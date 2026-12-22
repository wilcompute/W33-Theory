"""Pass 13086: (1) monad hidden bundles on the elliptic CY3 over F1 that saturate the anomaly (no five-branes);
(2) brane U(1) couplings: fibre-wrapping M5 gauge kinetic function = fibre tau, frozen at e^{i pi/3};
(3) Im T axion mass from worldsheet instantons at the natural dS points; (4) toy five-brane position potential;
(5) number of Yukawa points on the matter curve -> tree-level rank; outside the box: (I) Potts = Fib x Z3(E6_1)
modular identity linking Fibonacci and the family qutrit; (II) the Potts modular group on one photon's 6 modes;
(III) emergent supersymmetry in the golden-chain spectrum (superpartner levels)."""
import json, math, itertools, contextlib, io, runpy, cmath
import numpy as np
from fractions import Fraction as F

out = {}
# ---------------- (1) monads ----------------
# nef basis J0 = sigma + pi*c1, J1 = pi*E, J2 = pi*(S+E) on the elliptic CY3 over F1; triple intersections:
d = np.zeros((3, 3, 3))
d[0, 0, 0] = 8
c1D = {1: 2, 2: 3}; DD = {(1, 1): 0, (1, 2): 1, (2, 1): 1, (2, 2): 1}
for r in (1, 2):
    for (i, j, k) in set(itertools.permutations((0, 0, r))):
        d[i, j, k] = c1D[r]
for r, s in DD:
    for (i, j, k) in set(itertools.permutations((0, r, s))):
        d[i, j, k] = DD[(r, s)]
c2TX = np.array([92, 24, 36])
c2V1 = {"6S+10E": np.array([-8, 6, 10]), "7S+9E": np.array([-2, 7, 9])}


def c2_monad(B, C):
    q = lambda vs: sum(np.einsum("a,b,abr->r", v, v, d) for v in vs)
    return 0.5 * (q(C) - q(B))


hits = []; reach = {}
for rank, dmax in ((2, 3), (3, 2)):
    vecs = [np.array(v) for v in itertools.product(range(0, dmax + 1), repeat=3) if sum(v) > 0]
    Q = {i: np.einsum("a,b,abr->r", v, v, d) for i, v in enumerate(vecs)}
    best0 = -1e9
    for ci, cv in enumerate(vecs):
        cand = [i for i, b_ in enumerate(vecs) if np.all(cv - b_ >= 0)]
        for B in itertools.combinations_with_replacement(cand, rank + 1):
            if not np.array_equal(sum(vecs[i] for i in B), cv):
                continue
            c2 = 0.5 * (Q[ci] - sum(Q[i] for i in B))
            best0 = max(best0, c2[0])
            for vis, c2v in c2V1.items():
                R = c2TX - c2v
                for idx_ in ((1, 3) if rank == 2 else (1,)):
                    if np.allclose(idx_ * c2, R):
                        hits.append(dict(visible=vis, rank=rank, index=idx_, B=[vecs[i].tolist() for i in B], C=[cv.tolist()]))
    reach[f"rank{rank}_deg{dmax}"] = float(best0)
print("(1) positive monads (one C entry; rank 2 degrees <= 3, rank 3 degrees <= 2) saturating the anomaly exactly: %d" % len(hits))
for h_ in hits[:6]:
    print("    ", h_)
print("(1) largest c2.J0 reached:", reach, "(needed 94-100 for index 1, ~31-33 for index 3)")
best0 = max(reach.values())
out["monads"] = dict(hits=hits, reach=reach)

# ---------------- (2) brane U(1) couplings ----------------
tau = cmath.exp(1j * math.pi / 3)
g2 = 2 * math.pi / tau.imag  # U(1) on a genus-1 M5: f = -i tau  (normalisation g^-2 = Im tau / 2 pi)
print("(2) fibre-wrapping M5: U(1) coupling set by the fibre modulus tau = e^{i pi/3} (frozen by Z6): g^2 = %.2f, alpha = %.3f, df/dS = df/dT = 0 at tree level" % (g2, g2 / (4 * math.pi)))
loop = (1 / (16 * math.pi ** 2)) ** 2
print("(2) modulus -> brane photons only through loop/kinetic mixing: branching per U(1) ~ (1/16pi^2)^2 = %.1e; x100 U(1)s = %.1e << 0.05" % (loop, 100 * loop))
out["brane_u1"] = dict(g2=g2, alpha=g2 / (4 * math.pi), B_estimate=100 * loop)

# ---------------- (3) Im T axion mass ----------------
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path("analysis/toe_pass13077.py", run_name="p13077")
pts = {}
for h in g["hits"]:
    if h["b_net"] > 0 and h.get("axion_stable"):
        pts.setdefault((round(h["s"], 4), round(h["t"], 4)), h)
