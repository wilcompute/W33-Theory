"""Pass 13191 F: the seven step clock, family turn 3/7.  (1) complete alignment test and full strength count as in full.py; (2) the mass tables it gives, with the spread from unknown factors of order one."""
import json
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import toe_pass13191_full as A
import toe_pass13191_mix as X
def one(z):
    x, f = z; m = A.g2 * 2 * np.pi * f ** 2 * 9 / 7 * .207 ** 2; b = A.C.OR.job((x, (m,), 1))[0]["best"][0]; o = []
    for M in np.logspace(16.7, 17.5, 9):
        if b["forces"] != 12 or b["light"] != [0, 0, 9]: continue
        iR = A.count(b["t"], x, M, f * M, 1e16, f * M, 2, True)[2]; c = [(float(np.ptp(A.count(b["t"], x, M, f * M, u * iR, f * M))), float(u * iR)) for u in np.logspace(-4, -.31, 16)]; o.append(dict(M=float(M), h=float(f * M), miss=min(c)[0], mu=min(c)[1], neutrino=float(A.neut(f * M, iR))))
    return dict(x=x, f=f, forces=b["forces"], light=b["light"], turn=b["turn"], touched=b["touched"], rows=o)
if __name__ == "__main__":
    with ProcessPoolExecutor(6) as ex: O = list(ex.map(one, [(x, f) for x in (2 / 5, 3 / 7) for f in (.07, .09, .11, .13, .15, .18)]))
    for z in O: g = [r for r in z["rows"] if r["miss"] < .5 and .025 < r["neutrino"] < .1]; print("%.3f" % z["x"], z["f"], z["forces"], z["light"], z["turn"], "fit", len(g), g and (round(min(r["miss"] for r in g), 2), "h %.1e %.1e" % (min(r["h"] for r in g), max(r["h"] for r in g))))
    b = next(z for z in json.load(open("../data/toe_pass13191_mix.json")) if z["n"] == 7 and z["labels"] == [3, -3, 0]); cu, cd, s, bo = b["choice"]; Nu, Nd = (X.table(b["labels"], c, s, bo, 7) for c in (cu, cd)); e = b["eps"]; U, D = (np.linalg.svd(y * e ** n) for y, n in zip(X.Y, (Nu, Nd))); V = abs(np.einsum("nia,nib->nab", U[0].conj(), D[0])); Q = lambda v: [float(x) for x in np.quantile(v, [.16, .5, .84])]
    P = dict(c_over_t=Q(U[1][:, 1] / U[1][:, 0]), u_over_t=Q(U[1][:, 2] / U[1][:, 0]), s_over_b=Q(D[1][:, 1] / D[1][:, 0]), d_over_b=Q(D[1][:, 2] / D[1][:, 0]), Vus=Q(V[:, 2, 1]), Vcb=Q(V[:, 1, 0]), Vub=Q(V[:, 2, 0])); print(Nu, Nd, e); [print(k, np.array2string(np.array(v), precision=5)) for k, v in P.items()]
    json.dump(dict(worlds=O, up=Nu.tolist(), down=Nd.tolist(), eps=e, predicted=P), open("../data/toe_pass13191_seven.json", "w"), indent=1)
