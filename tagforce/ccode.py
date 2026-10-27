import os
import struct
import subprocess

ZIG = os.path.expanduser("~/tools/zig-x86_64-linux-0.17.0/zig")
CFLAGS = ["-target", "mipsel-freestanding-none", "-mcpu=mips2", "-O2", "-fno-pic", "-mno-abicalls",
          "-G0", "-g0", "-fno-asynchronous-unwind-tables", "-fno-unwind-tables", "-ffreestanding",
          "-fno-builtin", "-fno-jump-tables"]

ENGINE_SYMBOLS = {
    "tf_state": 0x556F3C,
    "tf_scratch": 0x556F40,
    "tf_scratch2": 0x556F44,
    "tf_draw": 0x07C7A8,
    "tf_batch_begin": 0x07B4EC,
    "tf_batch_end": 0x07B45C,
    "tf_discard_choose": 0x1D9958,
    "tf_inst": 0x5596D4,
    "tf_banish": 0x060B74,
    "tf_enqueue_trigger": 0x07EC9C,
    "tf_has_lingering": 0x00E4EC,
    "tf_check_race": 0x039880,
    "tf_battle_destroy_check": 0x1B00DC,
    "tf_tribute_cost_filter": 0x08BD40,
    "tf_sub_state": 0x556F48,
    "tf_selected": 0x1B8CDC,
    "tf_card_orig_atk": 0x4DAB20,
    "tf_uid_pos": 0x01B060,
    "tf_apply_mod": 0x05DC7C,
    "tf_cost_banish_gy": 0x0A9A04,
    "tf_effect_filter": 0x170050,
    "tf_crit_banished": 0x182B68,
    "tf_cb_def_eq": 0x183034,
}

R_MIPS_32, R_MIPS_26, R_MIPS_HI16, R_MIPS_LO16 = 2, 4, 5, 6


def compile_c(src, out, defines=None):
    flags = [f"-D{k}={v}" for k, v in (defines or {}).items()]
    subprocess.run([ZIG, "cc", *CFLAGS, *flags, "-c", src, "-o", out], check=True,
                   stderr=subprocess.PIPE)
    return out


class ElfObject:
    def __init__(self, path):
        d = open(path, "rb").read()
        self.d = d
        shoff = struct.unpack_from("<I", d, 0x20)[0]
        n = struct.unpack_from("<H", d, 0x30)[0]
        si = struct.unpack_from("<H", d, 0x32)[0]
        self.sh = [struct.unpack_from("<10I", d, shoff + i * 40) for i in range(n)]
        names = self._raw(si)
        self.names = [names[s[0]:names.index(b"\0", s[0])].decode() for s in self.sh]
        self.symtab = next(i for i, s in enumerate(self.sh) if s[1] == 2)
        strtab = self._raw(self.sh[self.symtab][6])
        st = self.sh[self.symtab]
        self.symbols = []
        for k in range(st[5] // 16):
            name, value, size, info, other, shndx = struct.unpack_from("<IIIBBH", d, st[4] + k * 16)
            nm = strtab[name:strtab.index(b"\0", name)].decode()
            self.symbols.append((nm, value, info, shndx))

    def _raw(self, i):
        s = self.sh[i]
        return self.d[s[4]:s[4] + s[5]]

    def section(self, name):
        return self.names.index(name)

    def data(self, name):
        return self._raw(self.section(name))

    def relocs(self, name):
        target = self.section(name)
        out = []
        for i, s in enumerate(self.sh):
            if s[1] == 9 and s[7] == target:
                raw = self._raw(i)
                for k in range(len(raw) // 8):
                    off, info = struct.unpack_from("<II", raw, k * 8)
                    out.append((off, info & 0xFF, self.symbols[info >> 8]))
        return out

    def functions(self):
        text = self.section(".text")
        return {nm: v for nm, v, info, shndx in self.symbols if shndx == text and info & 0xF == 2}


def link_into(patcher, obj_path, symbols=ENGINE_SYMBOLS):
    obj = ElfObject(obj_path)
    for sec in obj.names:
        if sec.startswith(".rel") and sec not in (".rel.text",) and not sec.startswith(".rel.debug") \
                and sec not in (".rel.pdr", ".rel.eh_frame"):
            raise ValueError(f"seção não suportada: {sec}")
    for sec in (".data", ".bss", ".rodata"):
        if sec in obj.names and obj.data(sec).strip(b"\0"):
            raise ValueError(f"o efeito não pode usar {sec} (só código)")
    code = bytearray(obj.data(".text"))
    base = patcher.add_data(bytes(code), align=16)
    text_idx = obj.section(".text")
    pending_hi = []
    for off, typ, (name, value, info, shndx) in obj.relocs(".text"):
        va = base + off
        if shndx == text_idx:
            target, seg = base + value, patcher.seg_index
            target_rel = target - patcher.seg_vaddr
        elif name in symbols:
            target, seg = symbols[name], 0
            target_rel = target
        else:
            raise ValueError(f"símbolo desconhecido: {name}")
        ins = struct.unpack_from("<I", code, off)[0]
        if typ == R_MIPS_26:
            addend = (ins & 0x03FFFFFF) << 2
            ins = (ins & 0xFC000000) | (((target_rel + addend) >> 2) & 0x03FFFFFF)
        elif typ == R_MIPS_HI16:
            pending_hi.append((off, target_rel))
            continue
        elif typ == R_MIPS_LO16:
            lo_add = struct.unpack("<h", struct.pack("<H", ins & 0xFFFF))[0]
            full = target_rel + lo_add
            for hoff, _ in pending_hi:
                hins = struct.unpack_from("<I", code, hoff)[0]
                hins = (hins & 0xFFFF0000) | (((full + 0x8000) >> 16) & 0xFFFF)
                struct.pack_into("<I", code, hoff, hins)
                patcher.new_relocs.append((base + hoff - patcher.seg_vaddr,
                                           R_MIPS_HI16 | patcher.seg_index << 8 | seg << 16))
            pending_hi = []
            ins = (ins & 0xFFFF0000) | (full & 0xFFFF)
        elif typ == R_MIPS_32:
            ins = (ins + target_rel) & 0xFFFFFFFF
        else:
            raise ValueError(f"relocação não suportada: {typ}")
        struct.pack_into("<I", code, off, ins)
        patcher.new_relocs.append((va - patcher.seg_vaddr, typ | patcher.seg_index << 8 | seg << 16))
    start = base - patcher.seg_vaddr
    patcher.blob[start:start + len(code)] = code
    return {nm: base + v for nm, v in obj.functions().items()}
