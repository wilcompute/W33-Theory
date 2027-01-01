"""Pass 13192 A: the loop mass of the partners of our twelve carriers.  exact argument, checked here on the actual numbers.
 spin 1/2 of E8 in ten dimensions = four kinds (two with spin +1/2, two with -1/2 in the plane of the height field).
 (1) J' = J - H: J turns that plane, H is an E8 charge with H.A1 = H.A2 = 1, zero on our twelve.  heights are neutral under J', partners carry +-1/2: no mass joining equal kinds.
 (2) the joining of opposite kinds is a vector of the four other directions; three are turned by a rotation nobody breaks, the circle direction is reversed by (reflect circle and one height direction) x (E8 reflection root -> -root), which keeps turn and heights: no mass.
 (3) numbers: sum over all E8 of index x sin(k phase) must vanish for every k; control with matter of one handedness only.
 the way out: twist the walk by J' with angle d: partners get d/R, height-type matter +2d, carriers 0.  scan d: alignment test, then full count."""
import json, os
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.optimize import minimize
import toe_pass13186_full as F
import toe_pass13187_parent as P
import toe_pass13189_label as B
import toe_pass13191_full as A
KK = F.KK[:, None]; OR = A.C.OR
def charge():
    un = B.HH; R = np.array([r for r in P.E8[:72] if abs(r @ P.A1) < 1e-9 and abs(r @ P.A2) < 1e-9]); t = np.array(next(z for z in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "toe_pass13191_full.json")))["turns"] if z["f"] == .11)["t"]); pr = F.ROOT @ t / 2 / np.pi; k = (abs(pr - np.round(pr)) < .008) & un; U = P.E8[:72][k]; Mx = np.r_[[P.A1, P.A2], U]; H = np.linalg.lstsq(Mx, np.r_[1, 1, np.zeros(len(U))], rcond=None)[0]; return H, float(abs(Mx @ H - np.r_[1, 1, np.zeros(len(U))]).max()), len(U), t, k
def odd(t, k, x=.4):
    f, r = B.index(k); X = np.array([x, -x, 0.]); ph = np.r_[F.ROOT @ t / 2 / np.pi, *[F.W27 @ t / 2 / np.pi + y for y in X], *[-(F.W27 @ t / 2 / np.pi + y) for y in X]]; w = np.r_[r, f, f, f, f, f, f]; s = np.sin(2 * np.pi * np.outer(np.arange(1, 13), ph)) @ w; h = np.sin(2 * np.pi * np.outer(np.arange(1, 13), ph[72:153])) @ w[72:153]; return float(abs(s).max()), float(abs(h).max())
def job(z):
    d, f, x = z; cw = np.cos(2 * np.pi * F.KK * d); ca, cm = F.K * (8 * cw - 3), F.K * 16 * cw; X = np.array([x, -x, 0.])
    def V0(t):
        r, w = F.ROOT @ t, F.W27 @ t; v = (ca[:, None] * np.cos(KK * r) / KK ** 5.).sum(); g = -((ca[:, None] * np.sin(KK * r) / KK ** 4.).sum(0)) @ F.ROOT
        for a in X:
            for q, s in ((cm, 0.), (np.full(len(cw), -2 * F.K), 2 * d)): h = w + 2 * np.pi * (a + s); v += (q[:, None] * np.cos(KK * h) / KK ** 5.).sum(); g = g - ((q[:, None] * np.sin(KK * h) / KK ** 4.).sum(0)) @ F.W27
        return v, g
    r = np.random.default_rng(11); R = [minimize(V0, r.uniform(-9, 9, 6), jac=True, method="BFGS", options=dict(gtol=1e-10)) for _ in range(24)]; T = OR.images(min(R, key=lambda o: o.fun).x); ph = T @ F.W27.T / 2 / np.pi; m = A.g2 * 2 * np.pi * f ** 2 * 9 / 7 * .207 ** 2; co = (m * B.CL).round(12); sp = {c: B.T8.spl(c) for c in np.unique(co) if c > 0}; e = np.zeros(len(T))
    for c, s in sp.items():
        for k, j in zip(*np.where(co == c)): e += s((ph[:, k] + X[j] + 2 * d) % 1)
    def V(t):
        v, g = V0(t)
        for c, s in sp.items(): k, j = np.where(co == c); u = (F.W27[k] @ t / 2 / np.pi + X[j] + 2 * d) % 1; v += s(u).sum(); g = g + s(u, 1) @ F.W27[k] / 2 / np.pi
        return v, g
    S = []; last = -1
    for i in np.argsort(e):
        if e[i] > last + 1e-11: S.append(i); last = e[i]
        if len(S) == 6: break
    o = min((minimize(V, T[i], jac=True, method="BFGS", options=dict(gtol=1e-10)) for i in S), key=lambda o: o.fun); t = o.x; un = abs(np.exp(1j * F.ROOT @ t) - 1) < .05; p = (F.W27 @ t / 2 / np.pi)[:, None] + X; L = lambda q: (abs(q - np.round(q)) < .012).sum(0).tolist()
    return dict(d=d, f=f, x=x, forces=int(4 + (un & B.HH).sum()), turn=int(6 + un.sum()), carriers=L(p), half=L(p + d), half2=L(p - d), spinless=L(p + 2 * d), t=t.tolist())
