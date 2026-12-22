"""Pass 13077: (1) F4 gaugino condensate + the 6D perturbative terms in 4D N=1 supergravity;
(2) audit of the E6 contents of Passes 13044/13060/13063; (3) F4 in 4D: asymptotic freedom, condensation scale,
gravitino mass; (4) tensor/pair modes on the crystal; (A) Fibonacci braid compilation; (B) a four-strand
Fibonacci/Jones register inside one photon (polarisation x OAM{-1,0,1}); (C) modular S, T of SU(3)_1 as OAM gates."""
import itertools, json, cmath
import numpy as np
from fractions import Fraction as F
from scipy.optimize import root

out = {}
rng = np.random.default_rng(11)

# ---------------- (1) condensate ----------------
def Vfun(z, p):
    s, t = np.exp(z)
    W0, A, a, L1, b, c = p
    W = W0 + A * np.exp(-a * s)
    DS = -a * A * np.exp(-a * s) - W / (2 * s)
    VF = (4 * s * s * DS * DS - 2 * W * W) / (4 * s * t)
    U = L1 * t / s ** 2 - b / (s * t) + c / (s * t * t)
    return VF + U


def grad(z, p, h=1e-6):
    return np.array([(Vfun(z + h * e, p) - Vfun(z - h * e, p)) / (2 * h) for e in np.eye(2)])


def hess(z, p, h=1e-4):
    H = np.zeros((2, 2))
    for i in range(2):
        for j in range(2):
            ei, ej = np.eye(2)[i] * h, np.eye(2)[j] * h
            H[i, j] = (Vfun(z + ei + ej, p) - Vfun(z + ei - ej, p) - Vfun(z - ei + ej, p) + Vfun(z - ei - ej, p)) / (4 * h * h)
    return H


# V = V_fixed + sum_k c_k f_k with three perturbative basis functions. Inverse design: pick (s*, t*) and the
# fixed part, choose c_3, solve grad V = 0 exactly for (c_1, c_2), then test V > 0 and the Hessian.
def num_grad(f, z, h=1e-6):
    return np.array([(f(z + h * e) - f(z - h * e)) / (2 * h) for e in np.eye(2)])


def num_hess(f, z, h=1e-4):
    H = np.zeros((2, 2))
    for i in range(2):
        for j in range(2):
            ei, ej = np.eye(2)[i] * h, np.eye(2)[j] * h
            H[i, j] = (f(z + ei + ej) - f(z + ei - ej) - f(z - ei + ej) + f(z - ei - ej)) / (4 * h * h)
    return H


def inverse_design(make_parts, sampler, n, m=30):
    from scipy.linalg import null_space
    tried, found = 0, []
    for _ in range(n):
        fixed, fs, z, _c3 = sampler(make_parts)
        G = np.array([num_grad(f, z) for f in [fixed] + fs]).T  # 2 x 4
        cp = np.linalg.lstsq(G[:, 1:], -G[:, 0], rcond=None)[0]
        N = null_space(G[:, 1:], rcond=1e-12)
        scale0 = np.abs(cp).max() + 1e-300
        for _k in range(m):
            c = cp + N @ (rng.normal(size=N.shape[1]) * scale0 * 10 ** rng.uniform(-3, 3))
            Vt = lambda zz, c=c: fixed(zz) + sum(ci * f(zz) for ci, f in zip(c, fs))
            sc = np.abs(G).max() * (1 + np.abs(c).sum())
            if np.linalg.norm(num_grad(Vt, z)) > 1e-7 * sc:
                continue
            tried += 1
            if Vt(z) > 0 and np.all(np.linalg.eigvalsh(num_hess(Vt, z)) > 0):
                found.append(dict(z=z.tolist(), c=c.tolist(), V=Vt(z)))
    return tried, found


def toy_sampler(_):
    z = np.array([np.log(10.0), np.log(rng.uniform(0.6, 2.0))])
    fixed = lambda zz: (np.exp(zz[0]) - 10) ** 2
    fs = [lambda zz: np.exp(-zz[1]), lambda zz: -np.exp(-2 * zz[1]), lambda zz: np.exp(-3 * zz[1])]
    return fixed, fs, z, 1.0


ctr_tried, ctr_found = inverse_design(None, toy_sampler, 300)
print("(1) control (known dS window in t): %d designed, %d dS minima found" % (ctr_tried, len(ctr_found)))
assert len(ctr_found) > 0


