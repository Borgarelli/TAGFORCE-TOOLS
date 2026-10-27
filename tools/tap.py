import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from ppsspp import Emu
from xwdshot import capture

SHOTS = "/tmp/claude-1000/-home-borgarelli-projetos/c16d3c8f-cd46-4e4f-abd2-edbf4c7312eb/scratchpad"


def tap(button, out, settle=4.0):
    e = Emu(timeout=90)
    e.send("input.buttons.press", button=button, duration=15)
    time.sleep(settle)
    return shrink(capture(f"{SHOTS}/{out}.png"))


def shrink(path, width=480):
    from PIL import Image
    img = Image.open(path)
    img.resize((width, img.height * width // img.width)).save(path)
    return path


if __name__ == "__main__":
    print(tap(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 4.0))
