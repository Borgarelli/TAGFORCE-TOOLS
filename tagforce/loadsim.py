import struct

PT_LOAD, SHT_PSPREL = 1, 0x700000A0


def load(data, base=0x08900000):
    phoff = struct.unpack_from("<I", data, 0x1C)[0]
    phnum = struct.unpack_from("<H", data, 0x2C)[0]
    shoff = struct.unpack_from("<I", data, 0x20)[0]
    shnum = struct.unpack_from("<H", data, 0x30)[0]
    phdrs = [struct.unpack_from("<8I", data, phoff + i * 32) for i in range(phnum)]
    shdrs = [struct.unpack_from("<10I", data, shoff + i * 40) for i in range(shnum)]
    seg = {}
    top = 0
    for i, p in enumerate(phdrs):
        if p[0] == PT_LOAD:
            seg[i] = base + p[2]
            top = max(top, p[2] + p[5])
    mem = bytearray(top)
    for i, p in enumerate(phdrs):
        if p[0] == PT_LOAD:
            mem[p[2]:p[2] + p[4]] = data[p[1]:p[1] + p[4]]

    def rd(addr):
        return struct.unpack_from("<I", mem, addr - base)[0]

    def wr(addr, v):
        struct.pack_into("<I", mem, addr - base, v & 0xFFFFFFFF)

    for s in shdrs:
        if s[1] != SHT_PSPREL:
            continue
        if not shdrs[s[7]][2] & 2:
            continue
        rels = [struct.unpack_from("<II", data, s[4] + k * 8) for k in range(s[5] // 8)]
        for r, (off, info) in enumerate(rels):
            t, rw, rel = info & 0xF, (info >> 8) & 0xFF, (info >> 16) & 0xFF
            if rw not in seg:
                continue
            addr = off + seg[rw]
            to = seg.get(rel, 0)
            op = rd(addr)
            if t == 2:
                op += to
            elif t == 4:
                op = (op & 0xFC000000) | ((((op & 0x03FFFFFF) << 2) + to) >> 2 & 0x03FFFFFF)
            elif t == 5:
                cur = (op & 0xFFFF) << 16
                for t2 in range(r + 1, len(rels)):
                    o2, i2 = rels[t2]
                    if i2 & 0xF == 5:
                        continue
                    lo = struct.unpack("<h", struct.pack("<H", rd(o2 + seg[(i2 >> 8) & 0xFF]) & 0xFFFF))[0]
                    cur = (cur + lo + to) & 0xFFFFFFFF
                    break
                hi = ((cur + 0x8000) >> 16) & 0xFFFF
                op = (op & 0xFFFF0000) | hi
            elif t == 6:
                op = (op & 0xFFFF0000) | (((op & 0xFFFF) + to) & 0xFFFF)
            elif t == 0:
                continue
            wr(addr, op)
    return mem, base, seg


def hilo_value(mem, base, hi_va, lo_va):
    hi = struct.unpack_from("<I", mem, hi_va)[0] & 0xFFFF
    lo = struct.unpack("<h", struct.pack("<H", struct.unpack_from("<I", mem, lo_va)[0] & 0xFFFF))[0]
    return ((hi << 16) + lo) & 0xFFFFFFFF
