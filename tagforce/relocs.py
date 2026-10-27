import struct
from collections import defaultdict
from dataclasses import dataclass

R_MIPS_NONE, R_MIPS_32, R_MIPS_26, R_MIPS_HI16, R_MIPS_LO16 = 0, 2, 4, 5, 6


@dataclass
class Ref:
    hi: int
    lo: int
    target: int


class RelocTable:
    def __init__(self, eng):
        self.eng = eng
        self.off, self.n = eng._reloc_segment()
        self.entries = [struct.unpack_from("<II", eng.data, self.off + i * 8) for i in range(self.n)]

    def insn(self, va):
        return self.eng.u32(va)

    def hilo_refs(self, window=0x800):
        if hasattr(self, "_refs"):
            return self._refs
        his = {o for o, i in self.entries if i & 0xFF == R_MIPS_HI16}
        refs = []
        for offset, info in self.entries:
            if info & 0xFF != R_MIPS_LO16:
                continue
            ins = self.insn(offset)
            base = (ins >> 21) & 0x1F
            lo_imm = struct.unpack("<h", struct.pack("<H", ins & 0xFFFF))[0]
            for va in range(offset - 4, max(offset - window, 0), -4):
                if va in his:
                    lui = self.insn(va)
                    if lui >> 26 == 0x0F and (lui >> 16) & 0x1F == base:
                        target = (((lui & 0xFFFF) << 16) + lo_imm) & 0xFFFFFFFF
                        refs.append(Ref(va, offset, target))
                        break
        self._refs = refs
        return refs

    def refs_into(self, lo, hi):
        out = defaultdict(list)
        for r in self.hilo_refs():
            if lo <= r.target < hi:
                out[r.target].append(r)
        return out
