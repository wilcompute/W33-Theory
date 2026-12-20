"""Pass 13022, part 2.  Families from the three fixed points of T^2/Z3 instead of flux (the 45 is neutral under the family flux,
parallel track 7b214cb3c).  Fixed-point multiplicity is blind to gauge charge, so 16s, 10s and 45s all come three times.
Flavour group Delta(54) (Kobayashi-Nilles-Ploger-Raby-Ratz hep-ph/0611020): theta-sector fields at fixed point i get
P: i -> i+1, Q: omega^i (space-group selection), R: transposition 1<->2.  theta^2 fields: conjugate.  Untwisted: trivial.
Count invariant tensors for each sector assignment of (psi, partner, Higgs) and of the arrow terms."""
import itertools, json, os, numpy as np
w = np.exp(2j * np.pi / 3)
P = np.roll(np.eye(3), 1, axis=0); Q = np.diag([1, w, w * w]); R = np.eye(3)[[0, 2, 1]]
def rep(kind, sign=1):
    if kind == "u": return [np.eye(1)] * 3
    g = [P, Q, sign * R]; return g if kind == "t" else [x.conj() for x in g]
def invariants(kinds, signs=None):
    signs = signs or [1] * len(kinds); dims = [1 if k == "u" else 3 for k in kinds]; N = int(np.prod(dims))
    A = np.zeros((0, N), complex)
    for gi in range(3):
        G = np.ones((1, 1))
        for k, s in zip(kinds, signs): G = np.kron(G, rep(k, s)[gi])
        A = np.vstack([A, G - np.eye(N)])
    _, sv, vh = np.linalg.svd(A); null = vh[np.sum(sv > 1e-9):].conj()
    return null.reshape(-1, *dims)
O = {}
for name, kinds in {"psi(t) X(t2) phi(u)": "ttu"[:0] + "t" + "b" + "u", "psi(t) X(t) phi(t)": "ttt", "psi(t) X(t) phi(u)": "ttu", "psi(t) X(t2) phi(t)": "tbt"}.items():
    inv = invariants(list(kinds)); O[name] = len(inv)
    print(name, "invariants:", len(inv))
    if name.startswith("psi(t) X(t2) phi(u)"): C = inv[0].reshape(3, 3); C = C / C[0, 0]; print("  coupling matrix =\n", np.round(C, 12).real); O["universal_matrix"] = np.round(C.real, 12).tolist()
# arrow terms: partner mass X_i X_j a_k (X, a in theta sector), with or without a sign singlet (Sigma odd under R)
for sg in (1, -1):
    inv = invariants(list("ttt"), [1, 1, sg]) if False else None
    # R-odd singlet multiplies the tensor by sg: equivalent to imposing T = sg * R T
    kinds = list("ttt"); N = 27; A = []
    for gi, sgn in ((0, 1), (1, 1), (2, sg)):
        G = np.ones((1, 1))
        for k in kinds: G = np.kron(G, rep(k)[gi])
        A.append(G - sgn * np.eye(N))
    _, sv, vh = np.linalg.svd(np.vstack(A)); null = vh[np.sum(sv > 1e-9):].conj().reshape(-1, 3, 3, 3)
    eps = np.zeros((3, 3, 3)); absE = np.zeros((3, 3, 3)); dlt = np.zeros((3, 3, 3))
    for i, j, k in itertools.permutations(range(3)): eps[i, j, k] = np.linalg.det(np.eye(3)[[i, j, k]]); absE[i, j, k] = 1
    for i in range(3): dlt[i, i, i] = 1
    def inspan(T): B = null.reshape(len(null), -1).T; c = np.linalg.lstsq(B, T.ravel(), rcond=None)[0]; return bool(np.linalg.norm(B @ c - T.ravel()) < 1e-9)
    key = "X X a" + (" Sigma(R-odd)" if sg < 0 else ""); O[key] = dict(n=len(null), eps=inspan(eps), abs_eps=inspan(absE), delta=inspan(dlt)); print(key, O[key])
json.dump(O, open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "toe_pass13022_fixed.json"), "w"), indent=1)
