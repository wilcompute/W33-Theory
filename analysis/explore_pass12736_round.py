"""Pass 12736 (Claude track): lepton triangle, round three.
 (1) Completeness: a 3-site circulant has exactly 3 real parameters (A, B, delta); on a triangle every pair of sites is a nearest neighbour,
     so there is no "next-neighbour" term.  All symmetric functions depend on delta only through cos(3 delta):
     det H / A^3 = 1 - 3B^2/4 + (B^3/4) cos 3 delta.  With B^2 = 2: sqrt(m_e m_mu m_tau)/A^3 = -1/2 + cos(3 delta)/sqrt2, zero at 3 delta = pi/4.
     So delta = 2/9 <=> a statement about the product of the masses; m_tau/m_mu (13.9 at the zero mode, 16.8 observed) is a function of delta alone.
 (2) Quark triangles from scheme-independent lattice ratios (FLAG 2024): m_s/m_ud = 27.23(10), m_c/m_s = 11.77(6), m_b/m_c = 4.578(8),
     m_u/m_d = 0.465(24); m_t/m_b at a common scale = 59.3(6) (Huang-Zhou running at M_Z).
 (3) Koide-Yamashita family bosons with lepton mixing theta: mu -> 3e and the Mu3e reach (contact-operator estimate).
 (4) Random-triangle ensemble: H = a 1 + GUE-like Hermitian circulant-free 3x3 matrix; density of B^2 at 2 and of (B^2 ~ 2 and a near-zero mode).
 (6) One principle instead of two: impose only "total flux = Q" (3 delta = Q, B^2 = 6Q - 2), fit A and Q to m_e/m_mu, predict m_tau.
usage: py -3 analysis/explore_pass12736_round.py"""
import json, math, os, random

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
me, mmu, mtau, smt = 0.51099895, 105.6583755, 1776.93, 0.09
GF = 1.1663787e-5; alpha = 1 / 137.036


def Q(ms):
    return sum(ms) / sum(math.sqrt(m) for m in ms) ** 2


def brannen(ms):
    ms = sorted(ms); r = [math.sqrt(m) for m in ms]; A = sum(r) / 3
    idx = {0: 2, 1: 0, 2: 1}
    c = sum((r[idx[n]] / A - 1) * complex(math.cos(2 * math.pi * n / 3), -math.sin(2 * math.pi * n / 3)) for n in range(3)) * 2 / 3
    return A, abs(c), math.atan2(c.imag, c.real)


def tri(A, B, d):
    lam = [A * (1 + B * math.cos(d + 2 * math.pi * n / 3)) for n in range(3)]
    return lam[1] ** 2, lam[2] ** 2, lam[0] ** 2  # e, mu, tau


# (1)
A, B, d = brannen((me, mmu, mtau))
detH = math.sqrt(me * mmu * mtau) / A ** 3
formula = 1 - 3 * B * B / 4 + (B ** 3 / 4) * math.cos(3 * d)
scan = []
for dd in (0.18, 0.20, 0.2222, 0.24, math.pi / 12):
    e_, m_, t_ = tri(1, math.sqrt(2), dd)
    scan.append(dict(delta=dd, mtau_over_mmu=t_ / m_, me_over_mmu=e_ / m_))
res["completeness"] = dict(params=3, det_over_A3=detH, det_formula=formula, det_at_B2_2=-0.5 + math.cos(3 * d) / math.sqrt(2),
                           cos3delta=math.cos(3 * d), scan=scan,
                           verdict="no next-neighbour freedom on a triangle; delta = 2/9 is equivalent to sqrt(m_e m_mu m_tau)/A^3 = -1/2 + cos(2/3)/sqrt2 = "
                                   f"{-0.5 + math.cos(2/3)/math.sqrt(2):.5f}; the 13.9 -> 16.8 gap is the second-order effect of the same detuning")
print(f"(1) det H / A^3 = {detH:.6f} (formula {formula:.6f}); with B^2 = 2 and 3 delta = 2/3: {-0.5 + math.cos(2/3)/math.sqrt(2):.6f}")
for s in scan:
    print(f"    delta = {s['delta']:.4f}: m_tau/m_mu = {s['mtau_over_mmu']:.2f}, m_e/m_mu = {s['me_over_mmu']:.2e}")

