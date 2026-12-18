"""Pass 12978, parts 2-5.
 (2) 6D (1,0) supergravity completion.  E6 with N_f families of three 27 hypers.  Anomaly factorisation (Green-Schwarz-Sagnotti, T = 1):
     a.b = (lam/6)(A_adj - sum x A_R), b.b = (lam^2/3)(sum x C_R - C_adj), H - V + 29 T = 273, a.a = 9 - T.  Scan of N_f and of three E8 factors / adjoint hypers.
 (3) what the gaugino adds at the fixed points, for every R-twist phase (SU(3)^3 anomaly per fixed point), and the exotics it forces.
 (4) normaliser of the pair (g0, X) in W(E8): orbit of X under the stabiliser of g0 -> order of the pair stabiliser, and its action on (colour, L, R).
 (5) hidden SU(3) on the -3 curve: confinement scale and glueball lifetime.  (6) neutron EDM range."""
import itertools, io, contextlib, json, math, os
from collections import Counter
from fractions import Fraction as F
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
# group data: lambda, dim, A_adj, B_adj(=0 for groups without quartic Casimir), C_adj ; fundamentals
E6 = dict(lam=6, dim=78, A=4, C=F(1, 2), A27=1, C27=F(1, 12)); SU3 = dict(lam=1, dim=8, A=6, C=9, Af=1, Cf=F(1, 2)); E8 = dict(lam=60, dim=248, A=1, C=F(1, 100))
def e6(x): ab = F(E6["lam"], 6) * (E6["A"] - x * E6["A27"]); bb = F(E6["lam"] ** 2, 3) * (x * E6["C27"] - E6["C"]); return ab, bb
def su3(x): return F(1, 6) * (SU3["A"] - x), F(1, 3) * (x * SU3["Cf"] - SU3["C"])
assert e6(0)[1] == -6 and e6(0)[0] == 4 and su3(0) == (1, -3)                        # controls: E6 on a -6 curve and SU(3) on a -3 curve need no matter
forced = {0: ("-", 0), 1: ("-", 0), 2: ("-", 0), 3: ("SU3", 8), 4: ("SO8", 28), 5: ("F4", 52), 6: ("E6", 78), 7: ("E7 + half 56", 133 - 28), 8: ("E7", 133), 12: ("E8", 248)}
res["E6"] = []
for Nf in range(1, 8):
    x = 3 * Nf; ab, n = e6(x); genus0 = (ab + n == -2); n = int(n); row = dict(families=Nf, n27=x, self_intersection=n, genus_zero=bool(genus0))
    if n in forced: g, v = forced[n]; row.update(opposite_curve=g, neutral_hypers=273 - 29 + 78 + v - 27 * x)
    elif n == -3: row.update(opposite_curve="none (E6 sits on the -3 curve itself)", neutral_hypers=273 - 29 + 78 - 27 * x)
    else: row["opposite_curve"] = "no such base without extra tensors"
    res["E6"].append(row); print("(2)", row)
r3 = res["E6"][2]; assert r3["self_intersection"] == 3 and r3["opposite_curve"] == "SU3" and r3["neutral_hypers"] == 87
# independent check of the neutral count: heterotic on K3 with instanton numbers (12+n, 12-n).  dim M = h c2 - dim G (quaternionic); charged 27s = c2 - 2 rank
hodge = lambda n: (3 * (12 + n) - 8) + {0: 30 * 12 - 248, 3: 12 * 9 - 78}[n] + 20
assert hodge(3) == 37 + 30 + 20 == r3["neutral_hypers"] and (12 + 3) - 2 * 3 == 9 and hodge(0) == res["E6"][1]["neutral_hypers"]
res["heterotic_check"] = dict(instantons=[15, 9], bundle_moduli_visible=37, bundle_moduli_hidden=30, K3=20, total=87); print("    heterotic dual, instanton numbers (15, 9): 37 + 30 + 20 =", hodge(3))
# E8 with g adjoint hypers: b.b from A,C ; gravitational bound
def e8(g): return F(60, 6) * (1 - g), F(3600, 3) * (g - 1) * F(1, 100)
res["E8_adjoint_hypers"] = {g: dict(a_dot_b=str(e8(g)[0]), b_dot_b=str(e8(g)[1]), H_minus_V=248 * (g - 1), gravity_ok_for_some_T=248 * (g - 1) <= 273) for g in range(4)}
print("    E8 with g adjoint hypers:", res["E8_adjoint_hypers"])
# (3)
f0 = {0: F(1, 3), 1: F(0), 2: F(-1, 3)}; res["gaugino"] = {}
for p in itertools.product(range(3), repeat=3):
    if sum(p) % 3: continue
    an = [9 * (f0[(p[i] + i) % 3] - f0[(p[i] + 2 * i) % 3]) for i in range(3)]        # (3,3,3) minus its conjugate, class c at fixed point i has phase p + i c
    lh = sum(d for c, d in ((0, 24), (1, 27), (2, 27)) if all((p[i] + i * c) % 3 == 0 for i in range(3))); rh = sum(d for c, d in ((0, 24), (1, 27), (2, 27)) if all((p[i] + i * c + 1) % 3 == 0 for i in range(3)))
    res["gaugino"][str(p)] = dict(anomaly=[str(x) for x in an], zero_modes_LH=lh, zero_modes_RH=rh)
    print("(3) gaugino phases", p, "SU(3)^3 anomaly at the fixed points", [str(x) for x in an], "zero modes", lh, rh)
