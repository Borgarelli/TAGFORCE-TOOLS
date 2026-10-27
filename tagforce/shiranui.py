import collections
import struct

from .ccode import compile_c
from .effects import EnginePatch, EffectRow, apply, clone_card, load_lists
from .engine import Engine
from .newcards import DEFAULT_CDB, build_full_iso
from .relocs import RelocTable

ROOT = __file__.rsplit("/", 2)[0]
ASK_OPTIONAL = 0xA924C
CRIT_SUMMON_HAND_DECK = 0x1877B0
CRIT_SUMMON_HAND_GY = 0x18BD3C
CRIT_DECK_DEF_EQ = 0x18BB18
CRIT_SEARCH_DECK = 0x183670
BANISH = 0x60B74
BATTLE_DESTROY_CHECK = 0x1B00DC
SYNCHRO_MAT_SITE = 0x1F73E4
MOVE_A0_S2 = 0x02402021
CAN_COST_COUNT = 0xC37A4
CRIT_GY_MONSTER = 0x183430
RETURN_TO_GY = 0x111328
EFFECT_FILTER = 0x170050
TRIGGER_DESTROYED_TO_GY = 0xC04
SHIRANUI = 231
ZOMBIE = 0x2
ATK_TABLE, ATK_TABLE_META = 0x473AC4, (0xCF, 6, True, 1)
TARGET_TABLE, TARGET_TABLE_META = 0x475840, (0x27B, 12, True, 1)
TOKEN_TABLE, TOKEN_TABLE_META = 0x472198, (0x67, 8, True, 1)
ROW_SELECT_TABLE, ROW_SELECT_META = 0x48E8A0, (0x5F, 4, True, 1)
CRIT_SELECT_TABLE, CRIT_SELECT_META = 0x48DB50, (0x8E, 2, True, 1)

BANISHED_ATK_ROWS = [
    ("Shiranui Swordmaster", (0xFB3A0, 0xA5CA0, 0x1A85E4, ASK_OPTIONAL, 0x170018), 600, (ZOMBIE, 0x6000001, 0x414)),
    ("Shiranui Samuraisaga", (0xFB098, 0xA5CA0, 0x1A85E4, ASK_OPTIONAL, 0x170030), -500, (0x0, 0x2, 0x414)),
]
BANISHED_REF_ROWS = [
    ("Shiranui Spiritmaster", (0xF10C8, 0x99A4C, 0, ASK_OPTIONAL, 0x170028), None),
    ("Shiranui Samurai", (0xFAE10, 0, 0xC2E2C, ASK_OPTIONAL, 0x1719B8), (SHIRANUI, 0x183864, 0x10022)),
]


def _ids(db):
    return {c.name: c.id for c in db.cards}


CRITERIA_TABLE, CRITERIA_META = 0x485AE0, (0xAA2, 12, True, 1)


def _criteria_entry(card_id, param, func, flags):
    """func pode ser endereço do motor ou nome de função C (efeitos_src)."""
    if isinstance(func, str):
        return (struct.pack("<HHII", card_id, param, 0, flags), [4], {4: func})
    return (struct.pack("<HHII", card_id, param, func, flags), [4])


def _set_criteria(patch, card_id, param, func, flags):
    recs = patch.list_adds.setdefault(CRITERIA_TABLE, [])
    for k, rec in enumerate(recs):
        if struct.unpack_from("<H", rec[0])[0] == card_id:
            recs[k] = _criteria_entry(card_id, param, func, flags)
            return
    _append_criteria(patch, card_id, param, func, flags)


def _append_criteria(patch, card_id, param, func, flags):
    rec, words, *cw = _criteria_entry(card_id, param, func, flags)
    patch.add_to_list(CRITERIA_TABLE, rec, CRITERIA_META, words, cw[0] if cw else None)


def _replace_effect_row(patch, kind, card_id, *slots):
    rows = patch.rows.setdefault(kind, [])
    for k, r in enumerate(rows):
        if r.card_id == card_id:
            rows[k] = EffectRow(card_id, slots)
            return
    patch.add_effect(kind, card_id, *slots)