# (2) quark triangles from lattice ratios
random.seed(1)
def quark_draw(central=False):
    g = (lambda m, s: m) if central else (lambda m, s: random.gauss(m, s))
    rs, rc, rb, rud, rt = g(27.23, 0.10), g(11.77, 0.06), g(4.578, 0.008), g(0.465, 0.024), g(59.3, 0.6)
    mud = 1.0; mu = 2 * rud / (1 + rud) * mud; md = 2 / (1 + rud) * mud
    ms = rs * mud; mc = rc * ms; mb = rb * mc; mt = rt * mb
    return (mu, mc, mt), (md, ms, mb)
qs = {"up": [], "down": []}
for _ in range(20000):
    u, dn = quark_draw()
    for k, ms in (("up", u), ("down", dn)):
        a_, b_, d_ = brannen(ms); qs[k].append((b_ * b_, d_, Q(ms)))
qres = {}
for k, v in qs.items():
    for j, nm in enumerate(("B2", "delta", "Q")):
        xs = sorted(x[j] for x in v); qres[f"{k}_{nm}"] = dict(median=xs[len(xs) // 2], lo=xs[int(0.16 * len(xs))], hi=xs[int(0.84 * len(xs))])
res["quarks_lattice"] = qres
for k in ("up", "down"):
    print(f"(2) {k:4s}: Q = {qres[k+'_Q']['median']:.4f} [{qres[k+'_Q']['lo']:.4f}, {qres[k+'_Q']['hi']:.4f}], B^2 = {qres[k+'_B2']['median']:.3f}, "
          f"delta = {qres[k+'_delta']['median']:.4f} [{qres[k+'_delta']['lo']:.4f}, {qres[k+'_delta']['hi']:.4f}] (leptons 0.2222, zero mode 0.2618)")

# (3) mu -> 3e from family bosons with mixing
lfv = {}
for M in (1e3, 3e3, 1e4, 3e4, 1e5):
    for th in (0.01, 0.1):
        G = 4 * math.pi * 2 * alpha * th / M ** 2
        br = 2 * (G / (4 * math.sqrt(2) * GF)) ** 2 * 4  # contact (e mu)(e e) vs the muon decay normalisation (order-of-magnitude)
        lfv[f"M={M/1e3:g}TeV,theta={th}"] = br
res["lfv"] = dict(BR_mu3e=lfv, limits=dict(SINDRUM=1e-12, Mu3e_I=2e-15, Mu3e_II=1e-16),
                  note="order-of-magnitude contact estimate; with theta ~ 0.1 Mu3e phase II reaches M ~ 30-100 TeV")
print("(3) BR(mu->3e): " + ", ".join(f"{k}: {v:.0e}" for k, v in lfv.items()))

# (4) random triangle ensemble
random.seed(4); N = 300000; nB = nBz = nH = 0; eps = 0.01
for _ in range(N):
    # Hermitian 3x3 with Gaussian entries plus a random positive shift (spectrum = sqrt m must be one-signed or allow one sign flip)
    a = [random.gauss(0, 1) for _ in range(3)]; z = [complex(random.gauss(0, 1), random.gauss(0, 1)) / math.sqrt(2) for _ in range(3)]
    shift = abs(random.gauss(0, 2))
    # eigenvalues via characteristic polynomial (numpy-free)
    H = [[a[0] + shift, z[0], z[1]], [z[0].conjugate(), a[1] + shift, z[2]], [z[1].conjugate(), z[2].conjugate(), a[2] + shift]]
    tr = sum(H[i][i].real for i in range(3))
    tr2 = sum((H[i][j] * H[j][i]).real for i in range(3) for j in range(3))
    det = (H[0][0] * (H[1][1] * H[2][2] - H[1][2] * H[2][1]) - H[0][1] * (H[1][0] * H[2][2] - H[1][2] * H[2][0]) + H[0][2] * (H[1][0] * H[2][1] - H[1][1] * H[2][0])).real
    if abs(tr) < 1e-9:
        continue
    Qv = tr2 / tr ** 2; B2 = 6 * Qv - 2
    if abs(B2 - 2) < eps:
        nB += 1
        if abs(det) / (abs(tr) / 3) ** 3 < 0.1:
            nBz += 1
    if abs(det) / (abs(tr) / 3) ** 3 < 0.1:
        nH += 1
res["ensemble"] = dict(N=N, eps=eps, p_B2_window=nB / N, density_B2_at_2=nB / N / (2 * eps), p_zero_mode=nH / N,
                       p_zero_given_B2=nBz / max(nB, 1), p_joint=nBz / N,
                       verdict="in a Gaussian Hermitian ensemble B^2 = 2 sits in the bulk (it is the 45-degree cone) and near-zero modes are common, "
                               "so equipartition plus a near-massless state is not rare at percent level; the rarity is only the 1e-5 precision")
print(f"(4) ensemble: P(|B^2 - 2| < {eps}) = {nB/N:.3f} (density {nB/N/(2*eps):.2f} per unit B^2); P(near-zero mode) = {nH/N:.3f}; "
      f"P(zero mode | B^2 ~ 2) = {nBz/max(nB,1):.3f}")

# (6) one principle: total flux = Q
def fit_flux_eq_Q():
    target = math.log(me / mmu)
    lo, hi = 0.60, 0.72
    f = lambda q: math.log(tri(1, math.sqrt(6 * q - 2), q / 3)[0] / tri(1, math.sqrt(6 * q - 2), q / 3)[1]) - target
    for _ in range(200):
        mid = (lo + hi) / 2
        if f(lo) * f(mid) <= 0: hi = mid
        else: lo = mid
    q = (lo + hi) / 2
    e_, m_, t_ = tri(1, math.sqrt(6 * q - 2), q / 3)
    return q, mmu * t_ / m_
qf, mt_pred = fit_flux_eq_Q()
res["flux_equals_Q"] = dict(Q_fit=qf, Q_minus_2_3=qf - 2 / 3, m_tau_pred=mt_pred, pull=(mt_pred - mtau) / smt,
                            verdict="one relation (3 delta = Q) plus m_e/m_mu predicts m_tau and returns Q close to 2/3")
print(f"(6) impose only 3 delta = Q: fit to m_e/m_mu gives Q = {qf:.7f} (Q - 2/3 = {qf - 2/3:+.1e}) and m_tau = {mt_pred:.3f} MeV "
      f"(pull {(mt_pred - mtau)/smt:+.2f})")
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12736_round.json"), "w"), indent=1, default=float)

# (7) conditional precision: with B^2 = 2 exactly, m_e/m_mu alone fixes delta (no m_tau needed); compare with 2/9
from fractions import Fraction
target = math.log(me / mmu)
lo, hi = 0.15, 0.26
g = lambda dd: math.log(tri(1, math.sqrt(2), dd)[0] / tri(1, math.sqrt(2), dd)[1]) - target
for _ in range(200):
    mid = (lo + hi) / 2
    if g(lo) * g(mid) <= 0: hi = mid
    else: lo = mid
dstar = (lo + hi) / 2
# precision of delta* from m_e, m_mu (relative errors 3e-10, 2e-8) is negligible; use 1e-9 as the floor
phases = sorted(set([float(Fraction(p, q)) for q in range(1, 11) for p in range(0, 2 * q + 1)] +
                    [math.pi * float(Fraction(p, q)) for q in range(1, 13) for p in range(0, q + 1)]))
miss = abs(dstar - 2 / 9)
near = [p for p in phases if 0.1 < p < 0.4]
p_delta_cond = len(near) / 0.3 * 2 * miss
pQ_any = 1.31e-3  # Pass 12734, any of 4 Q formulas within 5.1e-6 of p/q (q <= 10)
n_eff = 8.75
p_glob = 1 - (1 - pQ_any * p_delta_cond) ** n_eff
def z(p):
    lo_, hi_ = 0.0, 12.0
    for _ in range(100):
        m_ = (lo_ + hi_) / 2
        if 0.5 * math.erfc(m_ / math.sqrt(2)) > p: lo_ = m_
        else: hi_ = m_
    return m_
res["conditional_delta"] = dict(delta_star=dstar, minus_2_9=dstar - 2 / 9, phases_in_window=len(near), p_delta_given_Q=p_delta_cond,
                                p_global=p_glob, z_global=z(p_glob),
                                caveat="2/9 and the 'flux = Q' form were noticed after looking (Brannen 2006; Pass 12734); the phase set and trial count "
                                       "set the number; QED corrections are 1e-3, so a 1e-7 match of pole-mass relations has no known mechanism")
print(f"(7) with B^2 = 2, m_e/m_mu alone gives delta* = {dstar:.9f}; delta* - 2/9 = {dstar - 2/9:+.2e}; P(that close to one of {len(near)} simple phases) = "
      f"{p_delta_cond:.1e}; with Q: global p ~ {p_glob:.1e} (z = {z(p_glob):.2f})")
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12736_round.json"), "w"), indent=1, default=float)
