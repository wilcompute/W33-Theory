"""Pass 13087: open-item exploration. (1) five-brane absorption into hidden spectral covers (fibre branes -> small
instantons); (2) kinetic mixing of brane U(1)s; (3) the mu0 vacua and Im T as a QCD axion (quality threshold);
(5) gravity from information: Brown-Henneaux scale; (Q) quantum groups: finite vs universal braid images for SU(2)_k;
(D) information-axiom design search over products of small MTCs; (S) supersymmetry gap ratio on small rings."""
import json, math, itertools, contextlib, io, runpy
import numpy as np
from fractions import Fraction as F

out = {}
dot = lambda u, v: -u[0] * v[0] + u[0] * v[1] + u[1] * v[0]
c1 = (2, 3); c1sq = 8; chiB = 4


def omega(n, lam, eta):
    D = (eta[0] - n * c1[0], eta[1] - n * c1[1])
    return -F(n ** 3 - n, 24) * c1sq + (lam * lam - F(1, 4)) * F(n, 2) * dot(eta, D)


# ---------------- (1) absorb all fibre five-branes; base five-branes allowed ----------------
sols = []
for eta1, lam1 in [((7, 9), F(3, 2)), ((6, 10), F(1, 2))]:
    room_s = (24 - eta1[0], 36 - eta1[1]); room_f = chiB + 11 * c1sq - omega(3, lam1, eta1)
    for name, n, idx, lams, par in [("SU2_i1(E7)", 2, 1, [F(m) for m in range(-30, 31)], True), ("SU2_i3(F4xSU2)", 2, 3, [F(m) for m in range(-30, 31)], True),
                                    ("SU3(E6)", 3, 1, [F(2 * m + 1, 2) for m in range(-30, 30)], False)]:
        for a in range(0, 25):
            for b in range(0, 37):
                eta2 = (a, b); D2 = (a - n * c1[0], b - n * c1[1])
                if D2[0] < 0 or D2[1] < 0 or b < a:
                    continue
                if par and ((a - c1[0]) % 2 or (b - c1[1]) % 2):
                    continue
                W = (room_s[0] - idx * a, room_s[1] - idx * b)
                if W[0] < 0 or W[1] < 0:
                    continue
                for lam in lams:
                    if idx * omega(n, lam, eta2) == room_f:
                        sols.append(dict(visible=f"{eta1[0]}S+{eta1[1]}E", hidden=name, eta2=f"{a}S+{b}E", lam=str(lam), base_fivebranes=f"{W[0]}S+{W[1]}E", fibre_fivebranes=0))
print("(1) hidden spectral covers absorbing ALL fibre five-branes (|lambda| <= 30): %d" % len(sols))
for s_ in sols[:8]:
    print("    ", s_)
# genus of the remaining base five-brane curves (number of brane U(1)s)
def genus(W):
    a, b = W
    if a == 0 and b == 0:
        return None
    return 1 + (dot(W, W) - dot(c1, W)) // 2
for s_ in sols:
    a, b = map(int, s_["base_fivebranes"].replace("S", " ").replace("E", "").replace("+", " ").split())
    s_["base_genus"] = genus((a, b)) if b >= a else "reducible (contains S)"
irr = [s_ for s_ in sols if isinstance(s_["base_genus"], int)]
best = min(irr, key=lambda r: r["base_genus"]) if irr else None
print("(1) irreducible base-brane curves: %d of %d; smallest genus (= number of brane U(1)s) %s: %s" % (len(irr), len(sols), best["base_genus"] if best else None, best))
out["absorb"] = sols

# ---------------- (2) kinetic mixing ----------------
gY = 0.36; gb = math.sqrt(7.26)
chi_loop = gY * gb / (16 * math.pi ** 2) * math.log(10)  # one bifundamental tower, log ~ ln 10
print("(2) massless brane photon: mixing chi ~ gY g_b/(16 pi^2) ln(M/mu) ~ %.1e; for a MASSLESS dark photon the mixing is removed by a field rotation:" % chi_loop)
print("    SM currents do not couple to it (no dark radiation from the SM plasma); states charged under the brane U(1) (M2-branes from the M5 to the visible wall) acquire hypercharge millicharge eps ~ chi g_b/e = %.1e" % (chi_loop * gb / 0.303))
out["mixing"] = dict(chi=chi_loop, millicharge=chi_loop * gb / 0.303)

# ---------------- (3) the mu0 vacua and the Im T axion ----------------
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path("analysis/toe_pass13077.py", run_name="p13077")
pts = {}
for h in g["hits"]:
    if h["b_net"] > 0 and h.get("axion_stable"):
        pts.setdefault((round(h["s"], 4), round(h["t"], 4)), h)