def real_sampler(_):
    a = 2 * np.pi / 9
    W0 = -10 ** rng.uniform(-14, -2); A = 10 ** rng.uniform(-1, 1)
    z = np.log([rng.uniform(2, 150), 10 ** rng.uniform(0.3, 6)])
    fixed = lambda zz: Vfun(zz, (W0, A, a, 0, 0, 0))
    fs = [lambda zz: np.exp(zz[1] - 2 * zz[0]), lambda zz: -np.exp(-zz[0] - zz[1]), lambda zz: np.exp(-zz[0] - 2 * zz[1])]
    return fixed, fs, z, 10 ** rng.uniform(-25, 0)


PAR = []
def real_sampler2(mp):
    a = 2 * np.pi / 9
    W0 = -10 ** rng.uniform(-14, -2); A = 10 ** rng.uniform(-1, 1)
    z = np.log([rng.uniform(2, 150), 10 ** rng.uniform(0.3, 6)])
    PAR.append((W0, A, a, z))
    fixed = lambda zz: Vfun(zz, (W0, A, a, 0, 0, 0))
    fs = [lambda zz: np.exp(zz[1] - 2 * zz[0]), lambda zz: -np.exp(-zz[0] - zz[1]), lambda zz: np.exp(-zz[0] - 2 * zz[1])]
    return fixed, fs, z, 0.0


n_tried, raw = inverse_design(None, real_sampler2, 4000)
zmap = {tuple(np.round(P[3], 12)): P for P in PAR}
hits, seen = [], set()
for h_ in raw:
    L1, bnet, flux = h_["c"]
    key = tuple(np.round(h_["z"], 12))
    W0, A, a, z = zmap[key]
    s_, t_ = np.exp(z)
    if flux <= 0:
        continue  # flux squared must be positive
    W = W0 + A * np.exp(-a * s_)
    m32 = np.sqrt(1 / (4 * s_ * t_)) * abs(W)  # e^{K/2}|W| in M_P units
    rec = dict(s=s_, t=t_, V=h_["V"], Lambda1=L1, b_net=bnet, flux=flux, W0=W0, A=A, m32_MP=m32, m32_GeV=m32 * 2.435e18,
               DSW=float(-a * A * np.exp(-a * s_) - W / (2 * s_)))
    hits.append(rec); seen.add(key)
print("(1) physical (flux^2 > 0) dS minima: %d samples at %d distinct (s, t) points" % (len(hits), len(seen)))
signs = {}
for h_ in hits:
    k_ = ("L1+" if h_["Lambda1"] > 0 else "L1-") + (" b_net+" if h_["b_net"] > 0 else " b_net-")
    signs[k_] = signs.get(k_, 0) + 1
print("(1) sign patterns (Lambda1, net curvature-minus-brane coefficient b: V contains -b/(s t)):", signs)
if hits:
    print("(1) s range %.1f-%.1f, t range %.2g-%.2g, gravitino mass %.2g-%.2g GeV" % (min(h["s"] for h in hits), max(h["s"] for h in hits), min(h["t"] for h in hits), max(h["t"] for h in hits), min(h["m32_GeV"] for h in hits), max(h["m32_GeV"] for h in hits)))
print("(1) inverse design: %d stationary points with all coefficients solved exactly; dS minima: %d" % (n_tried, len(hits)))
for h_ in sorted(hits, key=lambda r: r["s"])[:3]:
    print("     s=%.2f t=%.3g V=%.2e L1=%.2e b=%.2e flux=%.2e W0=%.2e m3/2=%.2e GeV" % (h_["s"], h_["t"], h_["V"], h_["Lambda1"], h_["b_net"], h_["flux"], h_["W0"], h_["m32_GeV"]))
out["condensate"] = dict(n_designed=n_tried, n_dS=len(hits), n_points=len(seen), signs=signs, examples=sorted(hits, key=lambda r: r["s"])[:10], control_found=len(ctr_found))

# ---------------- (2) audit of E6 contents (KMT data, T = 1, a = (3,1)) ----------------
dot = lambda u, v: u[0] * v[0] - u[1] * v[1]
aa = (3, 1)
aud = []
for n27, n78 in [(3, 3), (6, 2), (8, 1), (9, 1), (9, 0)]:
    ab = 1 * (4 * (1 - n78) - n27)
    bb = 12 * (F(n27, 12) + n78 * F(1, 2) - F(1, 2))
    bs = [(x, y) for x in range(-30, 31) for y in range(-30, 31) if dot(aa, (x, y)) == ab and dot((x, y), (x, y)) == bb]
    H0 = 244 + 78 - 27 * n27 - 78 * n78
    aud.append(dict(n27=n27, n78=n78, ab=ab, bb=str(bb), b=bs, H0=H0, smooth_K3_bundle=(n78 == 0)))
    print("(2) E6 (%d,%d): a.b=%d b.b=%s integer b=%s H0=%d smooth-bundle realisable=%s" % (n27, n78, ab, bb, bs, H0, n78 == 0))
