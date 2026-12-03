r"""Pass 12788 (5, 2, 4): three checks.
(A) Pati-Salam vs left-right chain: in Pati-Salam, colour is unified with lepton number into SU(4) (lepton = 4th colour).  Can an SU(4)
order-3 holonomy diag(omega^k1, ..., omega^k4), sum k = 0 mod 3, acting on quarks (colour i) and leptons (4th colour), with conjugates for
antifields, filter the hopping class the way the SU(3) colour holonomy does?  Best leading |C_J| over all such holonomies, balanced code.
(B) Quartic-zero portal-sign theorem, two-field reduction: V = lambda_1 x^2 + rho_1 y^2 + alpha_1 x y (x = |Phi|^2, y = |Delta_R|^2) with
tree matching lambda_1 = lambda_SM(v_R) + alpha_1^2 / (4 rho_1).  Copositivity iff alpha_1 > -2 sqrt(lambda_1 rho_1).  Check numerically:
for lambda_SM(v_R) < 0 (v_R above mu_0), alpha_1 < 0 is never copositive; alpha_1 > 0 always is (with lambda_1 > 0).
(C) Z2 strings at v_R: Delta_R carries B-L = 2, so (-1)^{3(B-L)} (matter parity) survives; G mu ~ (v_R / M_Pl)^2.
usage: py -3 analysis/explore_pass12788_chain.py"""
import json, os, io, contextlib, itertools, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
out = {}
src = open(os.path.join(HERE, "explore_pass12779_families.py"), encoding="utf-8").read().split("out = {}")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12779_families.py"), "__name__": "f"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
nullspace_mod, rowspace, GX, r, c, amp, q, names = (G[k] for k in ("nullspace_mod", "rowspace", "GX", "r", "c", "amp", "q", "names"))
SA = np.vstack([GX, r]) % 3; SB = nullspace_mod(np.vstack([SA, c]) % 3, 3) % 3
KA = nullspace_mod(SA, 3) % 3; KB = nullspace_mod(SB, 3) % 3
RA = {tuple(x) for x in rowspace(SA)}; RB = {tuple(x) for x in rowspace(SB)}
lA = [v for v in rowspace(KA) if v.any() and tuple(v) not in RB]; lB = [v for v in rowspace(KB) if v.any() and tuple(v) not in RA]
vA = next(v for v in lA if (v != 0).sum() == 3); vB = next(v for v in lB if (v != 0).sum() == 3 and int(vA @ v) % 3 == 1)
cA = [v for v in lA if (v != 0).sum() == 3 and int(vB @ v) % 3 == 1]
a = np.array([float(amp(v, SA, scale=2)) for v in cA])
# colour index of each site: from colour Cartans (q[:, 2:]); identify the three colour states of quarks; leptons = 4th colour
colvec = [tuple(np.round(q[i, 2:], 6)) for i in range(15)]
quark_cols = sorted({cv for i, cv in enumerate(colvec) if names[i] in ("Q",)})
def col_index(i):
    n = names[i]
    if n in ("L", "e^c"): return 3, (1 if n == "L" else -1)          # lepton: 4th colour; e^c is an antifield
    cv = colvec[i]
    if cv in quark_cols: return quark_cols.index(cv), 1                 # quark (Q) colours
    neg = tuple(-x for x in cv)
    return quark_cols.index(neg), -1                                    # u^c, d^c are anticolour
sig = np.array([np.where(v == 1, 1, np.where(v == 2, -1, 0)) for v in cA])
W3 = np.exp(2j * np.pi / 3)
def CJ_holonomy(ks, nc):
    tot = 0
    for v, s in zip(a, sig):
        ph = 0
        for i in range(15):
            if s[i] == 0: continue
            ci, chir = col_index(i)
            if ci >= nc: continue                                       # SU(3) holonomy does not act on leptons
            ph += s[i] * chir * ks[ci]
        tot += v * W3 ** (ph % 3)
    return abs(tot)
su3 = min((CJ_holonomy(ks, 3), ks) for ks in itertools.product(range(3), repeat=3) if sum(ks) % 3 == 0)
su4 = min((CJ_holonomy(ks, 4), ks) for ks in itertools.product(range(3), repeat=4) if sum(ks) % 3 == 0)
out["chain"] = dict(C_nophase=float(a.sum()), best_SU3_colour_holonomy=float(su3[0]), best_SU4_PS_holonomy=float(su4[0]),
                    SU3_exponents=list(su3[1]), SU4_exponents=list(su4[1]))
print(f"(A) balanced code: C_J {a.sum():.4f}; best SU(3)_c holonomy {su3[0]:.4f} {su3[1]}; best SU(4)_PS holonomy {su4[0]:.4f} {su4[1]}", flush=True)
# (B)
rng = np.random.default_rng(1); viol = 0; ok = 0; n = 0
for _ in range(200000):
    rho = rng.uniform(0.01, 1.0); lamSM = rng.uniform(-0.01, 0.0); al = rng.uniform(-1, 1)
    lam1 = lamSM + al * al / (4 * rho)
    if lam1 <= 0: continue
    cop = al > -2 * math.sqrt(lam1 * rho); n += 1
    if al < 0 and cop: viol += 1
    if al > 0 and cop: ok += 1
out["portal_sign"] = dict(samples=n, negative_portal_copositive_when_lamSM_negative=viol, positive_portal_copositive=ok)
print(f"(B) lambda_SM(v_R) < 0: negative-portal copositive cases {viol} of {n}; positive-portal copositive {ok}", flush=True)
# (C)
MPl = 1.22e19
for vR in (1.3e10, 2.75e10):
    out.setdefault("strings", []).append(dict(v_R=vR, G_mu=(vR / MPl) ** 2))
    print(f"(C) v_R = {vR:.2e}: G mu ~ {(vR/MPl)**2:.1e}", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12788_chain.json"), "w"), indent=1)
