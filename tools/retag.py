import struct
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from ppsspp import Emu

HAND = 0x557D24
DECK = 0x557F04
HAND_N = 0x557BA0
DECK_N = 0x557BA4
INST = 0x5596D4


def uid(w):
    return ((w & 0x3FFFFFFF) >> 22) * 2 - ((w >> 14) & 1)


def retag(e, base, addr, n, ids):
    ws = list(struct.unpack(f"<{n}I", e.read(addr, 4 * n)))
    for i, w in enumerate(ws):
        new = ids[i % len(ids)]
        ws[i] = (w & ~0x3FFF) | new
        ia = base + INST + uid(w) * 8
        iw = struct.unpack("<I", e.read(ia, 4))[0]
        e.write(ia, struct.pack("<I", (iw & ~0x1FFFF) | new))
    e.write(addr, struct.pack(f"<{n}I", *ws))


def main(hand_ids, deck_ids, player=0):
    e = Emu()
    base = e.module_base("modduel_eng")
    off = player * 0xD88
    e.pause()
    nh = struct.unpack("<I", e.read(base + HAND_N + off, 4))[0]
    nd = struct.unpack("<I", e.read(base + DECK_N + off, 4))[0]
    retag(e, base, base + HAND + off, nh, hand_ids)
    retag(e, base, base + DECK + off, nd, deck_ids)
    e.resume()
    print("mão", [w & 0x3FFF for w in struct.unpack(f"<{nh}I", e.read(base + HAND + off, 4 * nh))])


if __name__ == "__main__":
    hand = [int(x) for x in sys.argv[1].split(",")]
    deck = [int(x) for x in sys.argv[2].split(",")]
    main(hand, deck)
