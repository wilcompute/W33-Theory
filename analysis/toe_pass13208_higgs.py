"""Pass 13208 C: do the protected models of 13207 (four parameters, five line bundles) really have a Higgs and a top mass?
 cohomology of O(k) on X = (2,2,2,2) in P1^4 from the product:   0 -> O(k-2) -> O(k) -> O(k)|X -> 0.   on each P1: k >= 0 polynomials, k <= -2 dual ones (negative powers), k = -1 nothing.
 the equation is a random one invariant under the group of order four (sign flips and swaps of all four P1), so the ranks are those of the space that is used.
 waves of type 1 come from H1(O(k)), of type 2 from H2(O(k-2)).  a product of three waves is zero if the types add up to less than 4 (Blesneag, Buchbinder, Candelas, Constantin, Lukas 2015-16)."""
import json, itertools
import numpy as np
r = np.random.default_rng(5); PP = {}
for m in itertools.product(range(3), repeat=4):
    if sum(m) % 2 == 0: w = tuple(2 - a for a in m); PP[m] = PP[w] if w in PP else r.normal()
def basis(k):
    """degree of the cohomology of O(k) on P1^4 and its Laurent monomials (powers of x; those of y follow)"""
    if -1 in k: return None, []
    return sum(a < 0 for a in k), list(itertools.product(*[range(a + 1) if a >= 0 else range(a + 1, 0) for a in k]))
def coh(k):
    k = tuple(k); m = tuple(a - 2 for a in k); dA, bA = basis(m); dB, bB = basis(k); h = [0] * 4; ty = {1: 0, 2: 0}; rk = 0
    if bA and bB and dA == dB:
        ix = {b: i for i, b in enumerate(bB)}; M = np.zeros((len(bB), len(bA)))
        for j, a in enumerate(bA):
            for q, c in PP.items():
                i = ix.get(tuple(x + y for x, y in zip(a, q)))
                if i is not None: M[i, j] += c
        rk = int(np.linalg.matrix_rank(M, tol=1e-9))
    if bB and dB <= 3: h[dB] += len(bB) - rk; ty[1] = len(bB) - rk if dB == 1 else 0
    if bA and 1 <= dA: h[dA - 1] += len(bA) - rk; ty[2] = len(bA) - rk if dA == 2 else 0
    return h, ty
def ind(k): k = np.array(k); return int(2 * sum(np.prod(k[list(c)]) for c in itertools.combinations(range(4), 3)) + 2 * k.sum())
if __name__ == "__main__":
    for k in itertools.product(range(-3, 4), repeat=4):
        if r.random() < .15: h, _ = coh(k); d, _ = coh([-a for a in k]); assert h[0] - h[1] + h[2] - h[3] == ind(k) and h == d[::-1], (k, h, d)
    D = json.load(open("../data/toe_pass13207_even_3_4.json")); out = []; n = lambda a, b: tuple(np.array(a) + b)
    for v in D:
        if not v["exact"]: continue
        K = np.array(v["k"]); T = [a for a in range(5) if ind(K[a]) < 0]; clean = all(coh(K[a])[0][2] == 0 for a in range(5)); cb = [coh(K[a] + K[b])[0] for a, b in itertools.combinations(range(5), 2)]
        for h in v["higgs"]:
            if not (h["up_tree"] or h["down_tree"]): continue
            a, b = h["h"]; hh, td = coh(K[a] + K[b]); hu, tu = coh(-K[a] - K[b]); up = []
            if h["up_tree"] and set((a, b)) <= set(T): ta, tb = coh(K[a])[1], coh(K[b])[1]; up = [(i, j, k) for i in ta if ta[i] for j in tb if tb[j] for k in tu if tu[k]]          # ten_a ten_b Hu with Hu in H1(L_a* L_b*)
            out.append(dict(k=K.tolist(), h=[a, b], pairs=hh[1], coh=hh, no_antiten=clean, up_tree=h["up_tree"], up_string=h["up_string"], down_tree=h["down_tree"], down_string=h["down_string"], types=up, top=any(sum(t) >= 4 for t in up), other_pairs=[c[1] if c[1] == c[2] else c for c in cb]))
    U = [o for o in out if o["up_tree"]]; print("protected models", sum(v["exact"] for v in D), "| positions with a top by charge", len(U), "in", len({str(o["k"]) for o in U}), "models | of these with a Higgs pair", sum(o["pairs"] > 0 for o in U), "| and a product that is not zero by type", sum(o["pairs"] > 0 and o["top"] for o in U), "| bottom positions", sum(o["down_tree"] > 0 for o in out), "with a pair", sum(o["down_tree"] > 0 and o["pairs"] > 0 for o in out))
    for o in U: print(o["k"], "Higgs at", o["h"], "pairs", o["pairs"], o["coh"], "types", o["types"], "top", o["top"], "strings", o["up_string"], o["down_string"], "no anti-tens", o["no_antiten"])
    json.dump(out, open("../data/toe_pass13208_higgs.json", "w"))
