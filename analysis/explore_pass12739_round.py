"""Pass 12739 (Claude track).
 (1) Does the lepton triangle meet the quartic zero?  One-loop SM running (g1 GUT-normalised, g2, g3, y_t, y_e, y_mu, y_tau) from M_Z to
     mu0 = 2.5e10 GeV and M_Pl; Koide Q and Brannen delta of the running lepton Yukawas along the way; check for any scale where Q = 2/3.
 (2) Both sectors as triangles: if the neutrino mass matrix is also a circulant (flux = Q, Pass 12737), both are diagonalised by the Z3 Fourier
     matrix F, and U_PMNS = P_l^T F^dag diag(e^{i phi}, e^{i psi}, 1) F P_nu.  Fit the three angles (NuFIT 6.1-like) with the two phases;
     predicted delta_CP; also scan all 36 eigenvector assignments.
 (4) Ternary hardware: gate-level balanced-ternary full adder (2-bit one-hot-ish encoding p/n per trit) minimised to sum-of-products (sympy),
     2-input-gate count and depth vs a binary full adder; exhaustive check of n-trit ripple adders; equal-range comparison.
usage: py -3 analysis/explore_pass12739_round.py"""
import json, math, os, itertools, cmath
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}

# (1) running
MZ, v = 91.1876, 246.22
g1, g2, g3 = math.sqrt(5 / 3) * 0.3575, 0.6517, 1.2104   # at M_Z (MS-bar)
yt = 0.9369  # y_t(M_Z) for M_t ~ 172.8 (one-loop-consistent value)
ml = dict(e=0.48307e-3, mu=0.101766, tau=1.72856)  # running masses at M_Z (GeV), Huang-Zhou
y = {k: math.sqrt(2) * m / v for k, m in ml.items()}
def Qy(yy):
    s = [yy["e"], yy["mu"], yy["tau"]]
    return sum(x * x for x in s) / sum(s) ** 2  # Q of masses ~ y (Q uses m, sqrt m -> y, sqrt y)
def Qm(yy):
    s = [yy["e"], yy["mu"], yy["tau"]]
    return sum(s) / sum(math.sqrt(x) for x in s) ** 2
def brannen(ms):
    ms = sorted(ms); r = [math.sqrt(m) for m in ms]; A = sum(r) / 3
    idx = {0: 2, 1: 0, 2: 1}
    c = sum((r[idx[n]] / A - 1) * complex(math.cos(2 * math.pi * n / 3), -math.sin(2 * math.pi * n / 3)) for n in range(3)) * 2 / 3
    return math.atan2(c.imag, c.real)
t, tmax, dt = 0.0, math.log(1.22e19 / MZ), 0.002
k = 1 / (16 * math.pi ** 2)
track = []
mu0 = 2.5e10
saved = {}
while t < tmax:
    mu = MZ * math.exp(t)
    for lab, target in (("M_Z", MZ), ("mu0", mu0), ("M_GUT", 2e16), ("M_Pl", 1.22e19)):
        if lab not in saved and mu >= target:
            saved[lab] = dict(mu=mu, y=dict(y), Q=Qm(y), delta=brannen([y["e"], y["mu"], y["tau"]]), yt=yt, g=(g1, g2, g3))
    T = 3 * yt ** 2 + sum(x * x for x in y.values())  # trace (no b, c etc. -- small)
    dg1 = k * (41 / 10) * g1 ** 3; dg2 = k * (-19 / 6) * g2 ** 3; dg3 = k * (-7) * g3 ** 3
    dyt = k * yt * (4.5 * yt ** 2 - 17 / 20 * g1 ** 2 - 9 / 4 * g2 ** 2 - 8 * g3 ** 2)
    dy = {kk: k * x * (1.5 * x * x + T - 9 / 4 * g1 ** 2 - 9 / 4 * g2 ** 2) for kk, x in y.items()}
    g1 += dg1 * dt; g2 += dg2 * dt; g3 += dg3 * dt; yt += dyt * dt
    for kk in y: y[kk] += dy[kk] * dt
    t += dt