out["audit"] = aud

# ---------------- (3) F4 in 4D ----------------
rows3 = []
for n26_chiral in range(0, 5):
    b0 = 3 * 9 - 3 * n26_chiral
    for g2 in (0.4, 0.5, 0.7):
        for Mc in (1e16, 1e17):
            Lam = Mc * np.exp(-8 * np.pi ** 2 / (b0 * g2))
            m32 = Lam ** 3 / (2.435e18) ** 2
            rows3.append(dict(n26=n26_chiral, b0=b0, g2=g2, Mc=Mc, Lambda=Lam, m32_GeV=m32))
sel = [r for r in rows3 if r["g2"] == 0.5 and r["Mc"] == 1e16]
for r in sel:
    print("(3) F4 with %d chiral 26s: b0=%d, Lambda=%.2e GeV, m3/2 ~ Lambda^3/M_P^2 = %.2e GeV (g^2=0.5, Mc=1e16)" % (r["n26"], r["b0"], r["Lambda"], r["m32_GeV"]))
print("(3) range over g^2 in [0.4,0.7], Mc in [1e16,1e17]: m3/2 from %.1e to %.1e GeV" % (min(r["m32_GeV"] for r in rows3), max(r["m32_GeV"] for r in rows3)))
out["F4_4d"] = rows3

# ---------------- (4) tensor / pair modes ----------------
V0 = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)], float)
arc = {}
for pm in itertools.permutations(range(4)):
    if sum(1 for x in range(4) for y in range(x + 1, 4) if pm[x] > pm[y]) % 2 == 0:
        i, j, k, l = pm
        arc[(l, k)] = (V0[j] - V0[i]) / 2


def Dk(q):
    M = np.zeros((4, 4), complex)
    for (s_, t_), v in arc.items():
        M[t_, s_] += np.exp(1j * q @ v) / 3
    return M


def theta(q):
    x = np.linalg.eigvalsh(Dk(q)).max()
    return np.arccos(np.clip((3 * x * x - 1) / 2, -1, 1)) / 2  # per shift


u = np.array([0.3, -0.8, 0.52]); u /= np.linalg.norm(u)
K = 0.02
best = min(theta(f * K * u + rng.normal(size=3) * 0) + theta((1 - f) * K * u) for f in np.linspace(0, 1, 41))
offaxis = min(theta(K * u / 2 + d) + theta(K * u / 2 - d) for d in [rng.normal(size=3) * 0.01 for _ in range(200)])
L_coef = 3 * (1 - np.linalg.eigvalsh(Dk(1e-3 * u)).max()) / 1e-6
print("(4) two-walker continuum edge at |K|=0.02: %.6f per shift -> speed %.5f (single walker 0.70711); off-collinear pairs higher: %s" % (best, best / K, offaxis > best))
print("(4) TT field with the walk's Laplacian L = 3(I-D): omega^2 = %.4f k^2 -> speed 1 per unit time; equals the walk only if one unit = sqrt2 shifts" % L_coef)
out["tensor"] = dict(pair_edge_speed=best / K, L_coef=L_coef)

# ---------------- (A) Fibonacci braids ----------------
phi = (1 + 5 ** 0.5) / 2
Fm = np.array([[1 / phi, 1 / phi ** 0.5], [1 / phi ** 0.5, -1 / phi]])
R = np.diag([np.exp(-4j * np.pi / 5), np.exp(3j * np.pi / 5)])
s1 = R; s2 = Fm @ R @ Fm
assert np.allclose(s1 @ s2 @ s1, s2 @ s1 @ s2)  # Yang-Baxter / braid relation
gens = {"a": s1, "A": s1.conj().T, "b": s2, "B": s2.conj().T}


def pdist(U, V):  # distance up to global phase
    return np.sqrt(max(0.0, 1 - abs(np.trace(U.conj().T @ V)) / 2))


target = np.array([[0, 1], [1, 0]], complex)
layer = {"": np.eye(2, dtype=complex)}
bestL = []
for L in range(1, 13):
    new = {}
    for w, M in layer.items():
        for g, G in gens.items():
            if w and ((w[-1] == g.swapcase()) or (len(w) >= 9 and w[-1] == g and w[-2] == g)):
                continue
            new[w + g] = M @ G
    # prune: keep a well-spread subset to bound memory
    if len(new) > 60000:
        keys = list(new)
        keep = rng.choice(len(keys), 60000, replace=False)
        new = {keys[i]: new[keys[i]] for i in keep}
    layer = new
    wbest = min(layer, key=lambda w: pdist(layer[w], target))
    bestL.append((L, wbest, pdist(layer[wbest], target)))
