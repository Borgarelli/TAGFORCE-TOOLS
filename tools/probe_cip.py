import struct
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from ppsspp import Emu

RAM_START, RAM_END = 0x08800000, 0x0A000000


def find_tables(e, magic=b"CIP\x1a"):
    hits = []
    for base in range(RAM_START, RAM_END, 0x100000):
        chunk = e.read(base, 0x100000)
        i = chunk.find(magic)
        while i != -1:
            if i % 4 == 0:
                hits.append(base + i)
            i = chunk.find(magic, i + 1)
    return hits


def main(card_id, magic=b"CIP\x1a"):
    e = Emu()
    tables = find_tables(e, magic)
    print("tabelas na RAM:", [hex(t) for t in tables])
    for t in tables:
        hdr = struct.unpack("<12I", e.read(t, 48))
        entry = t + 0x30 + (card_id - hdr[5]) * 8
        print(hex(t), "id_min", hdr[5], "entrada", hex(entry), e.read(entry, 8).hex())
        e.add_mem_breakpoint(entry, 4, write=False, read=True)
    print("role até a carta no baú…")
    if e.wait_stepping(timeout=300):
        r = e.regs()
        print("lido por pc", hex(r["pc"]), "ra", hex(r["ra"]))
        for name in ("a0", "a1", "a2", "a3", "v0", "v1", "t0", "t1"):
            print(" ", name, hex(r[name]))
    for t in tables:
        hdr = struct.unpack("<12I", e.read(t, 48))
        e.remove_mem_breakpoint(t + 0x30 + (card_id - hdr[5]) * 8, 4)
    e.resume()


if __name__ == "__main__":
    main(int(sys.argv[1]))
