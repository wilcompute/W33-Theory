"""Pass 13001, part 2.  Different origins of the neutrino masses on the same three points, 3 real sizes n_A each (2 ratios for 4 numbers), all sign choices, three phase centers where phases matter.
 A  partner Majorana mass  M_N = W n W^T, m_nu ~ M_N^-1 (model so far);  B  local Weinberg operator at the points, m_nu = W* n W^+;  C  Dirac, partner mass W n W^+, m_nu ~ (W n W^+)^-1 ;  D  Dirac, local coupling, m_nu = W n W^+ ;  E  linear/inverse seesaw: m_nu ~ M^-T (W n W^T)... = (W n W^+)^-T mu-universal: m_nu ~ (M_N M_N^T)^-1 with M_N = W n W^+ (universal small Majorana mass).
 Quark points exact from data (tree level), NuFIT 7.0, normal and inverted ordering for all."""
import itertools, json, math, os, sys
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
from toe_pass13000_reopen import center, rays, I, m as MQ
from toe_pass12994_leptons import sizes
from toe_pass12995_nufit7 import E7, T7
from toe_pass12995_real import delta
def mass(kind, W, n):
    H = (W * n) @ W.conj().T; S = (W * n) @ W.T
    if kind == "A": return np.linalg.inv(S), 1
    if kind == "B": return S.conj(), 1
    if kind == "F": return S, 1                       # local Weinberg operator, orientation that follows from zero-mode functions
    if kind == "G": return np.linalg.inv(S).conj(), 1  # partner Majorana mass in the same orientation = model of Passes 12995-13000
    if kind == "C": return np.linalg.inv(H), 0
    if kind == "D": return H, 0
    if kind == "E": K = np.linalg.inv(H); return K @ K.T, 1     # L-flavour basis: m = x M^-1 mu M^-T x^T
def lep(kind, Ue, W, n):
    M, maj = mass(kind, W, n); U0, s, _ = np.linalg.svd(M); U0, s = U0[:, ::-1], s[::-1]; U = Ue.conj().T @ U0
    return U, s
def numbers(U, s, io):
    if io: U, s = U[:, [1, 2, 0]], s[[1, 2, 0]]
    a = abs(U) ** 2; c = 1 - a[0, 2]; d31 = abs(s[2] ** 2 - s[0 if not io else 1] ** 2); return np.array([a[0, 1] / c, a[0, 2], a[1, 2] / c, (s[1] ** 2 - s[0] ** 2) / d31]), U, s
G = np.linspace(-4.5, 4.5, 13); TI = np.array([.304, .0225, .55, .0299]); EI = np.array([.0055, .00055, .03, .0004])
def scan(kind, W, io):
    best = (1e9,); T, E = (TI, EI) if io else (T7, E7)
    for s in itertools.product((1, -1), (1, -1), (1,)):
        c = sizes(W, np.array(s))
        if c is None: continue
        e, U0 = np.linalg.eigh((W * c) @ W.conj().T); Ue = U0[:, np.argsort(-abs(e))]
        for t in itertools.product((1, -1), repeat=2):
            nn = lambda p: np.array([1, t[0] * np.exp(p[0]), t[1] * np.exp(p[1])]); f = lambda p: (numbers(*lep(kind, Ue, W, nn(p)), io)[0] - T) / E
            for _, x, y in sorted((float(np.sum(f((x, y)) ** 2)), x, y) for x in G for y in G)[:3]:
                r = least_squares(f, (x, y), max_nfev=50)
                if 2 * r.cost < best[0]: o, U, s3 = numbers(*lep(kind, Ue, W, nn(r.x)), io); k = math.sqrt(2.514e-3 / abs(s3[2] ** 2 - s3[0 if not io else 1] ** 2)) * 1e3; best = (2 * r.cost, delta(U, o), k * s3.sum(), *(nn(r.x) / abs(nn(r.x)).max()), *s, *c)
    return list(map(float, best))
if __name__ == "__main__":
    import toe_pass13000_audit as Au; from inverse import mixing
    b = least_squares(lambda p: Au.ck(mixing(*p[:3], delta=p[3])), [.225, .0446, .00426, 1.15], x_scale=[.001, .001, .0001, .05]); V = mixing(*b.x[:3], delta=b.x[3]); out = {}; kinds = sys.argv[1] if len(sys.argv) > 1 else "ABCDE"
    for kind in kinds:
        for i, s in enumerate(I.PAIRS):
            R = rays(V, s, MQ)
            if R is None: continue
            row = []
            for j in (range(3) if kind in "ABFG" else (1,)):
                W = center(R[0], j)
                for io in (0, 1): q = scan(kind, W, io); row.append((q[0], j + 1, "IO" if io else "NO", q[1:]))
            row.sort(key=lambda x: x[0]); out[f"{kind}_{i}"] = row
            if row[0][0] < 60: print(kind, "version", i, [(round(x[0], 1), f"center {x[1]}", x[2], "delta %.0f sum %.0f" % (x[3][0], x[3][1])) for x in row[:3]], flush=True)
        print(kind, "done; best", min((out[k][0][0], k) for k in out if k[0] == kind), flush=True)
        json.dump({k: v for k, v in out.items() if k[0] == kind}, open(os.path.join(ROOT, "data", f"toe_pass13001_neutrino_{kind}.json"), "w"), indent=1)
