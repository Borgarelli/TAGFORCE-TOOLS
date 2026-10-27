import sys

sys.path.insert(0, __file__.rsplit("/", 2)[0])
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from ppsspp import Emu
from tagforce import loadsim

SEGMENT = 0x55BD30
EMUHACK = 0x68


def hotpatch(old_prx, new_prx, module="modduel_eng"):
    e = Emu(timeout=30)
    base = e.module_base(module)
    old = loadsim.load(old_prx, base)[0]
    new = loadsim.load(new_prx, base)[0]
    new = new[:len(new.rstrip(b"\0")) + 4]
    size = next(m["size"] for m in e.modules() if m["name"] == module)
    if len(new) > size and len(new) > len(old):
        spill = e.read(base + max(size, len(old)), len(new) - max(size, len(old)))
        if spill.strip(b"\0"):
            raise RuntimeError("segmento novo passa do módulo carregado: reinicie com a ISO nova")
    diffs = [o for o in range(0, SEGMENT, 4) if old[o:o + 4] != new[o:o + 4]]
    for o in diffs:
        live = e.read(base + o, 4)
        if live != bytes(old[o:o + 4]) and live[3] != EMUHACK:
            raise RuntimeError(f"memória viva em {o:#x} não bate com a PRX antiga")
    e.pause()
    try:
        e.write(base + SEGMENT, bytes(new[SEGMENT:]))
        for o in diffs:
            e.write(base + o, bytes(new[o:o + 4]))
    finally:
        e.resume()
    return diffs


if __name__ == "__main__":
    d = hotpatch(open(sys.argv[1], "rb").read(), open(sys.argv[2], "rb").read())
    print(len(d), "palavras + segmento novo aplicados")
