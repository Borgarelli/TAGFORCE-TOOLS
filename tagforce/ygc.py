import struct

GAME_KEY = {1: 0x0573, 2: 0x5730, 3: 0x3750, 4: 0x7305, 5: 0x0375, 6: 0x5073, 7: 0x5037}
TFS = 7
M32 = 0xFFFFFFFF


def _lcg(x):
    return (x * 0x41C64E6D + 0x3039) & M32


def build_ygc(name, card_id, game=TFS):
    out = bytearray(b"YGTFh$\x00\x00")
    out += struct.pack("<I", len(name) * 12 + 0x2E)
    for _ in range(6):
        out += struct.pack("<H", len(name) + 1)
        for ch in name.encode("latin-1"):
            out += bytes((ch, 0))
        out += b"\x00\x00"
    out += bytes(10)
    hdr = struct.unpack_from("<I", out, 8)[0]
    assert hdr == len(out)
    out += struct.pack("<H", card_id) + bytes(4)

    total = len(out)
    plen = total - hdr
    if plen == 4:
        s = 0x5847
    else:
        s = 0x5847
        for i in range(plen - 4):
            s = (s + (out[hdr + i] >> (i & 3))) & 0xFFFF
    struct.pack_into("<H", out, total - 4, s)

    n = plen - 2
    state = _lcg(struct.unpack_from("<H", out, 4)[0])
    steps = (state >> 16) & 0x1FF
    if steps and n:
        states = []
        for _ in range(steps):
            states.append(state)
            state = (state * 0xC2A29A69 + 0xD3DC167E) & M32
        for st in reversed(states):
            x = _lcg(st)
            a = ((x >> 16) & 0x7FFF) % n + hdr
            b = ((_lcg(x) >> 16) & 0x7FFF) % n + hdr
            if max(a, b) < total:
                out[a], out[b] = out[b], out[a]

    h = 0x4654
    for byte in out[:hdr - 2]:
        h = (h + byte) & 0xFFFF
    struct.pack_into("<H", out, hdr - 2, h)

    k = GAME_KEY.get(game, 0x0573)
    for byte in out[:total - 2]:
        k = ~(k + byte) & M32
    struct.pack_into("<H", out, total - 2, k & 0xFFFF)
    return bytes(out)
