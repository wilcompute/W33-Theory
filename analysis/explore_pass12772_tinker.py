r"""Pass 12772 tinkering: which SM-field triples are the weight-3 logicals in each K/J class of the SM code?
For the sign-bit SM code (checks w1..w4, weights c = -w5, p = 3) every weight-3 phase-type logical is labelled by its field content, the
hypercharge / charge / B / L sums of the triple (the fourth field of the operator is the logical N, Y = 0), and its K/J class.
Finding to test: the K/J = 169/32 class is exactly the hypercharge-neutral triples L L e^c and L Q d^c (the field content of the
lepton-number-violating R-parity couplings), i.e. the only logicals that form gauge-invariant operators with N (O_LNLe, O_LNQd).
usage: py -3 analysis/explore_pass12772_tinker.py"""
import json, os, sys, io, contextlib, itertools
import numpy as np
from fractions import Fraction
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
src = open(os.path.join(HERE, "explore_pass12764_round.py"), encoding="utf-8").read().split("conv = {}")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12764_round.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
W = np.array(G["W15"]); field = G["field"]
lab = [field(tuple(w)) for w in G["W15"]]


def KJ(s):
    a = sum(Fraction(1, x * x) for x in s); b = sum(Fraction(1, s[i] * s[j]) for i, j in itertools.combinations(range(3), 2))
    return 3 * a / b


out = {}
for p in (3, 5):
    G0 = ((1 - W[:, [0, 1, 2, 3]].T) // 2); c = (-W[:, 4]) % p; SX = (G0 * c) % p; LX = c % p; s0 = (SX != 0).sum(0)
    cls = defaultdict(lambda: defaultdict(int)); neutral = defaultdict(lambda: [0, 0])
    for supp in itertools.combinations(range(15), 3):
        ok = any(not (SX[:, supp] @ np.array(v) % p).any() and int(LX[list(supp)] @ np.array(v)) % p
                 for v in itertools.product(range(1, p), repeat=3))
        if not ok:
            continue
        kj = str(KJ([int(s0[i]) for i in supp])); names = "".join(sorted(lab[i]["field"] for i in supp))
        Y = sum(lab[i]["Y"] for i in supp)
        cls[kj][names] += 1; neutral[kj][0 if abs(Y) > 1e-9 else 1] += 1
    out[f"p{p}"] = dict(classes={k: dict(v) for k, v in cls.items()}, hypercharge_neutral_count={k: v[1] for k, v in neutral.items()},
                        charged_count={k: v[0] for k, v in neutral.items()})
    print(f"p = {p}: " + "; ".join(f"K/J {k}: {dict(v)} (Y-neutral {neutral[k][1]}, charged {neutral[k][0]})" for k, v in cls.items()), flush=True)
out["syndrome_weights"] = {f"{lab[i]['field']}{i}": int(v) for i, v in enumerate(((1 - W[:, [0, 1, 2, 3]].T) // 2 * ((-W[:, 4]) % 3) % 3 != 0).sum(0))}
out["verdict"] = ("the K/J = 169/32 class is exactly the hypercharge-neutral triples (L L e^c, L Q d^c): the only weight-3 logicals that form gauge-"
                  "invariant operators with the logical N (O_LNLe, O_LNQd). They are the most syndrome-unbalanced supports because e^c sits in one check "
                  "and L in three or four; all charged triples fall in the 27/8 and 49/12 classes. The physical (gauge-invariant) gauge-matter ratio "
                  "of the SM-code vertex theory is therefore 169/32 = 5.28, still below the deconfinement onset K/J ~ 10-16 (Pass 12771).")

# ---------------------------------------------------------------- selective deconfinement by weighted redundant checks (p = 3)
p = 3; G0 = ((1 - W[:, [0, 1, 2, 3]].T) // 2); c = (-W[:, 4]) % p; SX = (G0 * c) % p; LX = c % p
sups, neu = [], []
for supp in itertools.combinations(range(15), 3):
    if any(not (SX[:, supp] @ np.array(v) % p).any() and int(LX[list(supp)] @ np.array(v)) % p for v in itertools.product(range(1, p), repeat=3)):
        sups.append(supp); neu.append(abs(sum(lab[i]["Y"] for i in supp)) < 1e-9)
sups = np.array(sups); neu = np.array(neu)
out["gauge_invariant_supports_share_site"] = [lab[i]["field"] + f"{i} (T3L {lab[i]['T3L']}, Q {lab[i]['Q']})" for i in set.intersection(*[set(s) for s in sups[neu]])]
rs = np.unique(np.array([(np.array(cc) @ SX) % p for cc in itertools.product(range(p), repeat=4)]), axis=0); rs = rs[rs.any(1)]
R = (rs != 0).astype(float); base = np.zeros(len(rs))
for r0 in SX:
    base[np.where((rs == r0).all(1))[0][0]] += 1
sel = {}
for cap in (5.0, 8.0, 10.0):
    def score(w):
        s = w @ R
        if s.min() < 1:
            return (-1e9, 0, 0)
        S = s[sups]; a = (1 / S ** 2).sum(1); b = 1 / (S[:, 0] * S[:, 1]) + 1 / (S[:, 0] * S[:, 2]) + 1 / (S[:, 1] * S[:, 2]); K = 3 * a / b
        if K[~neu].max() > cap:
            return (-1e6 + K[neu].min() - K[~neu].max(), K[neu].min(), K[~neu].max())
        return (K[neu].min(), K[neu].min(), K[~neu].max())
    rng = np.random.default_rng(2); best = (score(base), base)
    for restart in range(30):
        w = base.copy() if restart == 0 else base + rng.exponential(1, len(rs)) * (rng.random(len(rs)) < 0.15) * 2
        cur = score(w)
        for it in range(3000):
            w2 = w.copy(); k = rng.integers(len(rs)); w2[k] = max(0, w2[k] + rng.normal(0, 0.7))
            sc = score(w2)
            if sc[0] >= cur[0]:
                w, cur = w2, sc
        if cur[0] > best[0][0]:
            best = (cur, w.copy())
    sel[str(cap)] = dict(min_gauge_invariant_KJ=float(best[0][1]), max_charged_KJ=float(best[0][2]), s=(best[1] @ R).round(2).tolist())
    print(f"charged K/J <= {cap}: best min gauge-invariant K/J {best[0][1]:.2f}", flush=True)
out["selective_deconfinement"] = dict(by_cap=sel, note="hill-climb over nonnegative weights on all 80 row-space checks with every site checked (s >= 1); "
                                      "the gauge-invariant class reaches only ~1.3-1.4x the charged cap, a bias but not a clean separation across the onset K/J ~ 10-16")
print("gauge-invariant supports share:", out["gauge_invariant_supports_share_site"])
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12772_tinker.json"), "w"), indent=1)
