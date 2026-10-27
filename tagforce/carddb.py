import re
import struct
from dataclasses import dataclass, field

TOKEN = re.compile(r"\$([dm])(\d{3,4})")


@dataclass
class Card:
    index: int
    w0: int
    w1: int
    genre: int
    name: str = ""
    desc: str = ""
    name_off: int = 0
    desc_off: int = 0

    @property
    def id(self):
        return self.w0 & 0x3FFF

    @property
    def atk(self):
        return ((self.w0 >> 14) & 0x1FF) * 10

    @property
    def defense(self):
        return (self.w0 >> 23) * 10

    @property
    def kind(self):
        return self.w1 & 0x7F

    @property
    def attribute(self):
        return (self.w1 >> 8) & 0x7

    @property
    def level(self):
        return (self.w1 >> 12) & 0xF

    @property
    def race(self):
        return (self.w1 >> 16) & 0x7F

    @property
    def scale_red(self):
        return (self.w1 >> 23) & 0xF

    @property
    def scale_blue(self):
        return (self.w1 >> 27) & 0x1F

    @property
    def flag7(self):
        return (self.w1 >> 7) & 1

    @property
    def flag11(self):
        return (self.w1 >> 11) & 1


def read_utf16z(buf, off):
    end = off
    while end + 1 < len(buf) and buf[end:end + 2] != b"\x00\x00":
        end += 2
    return buf[off:end].decode("utf-16le", errors="replace")


def _pad16(b):
    return bytes(b) + bytes(-len(b) % 16)


def huffman_decode(stream, tree, bit_off):
    out = []
    byte = bit_off >> 3
    bit = 7 - (bit_off & 7)
    node = 0
    while byte < len(stream):
        child = struct.unpack_from("<H", tree, node + ((stream[byte] >> bit) & 1) * 2)[0]
        if child == 0:
            ch = struct.unpack_from("<H", tree, node + 4)[0]
            if ch == 0:
                break
            out.append(ch)
            node = 0
            continue
        bit -= 1
        if bit < 0:
            byte += 1
            bit = 7
        node = child
    return "".join(map(chr, out))


