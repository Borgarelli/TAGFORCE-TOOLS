import base64
import itertools
import json
import os
import subprocess
import sys
import time

import websocket

URL = "ws://127.0.0.1:45695/debugger"
APP = "org.ppsspp.PPSSPP"


class Emu:
    def __init__(self, url=URL, timeout=90):
        deadline = time.time() + timeout
        while True:
            try:
                self.ws = websocket.create_connection(url, timeout=10)
                break
            except (OSError, websocket.WebSocketException):
                if time.time() > deadline:
                    raise
                time.sleep(1)
        self.seq = itertools.count(1)

    def call(self, event, **params):
        ticket = str(next(self.seq))
        self.ws.send(json.dumps({"event": event, "ticket": ticket, **params}))
        while True:
            msg = json.loads(self.ws.recv())
            if msg.get("ticket") == ticket:
                if msg.get("event") == "error":
                    raise RuntimeError(msg.get("message"))
                return msg

    def send(self, event, **params):
        self.ws.send(json.dumps({"event": event, **params}))

    def stepping(self):
        return self.call("cpu.status").get("stepping")

    def pause(self):
        if not self.stepping():
            self.send("cpu.stepping")
            while not self.stepping():
                time.sleep(0.05)

    def resume(self):
        if self.stepping():
            self.send("cpu.resume")
            while self.stepping():
                time.sleep(0.05)

    def screenshot(self, path):
        self.pause()
        try:
            r = self.call("gpu.buffer.screenshot", type="uri")
        finally:
            self.resume()
        data = r["uri"].split(",", 1)[1]
        with open(path, "wb") as f:
            f.write(base64.b64decode(data))
        return path

    def press(self, button, frames=6, wait=0.4):
        self.call("input.buttons.press", button=button, duration=frames)
        time.sleep(wait)

    def modules(self):
        return self.call("hle.module.list")["modules"]

    def module_base(self, name):
        for m in self.modules():
            if m.get("name") == name:
                return m["address"]
        return None

    def regs(self):
        cats = self.call("cpu.getAllRegs")["categories"]
        gpr = cats[0]
        return dict(zip(gpr["registerNames"], gpr["uintValues"]))

    def add_breakpoint(self, address, **opts):
        return self.call("cpu.breakpoint.add", address=address, **opts)

    def remove_breakpoint(self, address):
        return self.call("cpu.breakpoint.remove", address=address)

    def add_mem_breakpoint(self, address, size, write=True, read=False, **opts):
        return self.call("memory.breakpoint.add", address=address, size=size, write=write, read=read, **opts)

    def remove_mem_breakpoint(self, address, size):
        return self.call("memory.breakpoint.remove", address=address, size=size)

    def wait_stepping(self, timeout=60):
        deadline = time.time() + timeout
        while time.time() < deadline:
            if self.stepping():
                return True
            time.sleep(0.05)
        return False

    def write(self, address, data):
        return self.call("memory.write", address=address, base64=base64.b64encode(data).decode())

    def read(self, address, size):
        r = self.call("memory.read", address=address, size=size)
        return base64.b64decode(r["base64"])


def launch(iso):
    return subprocess.Popen(["flatpak", "run", "--user", APP, iso],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


if __name__ == "__main__":
    e = Emu()
    print(e.call("version"))
    print(e.call("game.status"))
    if len(sys.argv) > 1:
        print(e.screenshot(sys.argv[1]))
