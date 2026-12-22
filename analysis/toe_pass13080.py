"""Pass 13080: (1) FMW SU(3) spectral-cover bundles with three net families on elliptic CY3 over F_r and P2;
(2) landscape statistics: dS hit rate vs W0 and the expected number of small-Lambda vacua on the quintic lattice;
(3) stop-mixing window at tan beta = 1; (4) magic bounds for Fibonacci string-net preparation; (5) two-photon
8-strand register; (6) hexagonal fibres: rotation-fixed 3-torsion = family translations, Z3 Mordell-Weil torsion."""
import json, math, runpy, contextlib, io
import numpy as np
import sympy as sp
from fractions import Fraction as F
from math import log, log10

out = {}
rng = np.random.default_rng(13)

# ---------------- (1) FMW spectral covers, SU(3), N_gen = lambda eta.(eta - 3 c1), lambda in Z + 1/2, eta = c1 mod 2 ----
def inter_Fr(r):
    return lambda u, v: -r * u[0] * v[0] + u[0] * v[1] + u[1] * v[0]  # classes a S + b E


sols = []
for r in (0, 1, 2):
    dot = inter_Fr(r); c1 = (2, r + 2)
    for a in range(0, 25):
        for b in range(0, 12 * (r + 2) + 1):
            eta = (a, b); rem = (a - 3 * c1[0], b - 3 * c1[1])
            if rem[0] < 0 or rem[1] < 0:  # eta - 3 c1 effective
                continue
            if b < r * a:  # eta should be nef-like for an irreducible cover (b >= r a)
                continue
            if (a - c1[0]) % 2 or (b - c1[1]) % 2:  # eta = c1 mod 2 (n odd)
                continue
            I = dot(eta, rem)
            if I == 0:
                continue
            for m in range(-6, 6):
                lam = F(2 * m + 1, 2)
                if lam * I == 3:
                    hid = (24 - a, 12 * (r + 2) - b)  # 12 c1 - eta: room for hidden bundle + five-branes
                    if hid[0] >= 0 and hid[1] >= 0:
                        sols.append(dict(base=f"F{r}", eta=f"{a}S+{b}E", lam=str(lam), I=I, hidden_room=f"{hid[0]}S+{hid[1]}E", h11=3, h21=243))
# P2: c1 = 3H, eta = a H, a odd, eta - 3 c1 = (a - 9) H
for a in range(9, 37, 2):
    I = a * (a - 9)
    for m in range(-6, 6):
        if I and F(2 * m + 1, 2) * I == 3 and 36 - a >= 0:
            sols.append(dict(base="P2", eta=f"{a}H", lam=str(F(2 * m + 1, 2)), I=I, hidden_room=f"{36 - a}H", h11=2, h21=272))
print("(1) three-family SU(3) spectral covers (E6) with hidden room:", len(sols))
for s_ in sols[:8]:
    print("    ", s_)
out["fmw"] = sols

# ---------------- (2) landscape statistics ----------------
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path("analysis/toe_pass13077.py", run_name="p13077")
Vfun, inv = g["Vfun"], g["inverse_design"]
rate = []
for dec in range(-14, -2):
    def samp(_, dec=dec):
        a = 2 * np.pi / 9
        W0 = -10 ** rng.uniform(dec, dec + 1); A = 10 ** rng.uniform(-1, 1)
        z = np.log([rng.uniform(2, 150), 10 ** rng.uniform(0.3, 6)])
        fixed = lambda zz: Vfun(zz, (W0, A, a, 0, 0, 0))
        fs = [lambda zz: np.exp(zz[1] - 2 * zz[0]), lambda zz: -np.exp(-zz[0] - zz[1]), lambda zz: np.exp(-zz[0] - 2 * zz[1])]
        return fixed, fs, z, 0.0
    tried, found = inv(None, samp, 150, m=20)
    phys = [f_ for f_ in found if f_["c"][2] > 0]
    rate.append(dict(log10W0=dec + 0.5, tried=tried, dS=len(phys), frac=len(phys) / max(tried, 1),
                     medV=float(np.median([f_["V"] for f_ in phys])) if phys else None))
    print("(2) |W0| ~ 1e%+.1f: dS fraction %.4f  median V %s" % (dec + 0.5, rate[-1]["frac"], "%.1e" % rate[-1]["medV"] if phys else "-"))