@dataclass
class CardDb:
    files: dict
    cards: list = field(default_factory=list)
    same: list = field(default_factory=list)
    intid: list = field(default_factory=list)
    dirty: set = field(default_factory=set)

    @classmethod
    def load(cls, files):
        db = cls(files)
        prop = files["CARD_Prop.bin"]
        indx = files["CARD_Indx_R.bin"]
        genre = files["CARD_Genre.bin"]
        names = files["CARD_Name_R.bin"]
        desc = files["CARD_Desc_R.bin"]
        tree = files["CARD_Huff_R.bin"]
        for i in range(len(prop) // 8):
            w0, w1 = struct.unpack_from("<II", prop, i * 8)
            g = struct.unpack_from("<Q", genre, i * 8)[0]
            name_off, desc_off = struct.unpack_from("<II", indx, i * 8)
            db.cards.append(Card(i, w0, w1, g,
                                 read_utf16z(names, name_off),
                                 huffman_decode(desc, tree, desc_off),
                                 name_off, desc_off))
        s = files["CARD_Same.bin"]
        db.same = [struct.unpack_from("<HHH", s, o) for o in range(0, len(s) - 5, 6)]
        ii = files["CARD_IntID.bin"]
        db.intid = list(struct.unpack_from(f"<{len(ii) // 2}H", ii))
        return db

    @property
    def dictionary(self):
        if not hasattr(self, "_dict"):
            d = self.files["DICT_R.bin"]
            n, table, base = struct.unpack_from("<III", d, 0)
            offs = struct.unpack_from(f"<{n}I", d, table)
            self._dict = [read_utf16z(d, base + o) for o in offs]
        return self._dict

    def expand(self, text):
        names = getattr(self, "_names", None)
        if names is None:
            names = self._names = {c.id: c.name for c in self.cards}

        def repl(m):
            kind, num = m.group(1), int(m.group(2))
            if kind == "d":
                return self.dictionary[num] if num < len(self.dictionary) else m.group(0)
            return names.get(num, m.group(0))

        return TOKEN.sub(repl, text)

    def replace(self, index, w0, w1, name, desc, genre=0):
        c = self.cards[index]
        c.w0, c.w1, c.genre = w0, w1, genre
        c.name, c.desc = name, desc
        self.dirty.add(index)
        self.same = [s for s in self.same if c.id not in s[:2]]

    MIN_ID = 3459

    def free_ids(self):
        return [self.MIN_ID + i for i, x in enumerate(self.intid) if x == 0 and i > 0]

    def _aux(self, name):
        if not hasattr(self, "_aux_cache"):
            self._aux_cache = {}
        if name not in self._aux_cache:
            raw = self.files[name]
            self._aux_cache[name] = list(struct.unpack(f"<{len(raw) // 2}H", raw))
        return self._aux_cache[name]

    def add_card(self, card_id, w0, w1, name, desc, genre=0, pack=0):
        slot = card_id - self.MIN_ID
        if not 0 < slot < len(self.intid) or self.intid[slot] != 0:
            raise ValueError(f"id {card_id} não está livre")
        index = len(self.cards)
        w0 = (w0 & ~0x3FFF) | card_id
        card = Card(index, w0, w1, genre, name, desc)
        self.cards.append(card)
        self.intid[slot] = index
        self.dirty.add(index)
        for aux in ("CARD_Sort_R.bin", "CARD_Sort2_R.bin"):
            self._aux(aux).append(index)
        self._aux("CARD_Pack.bin").append(pack)
        return card

    def archetypes(self):
        d = self.files["CARD_Named.bin"]
        if not hasattr(self, "_named"):
            na, ne = struct.unpack_from("<HH", d, 0)
            heads = [struct.unpack_from("<HH", d, 4 + i * 4) for i in range(na)]
            ents = struct.unpack_from(f"<{ne}H", d, 4 + na * 4)
            self._named = [list(ents[s:s + c]) for s, c in heads]
        return self._named

    def add_archetype(self, member_ids):
        groups = self.archetypes()
        groups.append(sorted(member_ids))
        return len(groups) - 1

    def add_alias(self, child_id, mother_id):
        used = {t for c, m, t in self.same if m == mother_id and t & 0xFF}
        art = next((n for n in range(1, 8) if n not in used), None)
        if art is None:
            raise ValueError(f"carta {mother_id} já tem 7 artes alternativas")
        self.same = [s for s in self.same if s[0] != child_id]
        self.same.append((child_id, mother_id, art))
        self.same.sort(key=lambda s: s[0])
        return art

    def serialize(self):
        from .huffman import build_tree, encode_all, tree_codes

        out = dict(self.files)
        prop = bytearray()
        genre = bytearray()
        for c in self.cards:
            prop += struct.pack("<II", c.w0, c.w1)
            genre += struct.pack("<Q", c.genre)

        names = bytearray(self.files["CARD_Name_R.bin"])
        for i in sorted(self.dirty):
            c = self.cards[i]
            c.name_off = len(names)
            names += c.name.encode("utf-16le") + b"\x00\x00"

        tree = self.files["CARD_Huff_R.bin"]
        codes = tree_codes(tree)
        new_texts = [self.cards[i].desc for i in sorted(self.dirty)]
        if all(ord(ch) in codes for t in new_texts for ch in t):
            desc = bytearray(self.files["CARD_Desc_R.bin"])
            base = len(desc) * 8
            extra, offs = encode_all(new_texts, codes)
            desc += extra
            for i, o in zip(sorted(self.dirty), offs):
                self.cards[i].desc_off = base + o
        else:
            texts = [c.desc for c in self.cards]
            tree, codes = build_tree(texts)
            desc, offs = encode_all(texts, codes)
            desc = bytearray(desc)
            for c, o in zip(self.cards, offs):
                c.desc_off = o
            tree = _pad16(tree)
        desc = _pad16(desc)

        indx = b"".join(struct.pack("<II", c.name_off, c.desc_off) for c in self.cards)
        out["CARD_IntID.bin"] = struct.pack(f"<{len(self.intid)}H", *self.intid)
        for aux, values in getattr(self, "_aux_cache", {}).items():
            out[aux] = struct.pack(f"<{len(values)}H", *values)
        if hasattr(self, "_named"):
            heads, ents = [], []
            for g in self._named:
                heads.append((len(ents) if g else 0, len(g)))
                ents.extend(g)
            out["CARD_Named.bin"] = (struct.pack("<HH", len(heads), len(ents))
                                     + b"".join(struct.pack("<HH", *h) for h in heads)
                                     + struct.pack(f"<{len(ents)}H", *ents))
        same = b"".join(struct.pack("<HHH", *s) for s in sorted(self.same, key=lambda s: s[0]))

        out.update({
            "CARD_Prop.bin": bytes(prop),
            "CARD_Genre.bin": bytes(genre),
            "CARD_Name_R.bin": bytes(names),
            "CARD_Indx_R.bin": indx,
            "CARD_Desc_R.bin": bytes(desc),
            "CARD_Huff_R.bin": bytes(tree),
            "CARD_Same.bin": same + bytes(len(self.files["CARD_Same.bin"]) - len(same))
            if len(same) <= len(self.files["CARD_Same.bin"]) else same,
        })
        return out

    def by_id(self, card_id):
        return next((c for c in self.cards if c.id == card_id), None)

    def search(self, text):
        t = text.lower()
        return [c for c in self.cards if t in c.name.lower()]
