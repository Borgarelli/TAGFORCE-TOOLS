import struct
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from ppsspp import Emu
from xwdshot import capture

SHOTS = "/tmp/claude-1000/-home-borgarelli-projetos/c16d3c8f-cd46-4e4f-abd2-edbf4c7312eb/scratchpad"
HAND_COUNT = 0x557BA0


def hand(e, base, player):
    return struct.unpack("<I", e.read(base + HAND_COUNT + player * 0xD88, 4))[0]


def main(routine, timeout=900):
    e = Emu()
    base = e.module_base("modduel_eng")
    e.add_breakpoint(base + routine)
    print("aguardando", hex(routine))
    if not e.wait_stepping(timeout=timeout):
        print("efeito não foi ativado no tempo limite")
        e.remove_breakpoint(base + routine)
        return
    r = e.regs()
    ctx = r["a0"]
    words = struct.unpack("<8H", e.read(ctx, 16))
    player = words[1] ^ words[5]
    before = [hand(e, base, 0), hand(e, base, 1)]
    print("ctx", [hex(w) for w in words], "jogador", player, "mão antes", before)
    capture(f"{SHOTS}/efeito_antes.png")
    e.remove_breakpoint(base + routine)
    e.resume()
    time.sleep(4)
    print("mão depois", [hand(e, base, 0), hand(e, base, 1)])
    capture(f"{SHOTS}/efeito_depois.png")


if __name__ == "__main__":
    main(int(sys.argv[1], 16))
