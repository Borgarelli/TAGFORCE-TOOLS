import io
import json
import os
import struct
import urllib.request

import numpy as np
from PIL import Image

from .dxt import decode_psp_dxt1, encode_psp_dxt1

ROOT = __file__.rsplit("/", 2)[0]
CACHE = os.path.join(ROOT, "cache")
ATLAS_MAP = os.path.join(ROOT, "re", "ghidra", "cardh_map.json")
KONAMI_HEADER = os.path.join(ROOT, "re", "konami_jpeg_header.bin")
SECTOR = 2048
ID_MIN = 0xD83
ART_SCALE = 84
URL_CROPPED = "https://images.ygoprodeck.com/images/cards_cropped/{}.jpg"
URL_FULL = "https://images.ygoprodeck.com/images/cards/{}.jpg"


def fetch(url, path):
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        req = urllib.request.Request(url, headers={"User-Agent": "tagforce-tools"})
        with urllib.request.urlopen(req, timeout=30) as r, open(path, "wb") as f:
            f.write(r.read())
    return Image.open(path).convert("RGB")


def artwork(passcode):
    return fetch(URL_CROPPED.format(passcode), os.path.join(CACHE, "art", f"{passcode}.jpg"))


def full_card(passcode):
    return fetch(URL_FULL.format(passcode), os.path.join(CACHE, "full", f"{passcode}.jpg"))


class Cip:
    def __init__(self, data):
        self.data = bytearray(data)
        self.slot_sectors = struct.unpack_from("<I", self.data, 0x20)[0]

    def entry(self, card_id):
        return struct.unpack_from("<I", self.data, 0x30 + (card_id - ID_MIN) * 8)[0]

    def slot(self, card_id):
        sector = self.entry(card_id) & 0x7FFFFFFF
        if not sector:
            return None
        return bytes(self.data[sector * SECTOR:(sector + self.slot_sectors) * SECTOR])

    def put(self, card_id, payload):
        size = self.slot_sectors * SECTOR
        if len(payload) > size:
            raise ValueError(f"imagem de {len(payload)} bytes não cabe no slot de {size}")
        sector = self.entry(card_id) & 0x7FFFFFFF
        if not sector:
            self.data += bytes(-len(self.data) % SECTOR)
            sector = len(self.data) // SECTOR
            self.data += bytes(size)
            struct.pack_into("<I", self.data, 0x30 + (card_id - ID_MIN) * 8, sector)
        start = sector * SECTOR
        self.data[start:start + size] = payload + bytes(size - len(payload))
        struct.pack_into("<I", self.data, 4, len(self.data))

    def bytes(self):
        return bytes(self.data)


def _stream(seed, n):
    x = seed
    out = bytearray(n)
    for i in range(n):
        x = ((x * 0xC6A1 + 0xD0F) & 0xFFFFFFFF) >> 1 & 0xFFFF
        out[i] = (x >> 2) & 0xFF
    return out


def konami_header():
    with open(KONAMI_HEADER, "rb") as f:
        return f.read()[:0xA0]


def decode_album(slot):
    seed = struct.unpack_from(">H", slot, 0x9E)[0]
    body = bytes(a ^ b for a, b in zip(slot[0xA0:], _stream(seed, len(slot) - 0xA0)))
    return Image.open(io.BytesIO(konami_header() + body)).convert("RGB")


def _konami_qtables():
    hdr = konami_header()
    p = hdr.index(b"\xff\xdb") + 4
    tables = []
    while len(tables) < 2:
        pq_tq = hdr[p]
        p += 1
        tables.append(list(hdr[p:p + 64]))
        p += 64
    return tables


def encode_album(art, slot_size, seed=0x1234):
    img = art.resize((256, 256), Image.LANCZOS)
    for blur in (0, 1, 2, 3):
        src = img if not blur else img.resize((256 - 32 * blur,) * 2, Image.LANCZOS).resize((256, 256), Image.LANCZOS)
        buf = io.BytesIO()
        src.save(buf, "JPEG", qtables=_konami_qtables(), subsampling="4:2:0", optimize=False)
        jpg = buf.getvalue()
        sof = jpg.index(b"\xff\xc0")
        hdr = konami_header()
        dht_rest = hdr[hdr.index(b"\xff\xc4"):]
        std_dht = jpg[jpg.index(b"\xff\xc4"):jpg.index(b"\xff\xda")]
        body = _merge_dht(std_dht) + jpg[sof:jpg.index(b"\xff\xc4")] + jpg[jpg.index(b"\xff\xda"):]
        payload = bytes(0x9E) + struct.pack(">H", seed)
        consumed = len(dht_rest)
        tail = body[consumed:]
        if 0xA0 + len(tail) <= slot_size:
            enc = bytes(a ^ b for a, b in zip(tail, _stream(seed, len(tail))))
            return payload + enc
    raise ValueError("arte não coube no slot do álbum")


