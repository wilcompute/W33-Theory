"""Pass 13173 B: repair run by the square itself.  Links with N values on a 4-dimensional grid.  Every link adds up the errors reported by its six loops, e = sum (1 - exp(i F)); price:
  square : sum over links |e|^2 / 12    (near reports add first, then are squared)        plain : sum over loops (1-cos F)*2  (each report counts alone)
 Heat T; single-link steps accepted with odds exp(-change/T).  Start frozen or hot.  N small: does a law hold / form?   N=12: which waves (T-L as in 13171)?
usage: repair.py rule N L T steps start seed"""
import json, sys
import numpy as np, numba as nb


@nb.njit(cache=True)
def sweep(U, L, N, T, rule, steps, seed, meas, out):
    np.random.seed(seed); c = np.cos(2 * np.pi * np.arange(N) / N); s = np.sin(2 * np.pi * np.arange(N) / N); n = L ** 4; st = np.array([1, L, L * L, L ** 3])
    def sh(x, m, d):
        q = (x // st[m]) % L; return x + (((q + d) % L) - q) * st[m]
    F = np.zeros((4, 4, n), np.int64); er = np.zeros((4, n)); ei = np.zeros((4, n)); k = 0
    for x in range(n):
        for a in range(4):
            for b in range(a + 1, 4): F[a, b, x] = (U[a, x] + U[b, sh(x, a, 1)] - U[a, sh(x, b, 1)] - U[b, x]) % N
    def add(a, b, x, f, w):
        xa = sh(x, a, 1); xb = sh(x, b, 1)
        for (m, y, o) in ((a, x, 1), (b, xa, 1), (a, xb, -1), (b, x, -1)): er[m, y] += w * (1 - c[f]); ei[m, y] -= w * o * s[f]
    for x in range(n):
        for a in range(4):
            for b in range(a + 1, 4): add(a, b, x, F[a, b, x], 1.)
    acc = 0
    for t in range(steps):
        for _ in range(4 * n):
            m = np.random.randint(4); x = np.random.randint(n); d = np.random.randint(1, N); old = 0.; new = 0.
            P = [(0, 0, 0, 0)]; P.pop()
            for b in range(4):
                if b == m: continue
                y = sh(x, b, -1)
                if m < b: P.append((m, b, x, 1)); P.append((m, b, y, -1))
                else: P.append((b, m, x, -1)); P.append((b, m, y, 1))
            if rule == 1:
                L2 = [(0, 0)]; L2.pop()
                for (a, b, y, o) in P:
                    for q in ((a, y), (b, sh(y, a, 1)), (a, sh(y, b, 1)), (b, y)):
                        if q not in L2: L2.append(q)
                for q in L2: old += er[q[0], q[1]] ** 2 + ei[q[0], q[1]] ** 2
                for (a, b, y, o) in P: add(a, b, y, F[a, b, y], -1.); add(a, b, y, (F[a, b, y] + o * d) % N, 1.)
                for q in L2: new += er[q[0], q[1]] ** 2 + ei[q[0], q[1]] ** 2
                dE = (new - old) / 12
            else:
                dE = 0.
                for (a, b, y, o) in P: dE += 2 * (c[F[a, b, y]] - c[(F[a, b, y] + o * d) % N])
            if dE <= 0 or np.random.random() < np.exp(-dE / T):
                acc += 1; U[m, x] = (U[m, x] + d) % N
                for (a, b, y, o) in P: F[a, b, y] = (F[a, b, y] + o * d) % N
            elif rule == 1:
                for (a, b, y, o) in P: add(a, b, y, (F[a, b, y] + o * d) % N, -1.); add(a, b, y, F[a, b, y], 1.)
        if t >= steps // 2 and t % meas == 0 and k < len(out):
            for a in range(4):
                for b in range(a + 1, 4): out[k, a, b] = F[a, b]
            k += 1
    return k, acc / (4. * n * steps)


def run(rule, N, L, T, steps, start, seed):
    r = np.random.default_rng(seed); n = L ** 4; U = (r.integers(0, N, (4, n)) if start == "hot" else np.zeros((4, n), np.int64)).astype(np.int64); out = np.zeros((40, 4, 4, n), np.int16); k, ac = sweep(U, L, N, T, int(rule == "square"), steps, seed, max(1, steps // 80), out)
    P = [(a, b) for a in range(4) for b in range(a + 1, 4)]; cl = np.mean([(out[:k, a, b] == 0).mean() for a, b in P]); lo = np.mean([np.cos(2 * np.pi * out[:k, a, b] / N).mean() for a, b in P]); z = np.exp(2j * np.pi * U.reshape(4, L, L, L, L) / N); w = float(np.mean([abs(np.prod(z[m], axis=3 - m).mean()) for m in range(4)])); D = np.zeros(L // 2)
    for a, b in P:
        s = np.sin(2 * np.pi * out[:k, a, b] / N).reshape(k, L, L, L, L)
        for ax in range(4): f = np.fft.fft(s.sum(tuple(q + 1 for q in range(4) if q != 3 - ax)), axis=1); D += (1 if ax in (a, b) else -1) * (abs(f[:, 1:L // 2 + 1]) ** 2).mean(0) / n / 12
    return dict(rule=rule, N=N, L=L, T=T, start=start, seed=seed, closed=float(cl), loop=float(lo), around=w, waves=D.tolist(), accepted=float(ac))


if __name__ == "__main__":
    rule, N, L = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    for T in map(float, sys.argv[4].split(",")):
        x = run(rule, N, L, T, int(sys.argv[5]), sys.argv[6], int(sys.argv[7])); json.dump(x, open(f"../data/toe_pass13173_repair_{rule}_{N}_{L}_{T:g}_{sys.argv[6]}_{sys.argv[7]}.json", "w")); print(rule, N, L, T, sys.argv[6], f"closed={x['closed']:.3f} loop={x['loop']:.3f} around={x['around']:.2f} acc={x['accepted']:.3f}", np.round(x["waves"], 3))
