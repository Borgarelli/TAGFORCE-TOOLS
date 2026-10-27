import struct
from dataclasses import dataclass

DUELENG = "PSP_GAME/USRDIR/gmodule/rel_DuelEng.prx"
SEG_OFFSET = 0x98
DATA_START = 0x46F1E4
DATA_END = 0x4DD038

EFFECT_TABLES = {
    0x48EBB0: "tipo0",
    0x4998DC: "tipo1",
    0x4A5D30: "tipo2",
    0x4ADC24: "tipo3-zona10/11",
    0x4ADD60: "tipo3",
}
PARAM_TABLE = 0x47FF0C


@dataclass
class Table:
    addr: int
    stride: int
    count: int
    counted: bool
    id_width: int

    def ids(self, eng):
        fmt = "<H" if self.id_width == 2 else "<I"
        return [struct.unpack_from(fmt, eng.data, eng.off(self.addr + i * self.stride))[0]
                for i in range(self.count)]

    def rows(self, eng):
        return [eng.data[eng.off(self.addr + i * self.stride):eng.off(self.addr + (i + 1) * self.stride)]
                for i in range(self.count)]


class Engine:
    def __init__(self, data):
        self.data = data

    def off(self, va):
        return va + SEG_OFFSET

    def u32(self, va):
        return struct.unpack_from("<I", self.data, self.off(va))[0]

    def counted_table(self, addr, stride, id_width=4):
        return Table(addr, stride, self.u32(addr - 4), True, id_width)

    def effect_tables(self):
        return {name: self.counted_table(a, 24) for a, name in EFFECT_TABLES.items()}

    def discover(self, min_rows=8, id_range=(3000, 0x4000)):
        found = []
        va = DATA_START
        while va < DATA_END - 8:
            n = self.u32(va)
            if min_rows <= n < 4000:
                for stride in (4, 6, 8, 12, 16, 20, 24, 32):
                    end = va + 4 + n * stride
                    if end > DATA_END:
                        continue
                    for w in (2, 4):
                        fmt = "<H" if w == 2 else "<I"
                        ids = [struct.unpack_from(fmt, self.data, self.off(va + 4 + i * stride))[0]
                               for i in range(n)]
                        if all(id_range[0] <= x < id_range[1] for x in ids) and ids == sorted(ids):
                            found.append(Table(va + 4, stride, n, True, w))
                            break
                    else:
                        continue
                    break
            va += 4
        return found

    def replace_orphan_row(self, table, orphan_id, new_row):
        rows = table.rows(self)
        idx = next(i for i, r in enumerate(rows) if struct.unpack_from("<I", r)[0] == orphan_id)
        del rows[idx]
        new_id = struct.unpack_from("<I", new_row)[0]
        pos = next((i for i, r in enumerate(rows) if struct.unpack_from("<I", r)[0] > new_id), len(rows))
        rows.insert(pos, bytes(new_row))
        blob = b"".join(rows)
        start = self.off(table.addr)
        data = bytearray(self.data)
        data[start:start + len(blob)] = blob
        self.data = bytes(data)
        return pos

    def _reloc_segment(self):
        phoff = struct.unpack_from("<I", self.data, 0x1C)[0]
        phnum = struct.unpack_from("<H", self.data, 0x2C)[0]
        for i in range(phnum):
            t, off, _, _, filesz, _, _, _ = struct.unpack_from("<8I", self.data, phoff + i * 32)
            if t == 0x700000A0:
                return off, filesz // 8
        raise ValueError("segmento de relocação não encontrado")

    def relocate_effect_table(self, table):
        off, n = self._reloc_segment()
        lo, hi = table.addr, table.addr + table.count * table.stride
        slots = [i for i in range(n)
                 if lo <= struct.unpack_from("<I", self.data, off + i * 8)[0] < hi]
        wanted = []
        for r in range(table.count):
            for k in range(1, table.stride // 4):
                va = table.addr + r * table.stride + k * 4
                if self.u32(va):
                    wanted.append(va)
        if len(wanted) > len(slots):
            raise ValueError(f"faltam {len(wanted) - len(slots)} entradas de relocação")
        data = bytearray(self.data)
        for i, slot in enumerate(slots):
            entry = (wanted[i], 0x2) if i < len(wanted) else (0, 0)
            struct.pack_into("<II", data, off + slot * 8, *entry)
        self.data = bytes(data)
        return len(wanted), len(slots)

    def profile(self, card_id, tables):
        out = []
        for t in tables:
            for i, x in enumerate(t.ids(self)):
                if x == card_id:
                    row = self.data[self.off(t.addr + i * t.stride):self.off(t.addr + (i + 1) * t.stride)]
                    out.append((t, i, row))
        return out
