import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])

from ppsspp import Emu
from xwdshot import capture

SHOTS = "/tmp/claude-1000/-home-borgarelli-projetos/c16d3c8f-cd46-4e4f-abd2-edbf4c7312eb/scratchpad"


def run(seq, out, wait=1.0):
    e = Emu()
    for tok in seq:
        if tok.startswith("w"):
            time.sleep(float(tok[1:]))
            continue
        name, _, n = tok.partition("*")
        for _ in range(int(n or 1)):
            e.press(name, frames=5, wait=wait)
    return capture(f"{SHOTS}/{out}.png")


if __name__ == "__main__":
    print(run(sys.argv[2:], sys.argv[1]))
