import heapq
import itertools
import struct
from collections import Counter


def build_tree(texts):
    freq = Counter()
    for t in texts:
        freq.update(map(ord, t))
        freq[0] += 1
    seq = itertools.count()
    heap = [(n, next(seq), ("leaf", ch)) for ch, n in freq.items()]
    heapq.heapify(heap)
    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        heapq.heappush(heap, (a[0] + b[0], next(seq), ("node", a[2], b[2])))
    root = heap[0][2]
    if root[0] == "leaf":
        root = ("node", root, ("leaf", 0))

    out = bytearray()
    codes = {}

    def place(n, code):
        pos = len(out)
        if n[0] == "leaf":
            out.extend(struct.pack("<HHH", 0, 0, n[1]))
            codes[n[1]] = code
        else:
            out.extend(bytes(4))
            left = place(n[1], code + "0")
            right = place(n[2], code + "1")
            struct.pack_into("<HH", out, pos, left, right)
        return pos

    place(root, "")
    if len(out) > 0xFFFF:
        raise ValueError("árvore Huffman grande demais")
    return bytes(out), codes


def tree_codes(tree):
    codes = {}
    stack = [(0, "")]
    while stack:
        pos, code = stack.pop()
        left, right = struct.unpack_from("<HH", tree, pos)
        if left == 0 and right == 0:
            codes[struct.unpack_from("<H", tree, pos + 4)[0]] = code
        else:
            stack.append((left, code + "0"))
            stack.append((right, code + "1"))
    return codes


def encode_all(texts, codes):
    bits = []
    offsets = []
    for t in texts:
        offsets.append(len(bits))
        for ch in t:
            bits.extend(codes[ord(ch)])
        bits.extend(codes[0])
    out = bytearray((len(bits) + 7) // 8)
    for i, b in enumerate(bits):
        if b == "1":
            out[i >> 3] |= 0x80 >> (i & 7)
    return bytes(out), offsets
