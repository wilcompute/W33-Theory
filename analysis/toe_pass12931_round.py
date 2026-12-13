"""Pass 12931 (Claude track): follow-ups to the scale-invariance tests (Pass 12930).
 (1) "Living beyond the edge" (Bezrukov-Rubio-Shaposhnikov 1412.3811): Higgs(-dilaton) inflation with a metastable vacuum needs a threshold jump
     delta lambda at mu ~ M_P/sqrt(xi) taking lambda(M_P/sqrt xi) < 0 to lambda_+ > 0, with xi ~ 47000 sqrt(lambda_+) (A_s, N ~ 60).
     Size of the jump vs a one-loop threshold 1/(16 pi^2).
 (2) Scale-invariant plateau inflation with a non-Higgs inflaton (S-dilaton): n_s = 1 - 2/N, r = 12/N^2 at N ~ 55-57 (hot reheating).
 (3) Metastability selection as a top-mass prediction: stability boundary and lifetime boundary from the flat-space bounce
     S = 8 pi^2/(3 |lambda_min|), log10 p = 4 log10(mu_b T_U) - S/ln10 (Isidori-Ridolfi-Strumia normalisation, no gravity).
 (4) Vacuum lifetime under prescriptions I vs II: the prescriptions differ in the CW logs by ln Omega^2 = xi h^2/M_P^2, so delta lambda_eff ~
     beta_lambda(mu_b) xi mu_b^2/M_P^2, and delta S = S |delta lambda/lambda|.
usage: py -3 analysis/toe_pass12931_round.py   (~2 min)"""
import io, contextlib, json, math, os
import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
src = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read().split("# ======================================================================= (1)")[0]
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G3)
run, beta_sm = G3["G85"]["run"], G3["G85"]["beta_sm"]
MP = 2.435e18; TU = 13.8e9 * 3.156e7 / 6.582e-25  # GeV^-1

def lam_at(Mt, mu, a_s=0.1180):
    sol, Mt0 = run(Mt, a3=a_s); return float(sol.sol(min(math.log(mu / Mt0), sol.t[-1]))[4])

def lam_min(Mt, a_s=0.1180):
    sol, Mt0 = run(Mt, a3=a_s)
    ts = np.linspace(math.log(1e9 / Mt0), sol.t[-1], 400)
    ys = sol.sol(ts); i = int(np.argmin(ys[4]))
    gY, g2, g3, yt, lam = ys[:5, i]
    return float(lam), Mt0 * math.exp(ts[i]), float(beta_sm(gY, g2, g3, yt, lam)[4])

# ---- (1)
edge = {}
for Mt in (172.56, 172.80):
    for lp in (1e-4, 1e-3, 1e-2):
        xi = 47000 * math.sqrt(lp); mu = MP / math.sqrt(xi); l = lam_at(Mt, mu)
        d = lp - l
        edge[f"Mt {Mt}, lambda_+ {lp:g}"] = dict(xi=xi, mu=mu, lam_below=l, jump=d, jump_over_loop=d * 16 * math.pi ** 2)
        print(f"(1) M_t {Mt}, lambda_+ = {lp:g}: xi = {xi:.0f}, lambda(M_P/sqrt xi) = {l:+.4f}; jump {d:.4f} = {d * 16 * math.pi ** 2:.2f} x 1/(16 pi^2)")
res["beyond_the_edge"] = edge

# ---- (2)
si = {}
for N in (55, 57):
    ns, r = 1 - 2 / N, 12 / N ** 2
    si[str(N)] = dict(n_s=ns, r=r, pull_SPA=(ns - 0.9679) / 0.0033, pull_SPA_DESI=(ns - 0.9726) / 0.0028)
    print(f"(2) scale-invariant plateau, N = {N}: n_s = {ns:.4f} ({(ns - 0.9679) / 0.0033:+.1f} / {(ns - 0.9726) / 0.0028:+.1f} sigma), r = {r:.4f}")
res["si_plateau"] = si

# ---- (3)/(4)
def bounce(Mt):
    l, mub, b = lam_min(Mt)
    if l >= 0:
        return None
    S = 8 * math.pi ** 2 / (3 * abs(l))
    return dict(lam_min=l, mu_b=mub, beta=b, S=S, log10p=4 * math.log10(mub * TU) - S / math.log(10))
rows = {}
for Mt in (171.5, 172.56, 172.80, 175.0, 177.0, 178.0):
    rows[str(Mt)] = bounce(Mt)
    b = rows[str(Mt)]
    print(f"(3) M_t {Mt}: lambda_min {b['lam_min']:+.4f} at {b['mu_b']:.1e}, S = {b['S']:.0f}, log10 P(decay in past light cone) = {b['log10p']:.0f}")
M_stab = brentq(lambda m: lam_min(m)[0] + 1e-9, 170.0, 172.5, xtol=1e-3)
M_life = brentq(lambda m: bounce(m)["log10p"], 175.0, 182.0, xtol=1e-2)
gap = 172.80 - M_stab
res["selection"] = dict(M_stability=M_stab, M_lifetime=M_life, P_within_gap_uniform=gap / (M_life - M_stab),
                        P_within_gap_flat_pm15=gap / 30.0)
print(f"(3) stability boundary {M_stab:.2f}, lifetime boundary {M_life:.2f} GeV: metastability-selected M_t uniform there; "
      f"P(M_t within {gap:.2f} of the stability edge) = {gap / (M_life - M_stab):.2f} (vs {gap / 30:.2f} with no selection)")
pres = {}
for Mt in (172.56, 172.80):
    b = rows[str(Mt)]
    dl = abs(b["beta"]) * (1 / 6) * b["mu_b"] ** 2 / MP ** 2 + 1e-4 * (1 / 6) * b["mu_b"] ** 2 / MP ** 2  # beta at the minimum ~ 0: add a 1e-4 floor
    dS = b["S"] * dl / abs(b["lam_min"])
    pres[str(Mt)] = dict(delta_lambda=dl, delta_S=dS)
    print(f"(4) M_t {Mt}: prescription I vs II shifts lambda_eff by <= {dl:.1e}, the bounce action by <= {dS:.3f} (S = {b['S']:.0f})")
res["bounce"] = rows; res["prescription_lifetime"] = pres
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12931_round.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12931_round.json")
