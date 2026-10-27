import struct
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from ppsspp import Emu

COUNTS = 0x557BA0
LISTS = {"mão": (0, 0x557D24), "deck": (1, 0x557F04), "GY": (2, 0x55833C)}
PLAYER = 0xD88


def zones(player=0):
    e = Emu(timeout=30)
    base = e.module_base("modduel_eng") + player * PLAYER
    counts = struct.unpack("<4I", e.read(base + COUNTS, 16))
    out = {}
    for name, (k, addr) in LISTS.items():
        n = counts[k]
        ids = [w & 0x3FFF for w in struct.unpack(f"<{n}I", e.read(base + addr, 4 * n))] if n else []
        out[name] = ids if name != "deck" else n
    out["banidas?"] = counts[3]
    return out


if __name__ == "__main__":
    print(zones(int(sys.argv[1]) if len(sys.argv) > 1 else 0))
