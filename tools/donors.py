import re
import struct
import sys

sys.path.insert(0, __file__.rsplit("/", 2)[0])
from tagforce.carddb import CardDb
from tagforce.ehp import Ehp
from tagforce.engine import Engine
from tagforce.iso import Iso

ISO = "/home/borgarelli/Downloads/TFSP_Card_Editor/Yu-Gi-Oh! ARC-V TFSP New_Cards.iso"


def load():
    with Iso(ISO) as i:
        db = CardDb.load(Ehp.parse(i.read("PSP_GAME/USRDIR/duelsys/cardinfo_jpn.ehp")).files)
    e = Engine(open(__file__.rsplit("/", 2)[0] + "/re/bin/rel_DuelEng.prx", "rb").read())
    return db, e


def search(db, e, *patterns, limit=40):
    tabs = e.effect_tables()
    out = []
    for c in db.cards[1:]:
        t = db.expand(c.desc).replace("\r\n", " ")
        if all(re.search(p, t, re.I) for p in patterns):
            prof = [(n, [hex(x) for x in struct.unpack("<5I", row[4:])]) for n, tb in tabs.items()
                    for _, _, row in e.profile(c.id, [tb])]
            out.append((c, t, prof))
    for c, t, prof in out[:limit]:
        print(f"{c.id} {c.name} | {t[:230]}")
        print("     ", prof)
    print(len(out), "resultados")


if __name__ == "__main__":
    db, e = load()
    search(db, e, *sys.argv[1:])
