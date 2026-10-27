import sys
import time

import numpy as np
from PIL import Image

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from ppsspp import Emu
from xwdshot import capture

SHOTS = "/tmp/claude-1000/-home-borgarelli-projetos/c16d3c8f-cd46-4e4f-abd2-edbf4c7312eb/scratchpad"


def stable_capture(path, region=(0, 0, 300, 330), timeout=12):
    prev = None
    deadline = time.time() + timeout
    while time.time() < deadline:
        capture(path)
        cur = np.asarray(Image.open(path).crop(region), dtype=np.int16)
        if prev is not None and np.abs(cur - prev).mean() < 0.5:
            return path
        prev = cur
        time.sleep(0.7)
    return path


def step(button, out, wait=1.5):
    e = Emu()
    e.call("input.buttons.press", button=button, duration=15); time.sleep(wait)
    return stable_capture(f"{SHOTS}/{out}.png")


if __name__ == "__main__":
    print(step(sys.argv[1], sys.argv[2]))
