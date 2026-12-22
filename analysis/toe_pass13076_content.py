"""Pass 13076: audit of the K3 instanton split of Passes 13061-62 with the 6D gravitational anomaly,
and the consistent realisations of the E6 (9,0) content, with and without a Fibonacci (G2 -> F4) sector.

Hyper counts on K3 (h^1 of the bundle in each rep; real/pseudoreal reps halved):
  SU(n) bundle, k = c2: n_R(fund) = k - 2n (complex, SU(3): 27 count = k - 6); SU(2): n56 = (k - 4)/2
  G2 bundle: n26 = k - 7 (Pass 13075); moduli h(H) k - dim H
  line bundle L in E8 -> E7 x U(1) (V = L + L^-1 inside SU(2)): k = -c1^2 = 2m with m = -c1^2/2;
     charge-1 56s: m - 2 ; charge-2 singlets: 4m - 2 ; no moduli
Anomaly: H - V + 29 T = 273, T = 1 + n5, each five-brane adds one position hyper.
"""
import json
from fractions import Fraction as F


def su2(k): return dict(V=133, H=56 * F(k - 4, 2) + 2 * k - 3, k=k, ch={"56": F(k - 4, 2)})
def su3(k): return dict(V=78, H=27 * (k - 6) + 3 * k - 8, k=k, ch={"27": k - 6})
def g2(k): return dict(V=52, H=26 * (k - 7) + 4 * k - 14, k=k, ch={"26": k - 7})
def line(m): return dict(V=134, H=56 * (m - 2) + (4 * m - 2), k=2 * m, ch={"56_q1": m - 2, "1_q2": 4 * m - 2})
def triv(): return dict(V=248, H=0, k=0, ch={})


def total(a, b, n5):
    T = 1 + n5
    lhs = a["H"] + b["H"] + 20 + n5 - a["V"] - b["V"] + 29 * T
    return lhs, a["k"] + b["k"] + n5


out = {}
# control: SU(2) bundle split as L + L^-1 must match the SU(2) count at k = 2m
for m in (2, 3, 5):
    s, l = su2(2 * m), line(m)
    # SU(2) reducible: E7 x U(1) gauge (V+1), moduli lost; check anomaly both ways with the other E8 SU(2) 24-2m
    a = total(s, su2(24 - 2 * m), 0)[0]; b = total(l, su2(24 - 2 * m), 0)[0]
    print("control m=%d: SU(2) route %s, line-bundle route %s (want 273)" % (m, a, b))
    assert a == 273 and b == 273
# the 13061 split: SU(2) k = 22 + line bundle with -c1^2/2 = 2
lhs, ktot = total(su2(22), line(2), 0)
print("13061 split: H - V + 29T =", lhs, " total instanton number", ktot)
out["pass13061_split"] = dict(lhs=str(lhs), instanton_total=ktot, anomalous=lhs != 273)
# 13062 assumed T = 1 and fixed the neutral count from the anomaly (H = 457); it did not count moduli.
# consistent realisations of nine 27s of E6:
rows = []
for name, mk in [("trivial", lambda k: triv() if k == 0 else None), ("SU2", lambda k: su2(k) if k >= 4 else None),
                 ("line", lambda k: line(k // 2) if k % 2 == 0 and k >= 4 else None), ("G2", lambda k: g2(k) if k >= 7 else None)]:
    for k2 in range(0, 10):
        b = mk(k2)
        if b is None:
            continue
        n5 = 24 - 15 - k2
        if n5 < 0:
            continue
        lhs, kt = total(su3(15), b, n5)
        assert lhs == 273 and kt == 24
        if any(v < 0 for v in b["ch"].values()):
            continue
        neutral = 20 + (3 * 15 - 8) + n5 + (b["H"] - sum((int(r.split("_")[0]) * v) for r, v in b["ch"].items()))
        rows.append(dict(second=name, k2=k2, n5=n5, T=1 + n5, second_charged={r: str(v) for r, v in b["ch"].items()}, neutral=str(neutral)))
for r in rows:
    print("E6 nine 27s (SU(3) k=15) +", r)
out["realisations"] = rows
out["verdict"] = ("13061's split is anomalous (instanton number 26). Nine 27s need SU(3) k = 15; the 13062 content "
                  "(E7 x U(1) with no charged 56s and 6 singlets) needs the m = 2 line bundle (k = 4) plus five five-branes, T = 6. "
                  "With a G2 bundle k2 = 9 in the second E8 the (9,0) content and a Fibonacci F4 sector coexist with T = 1 and no five-branes.")
json.dump(out, open("data/toe_pass13076_content.json", "w"), indent=1, default=str)

# ---------- Green-Schwarz + positivity for E6 (nine 27s) x F4 (two 26s), T = 1 ----------
# Kumar-Morrison-Taylor (arXiv:1008.1062) group data: lambda, A, C (F4/E6 have no quartic Casimir: B = 0)
G = {"E6": dict(lam=6, adj=(4, F(1, 2)), R=(1, F(1, 12)), n=9),
     "F4": dict(lam=6, adj=(3, F(5, 12)), R=(1, F(1, 12)), n=2),
     "E7": dict(lam=12, adj=(3, F(1, 6)), R=(1, F(1, 24)), n=0)}


def ab_bb(g):
    d = G[g]
    ab = F(d["lam"], 6) * (d["adj"][0] - d["n"] * d["R"][0])
    bb = F(d["lam"] ** 2, 3) * (d["n"] * d["R"][1] - d["adj"][1])
    return ab, bb


for g in G:
    print("GS", g, "a.b, b.b =", ab_bb(g))
assert ab_bb("E6") == (-5, 3) and ab_bb("E7") == (6, -8)  # reproduce Pass 13062's values (control)
dot = lambda u, v: u[0] * v[0] - u[1] * v[1]
a = (3, 1)
assert dot(a, a) == 8
sols = {g: [(x, y) for x in range(-20, 21) for y in range(-20, 21) if (dot(a, (x, y)), dot((x, y), (x, y))) == ab_bb(g)] for g in ("E6", "F4")}
print("integer b vectors:", sols)
pairs = [(be, bf) for be in sols["E6"] for bf in sols["F4"] if dot(be, bf) == 0]  # no bifundamental hypers
print("pairs with b_E6.b_F4 = 0:", pairs)
js = [(x, y) for x in range(-30, 31) for y in range(-30, 31)
      if dot((x, y), (x, y)) > 0 and dot((x, y), a) < 0 and pairs and all(dot((x, y), b) > 0 for b in pairs[0])]
print("positivity vectors j:", len(js), "e.g.", js[:3])
H = 9 * 27 + 2 * 26 + 79; Vd = 78 + 52
print("gravitational: H - V + 29 =", H - Vd + 29)
assert H - Vd + 29 == 273 and pairs and js
out["E6xF4"] = dict(b_E6=pairs[0][0], b_F4=pairs[0][1], positivity_count=len(js), example_j=js[0], H=H, V=Vd, neutral=79)
json.dump(out, open("data/toe_pass13076_content.json", "w"), indent=1, default=str)
