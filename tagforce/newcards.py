import os

from .build import CARDINFO, candidates
from .carddb import CardDb
from .eboot import EBOOT, raise_archetype_limit
from .edopro import LINK, EdoDb, encode_prop
from .ehp import Ehp
from .engine import DUELENG
from .iso import Iso
from .isopatch import copy_iso, replace_file

DEFAULT_CDB = os.path.expanduser("~/Downloads/ProjectIgnis/expansions/cards.cdb")
CLEAN_IDS = __file__.rsplit("/", 2)[0] + "/re/ghidra/free_ids_clean.json"


def clean_free_ids(db):
    import json
    with open(CLEAN_IDS) as f:
        clean = set(json.load(f))
    return [i for i in db.free_ids() if i in clean]


def candidates_with_tokens(edo, query):
    return [c for c in edo.search(query) if not c.type & LINK]


def add_from_edopro(db, edo_cards):
    existing = {c.name.lower() for c in db.cards}
    free = iter(clean_free_ids(db))
    added = []
    for e in edo_cards:
        if e.name.lower() in existing:
            continue
        nid = next(free)
        w0, w1 = encode_prop(e, nid)
        desc = e.desc.replace("\r\n", "\n").replace("\n", "\r\n")
        added.append((db.add_card(nid, w0, w1, e.name, desc), e))
        existing.add(e.name.lower())
    return added


def ensure_archetype(db, member_ids):
    groups = db.archetypes()
    member_set = set(member_ids)
    for idx, g in enumerate(groups):
        if member_set & set(g):
            groups[idx] = sorted(set(g) | member_set)
            return idx
    return db.add_archetype(member_ids)


CIPS = {
    "m": "PSP_GAME/USRDIR/card/cardm_j.cip",
    "h": "PSP_GAME/USRDIR/card/cardh_j.cip",
    "j": "PSP_GAME/USRDIR/card/cardj256_j.cip",
}


def build_new_cards(src, dst, cdb, query, archetype=True, images=True):
    from .images import ArtPacker
    with Iso(src) as iso:
        ehp = Ehp.parse(iso.read(CARDINFO))
        cips = {k: iso.read(p) for k, p in CIPS.items()} if images else {}
    db = CardDb.load(ehp.files)
    edo = EdoDb(cdb)
    added = add_from_edopro(db, candidates(edo, query))
    arch = db.add_archetype([c.id for c, _ in added]) if archetype else None
    packed = []
    if images and added:
        packer = ArtPacker(cips["m"], cips["h"], cips["j"], db)
        for card, e in added:
            packer.add(card.id, card.kind >> 1, e.id)
            packed.append(card.id)
        cips = dict(zip("mhj", packer.files()))
    ehp.files = db.serialize()
    copy_iso(src, dst)
    mode = replace_file(dst, CARDINFO, ehp.build())
    for k, data in cips.items():
        replace_file(dst, CIPS[k], data)
    return added, arch, mode


def build_full_iso(src, dst, query, effects_fn, cdb=DEFAULT_CDB, archetype=True, images=True):
    from .images import ArtPacker
    with Iso(src) as iso:
        ehp = Ehp.parse(iso.read(CARDINFO))
        prx = iso.read(DUELENG)
        eboot_raw = iso.read(EBOOT)
    db = CardDb.load(ehp.files)
    edo = EdoDb(cdb)
    edo_cards = candidates_with_tokens(edo, query)
    added = add_from_edopro(db, edo_cards)
    by_name = {c.name.lower(): c.id for c in db.cards}
    arch_ids = [by_name[e.name.lower()] for e in edo_cards if e.name.lower() in by_name]
    arch = ensure_archetype(db, arch_ids) if archetype else None
    cips = {}
    if images and added:
        with Iso(src) as iso:
            raw_cips = {k: iso.read(p) for k, p in CIPS.items()}
        packer = ArtPacker(raw_cips["m"], raw_cips["h"], raw_cips["j"], db)
        for card, e in added:
            packer.add(card.id, card.kind >> 1, e.id)
        cips = dict(zip("mhj", packer.files()))
    (out_prx, report), log = effects_fn(prx, db)
    eboot, _ = raise_archetype_limit(eboot_raw)
    copy_iso(src, dst)
    if added or archetype:
        ehp.files = db.serialize()
        replace_file(dst, CARDINFO, ehp.build())
    for k, data in cips.items():
        replace_file(dst, CIPS[k], data)
    mode = replace_file(dst, DUELENG, out_prx)
    replace_file(dst, EBOOT, eboot)
    return report, log, mode, [c.name for c, _ in added], arch
