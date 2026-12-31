"""Pass 13168 B: the count-squared repair rule inside a real force field.  Links of a d-dimensional grid carry 0..N-1 (group Z_N).  Each of the 2(d-1)
small loops through a link says which value would close it.  Repair: value v with odds (number of loops asking for v)^a; a=2 hands add before squaring,
a=1 after.  With chance eps the link gets a random value.  Estimate for one wrong link: 6(d-1) links each see 1 wrong and 2d-3 right loops,
so it makes R = 6(d-1)/(1+(2d-3)^a) new ones.   usage: gauge.py N d L a eps,eps steps seed"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
R = lambda d, a: 6 * (d - 1) / (1 + (2 * d - 3) ** a)


def ask(U, m, d, N):
    """values asked for by the loops through links of direction m"""
    out = []
    for n in range(d):
        if n == m: continue
        s = lambda F, k, ax: np.roll(F, -k, ax)
        # U_m(x)+U_n(x+m)-U_m(x+n)-U_n(x)=0
        out.append((s(U[m], 1, n) + U[n] - s(U[n], 1, m)) % N)
        # lower: U_m(x) = U_m(x-n) + U_n(x-n+m) - U_n(x-n)
        out.append((s(U[m], -1, n) + s(s(U[n], -1, n), 1, m) - s(U[n], -1, n)) % N)
    return np.stack(out)


def run(N, d, L, a, eps, steps, seed, start="cold", own=0.0):
    r = np.random.default_rng(seed); U = np.zeros((d,) + (L,) * d, np.int8) if start == "cold" else r.integers(0, N, (d,) + (L,) * d).astype(np.int8); par = np.indices((L,) * d).sum(0) % 2; tr = []
    for t in range(steps):
        for m in range(d):
            for q in (0, 1):
                A = ask(U, m, d, N); n = np.stack([(A == v).sum(0) for v in range(N)]).astype(float)
                n = (n + own * np.stack([U[m] == v for v in range(N)])) ** a
                c = np.cumsum(n, 0); v = (c <= r.random(c.shape[1:]) * c[-1]).sum(0)
                v = np.where(r.random(v.shape) < eps, r.integers(0, N, v.shape), v); U[m] = np.where(par == q, v, U[m])
        if t >= steps // 2 and t % 5 == 0:
            z = np.exp(2j * np.pi * U / N); p = np.mean([(ask(U, m, d, N) == U[m]).mean() for m in range(d)])
            def W(k):
                ln = lambda m: np.prod([np.roll(z[m], -i, m) for i in range(k)], 0); X, Y = ln(0), ln(1); return float((X * np.roll(Y, -k, 0) * np.conj(np.roll(X, -k, 1)) * np.conj(Y)).mean().real)
            P = np.mean([abs(np.prod(z[m], axis=m).mean()) for m in range(d)]); w = [W(k) for k in (1, 2, 3)]; tr.append([p, P] + w)
    T = np.mean(tr, 0); w = T[2:]
    chi = lambda i: float(-np.log(max(w[i + 1], 1e-6)) + np.log(max(w[i], 1e-6)))
    return dict(own=own, N=N, d=d, L=L, a=a, eps=eps, seed=seed, start=start, R=R(d, a), closed_loops=float(T[0]), round_the_world=float(T[1]), loops=[float(x) for x in w])


def scan(d, L, own, eps, steps, aa, N=2):
    rows = [run(N, d, L, a, eps, steps, 1, own=own) for a in aa]
    json.dump(rows, open(HERE + f"/../data/toe_pass13168_scan_{N}_{d}_{own:g}_{eps:g}.json", "w"), indent=1)
    print(f"N={N} d={d} own={own} eps={eps}", " ".join(f"a={r['a']:g}:{r['closed_loops']:.3f}/{r['round_the_world']:.2f}" for r in rows))


if __name__ == "__main__":
    if sys.argv[1] == "scan": scan(int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]), [float(v) for v in sys.argv[7].split(",")]); sys.exit()
    if sys.argv[1] == "own":                                         # own N d L steps seed eps,eps : squares with the link's own hand
        N, d, L, st, sd = map(int, sys.argv[2:7]); rows = [run(N, d, L, 2.0, float(e), st, sd, own=1.0) for e in sys.argv[7].split(",")]
        json.dump(rows, open(HERE + f"/../data/toe_pass13168_own_{N}_{d}_{L}_2_{sd}.json", "w"), indent=1); print([(r["eps"], round(r["closed_loops"], 3), round(r["round_the_world"], 2)) for r in rows]); sys.exit()
    N, d, L, a = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]); st = sys.argv[8] if len(sys.argv) > 8 else "cold"
    rows = [run(N, d, L, a, float(e), int(sys.argv[6]), int(sys.argv[7]), st) for e in sys.argv[5].split(",")]
    json.dump(rows, open(HERE + f"/../data/toe_pass13168_gauge_{N}_{d}_{L}_{a:g}_{sys.argv[7]}{'_' + st if st != 'cold' else ''}.json", "w"), indent=1)
    for r in rows: print(N, d, L, a, r["eps"], f"R={r['R']:.2f} closed={r['closed_loops']:.3f} world={r['round_the_world']:.3f} loops=" + " ".join(f"{x:.3f}" for x in r["loops"]))