MP = 2.435e18
rows = []
for h in pts.values():
    s, t = h["s"], h["t"]
    W = abs(h["W0"] + h["A"] * math.exp(-2 * math.pi / 9 * s))
    m32 = W / math.sqrt(4 * s * t) * MP
    lnm2 = math.log(6 * W) - math.log(4 * s * t) - 2 * math.pi * t + 2 * math.log(2 * math.pi) + math.log(2 * t * t)
    log10m_ws = 0.5 * lnm2 / math.log(10) + math.log10(MP * 1e9)
    f = MP / (2 * math.pi * math.sqrt(2) * t)
    mQCD = 5.7e-6 * (1e12 / f)  # eV
    quality = log10m_ws - math.log10(mQCD)  # need < -5 (theta < 1e-10)
    rows.append(dict(s=s, t=t, m32=m32, log10_m_ws_eV=log10m_ws, f=f, m_QCD_eV=mQCD, log10_ws_over_QCD=quality))
rows.sort(key=lambda r: r["m32"])
mu0 = 6.16e10
for r_ in rows:
    near = 0.1 * mu0 < r_["m32"] < 10 * mu0
    role = "QCD axion with quality" if r_["log10_ws_over_QCD"] < -5 else ("ws-dominated" if r_["log10_ws_over_QCD"] > 0 else "QCD axion, poor quality")
    if near or r_["t"] in (35.1,):
        print("(3) %s t = %6.2f: m3/2 = %.1e GeV, m_ws = 10^%.1f eV, f = %.1e GeV, m_QCD = %.1e eV -> %s" % ("[mu0]" if near else "     ", r_["t"], r_["m32"], r_["log10_m_ws_eV"], r_["f"], r_["m_QCD_eV"], role))
# quality threshold in t (for s ~ 25, W ~ 1e-8): solve m_ws/m_QCD = 1e-5
def ratio(t, s=25.0, W=1e-8):
    lnm2 = math.log(6 * W) - math.log(4 * s * t) - 2 * math.pi * t + 2 * math.log(2 * math.pi) + math.log(2 * t * t)
    f = MP / (2 * math.pi * math.sqrt(2) * t)
    return 0.5 * lnm2 / math.log(10) + math.log10(MP * 1e9) - math.log10(5.7e-6 * 1e12 / f)
from scipy.optimize import brentq
tq = brentq(lambda t: ratio(t) + 5, 5, 100)
print("(3) axion quality threshold: Im T solves strong CP (theta < 1e-10) for t > %.1f (f < %.1e GeV)" % (tq, MP / (2 * math.pi * math.sqrt(2) * tq)))
out["vacua"] = dict(points=rows, t_quality=tq)

# ---------------- (5) gravity from information ----------------
for name, c in [("golden chain", 0.7), ("Potts", 0.8), ("E8_1 worldsheet", 8.0), ("needed for R_AdS = 100 l_P", None)]:
    if c is None:
        print("(5) semiclassical AdS3 gravity needs c = 3R/(2G) >> 1: R = 100 l_P requires c = %d" % 150)
    else:
        print("(5) %-16s c = %.2f -> Brown-Henneaux R_AdS/G = 2c/3 = %.2f (sub-Planckian: no semiclassical geometry)" % (name, c, 2 * c / 3))
out["gravity_info"] = dict(golden=2 * 0.7 / 3, E8=16 / 3)

# ---------------- (Q) quantum groups: SU(2)_k braid images ----------------
def su2k_braid(k):
    A = np.exp(1j * math.pi * (k + 1) / (2 * (k + 2)))  # -A^2 - A^-2 = 2 cos(pi/(k+2)) (k = 3: A = e^{2 pi i/5})
    assert abs((-A ** 2 - A ** -2).real - 2 * math.cos(math.pi / (k + 2))) < 1e-12
    def qint(n):
        return ((-1) ** (n - 1) * (A ** (2 * n) - A ** (-2 * n)) / (A ** 2 - A ** (-2))).real
    jmax = F(k, 2)
    P = [[F(0)]]
    for _ in range(3):
        P = [p + [p[-1] + d] for p in P for d in (F(1, 2), F(-1, 2)) if 0 <= p[-1] + d <= jmax]
    P = [p for p in P if p[-1] == F(1, 2)]
    idx = {tuple(p): i for i, p in enumerate(P)}
    E = []
    for i in (1, 2):
        M = np.zeros((len(P), len(P)), complex)
        for p in P:
            if p[i - 1] != p[i + 1]:
                continue
            for q in P:
                if q[:i] == p[:i] and q[i + 1:] == p[i + 1:]:
                    M[idx[tuple(q)], idx[tuple(p)]] = math.sqrt(abs(qint(int(2 * p[i] + 1)) * qint(int(2 * q[i] + 1)))) / qint(int(2 * p[i - 1] + 1))
        E.append(M)
    return [A * np.eye(len(P)) + E_ / A for E_ in E], len(P)


def proj_order(gens, cap=4000):
    n = gens[0].shape[0]
    def key(M):
        kk = np.flatnonzero(abs(M.ravel()) > 1e-9)[0]
        return tuple(np.round((M / (M.ravel()[kk] / abs(M.ravel()[kk]))).ravel(), 6))
    el = {key(np.eye(n)): 1}; fr = [np.eye(n, dtype=complex)]
    while fr and len(el) < cap:
        nf = []
        for M in fr:
            for G in gens + [np.linalg.inv(G) for G in gens]:
                N = G @ M; kk = key(N)
                if kk not in el:
                    el[kk] = 1; nf.append(N)
        fr = nf
    return len(el), len(el) >= cap
