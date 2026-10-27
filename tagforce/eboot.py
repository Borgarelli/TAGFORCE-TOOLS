import struct

EBOOT = "PSP_GAME/SYSDIR/EBOOT.BIN"
LOAD_BASE = 0x08804000
ARCHETYPE_LIMIT_INSN = 0x1B9CC
ORIGINAL_ARCHETYPE_LIMIT = 0xE7


def file_off(data, va):
    phoff = struct.unpack_from("<I", data, 0x1C)[0]
    for i in range(struct.unpack_from("<H", data, 0x2C)[0]):
        t, off, vaddr, _, filesz = struct.unpack_from("<5I", data, phoff + i * 32)
        if t == 1 and vaddr <= va < vaddr + filesz:
            return off + va - vaddr
    raise ValueError(f"{va:#x} fora do EBOOT")


def raise_archetype_limit(data, limit=0x200):
    out = bytearray(data)
    o = file_off(out, ARCHETYPE_LIMIT_INSN)
    ins = struct.unpack_from("<I", out, o)[0]
    if ins >> 26 != 0x0A or ins & 0xFFFF not in (ORIGINAL_ARCHETYPE_LIMIT, limit):
        raise ValueError(f"instrução inesperada em {ARCHETYPE_LIMIT_INSN:#x}: {ins:#010x}")
    struct.pack_into("<I", out, o, (ins & 0xFFFF0000) | limit)
    return bytes(out), (ins & 0xFFFF0000) | limit
