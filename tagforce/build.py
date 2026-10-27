import re

from .carddb import CardDb
from .edopro import LINK, MONSTER, NORMAL, TOKEN, encode_prop
from .ehp import Ehp
from .iso import Iso
from .isopatch import copy_iso, replace_file

CARDINFO = "PSP_GAME/USRDIR/duelsys/cardinfo_jpn.ehp"


def victims(db, edo_by_name):
    referenced = {int(n) for c in db.cards for n in re.findall(r"\$m(\d{3,4})", c.desc)}
    related = {x for s in db.same for x in s[:2]}
    out = []
    for c in db.cards:
        level = (c.w1 >> 11) & 0xF
        if c.index == 0 or c.kind >> 1 != 0 or not 1 <= level <= 4:
            continue
        if c.id in referenced or c.id in related:
            continue
        e = edo_by_name.get(c.name.lower())
        if e is None or e.type != (MONSTER | NORMAL):
            continue
        out.append(c)
    return sorted(out, key=lambda c: (c.atk + c.defense, c.id))


def candidates(edo, query):
    return [c for c in edo.search(query) if not c.type & (LINK | TOKEN)]


def plan(db, edo, cards):
    pool = victims(db, edo.by_name())
    if len(pool) < len(cards):
        raise ValueError(f"vítimas insuficientes: {len(pool)} para {len(cards)} cartas")
    existing = {c.name.lower() for c in db.cards}
    todo = [c for c in cards if c.name.lower() not in existing]
    return list(zip(todo, pool))


def apply(db, pairs):
    for edo_card, victim in pairs:
        w0, w1 = encode_prop(edo_card, victim.id)
        desc = edo_card.desc.replace("\r\n", "\n").replace("\n", "\r\n")
        db.replace(victim.index, w0, w1, edo_card.name, desc)


def build(src_iso, dst_iso, pairs):
    with Iso(src_iso) as iso:
        ehp = Ehp.parse(iso.read(CARDINFO))
    db = CardDb.load(ehp.files)
    by_index = {c.index: c for c in db.cards}
    apply(db, [(e, by_index[v.index]) for e, v in pairs])
    ehp.files = db.serialize()
    data = ehp.build()
    copy_iso(src_iso, dst_iso)
    return replace_file(dst_iso, CARDINFO, data), len(data)
