"""Pass 13208 D2: the masses of the 13205 member with lengths that (nearly) solve the field equation: harmonic waves as in toe_pass13207_fibre.py, but the length matrix of V is the balanced one of toe_pass13208_hym.py (degree k).
 k = 0 means the inherited lengths of 13207.  the balancing uses its own, larger set of points; the overlaps use n plane sections."""
import sys, json, time
import numpy as np
import toe_pass13208_hym as Y
A, C, Z = Y.A, Y.C, Y.Z
class Eq(A.Space):
    def __init__(s, M, n, seed, k, big):
        super().__init__(M, n, seed); s.k = k; F = Y.Field(M, k, n, seed, steps=0); L = Y.Field(M, k, big, seed + 50, steps=40); F.Gi = L.Gi; s.dev = Y.deviation(F), L.hist[-1]; assert np.allclose(F.z, s.z); s.Q = F.Q; s.Lh = np.linalg.cholesky(F.lengths()).conj().transpose(0, 2, 1) @ F.Q.conj().transpose(0, 2, 1); s.v = np.sqrt(s.w / len(s.w)); s.ij = np.triu_indices(5, 1)
    def flat(s, x): return (np.einsum("nba,naj,njk->nbk", s.Lh, x, s.up.conj(), optimize=True) * s.v[:, None, None]).reshape(-1)
    def flat2(s, x): return (np.einsum("nca,nabj,ndb,njk->ncdk", s.Lh, x, s.Lh, s.up.conj(), optimize=True)[:, s.ij[0], s.ij[1]] * s.v[:, None, None]).reshape(-1)
def masses(M, n, seed, k, big=400):
    T = C.tables(M); s = Eq(M, n, seed, k, big) if k else A.Space(M, n, seed); W = {}
    for c in range(3): ix, X = M.tens(c); W["t%d" % c] = A.white(A.gram(A.harmonic(*A.tens(s, c, ix, X))))
    for c in (0, 1): ix, X = M.bars(c); X = T["V"][1:] @ X if c == 0 else X; W["b%d" % c] = A.white(A.gram(A.harmonic(*A.fives(s, c, ix, X))))
    return C.numbers(W["t2"] @ T["U"] @ W["t1"].T, W["t2"] @ T["D"] @ W["b1"].T, W["t0"] @ T["E"] @ W["b0"].T), (s.dev if k else None)
if __name__ == "__main__":
    k, sd, n = map(int, sys.argv[1:4]); t = time.time(); M = Y.best(); x, d = masses(M, n, sd, k); K = [a for a in C.ALL if a != "Vtd"]; w = 10 ** max(abs(np.log10(x[a] / C.ALL[a])) for a in K); print("k", k, "seed", sd, "deviation", d, {a: "%.2g" % x[a] for a in K}, "worst x%.2g" % w, round(time.time() - t), "s"); json.dump(dict(k=k, seed=sd, n=n, dev=d, worst=w, row={a: float(v) for a, v in x.items()}), open("../data/toe_pass13208_lengths_%d_%d.json" % (k, sd), "w"))
