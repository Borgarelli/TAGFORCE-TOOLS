import struct

PT_LOAD = 1
SHT_PROGBITS = 1
SHT_PSPREL = 0x700000A0
SHF_WRITE_ALLOC = 0x3
R_MIPS_32, R_MIPS_HI16, R_MIPS_LO16 = 2, 5, 6


def _align(n, a):
    return (n + a - 1) & ~(a - 1)


class PrxPatcher:
    def __init__(self, data):
        self.data = bytearray(data)
        e = self.data
        self.phoff = struct.unpack_from("<I", e, 0x1C)[0]
        self.shoff = struct.unpack_from("<I", e, 0x20)[0]
        self.phnum = struct.unpack_from("<H", e, 0x2C)[0]
        self.shnum = struct.unpack_from("<H", e, 0x30)[0]
        self.shstrndx = struct.unpack_from("<H", e, 0x32)[0]
        self.phdrs = [list(struct.unpack_from("<8I", e, self.phoff + i * 32)) for i in range(self.phnum)]
        self.shdrs = [list(struct.unpack_from("<10I", e, self.shoff + i * 40)) for i in range(self.shnum)]
        self.blob = bytearray()
        self.new_relocs = []
        loads = [p for p in self.phdrs if p[0] == PT_LOAD]
        end = max(p[2] + p[5] for p in loads)
        self.seg_vaddr = _align(end, 16)
        self.seg_index = len(self.phdrs)

    def seg_va(self, i):
        return self.phdrs[i][2]

    def file_off(self, va):
        for t, off, vaddr, _, filesz, _, _, _ in self.phdrs:
            if t == PT_LOAD and vaddr <= va < vaddr + filesz:
                return off + va - vaddr
        raise ValueError(f"{va:#x} fora dos segmentos")

    def u32(self, va):
        return struct.unpack_from("<I", self.data, self.file_off(va))[0]

    def put32(self, va, value):
        struct.pack_into("<I", self.data, self.file_off(va), value & 0xFFFFFFFF)

    def add_data(self, payload, align=16):
        pad = _align(len(self.blob), align) - len(self.blob)
        self.blob += bytes(pad)
        offset = len(self.blob)
        self.blob += payload
        return self.seg_vaddr + offset

    def add_pointer_reloc(self, va, target_segment=0):
        self.new_relocs.append((va - self.seg_vaddr, R_MIPS_32 | self.seg_index << 8 | target_segment << 16))

    def _reloc_sections(self):
        for i, s in enumerate(self.shdrs):
            if s[1] == SHT_PSPREL:
                yield i, s

    def retarget_hilo(self, hi_va, lo_va, new_target):
        rel = new_target - self.seg_vaddr
        lo = rel & 0xFFFF
        hi = ((rel + 0x8000) >> 16) & 0xFFFF
        self.put32(hi_va, (self.u32(hi_va) & 0xFFFF0000) | hi)
        self.put32(lo_va, (self.u32(lo_va) & 0xFFFF0000) | lo)
        found = set()
        for _, s in self._reloc_sections():
            for k in range(s[5] // 8):
                o = s[4] + k * 8
                r_off, info = struct.unpack_from("<II", self.data, o)
                if r_off in (hi_va, lo_va) and (info >> 8) & 0xFF == 0 and info & 0xFF in (R_MIPS_HI16, R_MIPS_LO16):
                    info = (info & 0xFF00FFFF) | self.seg_index << 16
                    struct.pack_into("<II", self.data, o, r_off, info)
                    found.add(r_off)
        missing = {hi_va, lo_va} - found
        if missing:
            raise ValueError(f"relocação HI/LO não encontrada para {[hex(m) for m in missing]}")

    def patch_imm16(self, va, value):
        self.put32(va, (self.u32(va) & 0xFFFF0000) | (value & 0xFFFF))

    def build(self, reserve=0x4000):
        self.blob += bytes(reserve)
        out = bytearray(self.data)
        blob_off = _align(len(out), 16)
        out += bytes(blob_off - len(out)) + self.blob
        phdrs = [list(p) for p in self.phdrs]
        phdrs.append([PT_LOAD, blob_off, self.seg_vaddr, 0, len(self.blob), len(self.blob), 6, 16])

        rel_off = _align(len(out), 16)
        rel_data = b"".join(struct.pack("<II", o, i) for o, i in self.new_relocs)
        extra = getattr(self, "extra_relocs", [])
        rel0_off = _align(rel_off + len(rel_data), 16)
        rel0_data = b"".join(struct.pack("<II", o, i) for o, i in extra)
        out += bytes(rel_off - len(out)) + rel_data
        out += bytes(rel0_off - len(out)) + rel0_data

        shdrs = [list(s) for s in self.shdrs]
        names = bytearray(self._section_bytes(self.shstrndx))
        blob_name = len(names)
        names += b".tfdata\0"
        rel_name = len(names)
        names += b".rel.tfdata\0"
        str_off = _align(len(out), 4)
        out += bytes(str_off - len(out)) + names
        shdrs[self.shstrndx][4] = str_off
        shdrs[self.shstrndx][5] = len(names)
        blob_sec = len(shdrs)
        shdrs.append([blob_name, SHT_PROGBITS, SHF_WRITE_ALLOC, self.seg_vaddr, blob_off, len(self.blob), 0, 0, 16, 0])
        shdrs.append([rel_name, SHT_PSPREL, 0, 0, rel_off, len(rel_data), 0, blob_sec, 4, 8])
        if rel0_data:
            shdrs.append([rel_name, SHT_PSPREL, 0, 0, rel0_off, len(rel0_data), 0, 1, 4, 8])

        ph_off = _align(len(out), 4)
        out += bytes(ph_off - len(out))
        for p in phdrs:
            out += struct.pack("<8I", *p)
        sh_off = _align(len(out), 4)
        out += bytes(sh_off - len(out))
        for s in shdrs:
            out += struct.pack("<10I", *s)

        struct.pack_into("<I", out, 0x1C, ph_off)
        struct.pack_into("<I", out, 0x20, sh_off)
        struct.pack_into("<H", out, 0x2C, len(phdrs))
        struct.pack_into("<H", out, 0x30, len(shdrs))
        return bytes(out)

    def _section_bytes(self, i):
        s = self.shdrs[i]
        return self.data[s[4]:s[4] + s[5]]


R_MIPS_26 = 4
REG = {"zero": 0, "a0": 4, "a1": 5, "a2": 6, "a3": 7, "s4": 20, "ra": 31}


def enc_lui(rt, imm):
    return 0x3C000000 | REG[rt] << 16 | (imm & 0xFFFF)


def enc_addiu(rt, rs, imm):
    return 0x24000000 | REG[rs] << 21 | REG[rt] << 16 | (imm & 0xFFFF)


def enc_move(rd, rs):
    return 0x00000025 | REG[rs] << 21 | REG[rd] << 11


def enc_jal(target):
    return 0x0C000000 | ((target >> 2) & 0x03FFFFFF)


def enc_j(target):
    return 0x08000000 | ((target >> 2) & 0x03FFFFFF)


def _neutralize_reloc(p, va, types):
    for _, s in p._reloc_sections():
        for k in range(s[5] // 8):
            o = s[4] + k * 8
            r_off, info = struct.unpack_from("<II", p.data, o)
            if r_off == va and (info >> 8) & 0xFF == 0 and info & 0xFF in types:
                struct.pack_into("<II", p.data, o, r_off, info & 0xFFFF0000)
                return True
    return False


def trampoline_lookup(p, site, resume, table_va, count, call, a3, a0_from="s4"):
    tramp = p.add_data(bytes(36), align=16)
    rel = table_va - p.seg_vaddr
    code = [
        enc_lui("a1", ((rel + 0x8000) >> 16) & 0xFFFF),
        enc_addiu("a1", "a1", rel & 0xFFFF),
        enc_move("a0", a0_from),
        enc_addiu("a2", "zero", count),
        enc_jal(call),
        enc_addiu("a3", "zero", a3),
        enc_j(resume),
        0,
    ]
    start = tramp - p.seg_vaddr
    p.blob[start:start + 32] = b"".join(struct.pack("<I", w) for w in code)
    seg = p.seg_index
    p.new_relocs.append((start + 0, R_MIPS_HI16 | seg << 8 | seg << 16))
    p.new_relocs.append((start + 4, R_MIPS_LO16 | seg << 8 | seg << 16))
    p.new_relocs.append((start + 16, R_MIPS_26 | seg << 8 | 0 << 16))
    p.new_relocs.append((start + 24, R_MIPS_26 | seg << 8 | 0 << 16))
    if not _neutralize_reloc(p, site, (R_MIPS_LO16,)):
        raise ValueError(f"relocação LO16 não encontrada em {site:#x}")
    p.put32(site, enc_j(start))
    p.extra_relocs = getattr(p, "extra_relocs", []) + [(site, R_MIPS_26 | 0 << 8 | seg << 16)]
    return tramp


def redirect_call(p, site, new_target):
    ins = p.u32(site)
    if ins >> 26 not in (2, 3):
        raise ValueError(f"{site:#x} não é j/jal")
    for _, s in p._reloc_sections():
        for k in range(s[5] // 8):
            o = s[4] + k * 8
            r_off, info = struct.unpack_from("<II", p.data, o)
            if r_off == site and (info >> 8) & 0xFF == 0 and info & 0xFF == R_MIPS_26:
                struct.pack_into("<II", p.data, o, r_off, (info & 0xFF00FFFF) | p.seg_index << 16)
                p.put32(site, (ins & 0xFC000000) | (((new_target - p.seg_vaddr) >> 2) & 0x03FFFFFF))
                return
    raise ValueError(f"relocação R_MIPS_26 não encontrada em {site:#x}")


def insert_call(p, site, new_target, delay_insn=None):
    p.put32(site, enc_jal(new_target - p.seg_vaddr))
    if delay_insn is not None:
        p.put32(site + 4, delay_insn)
    p.extra_relocs = getattr(p, "extra_relocs", []) + [(site, R_MIPS_26 | 0 << 8 | p.seg_index << 16)]


def call_sites(p, target):
    t = p.phdrs[0]
    return [va for va in range(t[2], t[2] + t[4], 4)
            if p.u32(va) >> 26 in (2, 3) and (p.u32(va) & 0x03FFFFFF) << 2 == target]
