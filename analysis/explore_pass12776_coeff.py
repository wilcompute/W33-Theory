r"""Pass 12776 (5): does sharing the top K/J class fix the ratio of the code-level coefficients of O_uddN and the portal L Q d^c N?
For the untwisted SM code and each twist w1..w5 (one spinor sign dropped from the checks, c = -w_k): every gauge-neutral holomorphic weight-3
logical (with N), its hopping amplitude C = amp(v, checks, scale = 2) (third-order coefficient, Pass 12774), its syndrome pattern and K/J.
Ratio C(uddN)/C(LQdN) within each colour twist.  Physics read-out: equal code-level coefficients tie Lambda_LQdN to Lambda_uddN, which
p -> pi+ N (tau > 3.9e32 yr, Super-K 1305.4391) pushes to ~1e16 GeV (2306.12578).
usage: py -3 analysis/explore_pass12776_coeff.py"""
import json, os, io, contextlib, itertools
import numpy as np
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12774_round.py"), encoding="utf-8").read().split("codes = []")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12774_round.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
W15, amp, field, colour, nuc = (G[k] for k in ("W15", "amp", "field", "colour", "nuc"))
W = np.array(W15); lab = [field(tuple(w)) for w in W15]
qn = lambda i: np.array([lab[i]["Y"], lab[i]["T3L"]] + list(colour(tuple(W15[i]))))
qN = np.array([field(tuple(nuc))["Y"], field(tuple(nuc))["T3L"]] + list(colour(tuple(nuc))))
hol = [s for s in itertools.combinations(range(15), 3) if np.allclose(sum(qn(i) for i in s) + qN, 0)]


def KJ(s):
    a = sum(Fraction(1, x * x) for x in s); b = sum(Fraction(1, s[i] * s[j]) for i, j in itertools.combinations(range(3), 2))
    return 3 * a / b


res = {}
for k in [None, 0, 1, 2, 3, 4]:
    if k is None:
        others, kk, name = [0, 1, 2, 3], 4, "untwisted"
    else:
        others, kk, name = [x for x in range(5) if x != k], k, f"w{k+1}"
    cc = (-W[:, kk]) % 3; SX = ((((1 - W[:, others].T) // 2)) * cc) % 3; s0 = (SX != 0).sum(0)
    rows = []
    for s in hol:
        for vals in itertools.product((1, 2), repeat=3):
            v = np.zeros(15, dtype=np.int64); v[list(s)] = vals
            if not ((SX @ v) % 3).any() and int(cc @ v) % 3 == 1:
                nm = " ".join(sorted(lab[i]["field"] for i in s)) + " N"
                rows.append(dict(op=nm, support=list(map(int, s)), C=str(amp(v, SX, scale=2)), C_float=float(amp(v, SX, scale=2)),
                                 s_pattern=sorted(int(s0[i]) for i in s), KJ=str(KJ([int(s0[i]) for i in s]))))
                break
    byop = {}
    for r_ in rows:
        byop.setdefault(r_["op"], []).append(r_["C_float"])
    ratio = None
    ud = [x for o, x in byop.items() if o.count("d^c") == 2]; lq = [x for o, x in byop.items() if o.startswith("L Q") or ("L" in o.split() and "Q" in o.split())]
    if ud and lq:
        ratio = [min(ud[0]) / max(lq[0]), max(ud[0]) / min(lq[0])]
    res[name] = dict(logicals=rows, ratio_uddN_over_LQdN=ratio)
    print(f"{name}: " + "; ".join(f"{r_['op']} C={r_['C']} s={r_['s_pattern']} K/J={r_['KJ']}" for r_ in rows) + (f"  -> C(uddN)/C(LQdN) in {np.round(ratio, 4).tolist()}" if ratio else ""), flush=True)
# physics: the dimension-6 rate p -> pi+ N ~ m_p W0^2 / (32 pi Lambda^4), W0 ~ 0.1 GeV^2 (lattice), tau > 3.9e32 yr
hbar = 6.582e-25; yr = 3.156e7; mp = 0.938; W0 = 0.1
Gmax = hbar / (3.9e32 * yr)
Lam_min = (mp * W0 ** 2 / (32 * np.pi * Gmax)) ** 0.25
res["physics"] = dict(tau_p_pi_nu_yr=3.9e32, W0_GeV2=W0, Lambda_uddN_min_GeV=float(Lam_min),
                      note="equal code-level coefficients -> Lambda_LQdN ~ Lambda_uddN unless a further selection rule suppresses O_uddN")
print(f"Lambda_uddN > {Lam_min:.2e} GeV (W0 = 0.1 GeV^2, unit coefficient)", flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12776_coeff.json"), "w"), indent=1)
