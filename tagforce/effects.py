import struct
from dataclasses import dataclass, field

from .engine import Engine
from .prxpatch import PrxPatcher
from .relocs import RelocTable

EFFECT_TABLES = {
    0: 0x48EBB0,
    1: 0x4998DC,
    2: 0x4A5D30,
    3: 0x4ADD60,
    "3z": 0x4ADC24,
}
CUSTOM_TABLES = {
    0x472198: {"n": 0x67, "stride": 8, "imms": [(0x1B5C0, 0)], "extra_refs": [(0x1B5B0, 0x1B5B4, 8)]},
    0x485AE0: {"n": 0xAA2, "stride": 12, "imms": [(0x19B904, -1), (0x19BA04, 0)]},
}
TRAMPOLINE_TABLES = {
    0x474AF8: {"site": 0x660E0, "resume": 0x660F4, "n": 0x130, "stride": 4, "call": 0x4DABB0, "a3": 4},
}
TRIGGER_TABLE = 0x474AF8
TRIGGER_BANISHED = 0x800
PARAM_TABLE = 0x47FF0C
PARAM_COUNT = 0x10D
PARAM_COUNT_INSNS = (0xF4904, 0xF4948)


@dataclass
class EffectRow:
    card_id: int
    slots: tuple

    def pack(self):
        s = list(self.slots) + [0] * (5 - len(self.slots))
        return struct.pack("<6I", self.card_id, *s)


@dataclass
class EnginePatch:
    rows: dict = field(default_factory=dict)
    params: dict = field(default_factory=dict)
    list_adds: dict = field(default_factory=dict)

    def add_effect(self, kind, card_id, *slots):
        self.rows.setdefault(kind, []).append(EffectRow(card_id, slots))

    def set_param(self, card_id, value):
        self.params[card_id] = value

    list_meta: dict = field(default_factory=dict)
    c_objects: list = field(default_factory=list)

    tramp_adds: dict = field(default_factory=dict)
    hooks: dict = field(default_factory=dict)
    call_inserts: list = field(default_factory=list)

    def hook_calls(self, original, c_func):
        self.hooks[original] = c_func

    def insert_call(self, site, c_func, delay_insn=None):
        self.call_inserts.append((site, c_func, delay_insn))

    def add_trigger(self, card_id, flags, table=TRIGGER_TABLE):
        self.tramp_adds.setdefault(table, []).append(struct.pack("<HH", card_id, flags))

    def add_c(self, obj_path):
        self.c_objects.append(obj_path)

    def add_to_list(self, addr, record, meta=None, pointer_words=(), c_words=None):
        """c_words: {deslocamento: nome_da_função_C} — palavras preenchidas com o endereço
        de uma função C linkada (o restante do registro é copiado como está)."""
        entry = (bytes(record), list(pointer_words))
        if c_words:
            entry = entry + (dict(c_words),)
        self.list_adds.setdefault(addr, []).append(entry)
        if meta:
            self.list_meta[addr] = meta


def load_lists(path):
    import json
    with open(path) as f:
        raw = json.load(f)
    dedicated = {PARAM_TABLE, *EFFECT_TABLES.values(), *CUSTOM_TABLES}
    return {int(a, 16): (v["n"], v["stride"], v.get("sorted", True), v.get("unit", 1))
            for a, v in raw.items() if int(a, 16) not in dedicated}


def _list_ids(eng, addr, n, stride):
    return [struct.unpack_from("<H", eng.data, eng.off(addr + i * stride))[0] for i in range(n)]


