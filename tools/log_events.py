import json
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from ppsspp import Emu

DISPATCH = 0x1A90C4
FORMAT = "EV {[a0]&0xFFFF} {([a0]>>16)&0xFFFF} {[a0+4]&0xFFFF} {([a0+4]>>16)&0xFFFF} {[a0+8]&0xFFFF}"


def main(out, max_seconds=600, idle_seconds=90, first_event_deadline=60):
    e = Emu()
    base = e.module_base("modduel_eng")
    if not base:
        print("motor de duelo não carregado")
        return
    e.call("cpu.breakpoint.add", address=base + DISPATCH, enabled=False, log=True, logFormat=FORMAT)
    seen = []
    start = last = time.time()
    next_check = start + 5
    reason = "limite de tempo"
    e.ws.settimeout(1)
    while time.time() - start < max_seconds:
        try:
            msg = json.loads(e.ws.recv())
        except Exception:
            msg = None
        if msg and msg.get("event") == "log" and "EV " in msg.get("message", ""):
            seen.append(msg["message"].split("EV ", 1)[1].strip())
            last = time.time()
        now = time.time()
        if not seen and now - start > first_event_deadline:
            reason = "nenhum evento no primeiro minuto"
            break
        if seen and now - last > idle_seconds:
            reason = "sem eventos por muito tempo"
            break
        if now >= next_check:
            next_check = now + 5
            e.ws.send(json.dumps({"event": "hle.module.list", "ticket": "mods"}))
            deadline = time.time() + 5
            while time.time() < deadline:
                try:
                    r = json.loads(e.ws.recv())
                except Exception:
                    continue
                if r.get("ticket") == "mods":
                    if not any(m.get("name") == "modduel_eng" for m in r.get("modules", [])):
                        reason = "duelo terminou"
                    break
                if r.get("event") == "log" and "EV " in r.get("message", ""):
                    seen.append(r["message"].split("EV ", 1)[1].strip())
                    last = time.time()
            if reason == "duelo terminou":
                break
    e.ws.settimeout(10)
    try:
        e.call("cpu.breakpoint.remove", address=base + DISPATCH)
    except Exception:
        pass
    with open(out, "w") as f:
        f.write("\n".join(seen))
    print(len(seen), "eventos; parou por:", reason)


if __name__ == "__main__":
    main(sys.argv[1])