def _merge_dht(segments):
    tables = b""
    p = 0
    while p < len(segments):
        assert segments[p:p + 2] == b"\xff\xc4"
        ln = struct.unpack_from(">H", segments, p + 2)[0]
        tables += segments[p + 4:p + 2 + ln]
        p += 2 + ln
    return b"\xff\xc4" + struct.pack(">H", len(tables) + 2) + tables


def build_mini(card_img):
    return encode_psp_dxt1(card_img.resize((64, 64), Image.LANCZOS))


def _atlas_regions():
    with open(ATLAS_MAP) as f:
        raw = {tuple(map(int, k.split(","))): tuple(v) for k, v in json.load(f).items()}
    regions = [
        [(bx, by) for bx in range(0, 80, 8) for by in range(0, 56, 8)],
        [(bx, by) for bx in range(80, 128, 8) for by in range(0, 16, 8)],
        [(bx, by) for bx in range(80, 112, 8) for by in range(24, 40, 8)],
    ]
    full = {}
    for blocks in regions:
        known = [(b, raw[b]) for b in blocks if b in raw]
        bx = np.array([b[0] for b, _ in known], dtype=float)
        by = np.array([b[1] for b, _ in known], dtype=float)
        mx = np.array([m[0] for _, m in known], dtype=float)
        my = np.array([m[1] for _, m in known], dtype=float)
        ax = np.polyfit(bx, mx, 1) if len(set(bx)) > 1 else (0.0, mx.mean())
        ay = np.polyfit(by, my, 1) if len(set(by)) > 1 else (0.0, my.mean())
        for b in blocks:
            full[b] = raw.get(b) or (int(round(np.polyval(ax, b[0]))), int(round(np.polyval(ay, b[1]))))
    return full


ART_SIZE = 80
ART_RECTS = [
    ((0, 0, 80, 60), (0, 0)),
    ((0, 60, 48, 68), (80, 0)),
    ((0, 68, 48, 76), (80, 8)),
    ((0, 76, 48, 80), (80, 16)),
    ((48, 60, 80, 64), (80, 20)),
    ((48, 64, 80, 72), (80, 24)),
    ((48, 72, 80, 80), (80, 32)),
]


def build_atlas(art, frame_atlas):
    canvas = art.resize((ART_SIZE, ART_SIZE), Image.LANCZOS)
    out = frame_atlas.copy()
    for box, dest in ART_RECTS:
        out.paste(canvas.crop(box), dest)
    return out


PIXELS_AT = 0x80
HEADER_END = 0x80


def gim_wrap(template_slot, atlas, slot_size):
    pixels = encode_psp_dxt1(atlas)
    return (template_slot[:HEADER_END] + pixels[HEADER_END - PIXELS_AT:])[:slot_size]


def decode_atlas(slot):
    pixels = slot[PIXELS_AT:]
    return decode_psp_dxt1(pixels + bytes(128 * 64 // 2 - len(pixels)), 128, 64)


def frame_median(cip_h, card_ids):
    stack = [np.asarray(decode_atlas(cip_h.slot(c)), dtype=np.uint8) for c in card_ids if cip_h.slot(c)]
    return Image.fromarray(np.median(np.stack(stack), axis=0).astype(np.uint8))


FRAME_GROUPS = {
    "normal": (0, 10), "effect": (1, 6, 7, 8, 9, 16, 24, 27, 28, 29, 30, 32), "fusion": (2, 3),
    "ritual": (4, 5), "synchro": (17, 18, 19, 21), "xyz": (22, 23), "pendulum": (25, 26),
    "spell": (13,), "trap": (14,), "tuner": (15,),
}


def frame_group(kind):
    for name, kinds in FRAME_GROUPS.items():
        if kind in kinds:
            return name
    return "effect"


class ArtPacker:
    def __init__(self, cip_m, cip_h, cip_j, db):
        self.m, self.h, self.j = Cip(cip_m), Cip(cip_h), Cip(cip_j)
        self.db = db
        self._frames = {}
        self.template = next(self.h.slot(c.id) for c in db.cards[1:] if self.h.slot(c.id))

    def frame(self, kind):
        group = frame_group(kind)
        if group not in self._frames:
            ids = [c.id for c in self.db.cards[1:] if frame_group(c.kind >> 1) == group][:150]
            self._frames[group] = frame_median(self.h, ids)
        return self._frames[group]

    def add(self, card_id, kind, passcode):
        art = artwork(passcode)
        card = full_card(passcode)
        self.m.put(card_id, build_mini(card))
        atlas = build_atlas(art, self.frame(kind))
        size = self.h.slot_sectors * SECTOR
        self.h.put(card_id, gim_wrap(self.template, atlas, size))
        self.j.put(card_id, encode_album(art, self.j.slot_sectors * SECTOR))

    def files(self):
        return self.m.bytes(), self.h.bytes(), self.j.bytes()
