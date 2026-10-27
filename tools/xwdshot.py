import struct
import subprocess
import sys

from PIL import Image


def find_window(title="Tag Force"):
    out = subprocess.run(["xwininfo", "-root", "-tree"], capture_output=True, text=True).stdout
    for line in out.splitlines():
        if title in line:
            return line.split()[0]
    raise RuntimeError("janela do PPSSPP não encontrada")


def capture(path, window=None):
    window = window or find_window()
    raw = subprocess.run(["xwd", "-id", window, "-silent"], capture_output=True, check=True).stdout
    h = struct.unpack(">25I", raw[:100])
    header_size, width, height = h[0], h[4], h[5]
    bpp, bpl, ncolors = h[11], h[12], h[19]
    pixels = raw[header_size + ncolors * 12:]
    if bpp != 32:
        raise RuntimeError(f"bits por pixel não suportado: {bpp}")
    im = Image.frombuffer("RGBX", (width, height), pixels, "raw", "BGRX", bpl, 1).convert("RGB")
    im.save(path)
    return path


if __name__ == "__main__":
    print(capture(sys.argv[1]))
