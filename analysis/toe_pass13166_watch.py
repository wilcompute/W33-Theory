"""Pass 13166 D: a watch that bends space.  Box world of Pass 13164: K(size fixed) as function of three weights
A, B and watch C.  J_ij = - second derivative of the generator.  Reading the watch leaves J_AB - J_CA J_CB / J_CC."""
import json
import numpy as np
from toe_pass13164_grains import blobs, solve, grid
from toe_pass13165_localclock import concurrence

N, G, S = 24, 0.02, 0.07


def J(places, sizes, h=0.04):
    f = [blobs(N, [x], s)[0] for x, s in zip(places, sizes)]
    gen = lambda e: np.sqrt(solve(np.full((N,) * 3, 1.0) + sum(a * b for a, b in zip(e, f)), G=G)[0])
    k0 = gen([0, 0, 0]); n = len(f); M = np.zeros((n, n)); I = np.eye(n) * h
    first = [(gen(I[i]) - gen(-I[i])) / 2 / h for i in range(n)]
    for i in range(n):
        for j in range(i, n):
            if i == j: v = (gen(I[i]) + gen(-I[i]) - 2 * k0) / h**2
            else: v = (gen(I[i] + I[j]) - gen(I[i] - I[j]) - gen(I[j] - I[i]) + gen(-I[i] - I[j])) / 4 / h**2
            M[i, j] = M[j, i] = -v
    return M / np.mean(first)          # rate of a weightless uniform watch = 1


def newton_J(places, sizes):
    q2 = (grid(N) ** 2).sum(0); q2[0, 0, 0] = np.inf
    f = [blobs(N, [x], s)[0] for x, s in zip(places, sizes)]
    return np.array([[4 * np.pi * G * (a * np.fft.ifftn(np.fft.fftn(b) / q2).real).mean() for b in f] for a in f])


def left(M): return float(M[0, 1] - M[0, 2] * M[1, 2] / M[2, 2])


def quantum(M, T, w=8.0, d=8192, fine=1 / 32):
    """check with an actual watch of energy spread w; levels so close that its dial never goes round twice"""
    c = (np.arange(d) - d // 2) * fine; g = np.exp(-c**2 / 4 / w**2); g /= np.linalg.norm(g)
    out = np.zeros((4, d), complex)
    for k, (a, b) in enumerate([(0, 0), (0, 1), (1, 0), (1, 1)]):
        e = a + b + c; quad = M[0, 0] * a * a + M[1, 1] * b * b + M[2, 2] * c * c + 2 * M[0, 1] * a * b + 2 * M[0, 2] * a * c + 2 * M[1, 2] * b * c
        out[k] = .5 * g * np.exp(-1j * T * (e - .5 * quad))
    f = np.fft.ifft(np.fft.ifftshift(out, axes=1), axis=1) * d**.5; p = (abs(f)**2).sum(0)
    return float(sum(q * concurrence(np.outer(v, v.conj()) / q) for v, q in zip(f.T, p) if q > 1e-8 * p.max()))


def main():
    A, B = (.2, .5, .5), (.7, .5, .5); rows = []
    for d in (0, .05, .1, .15, .2, .25):
        M = J([A, B, (A[0] + d, .5, .5)], [S] * 3); m = newton_J([A, B, (A[0] + d, .5, .5)], [S] * 3)
        rows.append(dict(watch_distance=d, J_AB=float(M[0, 1]), left=left(M), share=left(M) / float(M[0, 1]), newton_part_AB=float(m[0, 1]), clock_part=float(M[0, 1] - m[0, 1]), J_CC=float(M[2, 2]), M=M.tolist()))
    T = 0.6 / rows[0]["J_AB"]
    for r in rows: r["entangled_with_watch"] = quantum(np.array(r["M"]), T); r["entangled_by_size"] = float(abs(np.sin(T * r["J_AB"] / 2)))
    json.dump(dict(G=G, blob=S, T=T, rows=rows), open("../data/toe_pass13166_watch.json", "w"), indent=1); return rows


if __name__ == "__main__":
    for r in main(): r.pop("M"); print({k: round(v, 5) for k, v in r.items()})
