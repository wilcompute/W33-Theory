"""Pass 13053.  A radiative origin of the S hierarchy?  Hypothesis: each lighter up-type partner mass arises from the heavier one at one
more loop, S_{n+1} = f alpha(mu_n)/(4 pi) S_n, so the log steps are ln(4 pi / (f alpha(mu_n))).  Couplings run as in the fit
(independent.py: g3 = 0.6052, g2 = 0.55157, gY at v' = 1e12 GeV; b3 = 7, b2 = 19/6, bY = -41/6 in GUT normalisation conventions there).
Fitted S = (1.7508e17, 3.3188e14, 7.4819e11) GeV: steps 6.268, 6.096; kappa = 0.9726.
Fair null: couplings {alpha3, alpha2, alpha1(GUT-normalised)} x prefactors f in {1/2, 1, 4/3 (C_F), 2, 3, 4} x scale choice {upper partner,
lower partner, geometric mean} = 54 variants.  A variant passes if both steps lie within 0.05 of the fit and kappa within 0.007."""
import json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
S = [1.750824516953857e17, 3.318823020206081e14, 7.481908365706501e11]
st = [math.log(S[0] / S[1]), math.log(S[1] / S[2])]; kap = st[1] / st[0]
O["fit_steps"] = dict(steps=st, kappa=kap)
print(f"fitted steps {st[0]:.4f}, {st[1]:.4f}; kappa {kap:.4f}")
g3, g2, gY = .6052, .55157, .534498 * math.sqrt(.6); VP = 1e12
def inv_alpha(name, mu):
    s = math.log(mu / VP) / (8 * math.pi ** 2)
    if name == "a3": inv = 1 / g3 ** 2 + 7 * s
    elif name == "a2": inv = 1 / g2 ** 2 + 19 / 6 * s
    else: inv = 1 / gY ** 2 - 41 / 6 * s * (3 / 5) * 0 - 41 / 10 * s    # alpha1 (GUT normalised), b1 = -41/10
    return 4 * math.pi * inv
scales = {"upper": [S[0], S[1]], "lower": [S[1], S[2]], "geometric": [math.sqrt(S[0] * S[1]), math.sqrt(S[1] * S[2])]}
rows = []; passing = []
for cname in ("a3", "a2", "a1"):
    for f in (0.5, 1.0, 4 / 3, 2.0, 3.0, 4.0):
        for sname, mus in scales.items():
            pred = [math.log(4 * math.pi * inv_alpha(cname, mu) / f) for mu in mus]
            k = pred[1] / pred[0]
            ok = abs(pred[0] - st[0]) < 0.05 and abs(pred[1] - st[1]) < 0.05 and abs(k - kap) < 0.007
            rows.append(dict(coupling=cname, f=f, scale=sname, steps=pred, kappa=k, passes=ok))
            if ok: passing.append(rows[-1])
O["variants"] = rows; O["passing"] = passing
print(f"variants passing: {len(passing)} of {len(rows)}")
for r in rows:
    if r["coupling"] == "a3" and r["f"] in (1.0, 4 / 3):
        print(f"  {r['coupling']} f={r['f']:.3f} {r['scale']:9s}: steps {r['steps'][0]:.3f}, {r['steps'][1]:.3f}; kappa {r['kappa']:.4f} {'PASS' if r['passes'] else ''}")
for r in passing: print("  PASS:", r["coupling"], round(r["f"], 3), r["scale"], np.round(r["steps"], 3), round(r["kappa"], 4))
# how special is kappa alone: fraction of variants with kappa in band
O["kappa_only_rate"] = float(np.mean([abs(r["kappa"] - kap) < 0.007 for r in rows]))
print(f"fraction of variants with kappa in band (ignoring absolute steps): {O['kappa_only_rate']:.3f}")
# alpha values used
O["alpha3_inv"] = {f"{mu:.2e}": inv_alpha("a3", mu) for mu in scales["geometric"] + scales["upper"] + scales["lower"]}
print("1/alpha3:", {k: round(v, 2) for k, v in O["alpha3_inv"].items()})
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13053.json"), "w"), indent=1, default=str)
