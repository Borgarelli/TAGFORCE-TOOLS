import struct

from PIL import Image


def _rgb565(c):
    r, g, b = (c >> 11) & 31, (c >> 5) & 63, c & 31
    return (r << 3 | r >> 2, g << 2 | g >> 4, b << 3 | b >> 2)


def _palette(c0, c1):
    a, b = _rgb565(c0), _rgb565(c1)
    if c0 > c1:
        return [a, b,
                tuple((2 * x + y) // 3 for x, y in zip(a, b)),
                tuple((x + 2 * y) // 3 for x, y in zip(a, b))]
    return [a, b, tuple((x + y) // 2 for x, y in zip(a, b)), (0, 0, 0)]


def decode_psp_dxt1(data, width, height):
    img = Image.new("RGB", (width, height))
    px = img.load()
    bw = width // 4
    for bi in range((width // 4) * (height // 4)):
        idx, c0, c1 = struct.unpack_from("<IHH", data, bi * 8)
        pal = _palette(c0, c1)
        bx, by = (bi % bw) * 4, (bi // bw) * 4
        for p in range(16):
            px[bx + p % 4, by + p // 4] = pal[(idx >> (2 * p)) & 3]
    return img


def _to565(rgb):
    r, g, b = rgb
    return (r >> 3) << 11 | (g >> 2) << 5 | (b >> 3)


def encode_psp_dxt1(img):
    img = img.convert("RGB")
    width, height = img.size
    px = img.load()
    out = bytearray()
    for by in range(0, height, 4):
        for bx in range(0, width, 4):
            block = [px[bx + i % 4, by + i // 4] for i in range(16)]
            lum = [0.299 * r + 0.587 * g + 0.114 * b for r, g, b in block]
            hi = block[lum.index(max(lum))]
            lo = block[lum.index(min(lum))]
            c0, c1 = _to565(hi), _to565(lo)
            if c0 < c1:
                c0, c1 = c1, c0
            if c0 == c1:
                idx = 0
            else:
                pal = _palette(c0, c1)
                idx = 0
                for i, p in enumerate(block):
                    best = min(range(4), key=lambda k: sum((x - y) ** 2 for x, y in zip(p, pal[k])))
                    idx |= best << (2 * i)
            out += struct.pack("<IHH", idx, c0, c1)
    return bytes(out)
