"""Pass 13013, part 5.  Quotients of the order-192 wall group containing the S3 of the three common octads: is there an S4 (real family triplet)?  Then: what symmetric tensors and vectors does S4 allow?"""
import itertools, json, os
import numpy as np
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "research", "coherent_pencil_20261218"); oc = json.load(open(os.path.join(D, "octa_action.json"), encoding="utf-8-sig")); inv = json.load(open(os.path.join(D, "invariant_codes.json"), encoding="utf-8-sig"))
mul = lambda a, b: tuple(a[i] for i in b)
def gen(gs):
    e = tuple(range(12)); S = {e}; fr = [e]
    while fr:
        nx = []
        for g in fr:
            for h in gs:
                k = mul(h, g)
                if k not in S: S.add(k); nx.append(k)
        fr = nx
    return frozenset(S)
def invp(a): r = [0] * 12; [r.__setitem__(v, i) for i, v in enumerate(a)]; return tuple(r)
def run():
    G = gen([tuple(i - 1 for i in g) for g in oc["generators"]]); bl = [frozenset(frozenset(p) for p in b) for b in inv["common_anchors"]]; act = lambda g: tuple(bl.index(frozenset(frozenset(g[i] for i in q) for q in b)) for b in bl); K = frozenset(g for g in G if act(g) == (0, 1, 2)); cls = {}; seen = set()
    for g in K:
        if g not in seen: c = frozenset(mul(mul(h, g), invp(h)) for h in G); seen |= c; cls[g] = c
    base = {gen(c) for c in cls.values()}; N = set(base)
    while True:
        new = {gen(a | b) for a in N for b in base} - N
        if not new: break
        N |= new
    out = []
    for n in sorted(N, key=len):
        if len(n) != 8: continue
        cos = {}; [cos.setdefault(frozenset(mul(g, x) for x in n), g) for g in G]; o = Counter()
        for c, g in cos.items():
            k, p = 1, g
            while p not in n: p = mul(p, g); k += 1
            o[k] += 1
        out.append(dict(o))
    return len(G), len(K), sorted(len(n) for n in N), out
if __name__ == "__main__":
    a, b, n, o = run(); print("order", a, "kernel on octads", b, "normal subgroups inside the kernel, orders", n); print("quotients of order 24, element orders:", o, " (S4: 1:1, 2:9, 3:8, 4:6)"); json.dump(dict(order=a, kernel=b, normal=n, quotients=[{str(k): v for k, v in q.items()} for q in o]), open(os.path.join(ROOT, "data", "toe_pass13013_family.json"), "w"), indent=1)
