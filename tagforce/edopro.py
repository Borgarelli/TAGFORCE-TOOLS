import sqlite3
from dataclasses import dataclass

MONSTER, SPELL, TRAP = 0x1, 0x2, 0x4
NORMAL, EFFECT, FUSION, RITUAL = 0x10, 0x20, 0x40, 0x80
SPIRIT, UNION, GEMINI, TUNER = 0x200, 0x400, 0x800, 0x1000
SYNCHRO, TOKEN, QUICKPLAY, CONTINUOUS = 0x2000, 0x4000, 0x10000, 0x20000
EQUIP, FIELD, COUNTER, FLIP = 0x40000, 0x80000, 0x100000, 0x200000
TOON, XYZ, PENDULUM, SPSUMMON, LINK = 0x400000, 0x800000, 0x1000000, 0x2000000, 0x4000000

ATTRIBUTE = {0x10: 1, 0x20: 2, 0x02: 3, 0x04: 4, 0x01: 5, 0x08: 6, 0x40: 7}
ATTR_SPELL, ATTR_TRAP = 8, 9

RACE = {
    0x2000: 1, 0x10: 2, 0x8: 3, 0x80: 4, 0x40000: 5, 0x100: 6, 0x20: 7, 0x20000: 8,
    0x10000: 9, 0x800: 10, 0x4000: 11, 0x8000: 12, 0x400: 13, 0x40: 14, 0x1: 15,
    0x200: 16, 0x4: 17, 0x2: 18, 0x1000: 19, 0x80000: 20, 0x100000: 21, 0x800000: 22,
    0x200000: 23, 0x400000: 24,
}
RACE_SPELL, RACE_TRAP = 25, 26

ST_NORMAL, ST_FIELD, ST_CONTINUOUS, ST_RITUAL, ST_COUNTER, ST_EQUIP, ST_QUICKPLAY = range(7)

KIND = [
    (NORMAL | TOKEN, 10),
    (EFFECT | TUNER | FLIP, 32),
    (EFFECT | TUNER | SPSUMMON, 30),
    (EFFECT | TOON | SPSUMMON, 28),
    (EFFECT | SPIRIT | SPSUMMON, 29),
    (EFFECT | TUNER | SYNCHRO, 19),
    (EFFECT | SPSUMMON, 27),
    (NORMAL | PENDULUM, 25),
    (EFFECT | PENDULUM, 26),
    (EFFECT | XYZ, 23),
    (XYZ, 22),
    (EFFECT | SYNCHRO, 18),
    (SYNCHRO, 17),
    (NORMAL | TUNER, 15),
    (EFFECT | TUNER, 16),
    (EFFECT | FUSION, 3),
    (FUSION, 2),
    (EFFECT | RITUAL, 5),
    (RITUAL, 4),
    (EFFECT | TOON, 6),
    (EFFECT | SPIRIT, 7),
    (EFFECT | UNION, 8),
    (EFFECT | GEMINI, 9),
    (EFFECT | FLIP, 24),
    (EFFECT, 1),
    (NORMAL, 0),
]
KIND_SPELL, KIND_TRAP = 13, 14


@dataclass
class EdoCard:
    id: int
    alias: int
    setcode: int
    type: int
    atk: int
    defense: int
    level: int
    race: int
    attribute: int
    category: int
    name: str
    desc: str

    @property
    def lscale(self):
        return (self.level >> 24) & 0xFF

    @property
    def rscale(self):
        return (self.level >> 16) & 0xFF


def kind_index(t):
    if t & SPELL:
        return KIND_SPELL
    if t & TRAP:
        return KIND_TRAP
    for mask, k in KIND:
        if t & mask == mask:
            return k
    return 1


def st_icon(t):
    if t & FIELD:
        return ST_FIELD
    if t & CONTINUOUS:
        return ST_CONTINUOUS
    if t & RITUAL:
        return ST_RITUAL
    if t & COUNTER:
        return ST_COUNTER
    if t & EQUIP:
        return ST_EQUIP
    if t & QUICKPLAY:
        return ST_QUICKPLAY
    return ST_NORMAL


def stat10(v):
    if v < 0:
        return 0x1FF
    return min(v // 10, 0x1FE)


def encode_prop(c, tf_id):
    w0 = (tf_id & 0x3FFF) | stat10(c.atk) << 14 | stat10(c.defense) << 23
    w1 = 1 | kind_index(c.type) << 1
    if c.type & MONSTER:
        w1 |= ATTRIBUTE.get(c.attribute, 0) << 7
        w1 |= (c.level & 0xF) << 11
        w1 |= RACE.get(c.race, 0) << 18
        w1 |= (c.lscale & 0xF) << 23 | (c.rscale & 0x1F) << 27
    else:
        trap = bool(c.type & TRAP)
        w1 |= (ATTR_TRAP if trap else ATTR_SPELL) << 7
        icon = st_icon(c.type)
        w1 |= (icon & 3) << 16 | (icon >> 2) << 15
        w1 |= (RACE_TRAP if trap else RACE_SPELL) << 18
    return w0, w1


class EdoDb:
    def __init__(self, path):
        self.con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)

    def _rows(self, where="", args=()):
        q = ("select d.id, d.alias, d.setcode, d.type, d.atk, d.def, d.level, d.race, "
             "d.attribute, d.category, t.name, t.desc from datas d join texts t on t.id = d.id " + where)
        return [EdoCard(*r) for r in self.con.execute(q, args)]

    def get(self, card_id):
        r = self._rows("where d.id = ?", (card_id,))
        return r[0] if r else None

    def search(self, text):
        return self._rows("where t.name like ? and d.alias = 0", (f"%{text}%",))

    def by_name(self):
        out = {}
        for c in self._rows("where d.alias = 0"):
            out.setdefault(c.name.lower(), c)
        return out