def build_engine(prx, db):
    eng = Engine(prx)
    rt = RelocTable(eng)
    by = collections.defaultdict(list)
    for r in rt.hilo_refs():
        by[r.target].append(r)
    lists = {a: v for a, v in load_lists(ROOT + "/re/ghidra/lists.json").items() if by.get(a)}
    ids = _ids(db)
    p = EnginePatch()
    log = {}

    squire, spectral = ids["Shiranui Squire"], ids["Shiranui Spectralsword"]
    log["Squire: invocar Spectralsword (mão/Deck)"] = clone_card(eng, p, lists, 9702, squire, kinds=[1])
    _set_criteria(p, squire, spectral, CRIT_SUMMON_HAND_DECK, 0x2)
    p.add_c(compile_c(ROOT + "/effects_src/shiranui_squire.c", ROOT + "/effects_src/shiranui_squire.o"))
    p.add_effect(2, squire, "shiranui_squire_banished", 0, 0, ASK_OPTIONAL, 0)
    banish = [squire]

    spirit = ids["Shiranui Spiritmaster"]
    log["Spiritmaster: Invocação Normal → SS Shiranui (mão/GY)"] = clone_card(
        eng, p, lists, 9702, spirit, kinds=[1], with_criteria=False)
    _set_criteria(p, spirit, SHIRANUI, CRIT_SUMMON_HAND_GY, 0x22)

    swordsaga = ids["Shiranui Swordsaga"]
    token_id = ids.get("Shiranui Token", 3515)
    log["Swordsaga: Invocação Especial → mudar posição"] = clone_card(
        eng, p, lists, 9737, swordsaga, kinds=[1], with_criteria=False)
    _replace_effect_row(p, 1, swordsaga, 0xF7F24, 0xA13CC, 0x1A85E4, ASK_OPTIONAL, 0x16FFF0)
    p.add_effect(2, swordsaga, 0xF8738, 0, 0xC32B0, ASK_OPTIONAL, 0)
    p.add_to_list(TOKEN_TABLE, struct.pack("<4H", swordsaga, token_id, 1, 2), TOKEN_TABLE_META)
    banish.append(swordsaga)
    log["Swordsaga: banida → invocar Shiranui Token"] = [f"token id {token_id}", "tabela 0x472198"]

    smith = ids["Shiranui Smith"]
    log["Smith: Matéria Sincro → buscar card Shiranui"] = clone_card(
        eng, p, lists, 8966, smith, kinds=[2], with_criteria=False)
    _set_criteria(p, smith, SHIRANUI, CRIT_SEARCH_DECK, 0x2E)
    p.add_effect(2, smith, 0xFCEBC, 0, 0, ASK_OPTIONAL, 0)
    p.add_to_list(ROW_SELECT_TABLE, struct.pack("<HH", smith, 0x20), ROW_SELECT_META)
    p.insert_call(SYNCHRO_MAT_SITE, "tf_is_synchro_mat_trigger", MOVE_A0_S2)
    p.hook_calls(BATTLE_DESTROY_CHECK, "tf_check_battle_destroy")
    banish.append(smith)
    log["Smith: banida → Zumbis imunes a destruição em batalha"] = ["linha tipo2 0xFCEBC", "gancho 0x1B00DC"]

    solitaire = ids["Shiranui Solitaire"]
    log["Solitaire: Tributar Zumbi → SS Zumbi Regulador DEF 0"] = clone_card(
        eng, p, lists, 7568, solitaire, kinds=[3], with_criteria=False)
    _replace_effect_row(p, 3, solitaire, 0xFBCDC, "shiranui_solitaire_cost", 0xC418C, 0xAF3D0, 0)
    _set_criteria(p, solitaire, 0, CRIT_DECK_DEF_EQ, 0x10000C02)
    p.add_effect(2, solitaire, 0xF6C5C, 0, 0xC2FF8, ASK_OPTIONAL, 0x1719B8)
    _append_criteria(p, solitaire, SHIRANUI, 0x18973C, 0x10022)
    p.add_to_list(CRIT_SELECT_TABLE, struct.pack("<H", solitaire), CRIT_SELECT_META)
    banish.append(solitaire)
    log["Solitaire: banida → SS Shiranui banido"] = ["linha tipo2 0xF6C5C", "seletor 0x48DB50"]

    shogun = ids["Shiranui Shogunsaga"]
    log["Shogunsaga: Invocação Especial → banir Zumbi do GY, ganhar ATK original"] = clone_card(
        eng, p, lists, 9737, shogun, kinds=[1], with_criteria=False)
    _replace_effect_row(p, 1, shogun, "shiranui_shogunsaga_resolve", 0, CAN_COST_COUNT,
                        "shiranui_shogunsaga_cost", 0)
    _append_criteria(p, shogun, 0xFFFF, CRIT_GY_MONSTER, 0x10000002)
    p.add_to_list(ATK_TABLE, struct.pack("<HhH", shogun, 1, 0), ATK_TABLE_META)
    log["Shogunsaga: destruída → devolver Zumbi banido (DEF 0) ao GY"] = clone_card(
        eng, p, lists, 9448, shogun, kinds=[2], with_criteria=False)
    _replace_effect_row(p, 2, shogun, RETURN_TO_GY, 0, 0xC2E2C, ASK_OPTIONAL, 0x1719B8)
    _append_criteria(p, shogun, 0xFFFF, "shiranui_crit_banished_def0", 0x10010002)
    p.add_trigger(shogun, TRIGGER_DESTROYED_TO_GY)
    p.add_to_list(CRIT_SELECT_TABLE, struct.pack("<H", shogun), CRIT_SELECT_META)

    kind2_crit = [solitaire, shogun]
    p.add_c(compile_c(ROOT + "/effects_src/shiranui_extra.c", ROOT + "/effects_src/shiranui_extra.o",
                      {"TF_FILTER_KIND2_CASES": " ".join(f"case {i:#x}:" for i in kind2_crit)}))
    p.hook_calls(EFFECT_FILTER, "tf_hook_effect_filter")

    for name, row, crit in BANISHED_REF_ROWS:
        card = ids[name]
        p.add_effect(2, card, *row)
        if crit:
            _set_criteria(p, card, *crit)
        banish.append(card)
        log[f"{name}: banida"] = [f"linha tipo2 {[hex(x) for x in row]}", f"critério {crit}"]
    for name, row, atk, tgt in BANISHED_ATK_ROWS:
        card = ids[name]
        p.add_effect(2, card, *row)
        p.add_to_list(ATK_TABLE, struct.pack("<HhH", card, atk, 0), ATK_TABLE_META)
        p.add_to_list(TARGET_TABLE, struct.pack("<HHII", card, *tgt), TARGET_TABLE_META)
        banish.append(card)
        log[f"{name}: banida"] = [f"linha tipo2 {[hex(x) for x in row]}", f"ATK {atk:+}", f"alvo {tgt}"]
    cases = " ".join(f"case {i:#x}:" for i in banish)
    p.add_c(compile_c(ROOT + "/effects_src/hook_banish.c", ROOT + "/effects_src/hook_banish.o",
                      {"TF_BANISH_CASES": cases, "TF_SMITH_ID": str(smith)}))
    p.hook_calls(BANISH, "tf_hook_banish")
    log["Squire: banida → compre 1, descarte 1"] = ["C: shiranui_squire_banished",
                                                    "gancho FUN_00060b74 (banir)"]

    return apply(prx, p), log


def build_iso(src, dst, cdb=DEFAULT_CDB):
    report, log, mode, added, arch = build_full_iso(src, dst, "Shiranui", build_engine, cdb=cdb)
    if added:
        log["Cartas adicionadas ao banco/imagens"] = added
    return report, log, mode
