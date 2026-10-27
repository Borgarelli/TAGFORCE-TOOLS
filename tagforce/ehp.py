import struct
from dataclasses import dataclass

MAGIC = b"EHP\x03"


def _align16(n):
    return (n + 15) & ~15


@dataclass
class Ehp:
    tag: bytes
    files: dict

    @classmethod
    def parse(cls, data):
        if data[:4] != MAGIC:
            raise ValueError("EHP inválido")
        _, tag, count = struct.unpack_from("<I4sI", data, 4)
        files = {}
        for i in range(count):
            name_off, data_off = struct.unpack_from("<II", data, 0x10 + i * 8)
            end = data.index(b"\x00", name_off)
            name = data[name_off:end].decode("ascii")
            size = struct.unpack_from("<I", data, end + 1)[0]
            files[name] = data[data_off:data_off + size]
        return cls(tag, files)

    def build(self):
        names = list(self.files)
        table_size = (len(names) + 1) * 8
        out = bytearray(0x10 + table_size)
        offsets = []
        for name in names:
            name_off = len(out)
            out += name.encode("ascii") + b"\x00" + struct.pack("<I", len(self.files[name]))
            offsets.append([name_off, 0])
        out += bytes(_align16(len(out)) - len(out))
        for i, name in enumerate(names):
            offsets[i][1] = len(out)
            out += self.files[name]
            out += bytes(_align16(len(out)) - len(out))
        struct.pack_into("<4sI4sI", out, 0, MAGIC, len(out), self.tag, len(names))
        for i, (n, d) in enumerate(offsets):
            struct.pack_into("<II", out, 0x10 + i * 8, n, d)
        return bytes(out)