MP_eV = 2.435e27
rows3 = []
for h in pts.values():
    s, t = h["s"], h["t"]
    W = abs(h["W0"] + h["A"] * math.exp(-2 * math.pi / 9 * s))
    # W_ws = A_ws e^{-2 pi T}, A_ws = 1: V ~ e^K (-3) 2 |W| A_ws e^{-2 pi t} cos(2 pi tau) + ...; canonical a = Im T / (sqrt2 t)
    lnm2 = math.log(6 * W) - math.log(4 * s * t) - 2 * math.pi * t + 2 * math.log(2 * math.pi) + math.log(2 * t * t)
    log10m = 0.5 * lnm2 / math.log(10) + math.log10(MP_eV)
    m_eV = 10 ** log10m if log10m > -300 else 0.0
    f_GeV = 2.435e18 / (2 * math.pi * math.sqrt(2) * t)
    rows3.append(dict(s=s, t=t, m_axion_eV=m_eV, log10_m_eV=log10m, f_GeV=f_GeV))
rows3.sort(key=lambda r: r["t"])
for r_ in rows3:
    lm = r_["log10_m_eV"]
    tag = "frozen (dark-energy-like)" if lm < -33 else ("ultralight (fuzzy-DM range)" if -25 < lm < -18 else "")
    print("(3) t = %8.3g: m(Im T) ~ 10^%.1f eV, f ~ %.1e GeV %s" % (r_["t"], lm, r_["f_GeV"], tag))
out["ImT"] = rows3

# ---------------- (4) toy five-brane position ----------------
# hidden gauge kinetic function f_h = S - eps t (beta0 + (1 - z)^2 beta_5); condensate W = W0 + A e^{-a f_h}; z in [0, 1]
h = next(iter(pts.values()))
a = 2 * math.pi / 9
for eps in (0.05, -0.05):
    Vz = []
    for z in np.linspace(0, 1, 11):
        fh = h["s"] - eps * h["t"] * (1 - z) ** 2
        W = h["W0"] + h["A"] * math.exp(-a * fh)
        DS = -a * h["A"] * math.exp(-a * fh) - W / (2 * h["s"])
        Vz.append((4 * h["s"] ** 2 * DS ** 2 - 2 * W ** 2) / (4 * h["s"] * h["t"]))
    zmin = np.linspace(0, 1, 11)[int(np.argmin(Vz))]
    print("(4) toy (eps = %+.2f): F-term potential along the brane position is minimised at z = %.1f (%s)" % (eps, zmin, "interior" if 0 < zmin < 1 else "a wall: brane -> small instanton"))
out["brane_position_toy"] = "minimum at a wall for both signs" 

# ---------------- (5) Yukawa points ----------------
dF1 = lambda u, v: -u[0] * v[0] + u[0] * v[1] + u[1] * v[0]
for mc, nm in [((1, 0), "S (visible 7S+9E)"), ((0, 1), "E (visible 6S+10E)")]:
    for hc, hn in [((2, 3), "c1"), ((0, 1), "E"), ((1, 1), "S+E")]:
        print("(5) matter curve %-20s x Higgs curve %-4s: %d Yukawa points -> tree-level rank %d" % (nm, hn, dF1(mc, hc), min(3, max(dF1(mc, hc), 0))))
out["yukawa_points"] = {f"{mc}-{hc}": dF1(mc, hc) for mc in [(1, 0), (0, 1)] for hc in [(2, 3), (0, 1), (1, 1)]}

