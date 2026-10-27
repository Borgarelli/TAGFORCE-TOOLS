import struct
from dataclasses import dataclass, field


@dataclass
class Library:
    name: str
    functions: dict = field(default_factory=dict)


class Prx:
    def __init__(self, data):
        self.data = data
        self.phoff = struct.unpack_from("<I", data, 0x1C)[0]
        self.phnum = struct.unpack_from("<H", data, 0x2C)[0]
        self.segs = [struct.unpack_from("<8I", data, self.phoff + i * 32) for i in range(self.phnum)]
        seg0 = self.segs[0]
        self.base_off = seg0[1]
        self.modinfo = seg0[3] & 0x7FFFFFFF

    def off(self, va):
        for t, off, vaddr, paddr, filesz, memsz, flags, align in self.segs:
            if t == 1 and vaddr <= va < vaddr + filesz:
                return off + va - vaddr
        raise ValueError(f"vaddr {va:#x} fora dos segmentos")

    def cstr(self, va):
        o = self.off(va)
        return self.data[o:self.data.index(b"\0", o)].decode("ascii", "replace")

    def module_info(self):
        o = self.modinfo
        attr, ver, name = struct.unpack_from("<HH28s", self.data, o)
        gp, ent, ent_end, stub, stub_end = struct.unpack_from("<5I", self.data, o + 32)
        return name.rstrip(b"\0").decode(), ent, ent_end, stub, stub_end

    def imports(self):
        _, _, _, stub, stub_end = self.module_info()
        libs = []
        va = stub
        while va < stub_end:
            name_p, ver, flags, size, nvar, nfunc, nids, funcs = struct.unpack_from(
                "<IHHBBHII", self.data, self.off(va))
            lib = Library(self.cstr(name_p) if name_p else "?")
            for i in range(nfunc):
                nid = struct.unpack_from("<I", self.data, self.off(nids + i * 4))[0]
                lib.functions[funcs + i * 8] = nid
            libs.append(lib)
            va += size * 4
        return libs

    def exports(self):
        _, ent, ent_end, _, _ = self.module_info()
        libs = []
        va = ent
        while va < ent_end:
            name_p, ver, attr, size, nvar, nfunc = struct.unpack_from("<IHHBBH", self.data, self.off(va))
            table = struct.unpack_from("<I", self.data, self.off(va) + 12)[0]
            lib = Library(self.cstr(name_p) if name_p else "syslib")
            total = nvar + nfunc
            for i in range(nfunc):
                nid = struct.unpack_from("<I", self.data, self.off(table + i * 4))[0]
                addr = struct.unpack_from("<I", self.data, self.off(table + (total + i) * 4))[0]
                lib.functions[nid] = addr
            libs.append(lib)
            va += size * 4
        return libs
