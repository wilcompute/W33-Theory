"""Pass 13075: heterotic E8 x E8 on K3 bundle counts from the 6D gravitational anomaly.

Hypermultiplet counts for an H-bundle of instanton number k inside E8 (commutant G):
  charged:  n_r = T(r) k - dim(r)        (index theorem; T(doublet of SU(2)) = 1/2)
  moduli:   h_dual(H) k - dim(H)
Check: H - V = 273 - 29 T with T = 1, 20 K3 moduli, for every split k1 + k2 = 24 - n5,
with each five-brane adding one tensor (T = 1 + n5) and one hyper (its position).
"""
import json
from fractions import Fraction as F

# (bundle group, commutant dim, charged reps [(dim of G rep, T(r), dim r)], h_dual, dim H)
B = {
    "trivial": dict(V=248, reps=[], h=0, dH=0),
    "SU2": dict(V=133, reps=[(56, F(1, 2), 2)], h=2, dH=3),
    "SU3": dict(V=78, reps=[(27, F(1, 2), 3), (27, F(1, 2), 3)], h=3, dH=8),  # 27 + 27bar pair counted as one hyper of 27 per (3), here 3+3bar
    "G2": dict(V=52, reps=[(26, F(1), 7)], h=4, dH=14),
    "E8": dict(V=0, reps=[], h=30, dH=248),
}


def side(name, k):
    b = B[name]
    if name == "trivial":
        return dict(H=0, V=248, counts={})
    H = 0
    counts = {}
    for dimG, T, dr in b["reps"]:
        n = T * k - dr
        counts.setdefault(dimG, 0)
        counts[dimG] += n
        H += dimG * n
    H += b["h"] * k - b["dH"]
    return dict(H=H, V=b["V"], counts=counts)


def check(n1, k1, n2, k2, n5=0):
    a, b = side(n1, k1), side(n2, k2)
    T = 1 + n5
    lhs = a["H"] + b["H"] + 20 + n5 - a["V"] - b["V"]  # each five-brane: one tensor + one position hyper
    return lhs, 273 - 29 * T, a["counts"], b["counts"]


out = {"controls": [], "fib_scan": [], "five_branes": []}
# controls: known benchmarks
for c in [("SU2", 12, "SU2", 12), ("SU2", 24, "trivial", 0), ("E8", 24, "trivial", 0),
          ("SU3", 24, "trivial", 0), ("SU2", 22, "SU2", 2) ]:
    lhs, rhs, ca, cb = check(*c)
    out["controls"].append(dict(config=c, lhs=str(lhs), rhs=rhs, ok=lhs == rhs))
    print("control", c, lhs, rhs, lhs == rhs)
# the 13061 content: nine 56s needs SU(2) k1 = 22
assert side("SU2", 22)["counts"][56] == 9
# Fibonacci side: G2 bundle in second E8 (commutant F4)
for n5 in range(0, 4):
    for k2 in range(4, 25 - n5):
        k1 = 24 - n5 - k2
        if k1 < 4:
            continue
        lhs, rhs, ca, cb = check("SU2", k1, "G2", k2, n5)
        assert lhs == rhs, (k1, k2, n5)
        n56, n26 = ca[56], cb[26]
        row = dict(n5=n5, k1=k1, k2=k2, n56=str(n56), n26=str(n26),
                   six_delta=n56 >= 6, nine_families=n56 >= 9, G2_moduli=4 * k2 - 14)
        (out["fib_scan"] if n5 == 0 else out["five_branes"]).append(row)
best = max(F(r["n56"]) for r in out["fib_scan"] if F(r["n26"]) >= 0)
print("max n56 with G2 (n26 >= 0):", best)
for r in out["fib_scan"]:
    if F(r["n26"]) >= 0 and F(r["n56"]) >= 6:
        print("Fibonacci + six Delta:", r)
print("five-branes max n56:", max(F(r["n56"]) for r in out["five_branes"] if F(r["n26"]) >= 0))
out["verdict"] = ("n26 = k2 - 7 (anomaly-checked), not (k2-14)/2: Fibonacci F4 sector + six Delta pairs is "
                  "possible at (k1,k2) = (16,8) or (17,7); nine 56s (the (9,0) family content) needs k1 = 22, "
                  "leaving k2 = 2 < 7, so Fibonacci excludes the (9,0) content; five-branes lower k1 + k2 and never help")
json.dump(out, open("data/toe_pass13075_bundles.json", "w"), indent=1)
