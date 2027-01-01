"""Pass 13189 B: one E8 parent rescued by a turn of the family labels?  particles of ten dimensional E8 on the circle: 8 spin states for 78 and for 27 x 3 labels (4 sets each), 3 force states for 78 (mixed carriers stopped at the point).
 labels get a fixed extra phase (0, x, -x) at the point: a 27 with phase pulls the turn less or the other way.  'quiet': the label without a height keeps phase 0.  ns spinless copies of (27,3) with the E8 contact cost (ratio 1).  scan x, ns.
 then all copies on the circle: strengths with sum over every state of -b ln(2 sin(pi p)), p = its phase (exact for towers), for the 27s and the carriers."""
import json
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.optimize import minimize
import toe_pass13186_full as F
import toe_pass13187_parent as P
import toe_pass13188_turns as T8
import toe_pass13182_unify as U
CL = P.CO[78:159].reshape(27, 3); tt = (F.TI + F.TJ) > 0; KK = F.KK[:, None]; HH = (abs(F.ROOT @ F.W27[F.I]) < 1e-9) & (abs(F.ROOT @ F.W27[F.Jx]) < 1e-9)
def order3():
    r = np.random.default_rng(0); s = 2 / (F.ROOT[0] @ F.ROOT[0]); G = (F.ROOT[r.integers(0, 72, (40000, 4))].sum(1)) * s; W = np.round(3 * G @ F.W27.T).astype(int) % 9; u, i = np.unique(W, axis=0, return_index=True); return G[i] * 2 * np.pi / 3
O3 = order3()
def groups(both):                                                          # directions of the 4 left forces: SU(3), SU(2), hypercharge
    R = F.ROOT[both]; n = (abs(R @ R.T) > 1e-9).sum(1); c = R[n == n.max()]; w = R[n < n.max()]; B = np.linalg.svd(np.array([F.W27[F.I], F.W27[F.Jx], *R]))[2]; sp = np.array([F.W27[F.I], F.W27[F.Jx], *R]); y = np.linalg.svd(sp)[2][-1]; return c, w, y
def index(both):
    if both.sum() != 8: return None
    c, w, y = groups(both)
    if len(c) != 6 or len(w) != 2: return None
    Q = lambda V: np.array([(V @ y) ** 2, (V @ w[0]) ** 2 / (w[0] @ w[0]) ** 2 * 1., ((V @ c.T) ** 2).sum(1) / 6 / (c[0] @ c[0]) ** 2 * 2. * 1.]).T; f = Q(F.W27); f = f / f.sum(0) * 3; r = Q(F.ROOT); r = r / r.sum(0) * 12; return f, r   # each 27 has index 3, each 78 index 12
def job(z):
    a, x, ns, m, N, quiet = z; X = np.array([x, -x, 0.] if quiet else [0., x, -x]); co = (m * CL).round(12); sp = {c: T8.spl(c) for c in np.unique(co) if c > 0}
    def V(t):
        r, f = F.ROOT @ t, F.W27 @ t; v = F.K * (a - 3) * (np.cos(KK * r) / KK ** 5.).sum(); g = -F.K * (a - 3) * (np.sin(KK * r) / KK ** 4.).sum(0) @ F.ROOT
        for j in range(3): h = f + 2 * np.pi * X[j]; q = F.K * (4 * N - 2 * ns); v += q * (np.cos(KK * h) / KK ** 5.).sum(); g = g - q * (np.sin(KK * h) / KK ** 4.).sum(0) @ F.W27
        for c, s in sp.items():
            k, j = np.where(co == c); u = (f[k] / 2 / np.pi + X[j]) % 1; v += ns * s(u).sum(); g = g + ns * s(u, 1) @ F.W27[k] / 2 / np.pi
        return v, g
    e = np.array([V(t)[0] for t in O3]); od = np.argsort(e); S = []; last = -1e9
    for i in od:
        if e[i] > last + 1e-10: S.append(O3[i]); last = e[i]
        if len(S) == 5: break
    r = np.random.default_rng(4); R = [minimize(V, t, jac=True, method="BFGS", options=dict(gtol=1e-9)) for t in [*S, *r.uniform(-9, 9, (16, 6))]]; o = min(R, key=lambda q: q.fun); t = o.x; d = abs(np.exp(1j * F.ROOT @ t) - 1); un = d < .05; both = un & HH; ph = (F.W27 @ t / 2 / np.pi)[:, None] + X; ph = abs(ph - np.round(ph)); L = ph < .008
    return dict(quiet=quiet, X=X.tolist(), a=a, x=x, ns=ns, N=N, forces=int(4 + both.sum()), turn=int(6 + un.sum()), light=L.sum(0).tolist(), touched=[int((L[:, j] & tt).sum()) for j in range(3)], t=t.tolist(), energy=float(o.fun))
def strengths(z, M=1.04e17):                                             # M = lightest turned carrier; inverse strengths at scale 1/(2 pi R), all towers
    t = np.array(z["t"]); d = abs(np.exp(1j * F.ROOT @ t) - 1); both = (d < .05) & HH; i = index(both)
    if i is None: return None
    f, r = i; X = np.array(z["X"]); lg = lambda p: -np.log(2 * np.sin(np.pi * np.maximum(abs(p - np.round(p)), 1e-9))); pr = F.ROOT @ t / 2 / np.pi; pr = abs(pr - np.round(pr)); iR = M / pr[pr > .05].min(); LM = np.log(iR / 2 / np.pi); v = U.A - U.B / 2 / np.pi * (LM - np.log(U.MZ))
    for j in range(3): v = v - 4 / 3 * z["N"] / 2 / np.pi * (lg(F.W27 @ t / 2 / np.pi + X[j])[:, None] * f).sum(0)
    k = pr > .05; v = v - (4 / 3 * z["a"] / 4 / 2 - 7 / 2 / 1) / 2 / np.pi * (lg(pr[k])[:, None] * r[k]).sum(0); return v.tolist(), float(iR)
if __name__ == "__main__":
    J = [(8., x, ns, .0045, 4, q) for q in (True, False) for ns in (1, 2) for x in ((.25, .28, .3, .32, 1 / 3, .35, .375, .4, .42, .45, .5) if q else (.25, 1 / 3, .4, .5))]
    with ProcessPoolExecutor(6) as ex: o = list(ex.map(job, J))
    for z in o:
        s = strengths(z); z["inverse"] = s[0] if s else None; z["miss"] = float(np.ptp(s[0])) if s else None; print("quiet" if z["quiet"] else "height", "x %.3f ns %d" % (z["x"], z["ns"]), "forces", z["forces"], "turn", z["turn"], z["light"], z["touched"], None if s is None else np.round(s[0], 1), z["miss"])
    json.dump(o, open("../data/toe_pass13189_label.json", "w"), indent=1)
