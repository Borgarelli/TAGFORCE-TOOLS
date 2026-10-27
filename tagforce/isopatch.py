import os
import shutil
import struct

from .iso import SECTOR, Iso


def _both32(v):
    return struct.pack("<I", v) + struct.pack(">I", v)


def copy_iso(src, dst):
    if os.path.abspath(src) == os.path.abspath(dst):
        raise ValueError("a ISO de saída não pode ser a mesma da entrada")
    shutil.copyfile(src, dst)


def replace_file(iso_path, inner_path, data):
    with Iso(iso_path) as iso:
        e = iso.find(inner_path)
    allocated = -(-e.size // SECTOR) * SECTOR
    with open(iso_path, "r+b") as f:
        f.seek(0, os.SEEK_END)
        end = f.tell()
        is_last = e.lba * SECTOR + allocated >= end
        if len(data) <= allocated or is_last:
            lba = e.lba
            mode = "no lugar"
        else:
            lba = -(-end // SECTOR)
            mode = "no fim da ISO"
        f.seek(lba * SECTOR)
        f.write(data)
        f.write(bytes(-len(data) % SECTOR))
        if len(data) < allocated and lba == e.lba:
            f.write(bytes(allocated - len(data) - (-len(data) % SECTOR)))
        if is_last and lba == e.lba:
            f.truncate(f.tell())
        f.seek(e.record_offset + 2)
        f.write(_both32(lba))
        f.write(_both32(len(data)))
        f.seek(0, os.SEEK_END)
        total = f.tell() // SECTOR
        f.seek(16 * SECTOR + 80)
        f.write(_both32(total))
    return mode
