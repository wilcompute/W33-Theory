"""Pass 13192 B+C: balanced folds.  (1) which spin states survive an honest three-cornered point?  one plane turns by 1/3, a second by r2, sign s; E8 label turn = family number (78 + 8: 0, (27,3): 1/3).  count net states with no leftover phase along the circle: u for carriers type, q for matter type.  need u > 0 and q < 1.02 u.
 (2) grading lemma: a finite turn that stops every mixed carrier and no E6 or family carrier must be of order three.
 (3) u = q = 0 (supersymmetric): only contact with the heights decides.  spinless (27,3), one copy; all eight E8 angles free, random starts; what is left?  also: all E8 spinless states of one plane."""
import itertools, json
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.optimize import minimize
import toe_pass13186_full as F
import toe_pass13187_parent as P
import toe_pass13188_turns as T8
E8 = P.E8; G = np.round(E8 @ E8.T).astype(int)
def corner():
    O = []
    for r2, s in itertools.product([0, 1 / 6, 1 / 4, 1 / 3, 1 / 2, 2 / 3, 3 / 4, 5 / 6], (0, .5)):
        sp = [((a / 3 + b * r2) / 2 + s) % 1 for a in (1, -1) for b in (1, -1) for _ in (0, 1)]; sc = [1 / 3, -1 / 3, r2, -r2, 0., 0., 0., 0.]; hit = lambda L, y: sum(abs((a + y) - round(a + y)) < 1e-9 for a in L); u = hit(sp, 0) - hit(sc, 0); q = [2 * (hit(sp, y) - hit(sc, y)) for y in (1 / 3,)][0] * .5 + (hit(sp, -1 / 3) - hit(sc, -1 / 3)); O.append(dict(r2=r2, sign=s, u=u, q=float(q), half78=hit(sp, 0), half27=hit(sp, 1 / 3) + hit(sp, -1 / 3), spinless27=hit(sc, 1 / 3) + hit(sc, -1 / 3)))
    return O
def grading():                                                            # characters of E8 lattice that are zero on E6 + family roots: E8/(E6+A2) has order 3
    D = np.r_[P.E8[:72], P.E8[72:78]]; B = []; 
    for v in D:
        if np.linalg.matrix_rank(np.array(B + [v])) > len(B): B.append(v)
    S6 = None; import toe_pass13189_orbit as OR
    g = np.random.default_rng(0).normal(size=8); pos = [v for v in D if v @ g > 0]; S = [p for p in pos if not any(abs(p - a - b).max() < 1e-9 for i, a in enumerate(pos) for b in pos[:i])]; return len(S), float(np.sqrt(np.linalg.det(np.array(S) @ np.array(S).T)))
def contact(z):
    kind, m = z; idx = np.arange(78, 240) if kind == "27" else np.arange(240); co = (m * P.CO[idx]).round(12); sp = {c: T8.spl(c) for c in np.unique(co) if c > 0}; E = E8[idx]
    def V(t):
        v, g = 0., np.zeros(8)
        for c, s in sp.items(): h = co == c; u = (E[h] @ t / 2 / np.pi) % 1; v += s(u).sum() / 2; g = g + s(u, 1) @ E[h] / 4 / np.pi
        return v, g
    r = np.random.default_rng(3); R = [minimize(V, r.uniform(-9, 9, 8), jac=True, method="BFGS", options=dict(gtol=1e-11)) for _ in range(60)]; b = min(o.fun for o in R); C = {}
    for o in R:
        if o.fun > b + 1e-9 + 1e-5 * abs(b): continue
        p = E8 @ o.x / 2 / np.pi; un = abs(p - np.round(p)) < .01; hh = (abs(E8 @ P.A1) < 1e-9) & (abs(E8 @ P.A2) < 1e-9); L = un[78:159].reshape(27, 3).sum(0).tolist(); k = (int(6 + un[:72].sum()), int(4 + (un & hh)[:72].sum()), str(sorted(L)), str(sorted(np.round(abs(p - np.round(p))[72:78:2], 2).tolist()))); C[k] = C.get(k, 0) + 1
    tch = co > 0; return dict(kind=kind, cost=m, energy=float(b), hits=sum(C.values()), states=[dict(turn=k[0], forces=k[1], light=k[2], family=k[3], count=v) for k, v in C.items()][:12])
if __name__ == "__main__":
    c = corner(); [print(z) for z in c]; g = grading(); print("simple roots", g[0], "order of the quotient", g[1])
    with ProcessPoolExecutor(4) as ex: O = list(ex.map(contact, [(k, m) for k in ("27", "248") for m in (.0015, .05)]))
    for z in O: print(z["kind"], z["cost"], z["energy"], z["hits"]); [print("   ", s) for s in z["states"]]
    json.dump(dict(corner=c, quotient=g[1], contact=O), open("../data/toe_pass13192_balance.json", "w"), indent=1)
