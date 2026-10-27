import struct
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from ppsspp import Emu

DISPATCH = 0x1A90C4


def wait_module(e, name, timeout=120):
    deadline = time.time() + timeout
    while time.time() < deadline:
        base = e.module_base(name)
        if base:
            return base
        time.sleep(0.5)
    raise TimeoutError(name)


def main():
    e = Emu()
    if not e.module_base("modduel_eng"):
        e.press("circle", frames=5, wait=1)
    base = wait_module(e, "modduel_eng")
    print("modduel_eng em", hex(base))
    e.add_breakpoint(base + DISPATCH)
    hits = []
    for _ in range(6):
        if not e.wait_stepping(timeout=180):
            print("sem acerto no despachante")
            break
        r = e.regs()
        ctx = r["a0"]
        raw = e.read(ctx, 0x40)
        words = struct.unpack("<16H", raw[:32])
        ra = r["ra"] - base
        print(f"pc={r['pc'] - base:#x} ra={ra:#x} ctx={ctx:#x} ctx[0..15]={[hex(w) for w in words]}")
        hits.append((ctx, words[0], ra))
        e.resume()
    e.remove_breakpoint(base + DISPATCH)
    if not hits:
        return
    ctx = hits[-1][0]
    e.add_mem_breakpoint(ctx, 2, write=True)
    print("vigiando escrita em", hex(ctx))
    for _ in range(4):
        if not e.wait_stepping(timeout=240):
            print("nenhuma escrita observada")
            break
        r = e.regs()
        new = struct.unpack("<H", e.read(ctx, 2))[0]
        print(f"escrita: pc={r['pc'] - base:#x} ra={r['ra'] - base:#x} valor atual={new:#x}")
        e.resume()
    e.remove_mem_breakpoint(ctx, 2)


if __name__ == "__main__":
    main()