def clone_card(eng, patch, lists, donor, new_id, kinds=None, with_lists=True, with_criteria=True):
    from .relocs import RelocTable
    rt = RelocTable(eng)
    ptr_relocs = {o for o, i in rt.entries if i & 0xFF == 2 and (i >> 8) & 0xFF == 0 and (i >> 16) & 0xFF == 0}
    found = []
    for kind, base in EFFECT_TABLES.items():
        if kinds is not None and kind not in kinds:
            continue
        table = eng.counted_table(base, 24)
        for row in table.rows(eng):
            if struct.unpack_from("<I", row)[0] == donor:
                patch.add_effect(kind, new_id, *struct.unpack_from("<5I", row, 4))
                found.append(f"efeito tipo {kind}")
    for i in range(PARAM_COUNT):
        cid, val = struct.unpack_from("<Hh", eng.data, eng.off(PARAM_TABLE + i * 4))
        if cid == donor:
            patch.set_param(new_id, val)
            found.append(f"parâmetro {val}")
    for addr, meta in (CUSTOM_TABLES.items() if with_criteria else ()):
        n, stride = meta["n"], meta["stride"]
        for i, x in enumerate(_list_ids(eng, addr, n, stride)):
            if x == donor:
                rec = bytearray(eng.data[eng.off(addr + i * stride):eng.off(addr + (i + 1) * stride)])
                struct.pack_into("<H", rec, 0, new_id)
                start = addr + i * stride
                words = [k for k in range(0, stride, 4) if start + k in ptr_relocs]
                patch.add_to_list(addr, rec, (n, stride, True, 1), words)
                found.append(f"tabela {addr:#x}")
    for addr, (n, stride, srt, unit) in (lists.items() if with_lists else ()):
        for i, x in enumerate(_list_ids(eng, addr, n, stride)):
            if x == donor:
                rec = bytearray(eng.data[eng.off(addr + i * stride):eng.off(addr + (i + 1) * stride)])
                struct.pack_into("<H", rec, 0, new_id)
                start = addr + i * stride
                words = [k for k in range(0, stride, 4) if start + k in ptr_relocs] if start % 4 == 0 else []
                patch.add_to_list(addr, rec, (n, stride, srt, unit), words)
                found.append(f"lista {addr:#x}")
    return found


def _count_insns(eng, ref_lo, n):
    out = []
    for va in range(ref_lo - 0x40, ref_lo + 0x40, 4):
        w = eng.u32(va)
        if w >> 16 in (0x2404, 0x2405, 0x2406, 0x2407) and w & 0xFFFF == n:
            out.append(va)
    return out


def _hilo_for(rt, target):
    return [r for r in rt.hilo_refs() if r.target == target]