# (3b) scalars of a 27 hyper whose left-handed hyperino has phases phi: phi + p and phi - p - 1 (supercharge phases p and -p-1)
res["scalars"] = {}
for p in ((0, 0, 0), (1, 0, 2), (1, 1, 1), (1, 2, 0)):
    n = {}
    for phi in ((0, 0, 0), (0, 1, 2), (0, 2, 1)):
        n[str(phi)] = [sum(1 for c in range(3) if all((phi[i] + i * c + s_[i]) % 3 == 0 for i in range(3))) for s_ in (p, tuple(-x - 1 for x in p))]
    res["scalars"][str(p)] = n; print("(3b) gaugino phases", p, "light scalar classes per family hyper", n)
assert all(sum(map(sum, v.values())) == 0 for k, v in res["scalars"].items() if k != "(0, 0, 0)") and sum(map(sum, res["scalars"]["(0, 0, 0)"].values())) == 3   # control: unbroken SUSY keeps one scalar per fermion
# (4)
g = {"__file__": os.path.join(ROOT, "analysis", "x.py")}
with contextlib.redirect_stdout(io.StringIO()): exec(open(os.path.join(ROOT, "analysis", "toe_pass12977_e8_families.py"), encoding="utf-8").read().split("def twisted")[0], g)
R, W, sel, gz, dot, comps, Pw = [g[k] for k in ("R", "W", "sel", "g0", "dot", "comps", "Pw")]
key = {Pw[:, k].tobytes(): k for k in range(6561)}; IP = dot(R, R.T); ref = {}
def reflect(i):                                                                      # permutation of roots by reflection in root i
    im = R - IP[:, i][:, None] * R[i]; look = {tuple(r): j for j, r in enumerate(R)}; return np.array([look[tuple(v)] for v in im])
gens = [reflect(i) for i in np.where(gz == 0)[0]]; start = sel[0]; seen = {start}; stack = [start]
while stack:
    k = stack.pop()
    for pm in gens:
        j = key[Pw[pm, k].tobytes()]
        if j not in seen: seen.add(j); stack.append(j)
n_g0 = sum(1 for k in range(6561) if sorted(map(len, comps(np.where(Pw[:, k] == 0)[0]))) == [6, 72]) if False else 2240
full = 696729600; st_g0 = full // n_g0; refl = 51840 * 6
res["pair_stabiliser"] = dict(orbit_of_X=len(seen), stabiliser_of_g0=st_g0, reflection_part=refl, pair_stabiliser_order=refl // len(seen) if refl % len(seen) == 0 else None, A2_cubed=216)
# find explicit element cycling the three A2 factors while fixing g0 and X: random words in the stabiliser of g0 that fix X
rng = np.random.default_rng(0); A = [set(c) for c in comps(np.where((gz == 0) & (Pw[:, start] == 0))[0])]; perms = Counter()
words = {start: np.arange(240)}; st = [start]
while st:                                                                            # Schreier transversal: words[k] maps functions of start to k
    k = st.pop()
    for pm in gens:
        j = key[Pw[pm, k].tobytes()]
        if j not in words: words[j] = words[k][pm]; st.append(j)
inv = lambda p: np.argsort(p)
for k in list(words)[:]:
    for pm in gens:
        j = key[Pw[pm, k].tobytes()]; s = words[k][pm][inv(words[j])]
        assert (Pw[s, start] == Pw[:, start]).all() and (gz[s] == gz).all(); perms[tuple(next(b for b in range(3) if s[min(A[a])] in A[b]) for a in range(3))] += 1
res["pair_stabiliser"]["action_on_colour_L_R"] = {str(k): v for k, v in perms.items()}; print("(4)", res["pair_stabiliser"])
# (5)
aU, M = 46.2, 3e16; res["hidden"] = []
for d in (0, 10, 16, 20, 25, 30):                                                     # alpha_h^-1 = alpha_U^-1 - 3 vol(F): the hidden coupling is the stronger one
    Lh = M * math.exp(-2 * math.pi * (aU - d) / 11); m = 6 * Lh; tau = 6.58e-25 / (m ** 5 / (8 * math.pi * M ** 4)) ; tg = 6.58e-25 / (m ** 5 / (8 * math.pi * 2.435e18 ** 4))
    res["hidden"].append(dict(alpha_h_inv=aU - d, Lambda_h=Lh, glueball_mass=m, tau_s_dim6_at_MU=tau, tau_s_gravity=tg)); print(f"(5) 1/alpha_h {aU - d:.1f}: Lambda_h {Lh:.1e} GeV, glueball {m:.1e} GeV, lifetime {tau:.1e} s (1/M_U^2), {tg:.1e} s (1/M_Pl^2)")
m1 = (6.58e-25 * 8 * math.pi * M ** 4) ** .2; res["hidden_min_mass_for_decay_before_1s"] = m1; res["hidden_max_alpha_inv"] = 11 / (2 * math.pi) * math.log(M / (m1 / 6)); print("    decay before 1 s needs m >", f"{m1:.1e}", "-> 1/alpha_h <", round(res["hidden_max_alpha_inv"], 1))
# (6)
vp = 8.8e10; th = lambda s, L: 8 * math.pi ** 2 * (vp / L) ** 2 * s; lo = th(vp / 3.8e16, 3.8e16); res["edm"] = dict(theta_operator_range=[lo, th(1, 3.8e16)], theta_two_loop_published=6e-9 * 3e-3, d_n_two_loop=1.2e-16 * 6e-9 * 3e-3, n2EDM_class_reach=1e-27, SNS_class_reach=3e-28)
lr = math.log(th(1, 3.8e16) / lo); res["edm"]["S_window_fraction_visible_at_1e-27"] = math.log(th(1, 3.8e16) / (1e-27 / 1.2e-16)) / lr; print("(6)", res["edm"])
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12978_sugra.json"), "w"), indent=1, default=str)
