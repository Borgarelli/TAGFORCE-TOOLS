import struct
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from ppsspp import Emu
from tap import SHOTS, shrink
from xwdshot import capture

HAND_N, DECK_N = 0x557BA0, 0x557BA4


def run(out, steps):
    for step in steps:
        button, _, wait = step.partition(":")
        e = Emu(timeout=90)
        e.send("input.buttons.press", button=button, duration=15)
        time.sleep(float(wait or 2.5))
        e.ws.close()
    e = Emu(timeout=90)
    base = e.module_base("modduel_eng")
    if base:
        hand, deck = (struct.unpack("<I", e.read(base + a, 4))[0] for a in (HAND_N, DECK_N))
        print("mão", hand, "deck", deck)
    return shrink(capture(f"{SHOTS}/{out}.png"))


if __name__ == "__main__":
    print(run(sys.argv[1], sys.argv[2:]))
