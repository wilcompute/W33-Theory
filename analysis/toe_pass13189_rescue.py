"""Pass 13189 D: the world found in label.py (one E8, label without height unturned, other two turned by +-x), made self-consistent.
 free: x and the mass M of the lightest turned carrier.  contact m = g^2 2 pi |X|^2 R^2 with h = 1.2e16 and R from M.  more starts.  output: forces, light states, heavy quark masses, strengths with all towers, smallest miss.
 control: the 13186 world (a = 24, four sets, no family turn) with the same tower formula."""
import json
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import toe_pass13186_full as F
import toe_pass13186_shift as S
import toe_pass13189_label as B
def one(z):
    x, M, ns = z; iR = 3 * M
    for _ in range(3):
        m = 4 * np.pi / 36 * 2 * np.pi * 1.2e16 ** 2 * 9 / 7 / iR ** 2; w = B.job((8., x, ns, m, 4, True)); p = F.ROOT @ np.array(w["t"]) / 2 / np.pi; p = abs(p - np.round(p)); n = M / p[p > .05].min()
        if abs(n / iR - 1) < .03: break
        iR = n
    q = F.W27 @ np.array(w["t"]) / 2 / np.pi + w["X"][2]; q = abs(q - np.round(q)); L = q < .03; tt = B.tt; s = B.strengths(w, M); return dict(x=x, M=M, ns=ns, cost=m, iR=iR, forces=w["forces"], turn=w["turn"], light=[int((abs(y - np.round(y)) < .03).sum()) for y in (F.W27 @ np.array(w["t"]) / 2 / np.pi + k for k in w["X"])], touched=int((L & tt).sum()), Q_GeV=float(q[L & ~tt].mean() * iR) if (L & ~tt).any() else None, D_GeV=float(q[L & tt].mean() * iR) if (L & tt).any() else None, inverse=s[0] if s else None, miss=float(np.ptp(s[0])) if s else None, carriers=sorted(set(np.round(p[p > .002], 3))), t=w["t"], energy=w["energy"])
def control():
    o = {}; T = S.T0
    for M in (3e16, 1.04e17, 3e17):
        iR = 3 * M; m = 4 * np.pi / 33.7 * 2 * np.pi * 1.2e16 ** 2 * 9 / 7 / iR ** 2; e, sp = F.brane(m, 1.); r = S.minimize(F.V, T, args=(24., 16., 1, e, sp), jac=True, method="BFGS", options=dict(gtol=1e-11)); w = dict(t=r.x.tolist(), X=[0., 1e9, 1e9], N=4, a=24.); t = r.x
        d = abs(np.exp(1j * F.ROOT @ t) - 1); both = (d < .05) & B.HH; f, rr = B.index(both); lg = lambda p: -np.log(2 * np.sin(np.pi * np.maximum(abs(p - np.round(p)), 1e-9))); pr = F.ROOT @ t / 2 / np.pi; pr = abs(pr - np.round(pr)); k = pr > .05; LM = np.log(iR / 2 / np.pi); v = B.U.A - B.U.B / 2 / np.pi * (LM - np.log(B.U.MZ)) - 4 / 3 * 4 / 2 / np.pi * (lg(F.W27 @ t / 2 / np.pi)[:, None] * f).sum(0); v2 = v - (4 / 3 * 24 / 4 / 2 - 7 / 2) / 2 / np.pi * (lg(pr[k])[:, None] * rr[k]).sum(0); o["%.2e" % M] = dict(matter_only=v.tolist(), miss_matter=float(np.ptp(v)), all=v2.tolist(), miss_all=float(np.ptp(v2)))
    return o
if __name__ == "__main__":
    c = control(); [print("control", k, np.round(v["matter_only"], 2), round(v["miss_matter"], 2), np.round(v["all"], 2), round(v["miss_all"], 2)) for k, v in c.items()]
    J = [(x, M, 1) for x in (.385, .4, .41, .42, .43) for M in (1e16, 2e16, 4e16, 1.04e17)]
    with ProcessPoolExecutor(6) as ex: o = list(ex.map(one, J))
    for z in o: print("x %.3f M %.1e cost %.3f" % (z["x"], z["M"], z["cost"]), z["forces"], z["turn"], z["light"], z["touched"], "Q %.1e D %.1e" % (z["Q_GeV"] or 0, z["D_GeV"] or 0), None if z["inverse"] is None else np.round(z["inverse"], 1), None if z["miss"] is None else round(z["miss"], 2), z["carriers"][:4])
    json.dump(dict(control=c, scan=o), open("../data/toe_pass13189_rescue.json", "w"), indent=1)