fdS = np.mean([r_["frac"] for r_ in rate])
Vtyp = np.exp(np.mean([np.log(r_["medV"]) for r_ in rate if r_["medV"]]))
# quintic lattice: N(L) from the exact theta count
th = runpy.run_path("analysis/toe_pass13079.py", run_name="p13079") if False else None
def exact_count(K, Lmax):
    th = [0] * (Lmax + 1); th[0] = 1; n = 1
    while n * n <= Lmax:
        th[n * n] += 2; n += 1
    res = [1] + [0] * Lmax; base, e = th, K
    while e:
        if e & 1:
            res = [sum(res[i] * base[j - i] for i in range(j + 1)) for j in range(Lmax + 1)]
        e >>= 1
        if e:
            base = [sum(base[i] * base[j - i] for i in range(j + 1)) for j in range(Lmax + 1)]
    c, o = 0, []
    for x in res:
        c += x; o.append(c)
    return o
cnt = exact_count(204, 260)
need = Vtyp / (1e-120 * fdS)  # expected # with 0 < V < 1e-120, flat prior near 0
Lsmall = next(L for L, c in enumerate(cnt) if c >= need)
print("(2) mean dS fraction %.4f, typical V %.1e M_P^4 -> need N_vac >= %.1e for one vacuum below 1e-120: quintic flux radius sum n^2 <= %d" % (fdS, Vtyp, need, Lsmall))
out["landscape"] = dict(rates=rate, f_dS=fdS, V_typ=Vtyp, N_needed=need, quintic_L=Lsmall)

# ---------------- (3) stop mixing ----------------
yt, window = 0.514, 1.8e-3
coef = 3 * yt ** 4 / (16 * math.pi ** 2)  # corpus normalisation (lambda(Mt) = 0.126)
Xs = np.linspace(0, 4, 40001)
d = coef * (Xs ** 2 - Xs ** 4 / 12)
ok = Xs[np.abs(d) < window]
segs = []
start = ok[0]; prev = ok[0]
for x in ok[1:]:
    if x - prev > 1e-3:
        segs.append((start, prev)); start = x
    prev = x
segs.append((start, prev))
print("(3) stop threshold coefficient %.2e; |X_t/M_S| windows keeping M_S within x3 of mu0 at tan beta = 1:" % coef, [(round(a_, 3), round(b_, 3)) for a_, b_ in segs])
out["stops"] = dict(coef=coef, windows=segs)

# ---------------- (4) string-net magic bounds ----------------
d79 = json.load(open("data/toe_pass13079.json"))
m2 = d79["magic"]["golden"][-1]["M2_per_qubit"]
MT_state = log(4 / 3, 2)  # M2 of the T state |0> + e^{i pi/4}|1>
rows4 = []
for dist in (3, 5, 7):
    plaq = dist * dist; qubits = 3 * plaq  # honeycomb: 3 edges per plaquette
    lower = math.ceil(qubits * m2 / MT_state)
    upper = plaq * 12 * 314  # 12 F-moves per plaquette projector, ~314 T each at eps = 1e-6 (Pass 13079)
    rows4.append(dict(distance=dist, plaquettes=plaq, qubits=qubits, T_lower=lower, T_upper=upper, raw_magic_15to1=15 * upper))
    print("(4) Fibonacci string-net d=%d: %d qubits; T-count between %d (magic bound, M2/qubit %.3f) and ~%.1e (F-move circuits); 15:1 distillation raw states ~%.1e" % (dist, qubits, lower, m2, upper, 15 * upper))
out["stringnet"] = rows4

# ---------------- (5) two-photon 8-strand register ----------------
P = [[F(0)]]
for _ in range(8):
    P = [p + [p[-1] + dd] for p in P for dd in (F(1, 2), F(-1, 2)) if 0 <= p[-1] + dd <= F(3, 2)]
dim8 = len(P)
splits = []
for kk in range(1, 8):
    pa = {tuple(p[1:kk + 1]) for p in P}; pb = {tuple(p[kk + 1:]) for p in P}
    splits.append((kk, len(pa), len(pb)))
print("(5) 8-strand prefix/suffix splits (k, photon A states, photon B states):", splits)
best = min(splits, key=lambda t: max(t[1], t[2]))
prefixes = [0] * best[1]; suffixes = [0] * best[2]
fit = {}
for ns in range(4, 10):
    Q = [[F(0)]]
    for _ in range(ns):
        Q = [p + [p[-1] + dd] for p in Q for dd in (F(1, 2), F(-1, 2)) if 0 <= p[-1] + dd <= F(3, 2)]
    fit[ns] = (len(Q), any(len({tuple(p[1:kk + 1]) for p in Q}) <= 6 and len({tuple(p[kk + 1:]) for p in Q}) <= 6 for kk in range(1, ns)))