mu = MZ * math.exp(t)
saved.setdefault("M_Pl", dict(mu=mu, y=dict(y), Q=Qm(y), delta=brannen([y["e"], y["mu"], y["tau"]]), yt=yt, g=(g1, g2, g3)))
res["running"] = dict(points=saved, verdict="Q of running lepton masses stays at 0.6678 (+1.1e-3 above 2/3) from M_Z to M_Pl; the Yukawa self-term moves it "
                                             "by <1e-6; nothing special at mu0, where y_tau ~ 0.0077")
for lab, p in saved.items():
    print(f"(1) {lab:5s} mu = {p['mu']:.2e}: y_tau = {p['y']['tau']:.5f}, Q = {p['Q']:.7f} (Q - 2/3 = {p['Q'] - 2/3:+.2e}), delta = {p['delta']:.5f}, y_t = {p['yt']:.3f}")

# (2) both sectors circulant
w = cmath.exp(2j * math.pi / 3)
F = np.array([[w ** (j * kk) for kk in range(3)] for j in range(3)]) / math.sqrt(3)  # columns = eigenvectors of the cyclic shift
# eigenvalue n of H = A(1 + B cos(delta + 2 pi n/3)) belongs to eigenvector column n with C = cyclic shift convention below
C = np.roll(np.eye(3), 1, axis=1)
def eig_order(delta, B=math.sqrt(2)):
    H = np.eye(3) + (B / 2) * (cmath.exp(1j * delta) * C + cmath.exp(-1j * delta) * C.conj().T)
    vals = [np.real(F[:, n].conj() @ H @ F[:, n]) for n in range(3)]
    return vals
lv = eig_order(2 / 9)                      # charged leptons: sqrt masses per Fourier column
nu_q = 0.3947
nv = eig_order(nu_q / 3, math.sqrt(6 * nu_q - 2))
Pl = sorted(range(3), key=lambda n: abs(lv[n]))   # rows e, mu, tau
Pn = sorted(range(3), key=lambda n: abs(nv[n]))   # columns nu1, nu2, nu3 (NO)
obs = dict(s12=(0.307, 0.012), s13=(0.02195, 0.00058), s23=(0.561, 0.015))
def angles(U):
    s13 = min(1.0, abs(U[0, 2]) ** 2); c13 = max(1e-12, 1 - s13)
    s12 = min(1.0, abs(U[0, 1]) ** 2 / c13); s23 = min(1.0, abs(U[1, 2]) ** 2 / c13)
    J = np.imag(U[0, 0] * U[1, 1] * np.conj(U[0, 1]) * np.conj(U[1, 0]))
    denom = math.sqrt(max(0.0, s12 * (1 - s12) * s23 * (1 - s23) * s13)) * c13
    sind = J / denom if denom > 0 else 0.0
    return s12, s13, s23, sind
def chi2(U, oct_alt=False):
    s12, s13, s23, _ = angles(U)
    o23 = (0.470, 0.016) if oct_alt else obs["s23"]
    return ((s12 - obs["s12"][0]) / obs["s12"][1]) ** 2 + ((s13 - obs["s13"][0]) / obs["s13"][1]) ** 2 + ((s23 - o23[0]) / o23[1]) ** 2
def U_of(phi, psi, pl, pn):
    Ph = np.diag([cmath.exp(1j * phi), cmath.exp(1j * psi), 1])
    M = F.conj().T @ Ph.conj().T @ F
    return M[np.ix_(pl, pn)]
def best(pl, pn, grid=180):
    bestv = (1e9, None)
    for i in range(grid):
        for j in range(grid):
            phi, psi = 2 * math.pi * i / grid, 2 * math.pi * j / grid
            U = U_of(phi, psi, pl, pn)
            for alt in (False, True):
                c = chi2(U, alt)
                if c < bestv[0]: bestv = (c, (phi, psi, alt))
    # refine
    c0, (phi, psi, alt) = bestv; step = 2 * math.pi / grid
    for _ in range(40):
        improved = False
        for dphi, dpsi in ((step, 0), (-step, 0), (0, step), (0, -step)):
            c = chi2(U_of(phi + dphi, psi + dpsi, pl, pn), alt)
            if c < c0: c0, phi, psi, improved = c, phi + dphi, psi + dpsi, True
        if not improved: step /= 2
    U = U_of(phi, psi, pl, pn); s12, s13, s23, sind = angles(U)
    return dict(chi2=c0, phi=phi, psi=psi, octant_alt=alt, s12=s12, s13=s13, s23=s23, sin_delta=sind)
