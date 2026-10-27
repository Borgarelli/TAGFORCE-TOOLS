import struct
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
sys.path.insert(0, __file__.rsplit("/", 2)[0])
from ppsspp import Emu
from tagforce.carddb import CardDb
from tagforce.ehp import Ehp
from tagforce.iso import Iso

INSTANCES = 0x5596D4


def main(iso_path):
    with Iso(iso_path) as iso:
        db = CardDb.load(Ehp.parse(iso.read("PSP_GAME/USRDIR/duelsys/cardinfo_jpn.ehp")).files)
    names = {c.id: c.name for c in db.cards}
    e = Emu()
    base = e.module_base("modduel_eng")
    raw = e.read(base + INSTANCES, 8 * 256)
    seen = {}
    for uid in range(256):
        w = struct.unpack_from("<I", raw, uid * 8)[0]
        cid, art = w & 0x3FFF, (w >> 14) & 7
        if cid:
            seen.setdefault((cid, art), []).append(uid)
    for (cid, art), uids in sorted(seen.items(), key=lambda x: x[1][0]):
        print(f"uid {uids[0]:3} x{len(uids)}  id {cid:5} arte {art}  {names.get(cid, '?')}")


if __name__ == "__main__":
    main(sys.argv[1])
