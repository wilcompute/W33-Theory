r"""Pass 12777 (5): is there an exact baryon parity in the SM vertex code?
The four untwisted checks give each site i a Z_3^4 charge Q_k(i) = c_i b_k(i) (b_k = k-th spinor sign is minus, c = -w5); conjugates carry
-Q.  A monomial is code-allowed (commutes with every check, i.e. creates no syndrome) iff its charges sum to 0 for all k.  Enumerate every
gauge-neutral monomial of 2-4 distinct sites with any conjugations (N powers free: N is a gauge singlet; its count is fixed by the logical
charge sum c_i), for the untwisted code and the five twists.  Tabulate Delta B (and Delta L including the N count) of the allowed ones.
Then fit each check charge as a mod-3 linear combination of (6Y, 2T3, colour Cartans, 3B, L, field count) to name the symmetry.
usage: py -3 analysis/explore_pass12777_baryon.py"""
import json, os, io, contextlib, itertools
import numpy as np
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12774_round.py"), encoding="utf-8").read().split("codes = []")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12774_round.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
W15, field, colour, nuc = (G[k] for k in ("W15", "field", "colour", "nuc"))
W = np.array(W15); lab = [field(tuple(w)) for w in W15]; names = [l["field"] for l in lab]
q = np.array([[l["Y"], l["T3L"]] + list(colour(tuple(W15[i]))) for i, l in enumerate(lab)], float)
B3 = np.array([1 if n == "Q" else (-1 if n in ("u^c", "d^c") else 0) for n in names])
Lnum = np.array([1 if n == "L" else (-1 if n == "e^c" else 0) for n in names])
print("fields:", names, flush=True)


def charges(k):
    if k is None:
        others, kk = [0, 1, 2, 3], 4
    else:
        others, kk = [x for x in range(5) if x != k], k
    cc = (-W[:, kk]) % 3
    return ((((1 - W[:, others].T) // 2)) * cc) % 3, cc


mons = []
for n in (2, 3, 4):
    for S in itertools.combinations(range(15), n):
        for sg in itertools.product((1, -1), repeat=n):
            if np.allclose((np.array(sg)[:, None] * q[list(S)]).sum(0), 0):
                mons.append((S, sg))
print(f"gauge-neutral monomials (2-4 distinct sites, any conjugation): {len(mons)}", flush=True)
res = {}
for k in [None, 0, 1, 2, 3, 4]:
    QK, cc = charges(k); name = "untwisted" if k is None else f"w{k+1}"
    allowed = {"dB=0": 0, "dB!=0": 0}; examples = {}
    for S, sg in mons:
        s = np.array(sg)
        if ((QK[:, list(S)] * s).sum(1) % 3).any():
            continue
        dB = int((B3[list(S)] * s).sum()) // 3 if int((B3[list(S)] * s).sum()) % 3 == 0 else None
        nN = int(-(cc[list(S)] * s).sum()) % 3          # N power (mod 3) needed: operator x N^nN is the logical-neutral... (charge bookkeeping)
        key = "dB=0" if dB == 0 else "dB!=0"
        allowed[key] += 1
        if dB != 0:
            nm = " ".join(sorted(("~" if x < 0 else "") + names[i] for i, x in zip(S, sg)))
            examples.setdefault(nm, dict(dB=dB, n=0))["n"] += 1
    res[name] = dict(allowed=allowed, dB_violating=examples)
    print(f"{name}: code-allowed gauge-neutral monomials: dB=0 {allowed['dB=0']}, dB!=0 {allowed['dB!=0']}; dB-violating types {list(examples)[:8]}", flush=True)
# fit check charges of the untwisted code
QK, cc = charges(None)
basis = np.column_stack([np.round(6 * q[:, 0]), np.round(2 * q[:, 1])] + [np.round(q[:, j]) for j in range(2, q.shape[1])] + [B3, Lnum, np.ones(15)]).astype(int) % 3
labels = ["6Y", "2T3"] + [f"col{j}" for j in range(q.shape[1] - 2)] + ["3B", "L", "count"]
fits = {}
for kk in range(4):
    sols = [coef for coef in itertools.product(range(3), repeat=basis.shape[1]) if not ((basis @ np.array(coef) - QK[kk]) % 3).any()]
    fits[f"check{kk+1}"] = [dict(zip(labels, map(int, s))) for s in sols[:4]]
    print(f"check {kk+1} charge = " + (" ; ".join(" + ".join(f"{v}*{l}" for l, v in s.items() if v) for s in fits[f'check{kk+1}'][:2]) if sols else "not a linear function of (gauge, 3B, L, count) mod 3"), flush=True)
cfit = [dict(zip(labels, map(int, s))) for s in itertools.product(range(3), repeat=basis.shape[1]) if not ((basis @ np.array(s) - cc) % 3).any()][:2]
print("logical weight c =", cfit, flush=True)
res["fits"] = fits; res["c_fit"] = cfit
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12777_baryon.json"), "w"), indent=1)
