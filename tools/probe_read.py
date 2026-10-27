import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from ppsspp import Emu

EB = 0x8804000
READ = 0x32D28


def main(seconds=40):
    e = Emu()
    e.add_breakpoint(EB + READ)
    e.send("input.buttons.press", button="down", duration=240, ticket="x")
    log = []
    deadline = time.time() + seconds
    while time.time() < deadline:
        if not e.wait_stepping(timeout=3):
            continue
        r = e.regs()
        obj = r["a1"]
        flags = int.from_bytes(e.read(obj + 0x88, 4), "little") if 0x8800000 < obj < 0xA000000 else -1
        log.append((hex(r["ra"] - EB), hex(r["a2"]), hex(r["a3"]), hex(r["t0"]), hex(flags), hex(obj)))
        e.resume()
    e.remove_breakpoint(EB + READ)
    e.resume()
    for row in log:
        print(*row)


if __name__ == "__main__":
    main()
