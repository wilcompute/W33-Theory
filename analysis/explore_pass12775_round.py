r"""Pass 12775 round.
 (1) A balanced SM-labelled vertex code beyond the sign-bit family?  Checks = c * b_S, with b_S(i) = [prod_{a in S} eps_ia = -1] the parity of
     any nonempty subset S of the five spinor signs of site i (31 functions; sign bits are |S| = 1), weights c = -w5 (SM) or c = 1;
     logical row = c.  All 4-subsets of the 31 parity checks with a valid [[15,1]] code: hopping distance dA (<= 5) and conjugate distance dB;
     balanced codes (dA = dB); for those, g_m / J (Pass 12774 statistics) and whether the four holomorphic invariants stay logical.
 (4) Colour twist: for twists w1..w3 (colour sign dropped from the checks) the weight-3 logical supports, their field content, gauge
     neutrality (with conjugations) and K/J class -- does the baryon-violating d^c d^c u^c (with N: O_uddN, s-pattern (2,3,3)) appear, and is
     it top class?
usage: py -3 analysis/explore_pass12775_round.py"""
import json, math, os, sys, itertools, io, contextlib
import numpy as np
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
src = open(os.path.join(HERE, "explore_pass12774_round.py"), encoding="utf-8").read().split("codes = []")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12774_round.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
W15, nuc, field, colour, stats, nullspace_mod = (G[k] for k in ("W15", "nuc", "field", "colour", "stats", "nullspace_mod"))
W = np.array(W15); lab = [field(tuple(w)) for w in W15]; out = {}


def rank3(M):
    M = M.copy() % 3; r = 0
    for col in range(M.shape[1]):
        piv = next((i for i in range(r, M.shape[0]) if M[i, col]), None)
        if piv is None:
            continue
        M[[r, piv]] = M[[piv, r]]; M[r] = M[r] * pow(int(M[r, col]), -1, 3) % 3
        for i in range(M.shape[0]):
            if i != r and M[i, col]:
                M[i] = (M[i] - M[i, col] * M[r]) % 3
        r += 1
    return r


vecs = {w: [] for w in range(1, 6)}
for w in range(1, 6):
    for supp in itertools.combinations(range(15), w):
        for vals in itertools.product((1, 2), repeat=w):
            v = np.zeros(15, dtype=np.int64); v[list(supp)] = vals; vecs[w].append(v)