def count(z, M, loops=2):                                                  # two scales only: M and h = f M; partner mass is d / R
    lg, C = A.lg, A.C; d, f0, x = z["d"], z["f"], z["x"]; h = f0 * M; t = np.array(z["t"]); pr = F.ROOT @ t / 2 / np.pi; p0 = pr - np.round(pr); un = abs(p0) < .008; f, r = B.index(un & B.HH); iR = M / abs(p0[~un]).min(); v = C.up(np.log(iR / 2 / np.pi))[0 if loops == 2 else 1].copy(); D = 0.; mv = np.sqrt(A.g2 / 2 * (C.TO @ np.array([1., 2 / 7]))) * h
    for y in (x, -x, 0.): q = F.W27 @ t / 2 / np.pi + y; D = D - ((8 / 3 * (lg(q + d) + lg(q - d)) + 1 / 3 * lg(q + 2 * d))[:, None] * f).sum(0)
    D = D + ((7 / 2 * lg(pr[~un]) - 4 / 3 * (lg(pr[~un] + d) + lg(pr[~un] - d)))[:, None] * r[~un]).sum(0); k = un & ~B.HH; e = (lg(mv[k] / iR)[:, None] * r[k]).sum(0); D = D + 7 / 2 * e - 8 / 3 * (lg(np.hypot(mv[k] / iR, d))[:, None] * r[k]).sum(0) - 8 / 3 * lg(max(d, 1e-9)) * r[un & B.HH].sum(0)
    ms = np.sqrt(A.g2 * 9 / 7 * B.CL) * h; ms = np.where(B.CL < 1e-9, h, ms); D = D - 1 / 3 * (lg(np.minimum(ms / iR, .5))[:, :, None] * f[:, None, :]).sum((0, 1)) + 1 / 6 * e; return v + D / 2 / np.pi, iR
if __name__ == "__main__":
    H, err, n, t, k = charge(); s = odd(t, k); print("charge J' exists, error", err, "roots", n, "odd sums", s, "cubic of heights", any(np.allclose(F.W27[F.I] * a + F.W27[F.Jx] * (2 - a) + w, 0) for a in (0, 1, 2) for w in F.W27[[F.I, F.Jx]]))
    J = [(d, f, x) for d in (0, .01, .02, .04, 1 / 20, .06, .08, .1, .125, 1 / 6) for f in (.07, .1, .14) for x in (.4,)]
    with ProcessPoolExecutor(6) as ex: O = list(ex.map(job, J))
    for z in O: print({a: (round(b, 3) if isinstance(b, float) else b) for a, b in z.items() if a != "t"})
    W = []
    for z in O:
        if z["forces"] != 12 or z["d"] == 0: continue
        for M in np.logspace(16.3, 17.7, 29): w, iR = count(z, M); W.append(dict(d=z["d"], f=z["f"], M=float(M), h=float(z["f"] * M), miss=float(np.ptp(w)), inverse=w.tolist(), neutrino=float(A.neut(z["f"] * M, iR))))
    for d in sorted({w["d"] for w in W}): b = sorted([w for w in W if w["d"] == d], key=lambda w: w["miss"])[0]; g = [w for w in W if w["d"] == d and w["miss"] < .5]; print("d %.3f" % d, "best %.2f M %.1e h %.1e neutrino %.3f" % (b["miss"], b["M"], b["h"], b["neutrino"]), np.round(b["inverse"], 1), "working", [("%.1e" % w["h"], round(w["neutrino"], 3)) for w in g][:6])
    json.dump(dict(count=W, charge=H.tolist(), error=err, odd_sum=s[0], odd_control=s[1], twist=O), open("../data/toe_pass13192_partner.json", "w"), indent=1)
