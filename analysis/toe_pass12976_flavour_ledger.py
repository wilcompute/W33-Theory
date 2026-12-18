"""Pass 12976, part 4: flavour under Higgs Parity, and a separate Higgs Parity evidence row.
Flavour: parity forces Y_u, Y_d hermitian, Y_f = x_f M_f^-1 x_f^dagger (heavy X integrated out).  Same 7 observables, 0.5 dex windows, log-normal(0.5) x phase
coefficients as Passes 12945-12953 (textbook Froggatt-Nielsen control P ~ 0.20, rerun here).  Best charges are chosen on one sample and scored on a fresh one.
Ledger: same conventions as toe_ledger.py (W = 15 GeV, dark matter density against 1/0.3, trials 1/8); NOT merged into the A : B' ledger."""
import itertools, json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
T = np.array([1 / 290, 1 / 600, 1 / 50, 1 / 20, .225, .042, .0037])
def obs(Yu, Yd):
    Uu, su, _ = np.linalg.svd(Yu); Ud, sd, _ = np.linalg.svd(Yd); V = np.abs(np.einsum("nji,njk->nik", Uu.conj(), Ud))
    return np.stack([su[:, 1] / su[:, 0], su[:, 2] / su[:, 1], sd[:, 1] / sd[:, 0], sd[:, 2] / sd[:, 1], V[:, 2, 1], V[:, 1, 0], V[:, 2, 0]], -1)
ok = lambda o: np.all(np.abs(np.log10(np.maximum(o, 1e-30) / T)) < .5, axis=-1)
def sample(seed, n):
    r = np.random.default_rng(seed); c = lambda: np.exp(r.normal(0, .5, (n, 3, 3))) * np.exp(1j * r.uniform(0, 2 * np.pi, (n, 3, 3)))
    sg = lambda: r.choice([-1., 1.], (n, 3)) * np.exp(r.normal(0, .5, (n, 3))); return c(), c(), sg(), sg()
e = .2; pw = lambda q: e ** np.array(q, float)
def fn(S, Q, U, D): return S[0] * (pw(Q)[:, None] * pw(U)), S[1] * (pw(Q)[:, None] * pw(D))
def par(S, Q, p, d):     # hermitian: x = eps^Q_i c_ia ; 1/M_a = eps^p_a (signs allowed)
    f = lambda c, s, k: np.einsum("nia,na,nja->nij", c * pw(Q)[None, :, None], s * pw(k), (c * pw(Q)[None, :, None]).conj()); return f(S[0], S[2], p), f(S[1], S[3], d)
desc = lambda m: [t for t in itertools.product(range(m + 1), repeat=3) if t[0] >= t[1] >= t[2] == 0]
small, big = sample(1, 5000), sample(2, 100000)
def best(fam, combos):
    top = sorted(((ok(obs(*fam(small, *c))).mean(), c) for c in combos), reverse=True)[:25]
    mid = sample(3, 30000); c = max((ok(obs(*fam(mid, *c))).mean(), c) for _, c in top)[1]; return float(ok(obs(*fam(big, *c))).mean()), c
Z = (0, 0, 0)
for lab, fam, combos in (("textbook FN (Q,U,D free)", fn, [(q, u, d) for q in desc(4) for u in desc(5) for d in desc(3)]),
                         ("parity, heavy masses only (x anarchic)", par, [(Z, p, d) for p in desc(7) for d in desc(5)]),
                         ("parity, family charges only", par, [(q, Z, Z) for q in desc(5)]),
                         ("parity, family charges + heavy masses", par, [(q, p, d) for q in desc(4) for p in desc(4) for d in desc(3)])):
    P, c = best(fam, combos); o = np.median(obs(*fam(big, *c)), axis=0); res[lab] = dict(P=P, charges=c, n_choices=len(combos), median_over_target=(o / T).round(2).tolist()); print(f"{lab}: P = {P:.4f} at {c} (of {len(combos)}); median/target {(o / T).round(2).tolist()}", flush=True)
# ---- ledger row
th = json.load(open(os.path.join(ROOT, "data", "toe_pass12976_threshold.json"))); W, S0 = 15., th["budget"]["sigma"]; led = {}
g = lambda m: W * math.exp(-.5 * ((172.60 - m) / math.hypot(S0, .27)) ** 2) / math.hypot(S0, .27) / math.sqrt(2 * math.pi)
led["m_t: unification predicts it (range over the top's heavy partner)"] = [min(g(172.12), g(172.90)), max(g(172.63), g(172.58))]
# N1 freeze-in (2007.12711 eq 4.7): Omega/Omega_DM = (M1/150 keV)(1e10/vR)^4 (T/1e7)^3 ; ln Omega flat with width 3 ln(T range) + ln(M1 range)
# -> density at Omega = 0.26, times the reference 0.3
wid = 3 * math.log(5e10 / 1e-2) + math.log(300 / 2); dm = .3 / (.26 * wid); Tneed = lambda M, v: 1e7 * (150 / M * (v / 1e10) ** 4) ** (1 / 3)
led["dark matter: N1 freeze-in, T_RH log-uniform"] = [dm, dm]; res["T_RH_needed_GeV"] = {f"M1={M} keV, v'={v:.0e}": Tneed(M, v) for M in (10, 150) for v in (5e10, 9e10)}
led["trials (v' ~ mu0 mechanism chosen after the fact, as for A)"] = [1 / 8, 1 / 8]
L = json.load(open(os.path.join(ROOT, "data", "toe_ledger.json"))); Af = {f["name"]: f["value"] for f in L["A"]["factors"]}
bg = next(v for k, v in Af.items() if k.startswith("baryogenesis")); led["leptogenesis density (A's thermal value taken over; not recomputed)"] = [bg, bg] if not isinstance(bg, list) else bg
no = next(v for k, v in Af.items() if k.startswith("neutrino ordering")); led["neutrino ordering (either allowed: 1)"] = [1, 1]
lo = math.prod(v[0] for v in led.values()); hi = math.prod(v[1] for v in led.values()); res["ledger"] = dict(factors=led, evidence=[lo, hi], A=L["A"]["evidence"], Bprime=L["B'"]["evidence"])
res["M1_over_neutrino"] = dict(m1_light_eV={f"{M} keV": M * 1e3 * (174 / 9e10) ** 2 for M in (10, 150)}, M2_needed_GeV=.05e-9 * (9e10 / 174) ** 2)
print(json.dumps({k: res[k] for k in ("ledger", "T_RH_needed_GeV", "M1_over_neutrino")}, indent=1)); json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12976_flavour_ledger.json"), "w"), indent=1, default=float)