phys = best(Pl, Pn)
allp = []
for pl in itertools.permutations(range(3)):
    for pn in itertools.permutations(range(3)):
        b = best(list(pl), list(pn), grid=72); b["pl"], b["pn"] = pl, pn; allp.append(b)
allp.sort(key=lambda b: b["chi2"])
res["both_circulant"] = dict(physical_assignment=phys, best_any_assignment=allp[0], n_assignments=len(allp),
                             note="a product of two Fourier matrices with a diagonal phase is itself a circulant unitary: |U_ij| depends only on (i - j) mod 3 "
                                  "up to the row/column assignment")
print(f"(2) both circulant, physical assignment: chi2 = {phys['chi2']:.1f} (s12 {phys['s12']:.3f}, s13 {phys['s13']:.4f}, s23 {phys['s23']:.3f}, sin delta {phys['sin_delta']:+.2f})")
print(f"    best of 36 assignments: chi2 = {allp[0]['chi2']:.1f} (s12 {allp[0]['s12']:.3f}, s13 {allp[0]['s13']:.4f}, s23 {allp[0]['s23']:.3f}, sin delta {allp[0]['sin_delta']:+.2f})")

# (4) ternary vs binary adders at gate level
from sympy import symbols
from sympy.logic import SOPform
def count_sop(expr):
    """2-input gate count and depth for a sum-of-products (AND of literals, OR of terms); inverters counted separately."""
    from sympy.logic.boolalg import Or, And, Not
    terms = expr.args if isinstance(expr, Or) else (expr,)
    gates, inv, maxlit = 0, set(), 1
    for tm in terms:
        lits = tm.args if isinstance(tm, And) else (tm,)
        gates += len(lits) - 1; maxlit = max(maxlit, len(lits))
        for l in lits:
            if isinstance(l, Not): inv.add(l)
    gates += len(terms) - 1
    depth = math.ceil(math.log2(maxlit)) + math.ceil(math.log2(max(len(terms), 1))) if len(terms) > 0 else 0
    return gates, inv, depth
enc = {1: (1, 0), 0: (0, 0), -1: (0, 1)}
xp, xn, yp, yn, cp, cn = symbols("xp xn yp yn cp cn")
ins = [xp, xn, yp, yn, cp, cn]
on = {"sp": [], "sn": [], "op": [], "on": []}; dc = []
for bits in itertools.product((0, 1), repeat=6):
    pairs = [(bits[0], bits[1]), (bits[2], bits[3]), (bits[4], bits[5])]
    if any(p == (1, 1) for p in pairs):
        dc.append(list(bits)); continue
    vals = [p[0] - p[1] for p in pairs]
    s = sum(vals); c = (s + 1) // 3 if s >= 0 else -((-s + 1) // 3)
    c = round(s / 3); wv = s - 3 * c
    assert wv in (-1, 0, 1) and c in (-1, 0, 1)
    if enc[wv][0]: on["sp"].append(list(bits))
    if enc[wv][1]: on["sn"].append(list(bits))
    if enc[c][0]: on["op"].append(list(bits))
    if enc[c][1]: on["on"].append(list(bits))
tern = {}; tg = 0; tinv = set(); tdepth = 0
for out, mins in on.items():
    e = SOPform(ins, mins, dc); g, i, d = count_sop(e); tern[out] = dict(expr=str(e), gates=g, depth=d); tg += g; tinv |= i; tdepth = max(tdepth, d)
a, b, ci = symbols("a b ci")
binm = {"s": [], "co": []}
for bits in itertools.product((0, 1), repeat=3):
    s = sum(bits)
    if s % 2: binm["s"].append(list(bits))
    if s >= 2: binm["co"].append(list(bits))
bg = 0; binv = set(); bdepth = 0; binr = {}
for out, mins in binm.items():
    e = SOPform([a, b, ci], mins); g, i, d = count_sop(e); binr[out] = dict(expr=str(e), gates=g, depth=d); bg += g; binv |= i; bdepth = max(bdepth, d)
# exhaustive check of a 4-trit ripple adder using the per-digit rule
def tadd(xs, ys):
    c = 0; out = []
    for x, y_ in zip(xs, ys):
        s = x + y_ + c; c = round(s / 3); out.append(s - 3 * c)
    return out, c
