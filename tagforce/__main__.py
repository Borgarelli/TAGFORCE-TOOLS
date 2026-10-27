import argparse
import os
import sys

from .carddb import CardDb
from .edopro import EdoDb, encode_prop
from .ehp import Ehp
from .iso import Iso

CARDINFO = "PSP_GAME/USRDIR/duelsys/cardinfo_jpn.ehp"
DEFAULT_CDB = os.path.expanduser("~/Downloads/ProjectIgnis/expansions/cards.cdb")


def load_db(iso_path):
    with Iso(iso_path) as iso:
        return CardDb.load(Ehp.parse(iso.read(CARDINFO)).files)


def cmd_ls(a):
    with Iso(a.iso) as iso:
        for e in iso.walk():
            if not e.is_dir and (not a.filter or a.filter.lower() in e.path.lower()):
                print(f"{e.size:12} {e.path}")


def cmd_extract(a):
    with Iso(a.iso) as iso:
        ehp = Ehp.parse(iso.read(CARDINFO))
    os.makedirs(a.out, exist_ok=True)
    for name, data in ehp.files.items():
        with open(os.path.join(a.out, name), "wb") as f:
            f.write(data)
    with open(os.path.join(a.out, "ehp_info.txt"), "w") as f:
        f.write("\n".join([ehp.tag.decode("ascii"), *ehp.files]) + "\n")
    print(f"{len(ehp.files)} arquivos em {a.out}")


def show(c, full):
    print(f"#{c.index:<5} id {c.id:<6} {c.name}")
    print(f"       ATK {c.atk} DEF {c.defense} kind {c.kind >> 1} attr {(c.w1 >> 7) & 0xF} "
          f"lvl {(c.w1 >> 11) & 0xF} race {(c.w1 >> 18) & 0x1F} scales {c.scale_red}/{c.scale_blue}")
    if full:
        print("       " + c.desc.replace("\r\n", "\n       "))


def cmd_card(a):
    db = load_db(a.iso)
    hits = [db.by_id(int(a.query))] if a.query.isdigit() else db.search(a.query)
    for c in [h for h in hits if h][: a.limit]:
        show(c, a.desc)


def cmd_diff(a):
    db = load_db(a.iso)
    edo = EdoDb(a.cdb).by_name()
    total = same = 0
    for c in db.cards:
        e = edo.get(c.name.lower())
        if not e:
            continue
        total += 1
        if encode_prop(e, c.id) == (c.w0, c.w1):
            same += 1
        elif a.verbose:
            print(f"diverge: {c.name}")
    print(f"{total} cartas emparelhadas, {same} idênticas ({same / max(total, 1):.2%})")


def cmd_build(a):
    from .build import build, candidates, plan

    db = load_db(a.iso)
    edo = EdoDb(a.cdb)
    pairs = plan(db, edo, [c for q in a.query for c in candidates(edo, q)])
    for e, v in pairs:
        print(f"{e.name:58} -> id {v.id:<6} (era {v.name})")
    if a.dry_run:
        return
    mode, size = build(a.iso, a.out, pairs)
    print(f"{len(pairs)} cartas gravadas em {a.out} (cardinfo {size} bytes, {mode})")


def main(argv=None):
    p = argparse.ArgumentParser(prog="tagforce")
    p.add_argument("iso")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("ls"); s.add_argument("filter", nargs="?"); s.set_defaults(fn=cmd_ls)
    s = sub.add_parser("extract"); s.add_argument("out"); s.set_defaults(fn=cmd_extract)
    s = sub.add_parser("card"); s.add_argument("query"); s.add_argument("--desc", action="store_true")
    s.add_argument("--limit", type=int, default=20); s.set_defaults(fn=cmd_card)
    s = sub.add_parser("diff"); s.add_argument("--cdb", default=DEFAULT_CDB)
    s.add_argument("-v", "--verbose", action="store_true"); s.set_defaults(fn=cmd_diff)
    s = sub.add_parser("build"); s.add_argument("out"); s.add_argument("query", nargs="+")
    s.add_argument("--cdb", default=DEFAULT_CDB); s.add_argument("-n", "--dry-run", action="store_true")
    s.set_defaults(fn=cmd_build)
    a = p.parse_args(argv)
    a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
