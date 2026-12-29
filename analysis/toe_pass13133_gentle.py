"""Pass 13133c: a steadier growth rule.  13132 solved 'the counts of the new layer balance' on ONE throw of
dice; often no size solves it, and sizes overshoot.  Changes, one at a time (1+1, same past, same dice seeds):
 look R : the size is chosen from the average count over R possible throws of the new layer; one is then real
 debt b : the new layer must also pay back share b of the imbalance the real layers have left so far
Same smearing eps as 13132.  Exact answer: ln(size) goes on as a straight line."""
import json
import sys
from multiprocessing import Pool

import numpy as np
from toe_pass13132_dice import DT, H0, LAYERS, RHO, T0, f, order


def one(j):
    e, R, b, s, RING = j if len(j) == 5 else (*j, 3.0)
    r = np.random.default_rng([s, 32])
    m = r.poisson(RHO * RING * (np.exp(2 * H0 * T0) - 1) / (2 * H0))
    P = np.column_stack([np.log(1 + r.random(m) * (np.exp(2 * H0 * T0) - 1)) / (2 * H0), r.random(m) * RING])
    out = []
    debt = 0.0
    C = order(P, P, RING).astype(np.float32)
    for k in range(LAYERS):
        t = T0 + k * DT
        top = 3.5 * np.exp(2 * H0 * t)
        throws = []
        for _ in range(R):
            K = r.poisson(RHO * RING * DT * top)
            X = np.column_stack([t + r.random(K) * DT, r.random(K) * RING])
            CX, XX = order(P, X, RING).astype(np.float32), order(X, X, RING).astype(np.float32)
            throws.append((X, r.random(K) * top, CX, XX, C @ CX))

        def raw(y, z):
            X, mark, CX, XX, base = z
            a = mark < y
            if a.sum() < 3:
                return -0.5 * a.sum(), max(1, int(a.sum()))
            q = XX[np.ix_(a, a)]
            n = base[:, a] + CX[:, a] @ q
            return float(e * ((CX[:, a] * f(n, e)).sum() + (q * f(q @ q, e)).sum()) - 0.5 * a.sum()), int(a.sum())

        def g(y):
            v = np.array([raw(y, z) for z in throws])
            return float((v[:, 0].mean() + b * debt) / v[:, 1].mean())

        ys = np.geomspace(top / 30, top, 12)
        v = [g(y) for y in ys]
        want = 2 * H0 * (t + DT / 2)
        c = [i for i in range(11) if v[i] * v[i + 1] <= 0]
        if not c:
            out.append(None)
            break
        i = min(c, key=lambda i: abs(np.log(ys[i]) - 2 * (out[-1][1] if out else H0 * t)))
        lo, hi = ys[i], ys[i + 1]
        sg = np.sign(v[i]) or 1
        for _ in range(7):
            mid = (lo * hi) ** 0.5
            if np.sign(g(mid)) == sg:
                lo = mid
            else:
                hi = mid
        y = (lo * hi) ** 0.5
        X, mark, CX, XX, base = throws[0]
        debt += raw(y, throws[0])[0]
        a = mark < y
        out.append([t + DT / 2, float(np.log(y) / 2), float(want / 2), int(a.sum()), debt])
        n = len(P)
        Z = np.zeros((n + a.sum(),) * 2, np.float32)
        Z[:n, :n] = C
        Z[:n, n:] = CX[:, a]
        Z[n:, n:] = XX[np.ix_(a, a)]
        C = Z
        P = np.concatenate([P, X[a]])
    return dict(ring=RING, eps=e, look=R, debt=b, seed=s, layers=out)


CASES = [(e, R, b) for e in (0.3, 0.1) for R, b in ((1, 0.0), (6, 0.0), (1, 0.5), (6, 0.5), (6, 1.0))]
if __name__ == "__main__" and len(sys.argv) > 1:
    J = [(0.1, 6, 0.5, s, 7.0) for s in range(6)]
    with Pool(3) as p:
        A = p.map(one, J, chunksize=1)
    json.dump(A, open("data/toe_pass13133_gentle_big.json", "w"), indent=1)
    D = [x[1] - x[2] for q in A for x in q["layers"] if x]
    print("ring 7 eps .1 look 6 debt .5 finished", sum(None not in q["layers"] for q in A), "of 6 spread", round(float(np.sqrt(np.mean(np.square(D)))), 3), "mean", round(float(np.mean(D)), 3))
elif __name__ == "__main__":
    J = [(*c, s) for s in range(8) for c in CASES]
    with Pool(5) as p:
        A = p.map(one, J, chunksize=1)
    json.dump(A, open("data/toe_pass13133_gentle.json", "w"), indent=1)
    for c in CASES:
        G = [r["layers"] for r in A if (r["eps"], r["look"], r["debt"]) == c]
        D = [x[1] - x[2] for q in G for x in q if x]
        print("eps %s look %s debt %s" % c, "finished", sum(None not in q for q in G), "of 8  spread", round(float(np.sqrt(np.mean(np.square(D)))), 3) if D else None, "mean", round(float(np.mean(D)), 3) if D else None, flush=True)