qg = {}
for k in range(1, 9):  # controls: k = 1, 2, 4 finite (Freedman-Larsen-Wang), others universal
    gens, dim = su2k_braid(k)
    if dim < 2:
        qg[k] = dict(dim=dim, order=1, infinite=False); print("(Q) SU(2)_%d: 3-strand space dim %d (abelian)" % (k, dim)); continue
    order, inf = proj_order(gens)
    qg[k] = dict(dim=dim, order=order, infinite=inf)
    print("(Q) SU(2)_%d: 3-strand rep dim %d, projective braid image %s" % (k, dim, ">= 4000 (infinite: universal)" if inf else "finite, order %d (not universal)" % order))
assert not qg[2]["infinite"] and not qg[4]["infinite"] and qg[3]["infinite"]
out["quantum_groups"] = qg

# ---------------- (D) information-axiom design search ----------------
phi = (1 + 5 ** 0.5) / 2
mtcs = [  # name, total D^2, universal braiding, abelian qudit order (0 = none)
    ("Ising", 4.0, False, 0), ("Fib", 2 + phi, True, 0), ("SU(2)_3", 2 * (2 + phi), True, 0), ("SU(2)_5", 6 / (4 * math.sin(math.pi / 7) ** 2), True, 0),
    ("Z2 (semion)", 2.0, False, 2), ("Z3", 3.0, False, 3), ("Z5", 5.0, False, 5), ("toric code D(Z2)", 4.0, False, 2), ("D(Z3)", 9.0, False, 3),
    ("SU(3)_2", 2 * (2 + phi) * 3 / 2 / 1.0 * 0 + 3 * (2 + phi), True, 3), ("D(S3)", 36.0, False, 0)]
cands = []
for r in (1, 2):
    for combo in itertools.combinations(mtcs, r):
        D2 = float(np.prod([m[1] for m in combo])); univ = any(m[2] for m in combo)
        qud = max(m[3] for m in combo)
        if univ and qud >= 3 and all(p % qud for p in range(2, qud)):  # odd prime qudit
            cands.append((D2, " x ".join(m[0] for m in combo)))
cands.sort()
print("(D) axioms: (i) universal braiding, (ii) a protected odd-prime qudit, (iii) minimal total quantum dimension D^2:")
for D2, nm in cands[:6]:
    print("    D^2 = %6.2f : %s" % (D2, nm))
out["design"] = [dict(D2=D2, theory=nm) for D2, nm in cands[:10]]

# ---------------- (S) supersymmetry gap ratio on small rings ----------------
def qint2(n, A):
    return ((-1) ** (n - 1) * (A ** (2 * n) - A ** (-2 * n)) / (A ** 2 - A ** (-2))).real
gam = math.pi / 5; A_ = np.exp(1j * (math.pi - gam) / 2)
ratios = {}
for L in (6, 8, 10, 12, 14):
    labels = [F(x, 2) for x in range(4)]
    P = [[j] for j in labels]
    for _ in range(L - 1):
        P = [p + [p[-1] + d] for p in P for d in (F(1, 2), F(-1, 2)) if 0 <= p[-1] + d <= F(3, 2)]
    P = [p for p in P if abs(p[-1] - p[0]) == F(1, 2)]
    ix = {tuple(p): i for i, p in enumerate(P)}
    H = np.zeros((len(P), len(P)))
    for kk, p in enumerate(P):
        for i in range(L):
            jm, jp = p[(i - 1) % L], p[(i + 1) % L]
            if jm != jp:
                continue
            for ji in (jm - F(1, 2), jm + F(1, 2)):
                if 0 <= ji <= F(3, 2):
                    q = list(p); q[i] = ji; kq = ix.get(tuple(q))
                    if kq is not None:
                        H[kq, kk] -= math.sqrt(qint2(int(2 * p[i] + 1), A_) * qint2(int(2 * ji + 1), A_)) / qint2(int(2 * jm + 1), A_)
    w = np.linalg.eigvalsh(H)
    lev = sorted(set(np.round(w - w[0], 6)))
    v = math.pi * math.sin(gam) / gam
    x = [l * L / (2 * math.pi * v) for l in lev]
    xe = min(x[1:], key=lambda y: abs(y - 0.2)); xep = min(x[1:], key=lambda y: abs(y - 1.2))
    ratios[L] = dict(dim=len(P), x_eps=xe, x_epsp=xep, ratio=xep / xe)
    print("(S) ring L=%2d (dim %4d): x(eps) = %.3f, x(eps') = %.3f, ratio %.2f (SUSY: 6)" % (L, len(P), xe, xep, xep / xe))
out["susy_ratio"] = ratios
json.dump(out, open("data/toe_pass13087.json", "w"), indent=1, default=str)
