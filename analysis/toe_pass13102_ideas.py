"""Pass 13102.  (a) Newton's constant: homogeneous F-theory estimate M_KK = alpha M_P / sqrt(4 pi) against the unification scale of the flavour model.
(b) delta from volume scaling.  (c) charges for which one driving field X (S1 S3 - c S2^2) is the only relevant coupling.  (d) chance of delta = simple power of epsilon."""
import itertools, json, math, os
import numpy as np
import toe_pass13098_run as C
MP = 2.435e18
def gravity():
    """1/alpha = M*^4 V_S, M_P^2 = 4 pi M*^8 V_B (reduced), V_S = R^4, V_B = R^6 or with 2 pi R.  Exact one-loop matching for M_X, M_LQ with singlet partners"""
    X, LQ, g = np.array([26 / 3, 6, 4]), np.array([8 / 3, 0, 1]), np.array([5 / 3, 1, 1]); o = []
    for mu in (1e16, 3e16):
        k = 12 * math.pi; q = np.linalg.solve(np.c_[g, -21 * X / k, -21 * LQ / k], np.array(C.inv(mu)) + (X + LQ) / k); a, MX = q[0], mu * math.exp(-q[1]); Ms = MP * a**-.75 / math.sqrt(4 * math.pi); kk = Ms * a**-.25; o.append(dict(mu=mu, alpha_inv=a, M_X=MX, M_star=Ms, M_KK_R=kk, M_KK_2piR=2 * math.pi * kk, G_ratio=(MX / kk)**2, tau_p=2e35 * (kk / 6.7e15)**4 * (a / 45)**2))
    return o
def charges(N, eps=2e-3, s1=.05):
    """S_i charges q, q+1, q+2 under Z_N; driving field X has charge -(2q+2).  Terms X S^n / M^(n-2) must be smaller than S1 S3 by a factor 0.01"""
    good = []
    for q in range(N):
        t = (2 * q + 2) % N; ok = t != 0
        for n in (1, 2, 3, 4, 5):
            for m in itertools.combinations_with_replacement(range(3), n):
                if (n * q + sum(m)) % N == t and m not in ((0, 2), (1, 1)): ok &= s1**(n - 2) * eps**(sum(m) - 2) < .01
        if ok: good.append(q)
    return good
def chance(lo, hi, qmax):
    f = sorted({a / b for b in range(1, qmax + 1) for a in range(1, 2 * b + 1)}); u = np.linspace(.25, 1.25, 20001); w = (hi - lo) / 2; return float(np.mean([min(abs(v - x) for x in f) < w for v in u]))
if __name__ == "__main__":
    o = dict(gravity=gravity(), delta=dict(alpha14=[(1 / a)**.25 / math.sqrt(4 * math.pi) for a in (42, 46)], yukawa=[(1 / a)**.75 for a in (42, 46)]), charges={N: charges(N) for N in range(3, 13)})
    L = [-math.log(d) / 6.26 for d in (.019, .014)]; o["power"] = dict(range=L, chance={q: chance(*L, q) for q in (2, 3, 4)})
    for k, v in o.items(): print(k, v)
    json.dump(o, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "toe_pass13102_ideas.json"), "w"), indent=1)
