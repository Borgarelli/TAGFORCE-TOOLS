import re
import struct
import sys

sys.path.insert(0, __file__.rsplit("/", 2)[0])
from tagforce.carddb import CardDb
from tagforce.ehp import Ehp
from tagforce.engine import DUELENG, Engine
from tagforce.iso import Iso

ISO = "/home/borgarelli/Downloads/TFSP_Card_Editor/Yu-Gi-Oh! ARC-V TFSP New_Cards.iso"
TABLES = {0: 0x48EBB0, 1: 0x4998DC, 2: 0x4A5D30, 3: 0x4ADD60}
CRITERIA, CRITERIA_N = 0x485AE0, 0xAA2


def load():
    with Iso(ISO) as iso:
        db = CardDb.load(Ehp.parse(iso.read("PSP_GAME/USRDIR/duelsys/cardinfo_jpn.ehp")).files)
        eng = Engine(iso.read(DUELENG))
    return db, eng


def rows(eng, card_id):
    out = []
    for kind, base in TABLES.items():
        n = struct.unpack_from("<I", eng.data, eng.off(base - 4))[0]
        for i in range(n):
            r = struct.unpack_from("<6I", eng.data, eng.off(base + i * 24))
            if r[0] == card_id:
                out.append((kind, r[1:]))
    return out


def criteria(eng, card_id):
    return [struct.unpack_from("<HHII", eng.data, eng.off(CRITERIA + i * 12))[1:]
            for i in range(CRITERIA_N)
            if struct.unpack_from("<H", eng.data, eng.off(CRITERIA + i * 12))[0] == card_id]


def report(db, eng, pattern, limit=6):
    hits = 0
    for c in db.cards[1:]:
        text = db.expand(c.desc).replace("\r\n", " ")
        m = re.search(pattern, text, re.I)
        if not m:
            continue
        r, k = rows(eng, c.id), criteria(eng, c.id)
        if not r:
            continue
        print(f"  {c.id} {c.name} | …{m.group(0)[:120]}")
        print("     linhas:", [(kd, [hex(x) for x in s]) for kd, s in r])
        print("     critérios:", [(hex(p), hex(f), hex(fl)) for p, f, fl in k])
        hits += 1
        if hits >= limit:
            break


if __name__ == "__main__":
    db, eng = load()
    for pat in sys.argv[1:]:
        print("===", pat)
        report(db, eng, pat)