for L, w, d in bestL:
    if L % 2 == 0 or L > 9:
        print("(A) braid length %2d: best NOT approximation distance %.4f (%s)" % (L, d, w))
ob = min(bestL, key=lambda r: r[2]); print("(A) best NOT approximation found: length %d, distance %.4f (%s); Fibonacci braids are dense (Freedman-Larsen-Wang)" % (ob[0], ob[2], ob[1]))
out["fibonacci_compile"] = [dict(L=L, word=w, dist=d) for L, w, d in bestL]
# spins: G2_1 tau h = 2/5, F4_1 tau' h = 3/5 -> tau x tau' has h = 1: integer -> condenses into the E8_1 vacuum
print("(A) G2_1 x F4_1: h(tau) + h(tau') = 2/5 + 3/5 = 1 -> (tau, tau') is a spin-1 current of E8_1, the pair is invisible in E8")

# ---------------- (B) four-strand Jones register in one photon ----------------
def qint(n, A):
    return (-1) ** (n - 1) * (A ** (2 * n) - A ** (-2 * n)) / (A ** 2 - A ** (-2))


def paths(n, jmax):
    P = [[F(0)]]
    for _ in range(n):
        P = [p + [p[-1] + d] for p in P for d in (F(1, 2), F(-1, 2)) if 0 <= p[-1] + d <= jmax]
    return P


def braid_rep(n, A, jmax, sym=False):
    P = paths(n, jmax)
    idx = {tuple(p): m for m, p in enumerate(P)}
    E = []
    for i in range(1, n):
        M = np.zeros((len(P), len(P)), complex)
        for p in P:
            if p[i - 1] != p[i + 1]:
                continue
            for q in P:
                if q[:i] == p[:i] and q[i + 1:] == p[i + 1:]:
                    jm = p[i - 1]
                    if sym:  # Hermitian gauge (valid where quantum dimensions are positive)
                        M[idx[tuple(q)], idx[tuple(p)]] = np.sqrt((qint(int(2 * p[i] + 1), A) * qint(int(2 * q[i] + 1), A)).real) / qint(int(2 * jm + 1), A).real
                    else:  # sign-free gauge: e = v w^T with w = 1, v_q = [2 q_i + 1]/[2 jm + 1]
                        M[idx[tuple(q)], idx[tuple(p)]] = qint(int(2 * q[i] + 1), A) / qint(int(2 * jm + 1), A)
        E.append(M)
    Sg = [A * np.eye(len(P)) + (1 / A) * e for e in E]
    return P, E, Sg


def bracket(word, n, A, jmax):
    P, E, Sg = braid_rep(n, A, jmax)
    M = np.eye(len(P), dtype=complex)
    for ch in word:
        i = abs(ch) - 1
        M = M @ (Sg[i] if ch > 0 else np.linalg.inv(Sg[i]))
    d = qint(2, A)
    tot = sum(qint(int(2 * p[-1] + 1), A) * M[m, m] for m, p in enumerate(P))
    return tot / d


Ag = np.exp(0.37j)  # generic control point
d = -Ag ** 2 - Ag ** -2
assert np.isclose(bracket([1], 2, Ag, 99), -Ag ** 3)  # kink
assert np.isclose(bracket([], 3, Ag, 99), d ** 2)  # three circles
tref = bracket([1, 1, 1], 2, Ag, 99)
assert np.isclose(tref, Ag ** -7 - Ag ** -3 - Ag ** 5) or np.isclose(tref, Ag ** 7 - Ag ** 3 - Ag ** -5)
Af = np.exp(2j * np.pi / 5)  # delta = -2 cos(4 pi/5) = golden ratio : Fibonacci point (SU(2)_3)
assert np.isclose(-Af ** 2 - Af ** -2, phi)
words = {"trefoil (3 strands)": ([1, 1, 1], 3), "figure-eight": ([1, -2, 1, -2], 3), "4-strand (s1 s2 s3)^2 s1": ([1, 2, 3, 1, 2, 3, 1], 4),
         "4-strand s1^3 s2^-1 s3 s2^-1 s3": ([1, 1, 1, -2, 3, -2, 3], 4)}
resB = {}
for name, (w, n) in words.items():
    full = bracket(w, n, Af, 99); trunc = bracket(w, n, Af, F(3, 2))
    dim = len(paths(n, F(3, 2)))
    resB[name] = dict(full=complex(full), truncated=complex(trunc), agree=bool(np.isclose(full, trunc)), register_dim=dim)
    print("(B) %-34s bracket at Fibonacci point: full %s truncated %s agree=%s ; register dim %d" % (name, np.round(full, 5), np.round(trunc, 5), np.isclose(full, trunc), dim))
