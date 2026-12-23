"""Pass 13105. (a) powers of q allowed in a parity-symmetric modular mass matrix; (b) Z12 x Z3 charges separating U from D; (c) relations between the small entries, rule fixed in advance."""
import itertools, json, math, os
from fractions import Fraction as Fr
import numpy as np
def powers(N):
    """T acts with phases exp(2 pi i r/N).  Entry ij ~ q^(e_i + f_j mod 1).  Diagonal integer; common |12| = |21| power.  Returns allowed fractional parts of entry 12"""
    return sorted({Fr(e1 + f2, N) % 1 for e1, e2, f1, f2 in itertools.product(range(N), repeat=4) if (e1 + f1) % N == 0 == (e2 + f2) % N and (e1 + f2) % N == (e2 + f1) % N})
FAM = (3, 4, 5); S = {"S1": 6, "S2": 8, "S3": 10}; A = {"A12": 7, "A13": 8, "A23": 9, "A33": 10}
FIELDS = [(n, m, a * FAM[i], z, r) for i in range(3) for n, m, a, z, r in ((f"q{i}", 6, 1, 0, 1), (f"qc{i}", 6, 1, 0, 1), (f"l{i}", 2, 1, 0, 1), (f"lc{i}", 2, 1, 0, 1), (f"U{i}", 3, -1, 0, 1), (f"Uc{i}", 3, -1, 0, 1), (f"D{i}", 3, -1, -1, 1), (f"Dc{i}", 3, -1, -1, 1), (f"De{i}", 4, -1, -1, 1))] + [(k, 1, v, 0, 0) for k, v in S.items()] + [(k, 1, v, 2, 0) for k, v in A.items()] + [("phi", 1, 0, 1, 0), ("X", 1, 8, 0, 2)]
def anomalies():
    g = lambda c: dict(colour=sum(f[c] * {"q": 2, "U": 1, "D": 1}[f[0][0]] * (3 if 0 else 1) for f in FIELDS if f[0][0] in "qUD" and not f[0].startswith("De")), weak=sum(f[c] * {"q": 3, "l": 1, "De": 2}[f[0][:2] if f[0].startswith("De") else f[0][0]] for f in FIELDS if f[0][0] in "ql" and "c" not in f[0] or f[0].startswith("De")), gravity=sum(f[1] * f[c] for f in FIELDS)); a, b = g(2), g(3); return dict(Z12={k: v % (12 if k != "gravity" else 6) for k, v in a.items()}, Z3={k: v % 3 for k, v in b.items()})
def entries(delta=.0174, eps=math.exp(-2 * math.pi), nmax=4):
    """largest allowed term (up to nmax fields, R = 0 flavons) in every entry of M_U and M_D, relative to S1, with fitted sizes of the A fields"""
    r = delta**2 / 2.4; v = dict(S1=(6, 0, 1.), S2=(8, 0, eps), S3=(10, 0, eps**2), A12=(7, 2, .246 * r), A13=(8, 2, .0104 * r), A23=(9, 2, .001 * r), A33=(10, 2, .00084 * r), phi=(0, 1, delta)); o = {}
    for sec, z in (("U", 0), ("D", 2)):
        for i, j in itertools.combinations_with_replacement(range(3), 2):
            c = FAM[i] + FAM[j]; best = (0, "-")
            for n in range(1, nmax + 1):
                for t in itertools.combinations_with_replacement(v, n):
                    if (sum(v[x][0] for x in t) - c) % 12 == 0 and (sum(v[x][1] for x in t) - z) % 3 == 0: best = max(best, (math.prod(v[x][2] for x in t), "*".join(t)))
            o[f"{sec}{i+1}{j+1}"] = best
    return o
def relations(vals=(.0010, .01044, .00084, .24629), errs=(.02, .0125, .012, 0.), n=4000, seed=0):
    """rule fixed before looking: a1^i a2^j mu^k a3^l q^m = c, |i|,|j|,|k| <= 1 (not all zero), |l| <= 2, m in (-1,0,1), c in 1/2,1,2; hit = within one combined standard error"""
    E = np.array([e for e in itertools.product((-1, 0, 1), (-1, 0, 1), (-1, 0, 1), range(-2, 3), (-1, 0, 1)) if any(e[:3]) and next(x for x in e if x) > 0]); er = np.sqrt((E[:, :3]**2 @ np.array(errs[:3])**2)); C = np.log([.5, 1, 2])
    def hits(l): x = E[:, :4] @ l - 2 * math.pi * E[:, 4]; return np.abs(x[:, None] - C).min(1) < er
    l = np.log(vals); h = hits(l); rng = np.random.default_rng(seed); N = [hits(l + np.r_[rng.uniform(-1, 1, 3), 0]).sum() for _ in range(n)]; return dict(tested=len(E), hits=int(h.sum()), expected=float(np.mean(N)), chance=float(np.mean(np.array(N) >= h.sum())), which=E[h].tolist())
if __name__ == "__main__":
    o = dict(powers={N: [str(x) for x in powers(N)] for N in range(2, 13)}, anomalies=anomalies(), entries=entries(), relations=relations())
    for k, v in o.items(): print(k, v)
    json.dump(o, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "toe_pass13105_ideas.json"), "w"), indent=1)
