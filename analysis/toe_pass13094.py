"""Pass 13094.
 A. Tian-Yau family tensor epsilon with Z3 characters: which partner couplings survive for every Z3 Wilson line that keeps SU(3)xSU(2)LxSU(2)R.
 B. Finite-link values for the left-right model: every assignment of geometry numbers, with a random control."""
import itertools, json, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(H, "..", "research", "flavour_check"); P3 = list(itertools.permutations(range(3)))
def eps(a, b, c): return (a - b) * (b - c) * (c - a) % 3 and (1 if (a % 3, b % 3, c % 3) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1)
def shape(wx, wy, ws, s):
    """M_ij = eps with X in bundle i, Y in bundle j, singlet in the third.  Values are gauge fixed up to rephasings of X_i, Y_j; the invariant is r."""
    M = np.zeros((3, 3), int)
    for i, j in itertools.permutations(range(3), 2):
        k = 3 - i - j; w = {i: wx + s[i], j: wy + s[j], k: ws + s[k]}; M[i, j] = eps(w[0] % 3, w[1] % 3, w[2] % 3)
    n = int((M != 0).sum())
    if n == 0: return "zero"
    if n < 6: return "monomial" if n == 3 else str(n)
    return {-1: "antisymmetric", 1: "symmetric"}[M[0, 1] * M[1, 2] * M[2, 0] * M[0, 2] * M[1, 0] * M[2, 1]]
def wilson():
    """characters of D, D^c, H = (2,2), S in the 27: from E6 > SU(3)^3 with diag(c), diag(l,l,-2l), diag(r,r,-2r) in units of 1/3"""
    out = {}
    for c, l, r in itertools.product(range(9), repeat=3):
        w = dict(Q=c - l, D=c + 2 * l, Qc=-c + r, Dc=-c - 2 * r, H=l - r, L=l + 2 * r, Lc=-2 * l - r, S=2 * r - 2 * l)
        if any(v % 3 for v in w.values()): continue
        w = {k: v // 3 % 3 for k, v in w.items()}
        for s in itertools.product(range(3), repeat=3):
            if sum(s) % 3: continue
            k = (shape(w["D"], w["Dc"], w["S"], s), shape(w["H"], w["H"], w["S"], s)); out.setdefault(k, set()).add((tuple(w.items()), s))
    return {" | ".join(k): len(v) for k, v in sorted(out.items())}
def links():
    sys.path.insert(0, F); cwd = os.getcwd(); os.chdir(F); import join_couplings as J; os.chdir(cwd)
    X = np.linspace(math.log(1.01e12), math.log(3e17), 400); V = np.array([J.inv(math.exp(x)) for x in X]); aX, a2, a3 = V[:, 0] - V[:, 1], V[:, 1], V[:, 2]
    q2 = np.array([1 / 36, 1 / 9, 1 / 4, 4 / 9, 1]); geo = [4, 9, 12, 13, 26, 27, 36, 40, 45]; n = np.arange(4, 46); link = math.pi * np.sqrt(n * (n + 3)) / 2
    E1 = np.abs(np.log(aX[None, None] / (2 * math.pi * n[:, None, None] * q2[None, :, None]))); E2 = np.abs(np.log(a2[None] / link[:, None])); E3 = np.abs(np.log(a3[None] / link[:, None]))
    def best(S, W, C): return min(float(np.maximum(np.maximum(E1[a - 4].min(0), E2[b - 4]), E3[c - 4]).min()) for a in S for b in W for c in C)
    old = best([40], [27], [26]); allg = sorted((best([a], [b], [c]), a, b, c) for a in geo for b in geo for c in geo); rng = np.random.default_rng(3)
    rnd = [float(np.maximum(np.maximum(E1[g].min((0, 1)), E2[g].min(0)), E3[g].min(0)).min()) for g in (rng.choice(42, 9, replace=False) for _ in range(4000))]
    return dict(rank_range_a3=[float(a3.min()), float(a3.max())], rank_range_a2=[float(a2.min()), float(a2.max())], old=old, best=[list(map(float, r)) for r in allg[:4]], random_better=float(np.mean(np.array(rnd) <= allg[0][0])), n2=[float(-1.5 + math.sqrt(2.25 + (2 * v / math.pi)**2)) for v in (a2.min(), a2.max(), a3.min(), a3.max())])
if __name__ == "__main__":
    o = dict(couplings=wilson(), links=links()); print("D partner | lepton partner : number of cases"); [print("  ", k, v) for k, v in o["couplings"].items()]; print(json.dumps(o["links"], indent=1)); json.dump(o, open(os.path.join(H, "..", "data", "toe_pass13094.json"), "w"), indent=1)
