"""Pass 13009, part 4.  Neutrinos with one real symmetric matrix of their own, in the basis where S is diagonal; simplest = most zeros.  All patterns with 2 or 3 independent zeros, matrix or inverse, both orderings, three charged-lepton solutions.
 5 observables (ratio, 3 angles, delta).  Output: chi2, delta, sum of masses, m_betabeta.  Usage: data | control n"""
from toe_pass13008_nu import *
IDX = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]; DM = dict(NO=2.513e-3, IO=2.484e-3)
def fitz(q):
    e, zero, inv, io, seed = q; sg, x = J[e][1], J[e][2]; Ue = Ue_of(3., tuple(sg), x); free = [i for i in range(6) if i not in zero]; D = (NO, IO)[io]; T = None; rng = np.random.default_rng(seed + 7)
    if seed: z = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); Q = np.linalg.qr(z)[0]; a = abs(Q)**2; c = 1 - a[0, 2]; T = (np.array([a[0, 1] / c, a[0, 2], a[1, 2] / c]), rng.uniform(0, 360))
    def mat(y):
        M = np.zeros((3, 3), complex)
        for k, i in enumerate(free): a, b = IDX[i]; M[a, b] = M[b, a] = y[k]
        return np.linalg.inv(M + 1e-12 * np.eye(3)) if inv else M
    def f(y):
        M = mat(y)
        if not np.isfinite(M).all(): return np.full(5, 1e3)
        return np.r_[chi(obs(M[None], Ue)[io], D, io, T)[0], .01 * math.log(np.abs(y).max() + 1e-30)]
    B = None
    for _ in range(24 if seed else 40):
        try: b = least_squares(f, rng.normal(size=len(free)) * 10 ** rng.uniform(-1.5, .5, len(free)), max_nfev=100)
        except Exception: continue
        if B is None or 2 * b.cost < B[0]: B = (2 * b.cost, b.x)
    if B is None: return None
    M = mat(B[1]); o = obs(M[None], Ue)[io]; m = o[3][0]; k = math.sqrt(DM["IO" if io else "NO"] / abs((m[1] if io else m[2])**2 - (m[2] if io else m[0])**2)); mee = abs((Ue.conj().T @ M @ Ue.conj())[0, 0]) * k
    return (float((chi(o, D, io, T)[0]**2).sum()), len(zero), [str(IDX[i]) for i in zero], "inverse" if inv else "direct", "IO" if io else "NO", e, float(o[2][0]), (m * k * 1e3).tolist(), float(m.sum() * k * 1e3), float(mee * 1e3), o[1][0].tolist())
def jobs(seed, es): return [(e, z, inv, io, seed) for e in es for n in (2, 3) for z in itertools.combinations(range(6), n) for inv in (0, 1) for io in (0, 1)]
if __name__ == "__main__":
    with Pool(8) as P:
        if sys.argv[1] == "data":
            R = sorted((r for r in P.imap_unordered(fitz, jobs(0, (0, 1, 2)), chunksize=2) if r), key=lambda r: r[0]); json.dump(R, open(os.path.join(ROOT, "data", "toe_pass13009_nu0.json"), "w"))
            for n in (3, 2): L = [r for r in R if r[1] == n]; print(n, "zeros: tried", len(L), "below 3, 6, 12:", [sum(r[0] < c for r in L) for c in (3, 6, 12)]); [print("  %.2f" % r[0], r[2], r[3], r[4], "e-sol", r[5], "delta %.0f sum %.0f meV mbb %.1f" % (r[6], r[8], r[9]), "m", np.round(r[7], 1)) for r in L[:16]]
        else:
            C = []
            for s in range(1, int(sys.argv[2]) + 1): R = [r for r in P.imap_unordered(fitz, jobs(s, (0,)), chunksize=2) if r]; C.append([float(min(r[0] for r in R if r[1] == n)) for n in (3, 2)]); print(s, C[-1], flush=True)
            json.dump(C, open(os.path.join(ROOT, "data", "toe_pass13009_nu0_control.json"), "w"))
