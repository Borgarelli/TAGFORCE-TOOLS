import json
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from ppsspp import Emu

POINTS = {
    0x64968: "MOVE a0={a0} a1={a1} a2={a2} a3={a3} id={[0x095596D4+((a0&0x1FF)*8)]&0x3FFF}",
    0x660E0: "TRAMP a0={a0}",
    0x7EC9C: "ENQ a0={a0} a1={a1}",
    0x78EC0: "NONFIELD a0={a0} desc={[a1]}",
    0x55BE00: "HOOK a0={a0} desc={[a1]}",
}


def main(out, seconds=120):
    e = Emu()
    base = e.module_base("modduel_eng")
    fmt = {k: v.replace("0x095596D4", hex(base + 0x5596D4)) for k, v in POINTS.items()}
    for off, f in fmt.items():
        e.call("cpu.breakpoint.add", address=base + off, enabled=False, log=True, logFormat=f)
    print("pronto", flush=True)
    lines = []
    e.ws.settimeout(1)
    end = time.time() + seconds
    while time.time() < end:
        try:
            m = json.loads(e.ws.recv())
        except Exception:
            continue
        msg = m.get("message", "")
        if m.get("event") == "log" and any(t in msg for t in ("MOVE", "TRAMP", "ENQ", "NONFIELD", "HOOK")):
            lines.append(msg.strip())
    e.ws.settimeout(10)
    for off in fmt:
        e.call("cpu.breakpoint.remove", address=base + off)
    open(out, "w").write("\n".join(lines))
    print(len(lines), "linhas")


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]))
