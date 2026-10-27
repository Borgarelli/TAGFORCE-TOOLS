import struct

from .build import CARDINFO, victims
from .carddb import CardDb
from .edopro import ATTR_SPELL, KIND_SPELL, RACE_SPELL, EdoDb
from .ehp import Ehp
from .engine import DUELENG, Engine
from .iso import Iso
from .isopatch import copy_iso, replace_file

RAIGEKI_RESOLVE = 0xF1198
RAIGEKI_FILTER = 0x88EF4


def spell_prop(card_id):
    w0 = card_id & 0x3FFF
    w1 = 1 | KIND_SPELL << 1 | ATTR_SPELL << 7 | RACE_SPELL << 18
    return w0, w1


def build_raigeki_poc(src, dst, cdb, orphan_id=11427, skip=20):
    with Iso(src) as iso:
        ehp = Ehp.parse(iso.read(CARDINFO))
        eng = Engine(iso.read(DUELENG))
    db = CardDb.load(ehp.files)
    victim = victims(db, EdoDb(cdb).by_name())[skip]
    old_name = victim.name
    w0, w1 = spell_prop(victim.id)
    db.replace(victim.index, w0, w1, "Raigeki Teste",
               "Destrua todos os monstros que seu oponente controla. "
               "(Carta de teste: efeito do Raigeki ligado a um ID que não tinha efeito.)")
    ehp.files = db.serialize()

    table = eng.effect_tables()["tipo0"]
    row = struct.pack("<6I", victim.id, RAIGEKI_RESOLVE, RAIGEKI_FILTER, 0, 0, 0)
    pos = eng.replace_orphan_row(table, orphan_id, row)
    eng.relocate_effect_table(table)

    copy_iso(src, dst)
    m1 = replace_file(dst, CARDINFO, ehp.build())
    m2 = replace_file(dst, DUELENG, eng.data)
    return victim.id, old_name, pos, m1, m2
