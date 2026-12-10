r"""Pass 12837 -- all generalised CP transformations of Delta(54) inside the W(3,3) Clifford group, and their predictions.
CP: nu -> X nu*.  Consistency: X rho(g)* X^dag in rho(Delta(54)) for generators g; X X* proportional to 1.
Neutrino residual = CP only:  X^T m X = m* (Majorana).  Charged leptons diagonal in the clock basis (Z3 < Delta(27)).
For each consistent X: sample m, Takagi-diagonalise, record (s23^2, sin delta) over all row assignments of e (rows of
the clock basis) -> classify: free angles with delta in {0, pi}; theta23 = 45 deg & |sin delta| = 1; other relations.
"""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12835_orbifold_delta54.py")).read().split("res = dict(")[0]
exec(src)
D54keys = set(D54.keys())
gens54 = [su3(X), su3(Zc), su3(Pm)]
def in54(M):
    for ph in (1, np.exp(2j * np.pi / 3), np.exp(-2j * np.pi / 3)):
        if key(ph * M) in D54keys: return True
    return False
consistent = []
for k, Xc in group.items():
    if not all(in54(Xc @ g.conj() @ Xc.conj().T) for g in gens54): continue
    XXs = Xc @ Xc.conj()
    if not np.allclose(XXs, XXs[0, 0] * np.eye(3), atol=1e-8): continue
    consistent.append(Xc)
rng = np.random.default_rng(7)
def takagi(m):
    ev, U = np.linalg.eigh(m.conj().T @ m)
    D = U.T @ m @ U
    return U @ np.diag(np.exp(-0.5j * np.angle(np.diag(D))))
def ang(U):
    s13 = abs(U[0, 2]); c13 = np.sqrt(max(1 - s13 ** 2, 1e-15))
    s12 = abs(U[0, 1]) / c13; s23 = abs(U[1, 2]) / c13
    c12, c23 = np.sqrt(max(1 - s12 ** 2, 0)), np.sqrt(max(1 - s23 ** 2, 0))
    J = np.imag(U[0, 0] * U[1, 1] * np.conj(U[0, 1]) * np.conj(U[1, 0]))
    den = c12 * s12 * c23 * s23 * c13 ** 2 * s13
    return s13 ** 2, s23 ** 2, (J / den if den > 1e-9 else 0.0)
classes = {}
for Xc in consistent:
    samples = []
    for _ in range(200):
        A = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); A = A + A.T
        m = 0.5 * (A + (Xc.T @ A @ Xc).conj())
        samples.append(takagi(m))
    for rp in itertools.permutations(range(3)):
        vals = [ang(U[list(rp), :]) for U in samples]
        vals = np.array([v for v in vals if v[0] > 0.01])
        if len(vals) < 20: continue
        s23s, sds = vals[:, 1], np.abs(vals[:, 2])
        if np.allclose(sds, 0, atol=1e-6): cls = "CP-conserving: delta in {0, pi}, angles free"
        elif np.allclose(s23s, 0.5, atol=1e-6) and np.allclose(sds, 1, atol=1e-6): cls = "mu-tau reflection: theta23 = 45 deg, |sin delta| = 1"
        elif np.allclose(sds, 1, atol=1e-6): cls = "maximal delta, theta23 free"
        elif np.allclose(s23s, 0.5, atol=1e-6): cls = "theta23 = 45 deg, delta free"
        else: cls = "no constraint on (theta23, delta)"
        classes[cls] = classes.get(cls, 0) + 1
res = dict(consistent_CP_count=len(consistent), classes=classes)
res["data"] = {"NuFIT6_noSK": dict(delta=177, pull_from_pi=(180 - 177) / 19.5), "NuFIT6_SK": dict(delta=212, pull_from_pi=(212 - 180) / 41)}
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12837_generalised_cp.json"), "w"), indent=1)