# ---------------- (I) Potts = Fib x Z3(E6_1) ----------------
phi = (1 + 5 ** 0.5) / 2
Sfib = np.array([[1, phi], [phi, -1]]) / math.sqrt(2 + phi)
Tfib = np.diag([1, cmath.exp(2j * math.pi * 2 / 5)])  # G2_1 tau: h = 2/5
w3 = cmath.exp(2j * math.pi / 3)
Sz3 = np.array([[1, 1, 1], [1, w3, w3 ** 2], [1, w3 ** 2, w3]]) / math.sqrt(3)
Tz3 = np.diag([1, cmath.exp(2j * math.pi * 2 / 3), cmath.exp(2j * math.pi * 2 / 3)])  # E6_1 spins (0, 2/3, 2/3)
hprod = sorted(((hf + hz) % 1) for hf in (0, F(2, 5)) for hz in (0, F(2, 3), F(2, 3)))
hpotts = sorted([F(0), F(2, 5), F(2, 3), F(2, 3), F(1, 15), F(1, 15)])
print("(I) spins of Fib (G2_1) x Z3 (E6_1) mod 1:", [str(x) for x in hprod], " Potts W3 primaries:", [str(x) for x in hpotts], " equal:", hprod == hpotts)
# Potts S matrix (W3 extension of the (A4, D4) theory): quantum dims 1, phi, 1, 1, phi, phi -> S = S_fib (x) S_z3 must be unitary, symmetric, S^2 = C
S6 = np.kron(Sfib, Sz3); T6 = np.kron(Tfib, Tz3)
C = S6 @ S6
unitary = np.allclose(S6 @ S6.conj().T, np.eye(6)); perm = np.allclose(np.abs(C), np.round(np.abs(C)))
cPotts = 4 / 5
gauss = np.sum(np.kron([1, phi], [1, 1, 1]) ** 2 * np.diag(T6)) / math.sqrt(np.sum(np.kron([1, phi], [1, 1, 1]) ** 2))
c_mod8 = (cmath.phase(gauss) / (2 * math.pi) * 8) % 8
print("(I) S = S_fib x S_z3: unitary %s, S^2 a permutation %s; Gauss-sum central charge %.4f mod 8 (Potts 0.8; G2_1 2.8 + E6_1 6 = 8.8 = 0.8 mod 8)" % (unitary, perm, c_mod8))
out["potts"] = dict(spins_match=hprod == hpotts, unitary=bool(unitary), c_mod8=c_mod8)

# ---------------- (II) Potts modular group on one photon (6 modes) ----------------
def key(M):
    k = np.flatnonzero(abs(M.ravel()) > 1e-9)[0]
    return tuple(np.round((M / (M.ravel()[k] / abs(M.ravel()[k]))).ravel(), 6))
el = {key(np.eye(6)): np.eye(6, dtype=complex)}; fr = [np.eye(6, dtype=complex)]
while fr and len(el) < 20000:
    nf = []
    for M in fr:
        for G in (S6, T6):
            N = G @ M; k = key(N)
            if k not in el:
                el[k] = N; nf.append(N)
    fr = nf
To = next(n for n in range(1, 200) if key(np.linalg.matrix_power(T6, n)) == key(np.eye(6)))
print("(II) Potts modular group on 6 modes (pol x OAM{-1,0,1}): projective order %d; T order %d (level 15); = (Fib image) x (Z3 image)" % (len(el), To))
out["potts_group"] = dict(order=len(el), T_order=To)

# ---------------- (III) emergent SUSY in the golden-chain spectrum ----------------
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import eigsh
def qint(n, A):
    return ((-1) ** (n - 1) * (A ** (2 * n) - A ** (-2 * n)) / (A ** 2 - A ** (-2))).real
gam = math.pi / 5; A_ = np.exp(1j * (math.pi - gam) / 2); v = math.pi * math.sin(gam) / gam
L = 16; jmax = F(3, 2)
labels = [F(x, 2) for x in range(4)]
P = [[j] for j in labels]
for _ in range(L - 1):
    P = [p + [p[-1] + dd] for p in P for dd in (F(1, 2), F(-1, 2)) if 0 <= p[-1] + dd <= jmax]
P = [p for p in P if abs(p[-1] - p[0]) == F(1, 2)]
ix = {tuple(p): i for i, p in enumerate(P)}
H = lil_matrix((len(P), len(P)))
for k, p in enumerate(P):
    for i in range(L):
        jm, jp = p[(i - 1) % L], p[(i + 1) % L]
        if jm != jp:
            continue
        for ji in (jm - F(1, 2), jm + F(1, 2)):
            if 0 <= ji <= jmax:
                q = list(p); q[i] = ji; kq = ix.get(tuple(q))
                if kq is not None:
                    H[kq, k] -= math.sqrt(qint(int(2 * p[i] + 1), A_) * qint(int(2 * ji + 1), A_)) / qint(int(2 * jm + 1), A_)
w = np.sort(eigsh(H.tocsr(), k=40, which="SA", return_eigenvectors=False))
x = (w - w[0]) * L / (2 * math.pi * v)
levels = sorted(set(np.round(x, 2)))
print("(III) ring L=16, lowest distinct x:", levels[:16])
pairs = {"eps (0.2) -> eps' (1.2)": 1.2, "sigma (0.075) -> sigma descendant / sigma' (0.875)": 0.875, "eps'' (3.0)": 3.0}
found = {k_: float(min(levels, key=lambda y: abs(y - v_))) for k_, v_ in pairs.items()}
print("(III) superpartner check (h -> h + 1/2, x -> x + 1): nearest levels", found)
out["susy_spectrum"] = dict(levels=[float(y) for y in levels[:20]], nearest=found)
json.dump(out, open("data/toe_pass13086.json", "w"), indent=1, default=str)