def apply(prx_bytes, patch):
    eng = Engine(prx_bytes)
    rt = RelocTable(eng)
    p = PrxPatcher(prx_bytes)
    report = {}
    from .ccode import link_into
    c_funcs = {}
    if patch.c_objects:
        p.add_data(bytes(16))
    for obj in patch.c_objects:
        c_funcs.update(link_into(p, obj))
    report["c"] = {k: hex(v) for k, v in c_funcs.items()}
    from .prxpatch import call_sites, insert_call, redirect_call
    for original, name in patch.hooks.items():
        sites = call_sites(p, original)
        for site in sites:
            redirect_call(p, site, c_funcs[name])
        report[f"hook {original:#x}"] = [hex(x) for x in sites]
    for site, name, delay in patch.call_inserts:
        insert_call(p, site, c_funcs[name], delay)
        report[f"call {site:#x}"] = name
    own = set()
    for rows in patch.rows.values():
        for r in rows:
            slots = []
            for x in r.slots:
                if isinstance(x, str):
                    own.add(c_funcs[x] - p.seg_vaddr)
                    slots.append(c_funcs[x] - p.seg_vaddr)
                else:
                    slots.append(x)
            r.slots = tuple(slots)
            r.own = {k for k, x in enumerate(slots, 1) if x in own and isinstance(x, int)}

    for kind, base in EFFECT_TABLES.items():
        extra = patch.rows.get(kind)
        if not extra:
            continue
        table = eng.counted_table(base, 24)
        rows = table.rows(eng)
        for r in extra:
            packed = r.pack()
            pos = next((i for i, x in enumerate(rows) if struct.unpack_from("<I", x)[0] > r.card_id), len(rows))
            rows.insert(pos, packed)
        payload = struct.pack("<I", len(rows)) + b"".join(rows)
        new_count = p.add_data(payload)
        new_base = new_count + 4
        own_rows = {r.pack(): r.own for r in extra if getattr(r, "own", None)}
        for i, row in enumerate(rows):
            mine = own_rows.get(row, set())
            for k in range(1, 6):
                if struct.unpack_from("<I", row, k * 4)[0]:
                    p.add_pointer_reloc(new_base + i * 24 + k * 4, p.seg_index if k in mine else 0)
        refs_count = _hilo_for(rt, base - 4)
        refs_base = _hilo_for(rt, base)
        if not refs_count or not refs_base:
            raise ValueError(f"referências da tabela {kind} não encontradas")
        for r in refs_count:
            p.retarget_hilo(r.hi, r.lo, new_count)
        for r in refs_base:
            p.retarget_hilo(r.hi, r.lo, new_base)
        report[kind] = (table.count, len(rows), hex(new_base))

    if patch.params:
        entries = {}
        for i in range(PARAM_COUNT):
            cid, val = struct.unpack_from("<Hh", eng.data, eng.off(PARAM_TABLE + i * 4))
            entries[cid] = val
        entries.update(patch.params)
        blob = b"".join(struct.pack("<Hh", cid, entries[cid]) for cid in sorted(entries))
        new_table = p.add_data(blob)
        for r in _hilo_for(rt, PARAM_TABLE):
            p.retarget_hilo(r.hi, r.lo, new_table)
        for va in PARAM_COUNT_INSNS:
            p.patch_imm16(va, len(entries))
        report["param"] = (PARAM_COUNT, len(entries), hex(new_table))

    ptr_relocs = {o for o, i in rt.entries if i & 0xFF == 2 and (i >> 8) & 0xFF == 0 and (i >> 16) & 0xFF == 0}
    for addr, adds in patch.list_adds.items():
        n, stride, srt, unit = patch.list_meta[addr]
        records = []
        for i in range(n):
            start = addr + i * stride
            words = [k for k in range(0, stride, 4) if start + k in ptr_relocs] if start % 4 == 0 else []
            records.append((eng.data[eng.off(start):eng.off(start + stride)], words))
        for add in adds:
            rec, src_words = bytearray(add[0]), list(add[1])
            cw = add[2] if len(add) > 2 else {}
            for k, name in cw.items():
                struct.pack_into("<I", rec, k, c_funcs[name] - p.seg_vaddr)
                src_words = [w for w in src_words if w != k]
            rid = struct.unpack_from("<H", rec)[0]
            pos = len(records) if not srt else next(
                (i for i, x in enumerate(records) if struct.unpack_from("<H", x[0])[0] > rid), len(records))
            records.insert(pos, (bytes(rec), src_words, set(cw)))
        new_addr = p.add_data(b"".join(r[0] for r in records), align=4)
        for i, rec in enumerate(records):
            for k in rec[1]:
                p.add_pointer_reloc(new_addr + i * stride + k)
            for k in (rec[2] if len(rec) > 2 else ()):
                p.add_pointer_reloc(new_addr + i * stride + k, p.seg_index)
        refs = _hilo_for(rt, addr)
        if not refs:
            raise ValueError(f"lista {addr:#x} sem referência localizável")
        for r in refs:
            p.retarget_hilo(r.hi, r.lo, new_addr)
        if addr in CUSTOM_TABLES:
            for hi, lo, off in CUSTOM_TABLES[addr].get("extra_refs", ()):
                p.retarget_hilo(hi, lo, new_addr + off)
            for va, delta in CUSTOM_TABLES[addr]["imms"]:
                p.patch_imm16(va, len(records) + delta)
        else:
            counts = sorted({va for r in refs for va in _count_insns(eng, r.lo, n * unit)})
            if not counts:
                raise ValueError(f"lista {addr:#x} sem contagem localizável")
            for va in counts:
                p.patch_imm16(va, len(records) * unit)
        report[hex(addr)] = (n, len(records), hex(new_addr))

    from .prxpatch import trampoline_lookup
    for addr, adds in patch.tramp_adds.items():
        meta = TRAMPOLINE_TABLES[addr]
        n, stride = meta["n"], meta["stride"]
        records = [eng.data[eng.off(addr + i * stride):eng.off(addr + (i + 1) * stride)] for i in range(n)]
        for rec in adds:
            rid = struct.unpack_from("<H", rec)[0]
            pos = next((i for i, x in enumerate(records) if struct.unpack_from("<H", x)[0] > rid), len(records))
            records.insert(pos, rec)
        new_addr = p.add_data(b"".join(records), align=4)
        trampoline_lookup(p, meta["site"], meta["resume"], new_addr, len(records), meta["call"], meta["a3"])
        report[hex(addr)] = (n, len(records), hex(new_addr))

    return p.build(), report