P4, E4, S4 = braid_rep(4, Af, F(3, 2), sym=True)
unit = all(np.allclose(S.conj().T @ S, np.eye(len(P4))) for S in S4)
br = np.allclose(S4[0] @ S4[1] @ S4[0], S4[1] @ S4[0] @ S4[1]) and np.allclose(S4[0] @ S4[2], S4[2] @ S4[0])
print("(B) 4-strand truncated register: dimension %d (fits polarisation x OAM{-1,0,1} = 6), unitary=%s, braid relations=%s" % (len(P4), unit, br))
out["photon_jones"] = dict(results={k: dict(full=str(v["full"]), truncated=str(v["truncated"]), agree=v["agree"], dim=v["register_dim"]) for k, v in resB.items()},
                           register_dim_4strand=len(P4), unitary=unit, braid_relations=br)

# ---------------- (C) modular S, T of SU(3)_1 as qutrit gates ----------------
w3 = np.exp(2j * np.pi / 3)
S = np.array([[w3 ** (-(a_ * b_)) for b_ in range(3)] for a_ in range(3)]) / np.sqrt(3)
# SU(3)_1 spins h = 0, 1/3, 1/3 ; T = e^{2 pi i (h - c/24)} with c = 2
T = np.diag([np.exp(2j * np.pi * (h - 2 / 24)) for h in (0, 1 / 3, 1 / 3)])
X = np.roll(np.eye(3), 1, axis=0); Zg = np.diag([1, w3, w3 ** 2])


def proj_key(M):
    k = np.flatnonzero(abs(M.ravel()) > 1e-9)[0]
    Mn = M / (M.ravel()[k] / abs(M.ravel()[k]))
    return tuple(np.round(Mn.ravel(), 6))


def gen_group(gs, cap=5000):
    el = {proj_key(np.eye(3)): np.eye(3, dtype=complex)}
    frontier = list(el.values())
    while frontier and len(el) < cap:
        nf = []
        for M in frontier:
            for g in gs:
                N = g @ M
                k = proj_key(N)
                if k not in el:
                    el[k] = N; nf.append(N)
        frontier = nf
    return el


mod = gen_group([S, T]); cl = gen_group([S, T, X, Zg])
Rrot = S @ np.linalg.matrix_power(T, -2)
o = next(n for n in range(1, 50) if proj_key(np.linalg.matrix_power(Rrot, n)) == proj_key(np.eye(3)))
print("(C) <S,T> of SU(3)_1, projective order %d (SL(2,Z3)/centre image); with Wilson loops X,Z: %d (qutrit Clifford mod phases = 216)" % (len(mod), len(cl)))
print("(C) family rotation R = S T^-2: projective order %d" % o)
out["modular"] = dict(ST_order=len(mod), clifford_order=len(cl), R_order=o)
json.dump(out, open("data/toe_pass13077.json", "w"), indent=1, default=str)

# axion (Im S) stability at every dS hit: complex W = W0 + A e^{-a S}, S = s + i sigma
def VF_complex(s_, t_, sig, W0, A, a):
    S_ = s_ + 1j * sig
    W = W0 + A * np.exp(-a * S_)
    DS = -a * A * np.exp(-a * S_) - W / (2 * s_)
    return (4 * s_ * s_ * abs(DS) ** 2 - 2 * abs(W) ** 2) / (4 * s_ * t_)
ax_ok = 0
nat = set()
for h_ in hits:
    e = 1e-3
    d2 = VF_complex(h_["s"], h_["t"], e, h_["W0"], h_["A"], 2 * np.pi / 9) + VF_complex(h_["s"], h_["t"], -e, h_["W0"], h_["A"], 2 * np.pi / 9) - 2 * VF_complex(h_["s"], h_["t"], 0, h_["W0"], h_["A"], 2 * np.pi / 9)
    h_["axion_stable"] = bool(d2 > 0)
    ax_ok += d2 > 0
    if h_["b_net"] > 0 and d2 > 0:
        nat.add((round(h_["s"], 6), round(h_["t"], 6)))
print("(1) axion direction stable at %d of %d dS samples; natural-sign (curvature-dominated) stable points: %d distinct" % (ax_ok, len(hits), len(nat)))
out["condensate"]["axion_stable"] = int(ax_ok); out["condensate"]["natural_sign_points"] = len(nat)
json.dump(out, open("data/toe_pass13077.json", "w"), indent=1, default=str)
