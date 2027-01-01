"""Pass 13183 C: does the winding energy fix the size of the circle?  energy per volume ~ L^-4 sum_k k^-5 [ -5 - 3 tr78 + n + (b tr27) + f(kLM) a tr78 ], f(z) = (1+z+z^2/3) e^-z for particles of mass M; n: states of neutral massless matter; -5: gravity.
 two turns compared: none, and the order three turn (tr78 = -3 or 78, tr27 = 0 or 27)."""
import json
import numpy as np
k = np.arange(1, 61.); f = lambda z: (1 + z + z * z / 3) * np.exp(-z); t3 = np.where(k % 3 == 0, 78., -3.); s3 = np.where(k % 3 == 0, 27., 0.)
def c(L, n, a, b, turn): A, F = (t3, s3) if turn else (78 + 0 * k, 27 + 0 * k); return ((n - 5 - 3 * A + b * F + a * A * f(k * L)) / k ** 5).sum()
def run(a, b):
    L = np.exp(np.linspace(np.log(.02), np.log(40), 2000)); z = float((1 / k ** 5).sum()); C0, C3 = (np.array([c(x, 0, a, b, u) for x in L]) for u in (0, 1)); d = C3 - C0; i = np.where(d[:-1] * d[1:] < 0)[0]; out = []
    for n in range(0, 401, 4):
        v = np.minimum(C0, C3) + n * z; v = v / L ** 4; m = np.where((v[1:-1] < v[:-2]) & (v[1:-1] < v[2:]))[0] + 1
        if len(m): out.append(dict(neutral=n // 4, size_times_mass=float(L[m[0]]), three_SU3=bool(C3[m[0]] < C0[m[0]]), energy=float(v[m[0]])))
    return dict(a=a, b=b, turn_changes_at=[float(L[j]) for j in i], minima=out)
if __name__ == "__main__":
    o = [run(4, 0), run(12, 4), run(12, 8), run(16, 8), run(40, 8)]
    for r in o: m = r["minima"]; t = [x for x in m if x["three_SU3"]]; print(r["a"], r["b"], r["turn_changes_at"], len(m), len(t), m[:1], m[-1:], t[:1], t[-1:])
    json.dump(o, open("../data/toe_pass13183_size.json", "w"), indent=1)