print("(5) strands -> (dim, fits two photons with a prefix/suffix split):", fit)
# generator sigma_i reads labels j_{i-1}, j_i, j_{i+1}; photon A holds j_1..j_4, B holds j_5..j_8
cross = [i for i in range(1, 8) if not ({i - 1, i, i + 1} - {0} <= {1, 2, 3, 4} or {i - 1, i, i + 1} <= {5, 6, 7, 8})]
print("(5) 8 strands: dim %d; best split k=%d gives %d x %d states (needs <= 6 x 6): %s; crossing generators for the middle cut %s"
      % (dim8, best[0], best[1], best[2], best[1] <= 6 and best[2] <= 6, cross))
words = {"(s1..s7) once": list(range(1, 8)), "trefoil on strands 1-2": [1, 1, 1], "local braid on B": [5, 6, 5, 6]}
for k, w in words.items():
    c = sum(1 for x in w if x in cross)
    print("    %-26s crossing gates %d -> postselected success (1/9)^%d = %.3g" % (k, c, c, (1 / 9) ** c))
out["two_photon"] = dict(dim=dim8, splits=splits, fit=fit, crossing=cross)

# ---------------- (6) hexagonal fibre: rotation-fixed 3-torsion ----------------
w = complex(-0.5, 3 ** 0.5 / 2)
lat = [complex(m, 0) + n * w for m in range(-3, 4) for n in range(-3, 4)]
def mod_lat(z):  # reduce to fundamental cell coordinates (u, v) with z = u + v w
    v = z.imag / w.imag; u = z.real - v * w.real
    return (round(u % 1, 9) % 1, round(v % 1, 9) % 1)
tors3 = {mod_lat((m + n * w) / 3) for m in range(3) for n in range(3)}
def same(p_, q_):
    return all(min(abs(x_ - y_), 1 - abs(x_ - y_)) < 1e-7 for x_, y_ in zip(p_, q_))
tors3 = [t for k_, t in enumerate(sorted(tors3)) if not any(same(t, u_) for u_ in sorted(tors3)[:k_])]
fixed = [t for t in tors3 if same(mod_lat(w * (t[0] + t[1] * w)), t)]
# family translations T_t commute with the rotation R iff omega t = t mod lattice: exactly these points
assert len(tors3) == 9 and len(fixed) == 3
print("(6) 3-torsion points of the hexagonal fibre: %d; fixed by the 120-degree rotation (ker(1 - omega)): %d -> %s" % (len(tors3), len(fixed), fixed))
x, y, a_ = sp.symbols("x y a")
# y^2 = x^3 + a^2 : P = (0, a); tangent slope 3x^2/(2y) = 0 -> line y = a meets the cubic in x^3 = 0 (triple) -> 3P = O
tangent_meets = sp.factor(sp.expand((x ** 3 + a_ ** 2) - a_ ** 2))
print("(6) on y^2 = x^3 + a^2 the tangent at (0, a) meets the cubic at", tangent_meets, "= 0 (triple root) -> (0, +-a) are 3-torsion sections: Z3 Mordell-Weil torsion with j = 0 fibres")
out["fibre"] = dict(torsion3=len(tors3), rotation_fixed=len(fixed))
json.dump(out, open("data/toe_pass13080.json", "w"), indent=1, default=str)

# the g = a^2 locus over F1: a in H0(3 c1) = H0(6S + 9E): sum_{i=0}^{6} (9 - i + 1) sections, Aut(F1) has dim 6
h0 = sum(max(0, 9 - 1 * i + 1) for i in range(0, 7))
cs = h0 - 1 - 6
K = 2 * (cs + 1)
cntK = exact_count(K, 3000)
LK = next((L for L, c in enumerate(cntK) if c >= need), None)
print("(6) g = a^2 locus over F1: h0(3c1) = %d -> about %d complex-structure moduli, %d invariant flux integers; one vacuum below 1e-120 needs sum n^2 <= %s" % (h0, cs, K, LK))
out["fibre"].update(dict(h0_3c1=h0, moduli=cs, flux_integers=K, L_needed=LK))
json.dump(out, open("data/toe_pass13080.json", "w"), indent=1, default=str)
