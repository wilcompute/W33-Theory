"""Pass 13204 C2: mixing and ratios when the optional terms of F are larger or smaller than the three fixed terms (factor kappa), all seven terms present;  and with every term drawn over two decades (kappa = 0)."""
import sys, json
import numpy as np
import toe_pass13204_size as Z
FIX = [(0, 1, 0, 3, 0), (0, 2, 0, 0, 2), (1, 0, 1, 0, 2)]; OPT = [(0, 0, 0, 0, 4), (0, 0, 0, 3, 1), (0, 0, 1, 1, 2), (0, 1, 0, 0, 3)]
def one(kappa, seed, logs=None):
    r = np.random.default_rng(seed); F = {}
    for i, m in enumerate(FIX + OPT): F[m] = r.normal() * (10 ** logs[i] if logs is not None else (10 ** r.uniform(-2, 0) if kappa == 0 else (kappa if i > 2 else 1)))
    s = Z.M(F, r); t = {c: s.tens(c) for c in range(3)}; U = np.array([[sum(a * b * s.F.get(Z.add(m, n), 0) for (_, m), a in zip(t[2][0], x) for (_, n), b in zip(t[1][0], y)) for y in t[1][1]] for x in t[2][1]])
    b0, b1 = s.bars(0), s.bars(1); ix, lam, res = s.top(0, r); Qd = Z.table(s, t[2], b1, b0, ix, lam); eL = Z.table(s, t[0], b0, b0, ix, lam); _, S, V = np.linalg.svd(Qd.reshape(-1, 4)); dn = Qd @ V[0]; lp = np.einsum("eab,a,mb->em", eL, V[0], V[1:]); a, su, _ = np.linalg.svd(U); b, sd, _ = np.linalg.svd(dn); sl = np.linalg.svd(lp, compute_uv=False); K = np.abs(a.T @ b)
    return dict(kappa=kappa, seed=seed, F=[F[m] for m in FIX + OPT], ct=su[1] / su[0], sb=sd[1] / sd[0], mutau=sl[1] / sl[0], etau=sl[2] / sl[0], btau=sd[0] / sl[0], Vtb=K[0, 0], Vcb=K[1, 0], Vub=K[2, 0], Vus=K[2, 1], Vcs=K[1, 1], Vud=K[2, 2], span=S[1] / S[0], zero=[su[2] / su[0], sd[2] / sd[0]])
if __name__ == "__main__":
    part, n = int(sys.argv[1]), int(sys.argv[2]); ks = [float(x) for x in sys.argv[3:]]; o = []
    for i in range(n):
        for k in ks: x = one(k, 100 * part + i); o.append(x); print(k, {a: float("%.2g" % x[a]) for a in ("ct", "sb", "mutau", "etau", "btau", "Vtb", "Vcb", "Vub", "Vus", "Vcs", "Vud")}, flush=True); json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/scan_%s_%d.json" % ("_".join(sys.argv[3:]), part), "w"))