V3 = np.array(vecs[1] + vecs[2] + vecs[3]); w3 = (V3 != 0).sum(1)
V45 = np.array(vecs[4] + vecs[5]); w45 = (V45 != 0).sum(1)
subsets = [S for r in range(1, 6) for S in itertools.combinations(range(5), r)]
par = {S: ((1 - np.prod(W[:, list(S)], axis=1)) // 2).astype(np.int64) for S in subsets}
qn = lambda i: np.array([lab[i]["Y"], lab[i]["T3L"]] + list(colour(tuple(W15[i]))))
qN = np.array([field(tuple(nuc))["Y"], field(tuple(nuc))["T3L"]] + list(colour(tuple(nuc))))
hol = [s for s in itertools.combinations(range(15), 3) if 14 in s and np.allclose(sum(qn(i) for i in s) + qN, 0)]
res1 = {}
for cname, c in (("c=-w5", (-W[:, 4]) % 3), ("c=1", np.ones(15, dtype=np.int64))):
    census = {}; balanced = []
    for quad in itertools.combinations(subsets, 4):
        SX = np.array([(c * par[S]) % 3 for S in quad]); L = c % 3
        if rank3(SX) < 4 or rank3(np.vstack([SX, L])) < 5:
            continue
        GB = np.vstack([SX, L])
        dB = min(int(((np.array(a) @ GB) % 3 != 0).sum()) for a in itertools.product(range(3), repeat=5) if a[-1])
        ok = (~((SX @ V3.T) % 3).any(0)) & ((L @ V3.T) % 3 != 0)
        if ok.any():
            dA = int(w3[ok].min())
        elif dB >= 4:
            ok45 = (~((SX @ V45.T) % 3).any(0)) & ((L @ V45.T) % 3 != 0)
            dA = int(w45[ok45].min()) if ok45.any() else 6
        else:
            dA = 4
        census[(dA, dB)] = census.get((dA, dB), 0) + 1
        if dA == dB:
            balanced.append([list(S) for S in quad])
    res1[cname] = dict(census={f"dA={a},dB={b}": n for (a, b), n in sorted(census.items())}, balanced=len(balanced), examples=balanced[:5])
    print(f"(1) parity checks, {cname}: (dA, dB) census {res1[cname]['census']}; balanced {len(balanced)}", flush=True)
    det = []
    for quad in balanced[:6]:
        SX = np.array([(c * par[tuple(S)]) % 3 for S in quad]); L = c % 3
        SZ = nullspace_mod(np.vstack([SX, L]) % 3, 3) % 3
        with contextlib.redirect_stdout(io.StringIO()):
            st = stats(SX, SZ, f"parity {quad}")
        ok = (~((SX @ V3.T) % 3).any(0)) & ((L @ V3.T) % 3 != 0)
        logical3 = {tuple(np.nonzero(v)[0]) for v in V3[ok & (w3 == 3)]}
        st["holomorphic_logical"] = sum(1 for s in hol if s in logical3)
        det.append(st)
        print(f"    balanced {quad}: d = {st['dA']}, g_m/J {st.get('g_m_over_J_range')}, deconfined {st.get('deconfined')}, holomorphic invariants logical {st['holomorphic_logical']}/4", flush=True)
    res1[cname]["balanced_details"] = det
out["parity_codes"] = res1
# ---------------------------------------------------------------- (4) colour twist
def KJ(s):
    a = sum(Fraction(1, x * x) for x in s); b = sum(Fraction(1, s[i] * s[j]) for i, j in itertools.combinations(range(3), 2))
    return 3 * a / b
allw = [tuple(w) for w in W15] + [tuple(nuc)]
def gq(j, n):
    f = field(allw[j]); return np.array([n * f["Y"], n * f["T3L"]] + list(n * colour(allw[j])))
neutral = [(supp, ns, nn) for supp in itertools.combinations(range(15), 3) for ns in itertools.product((1, -1), repeat=3) for nn in (1, -1)
           if np.allclose(gq(15, nn) + sum(gq(j, n) for j, n in zip(supp, ns)), 0)]
res4 = {}
for k in range(5):
    others = [x for x in range(5) if x != k]
    G0 = ((1 - W[:, others].T) // 2) % 3; cc = (-W[:, k]) % 3; SXk = (G0 * cc) % 3; Lk = cc % 3; s0 = (SXk != 0).sum(0)
    found = {}
    for supp, ns, nn in neutral:
        v = np.array([1 if n == 1 else 2 for n in ns])
        if not (SXk[:, supp] @ v % 3).any():
            lp = int(Lk[list(supp)] @ v % 3)
            if lp and (1 if lp == 1 else -1) == nn:
                kind = "holomorphic" if all(n == 1 for n in ns) and nn == 1 else ("antiholomorphic" if all(n == -1 for n in ns) and nn == -1 else "mixed")
                name = " ".join(sorted(("" if n > 0 else "~") + lab[j]["field"] for j, n in zip(supp, ns))) + (" N" if nn > 0 else " ~N")
                key = f"{kind}: {name}"
                kj = str(KJ([int(s0[i]) for i in supp]))
                found.setdefault(key, {"KJ": kj, "count": 0})["count"] += 1
    classes = sorted({str(KJ([int(s0[i]) for i in supp])) for supp in itertools.combinations(range(15), 3)
                      if any(not (SXk[:, supp] @ np.array(v) % 3).any() and int(Lk[list(supp)] @ np.array(v)) % 3 for v in itertools.product((1, 2), repeat=3))},
                     key=Fraction)
    res4[f"w{k+1}"] = dict(kind="colour" if k < 3 else "electroweak", classes=classes, neutral_logicals=found)
    print(f"(4) twist w{k+1} ({res4[f'w{k+1}']['kind']}): K/J classes {classes}; gauge-neutral logicals {found}", flush=True)
out["twists"] = res4
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12775_round.json"), "w"), indent=1, default=str)
