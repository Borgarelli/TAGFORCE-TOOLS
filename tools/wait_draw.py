import struct
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import retag
from ppsspp import Emu
from tap import shrink
from xwdshot import capture

SHOTS = "/tmp/claude-1000/-home-borgarelli-projetos/c16d3c8f-cd46-4e4f-abd2-edbf4c7312eb/scratchpad"
TEST_HAND = [5236, 4857, 3533, 3533, 3530, 3530]
TEST_DECK = [3533, 3530]
GY_N, GY = 0x557BA8, 0x55833C


def main(limit, target, press, hand_ids=TEST_HAND, deck_ids=TEST_DECK, gy_ids=None):
    e = Emu(timeout=30)
    base = e.module_base("modduel_eng")
    start = time.time()
    hand = 0
    while time.time() - start < limit:
        hand = struct.unpack("<I", e.read(base + retag.HAND_N, 4))[0]
        if hand >= target:
            break
        time.sleep(0.5)
        if press and int(time.time() - start) % 4 == 0:
            e.call("input.buttons.press", button="cross", duration=5)
    else:
        print("tempo esgotado, mão", hand)
        capture(f"{SHOTS}/wd.png")
        return
    print("mão", hand, "após", int(time.time() - start), "s")
    e.pause()
    nh = struct.unpack("<I", e.read(base + retag.HAND_N, 4))[0]
    nd = struct.unpack("<I", e.read(base + retag.DECK_N, 4))[0]
    retag.retag(e, base, base + retag.HAND, nh, hand_ids)
    retag.retag(e, base, base + retag.DECK, nd, deck_ids)
    if gy_ids:
        ng = struct.unpack("<I", e.read(base + GY_N, 4))[0]
        retag.retag(e, base, base + GY, min(ng, len(gy_ids)), gy_ids)
    e.resume()
    print("mão", [w & 0x3FFF for w in struct.unpack(f"<{nh}I", e.read(base + retag.HAND, 4 * nh))])
    time.sleep(6)
    shrink(capture(f"{SHOTS}/wd.png"))


if __name__ == "__main__":
    ids = [[int(x) for x in a.split(",")] for a in sys.argv[4:7]]
    main(float(sys.argv[1]), int(sys.argv[2]), sys.argv[3] == "press", *ids)
