"""Pass 13190 D: the electric strength in the world of 13189 (one E8, family turn .4).  what moves it?  (1) two loop running of the known particles; (2) ratio l and height h: light quark masses scale with the contact, h^2;  (3) the same for the older world with five sets of carrier type.
 all towers counted; M = mass of the lightest turned carrier."""
import json
import numpy as np
from scipy.integrate import solve_ivp
import toe_pass13186_full as F
import toe_pass13186_shift as S
import toe_pass13189_label as B
import toe_pass13182_unify as U
b2 = np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12], [11 / 10, 9 / 2, -26]]); yt = np.array([17 / 10, 3 / 2, 2.])
def up(L):                                                                # inverse strengths of the known particles at ln scale L, one and two loops (top coupling run at one loop)
    def f(x, y): a = 1 / y[:3]; t = y[3]; g = 4 * np.pi * a; return np.r_[-(U.B + b2 @ a / 4 / np.pi - yt * t / 16 / np.pi ** 2) / 2 / np.pi, t / 8 / np.pi ** 2 * (4.5 * t - 17 / 20 * g[0] - 9 / 4 * g[1] - 8 * g[2])]
    o = solve_ivp(f, (np.log(U.MZ), L), np.r_[U.A, .94 ** 2], rtol=1e-8, atol=1e-10); return o.y[:3, -1], U.A - U.B / 2 / np.pi * (L - np.log(U.MZ))
lg = lambda p: -np.log(2 * np.sin(np.pi * np.maximum(abs(p - np.round(p)), 1e-12)))
def world(w, M, scale, loops):                                            # scale: factor on the small phases of the light nine (contact ~ h^2)
    t = np.array(w["t"]); both = (abs(np.exp(1j * F.ROOT @ t) - 1) < .05) & B.HH; f, r = B.index(both); p = F.W27 @ t / 2 / np.pi; pr = F.ROOT @ t / 2 / np.pi; pr = abs(pr - np.round(pr)); iR = M / pr[pr > .05].min(); v = up(np.log(iR / 2 / np.pi))[0 if loops == 2 else 1].copy(); out = {}
    for x in w["X"]:
        q = p + x; q = abs(q - np.round(q)); L = q < .03; q = np.where(L, q * scale, q); v -= 16 / 3 / 2 / np.pi * (lg(q)[:, None] * f).sum(0)
        if L.any(): out = dict(Q=float(q[L & ~B.tt].mean() * iR), D=float(q[L & B.tt].mean() * iR))
    k = pr > .05; return v - (4 / 3 - 3.5) / 2 / np.pi * (lg(pr[k])[:, None] * r[k]).sum(0), out
def old(a, M, l, h, loops):
    iR = 3 * M; m = 4 * np.pi / 33.7 * 2 * np.pi * h ** 2 * 9 / 7 / iR ** 2; q, d, _ = S.phases(a, 16, 1, m, l); ph = S.PH / 3.; ph[S.TQ] = abs(q).mean(); ph[S.TD] = abs(d).mean(); un = abs(np.exp(1j * F.ROOT @ S.T0) - 1) < .05; f, _ = B.index(un & B.HH); return up(np.log(iR / 2 / np.pi))[0 if loops == 2 else 1] - 16 / 3 / 2 / np.pi * (lg(ph)[:, None] * f).sum(0)
if __name__ == "__main__":
    w = [z for z in json.load(open("../data/toe_pass13189_orbit.json")) if z["x"] == .4 and z["cost"] == .0045][0]; w = dict(t=w["best"][0]["t"], X=[.4, -.4, 0.]); a, b = up(np.log(1e17)); o = dict(two_loop_shift=(a - b).tolist(), scan=[], old=[]); print("two loop minus one loop at 1e17", np.round(a - b, 2))
    for M in (3e16, 6e16, 1.04e17, 2e17):
        for h in (1e15, 2e15, 3e15, 4e15, 6e15, 8e15, 1.2e16, 2e16):
            ir = 1 / .207 * M; m = 4 * np.pi / 36 * 2 * np.pi * h ** 2 * 9 / 7 / ir ** 2
            for L in (1, 2): v, q = world(w, M, m / .0045, L); o["scan"].append(dict(M=M, h=h, loops=L, miss=float(np.ptp(v)), inverse=v.tolist(), **q))
    for L in (1, 2): g = sorted([z for z in o["scan"] if z["loops"] == L], key=lambda z: z["miss"])[:3]; [print(L, "loops M %.1e h %.1e miss %.2f Q %.1e" % (z["M"], z["h"], z["miss"], z["Q"]), np.round(z["inverse"], 1)) for z in g]
    for A in (20, 24):
        for L in (1, 2): T = [(float(np.ptp(old(A, M, l, 1.2e16, L))), float(l), M) for M in (6e16, 1.04e17) for l in np.linspace(.9, 2.2, 66)]; ok = {M: [round(t[1], 2) for t in T if t[2] == M and t[0] < .5] for M in (6e16, 1.04e17)}; o["old"].append(dict(a=A, loops=L, windows={str(k): [min(v), max(v)] if v else None for k, v in ok.items()})); print("older", A, "loops", L, o["old"][-1]["windows"])
    json.dump(o, open("../data/toe_pass13190_strength.json", "w"), indent=1)
