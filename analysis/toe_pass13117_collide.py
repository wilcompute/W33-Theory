"""Pass 13117d: second universes counted, not searched.  Ising chain H = sum J ZZ + x X + z Z over the field F_p.
Take EVERY law over F_p (one per class of known relabelings), compute its exact spectrum (characteristic polynomial)
and count pairs of different classes with one spectrum.  Lang-Weil: if a second law existed for a typical law, the number
of such partners per law would tend to at least 1 as p grows; if not, it falls like 1/p."""
import json, sys, itertools, numpy as np
from numba import njit, prange


@njit(cache=True)
def charpoly_hash(H, p, inv):
    n = len(H); A = H.copy()
    for m in range(1, n - 1):                       # Hessenberg form
        i = m
        while i < n and A[i, m - 1] == 0: i += 1
        if i == n: continue
        if i != m:
            for j in range(n): t = A[i, j]; A[i, j] = A[m, j]; A[m, j] = t
            for j in range(n): t = A[j, i]; A[j, i] = A[j, m]; A[j, m] = t
        for i in range(m + 1, n):
            if A[i, m - 1]:
                u = A[i, m - 1] * inv[A[m, m - 1]] % p
                for j in range(m - 1, n): A[i, j] = (A[i, j] - u * A[m, j]) % p
                for j in range(n): A[j, m] = (A[j, m] + u * A[j, i]) % p
    P = np.zeros((n + 1, n + 1), np.int64); P[0, 0] = 1
    for m in range(1, n + 1):
        for j in range(m): P[m, j + 1] = P[m - 1, j]
        for j in range(m): P[m, j] = (P[m, j] - A[m - 1, m - 1] * P[m - 1, j]) % p
        t = 1
        for i in range(1, m):
            t = t * A[m - i, m - i - 1] % p
            if t == 0: break
            c = t * A[m - i - 1, m - 1] % p
            for j in range(m - i): P[m, j] = (P[m, j] - c * P[m - i - 1, j]) % p
    h = 0
    for j in range(n): h = h * p + P[n, j]          # exact: p^16 < 2^63 for p <= 13
    return h


@njit(parallel=True, cache=True)
def spectra(T, N, p, inv):
    out = np.zeros(len(T), np.int64); D = 2**N
    for q in prange(len(T)):
        H = np.zeros((D, D), np.int64); v = T[q]
        for i in range(D):
            s = 0
            for k in range(N): s += v[2 * N - 1 + k] * (1 - 2 * ((i >> k) & 1))
            for k in range(N - 1): s += v[k] * (1 - 2 * (((i >> k) ^ (i >> (k + 1))) & 1))
            H[i, i] = s % p
            for k in range(N): H[i, i ^ (1 << k)] = v[N - 1 + k]
        out[q] = charpoly_hash(H, p, inv)
    return out


def classes(N, p, fold=True):
    """J,x,z all nonzero (the open set of typical laws); x up to sign; flips fix the sign of every z; reflection by the smaller word"""
    h = range(1, (p - 1) // 2 + 1); a = np.array(list(itertools.product(*([range(1, p)] * (N - 1) + [h] * (2 * N)))), dtype=np.int64)
    r = np.concatenate([a[:, :N - 1][:, ::-1], a[:, N - 1:2 * N - 1][:, ::-1], a[:, 2 * N - 1:][:, ::-1]], 1); w = p**np.arange(a.shape[1]); return a[a @ w <= r @ w] if fold else a


if __name__ == "__main__":
    out = []
    for N, p in ((3, 5), (3, 7), (3, 11), (4, 5), (4, 7), (3, 13)):
        T = classes(N, p); inv = np.array([0] + [pow(i, -1, p) for i in range(1, p)]); s = spectra(T, N, p, inv); u, i, c = np.unique(s, return_inverse=True, return_counts=True)
        out.append(dict(N=N, p=p, classes=len(T), partners_per_law=float((c[i] - 1).mean()), share_of_laws_with_partner=float((c[i] > 1).mean()), partners_if_spectra_were_random=len(T) / p**(2**N - 1))); print(*out[-1].values(), flush=True)
    T = classes(4, 5, False); inv = np.array([0] + [pow(i, -1, 5) for i in range(1, 5)]); u, i, c = np.unique(spectra(T, 4, 5, inv), return_inverse=True, return_counts=True)
    out.append(dict(control="N=4, p=5, left-right mirror NOT identified: a true second solution", classes=len(T), partners_per_law=float((c[i] - 1).mean()))); print(out[-1])
    json.dump(out, open("data/toe_pass13117_collide.json", "w"), indent=1)
