import struct
from dataclasses import dataclass

SECTOR = 2048


@dataclass
class IsoEntry:
    path: str
    lba: int
    size: int
    is_dir: bool
    record_offset: int


class Iso:
    def __init__(self, path):
        self.path = path
        self.f = open(path, "rb")
        pvd = self._read(16 * SECTOR, SECTOR)
        if pvd[0] != 1 or pvd[1:6] != b"CD001":
            raise ValueError("não é uma ISO9660")
        root = pvd[156:156 + 34]
        lba, size = struct.unpack_from("<I", root, 2)[0], struct.unpack_from("<I", root, 10)[0]
        self.root = IsoEntry("/", lba, size, True, 16 * SECTOR + 156)

    def close(self):
        self.f.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()

    def _read(self, offset, size):
        self.f.seek(offset)
        return self.f.read(size)

    def _children(self, d):
        data = self._read(d.lba * SECTOR, d.size)
        pos = 0
        while pos < len(data):
            n = data[pos]
            if n == 0:
                pos = (pos // SECTOR + 1) * SECTOR
                continue
            rec = data[pos:pos + n]
            lba = struct.unpack_from("<I", rec, 2)[0]
            size = struct.unpack_from("<I", rec, 10)[0]
            flags = rec[25]
            name_len = rec[32]
            raw = rec[33:33 + name_len]
            if raw not in (b"\x00", b"\x01"):
                name = raw.decode("ascii").split(";")[0]
                base = "" if d.path == "/" else d.path
                yield IsoEntry(f"{base}/{name}", lba, size, bool(flags & 2), d.lba * SECTOR + pos)
            pos += n

    def walk(self, d=None):
        d = d or self.root
        for e in self._children(d):
            yield e
            if e.is_dir:
                yield from self.walk(e)

    def find(self, path):
        cur = self.root
        for part in [p for p in path.split("/") if p]:
            for e in self._children(cur):
                if e.path.rsplit("/", 1)[-1].lower() == part.lower():
                    cur = e
                    break
            else:
                raise FileNotFoundError(path)
        return cur

    def read(self, path):
        e = self.find(path)
        return self._read(e.lba * SECTOR, e.size)

    def capacity(self, path):
        e = self.find(path)
        return -(-e.size // SECTOR) * SECTOR