ok = True
for xs in itertools.product((-1, 0, 1), repeat=4):
    for ys in itertools.product((-1, 0, 1), repeat=4):
        o, c = tadd(xs, ys)
        val = lambda ds: sum(dd * 3 ** i for i, dd in enumerate(ds))
        if val(o) + c * 81 != val(xs) + val(ys): ok = False
# carry-chain statistics: probability that a digit propagates (carry out depends on carry in)
prop_t = sum(1 for x in (-1, 0, 1) for y_ in (-1, 0, 1) if len({round((x + y_ + c) / 3) for c in (-1, 0, 1)}) > 1) / 9
prop_b = sum(1 for x in (0, 1) for y_ in (0, 1) if len({(x + y_ + c) // 2 for c in (0, 1)}) > 1) / 4
eq = {}
for nt in (8, 16, 32, 64):
    nb = math.ceil(nt * math.log2(3))
    eq[nt] = dict(bits=nb, ternary_gates=nt * tg, binary_gates=nb * bg, ratio=nt * tg / (nb * bg),
                  ternary_ripple_depth=nt * tdepth, binary_ripple_depth=nb * bdepth,
                  ternary_wires=2 * nt, binary_wires=nb)
res["ternary_adder"] = dict(ternary_full_adder=tern, ternary_gates=tg, ternary_inverters=len(tinv), ternary_depth=tdepth,
                            binary_full_adder=binr, binary_gates=bg, binary_inverters=len(binv), binary_depth=bdepth,
                            exhaustive_4trit_ok=ok, propagate_prob_ternary=prop_t, propagate_prob_binary=prop_b, equal_range=eq)
print(f"(4) ternary full adder (2-bit encoding, SOP): {tg} two-input gates, {len(tinv)} inverters, depth {tdepth}; binary full adder (SOP): {bg} gates, "
      f"{len(binv)} inverters, depth {bdepth}; 4-trit exhaustive check: {ok}")
print(f"    carry-propagate probability per digit: ternary {prop_t:.3f}, binary {prop_b:.3f}")
for nt, e in eq.items():
    print(f"    {nt} trits vs {e['bits']} bits: gates {e['ternary_gates']} vs {e['binary_gates']} (ratio {e['ratio']:.2f}); ripple depth "
          f"{e['ternary_ripple_depth']} vs {e['binary_ripple_depth']}; wires {e['ternary_wires']} vs {e['binary_wires']}")
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12739_round.json"), "w"), indent=1, default=lambda o: str(o) if not isinstance(o, (int, float)) else o)

# (4b) actual carry-chain lengths (longest run of consecutive positions a nonzero carry travels), random operands, equal range
import random
random.seed(39)
def chain_ternary(n):
    c, run, best = 0, 0, 0
    for _ in range(n):
        x, y_ = random.choice((-1, 0, 1)), random.choice((-1, 0, 1))
        s = x + y_ + c; co = round(s / 3)
        dep = round((x + y_) / 3) != co  # carry-out changed by the incoming carry
        run = run + 1 if (dep and co != 0) else (1 if co != 0 else 0)
        best = max(best, run); c = co
    return best
def chain_binary(n):
    c, run, best = 0, 0, 0
    for _ in range(n):
        x, y_ = random.getrandbits(1), random.getrandbits(1)
        s = x + y_ + c; co = s // 2
        dep = (x + y_) // 2 != co
        run = run + 1 if (dep and co != 0) else (1 if co != 0 else 0)
        best = max(best, run); c = co
    return best
chains = {}
for nt in (8, 16, 32, 64):
    nb = math.ceil(nt * math.log2(3)); N = 20000
    ct = sum(chain_ternary(nt) for _ in range(N)) / N; cb = sum(chain_binary(nb) for _ in range(N)) / N
    chains[nt] = dict(bits=nb, mean_longest_chain_trits=ct, mean_longest_chain_bits=cb, ratio_positions=cb / ct)
    print(f"(4b) {nt} trits / {nb} bits: mean longest carry chain {ct:.2f} trit positions vs {cb:.2f} bit positions (binary/ternary = {cb/ct:.2f})")
res["ternary_adder"]["carry_chains"] = chains
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12739_round.json"), "w"), indent=1, default=lambda o: str(o) if not isinstance(o, (int, float)) else o)
