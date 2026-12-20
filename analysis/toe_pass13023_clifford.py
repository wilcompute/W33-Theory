"""Pass 13023, part 1.  Kill the lepton delta_ijk term with the qutrit Clifford group (the W(3,3) point stabiliser, Pass 11105).
Delta(54) = <P, Q, R> on the three fixed points allows X X a through delta_ijk (same point) and |eps_ijk| (three points); the fit needs
delta < 2e-3 of |eps| (Pass 13022).  The Clifford quadratic phase D = diag(omega^(c^2)) = diag(1, w, w) normalises H27
(D P D^-1 = P Q-type, Pass 11105: not a symmetry of the string selection rule, so this is a field-theory flavour symmetry).
On delta_iii it gives omega^(3c^2) = 1, on the triple (0,1,2) omega^(0+1+4) = omega^2.  So a flavon a with character chi(D) = omega
couples only to |eps| (and eps), never to delta.  Check every term of the model in the group <P, Q, R, D> with characters."""
import itertools, json, os
import numpy as np
w = np.exp(2j * np.pi / 3)
P = np.roll(np.eye(3), 1, axis=0); Q = np.diag([1, w, w * w]); R = np.eye(3)[[0, 2, 1]]; D = np.diag([1, w, w])
GEN = [P, Q, R, D]
def rep(kind, chiD=1, chiR=1):
    """kind t: triplet, b: conjugate triplet, u: singlet; chi = extra one-dimensional character on (R, D)."""
    if kind == "u": return [np.eye(1), np.eye(1), chiR * np.eye(1), chiD * np.eye(1)]
    g = [P, Q, chiR * R, chiD * D]; return g if kind == "t" else [x.conj() for x in g]
def invariants(fields):
    dims = [1 if f[0] == "u" else 3 for f in fields]; N = int(np.prod(dims)); A = []
    for gi in range(4):
        G = np.ones((1, 1))
        for f in fields: G = np.kron(G, rep(*f)[gi])
        A.append(G - np.eye(N))
    _, sv, vh = np.linalg.svd(np.vstack(A)); return vh[np.sum(sv > 1e-9):].conj().reshape(-1, *[d for d in dims if d > 1] or [1])
eps = np.zeros((3, 3, 3)); absE = np.zeros((3, 3, 3)); dlt = np.zeros((3, 3, 3))
for i, j, k in itertools.permutations(range(3)): eps[i, j, k] = np.linalg.det(np.eye(3)[[i, j, k]]); absE[i, j, k] = 1
for i in range(3): dlt[i, i, i] = 1
def contains(null, T):
    if len(null) == 0: return False
    B = null.reshape(len(null), -1).T; c = np.linalg.lstsq(B, T.ravel(), rcond=None)[0]; return bool(np.linalg.norm(B @ c - T.ravel()) < 1e-9)
def report(name, fields, tensors=True):
    null = invariants(fields); r = dict(n=len(null))
    if tensors and null.ndim == 4: r.update(delta=contains(null, dlt), abs_eps=contains(null, absE), eps=contains(null, eps))
    if null.ndim == 3 and len(null): C = null[0] / null[0][0, 0] if abs(null[0][0, 0]) > 1e-9 else null[0]; r["matrix_is_identity"] = bool(np.allclose(C, np.eye(3)))
    print(f"{name:42s}", r); return r
O = {}
# psi: theta (t);  partners X, X~: theta^2 (b);  Higgs, Sigma: bulk;  arrow a: b with chi(D) = w^-1 so that a* style phases cancel
for chi in (1, w, w * w):
    tag = {1: "1", w: "w", w * w: "w2"}[chi]
    O[f"X X a (chi_a(D)={tag})"] = report(f"X X a, chi_a(D)={tag}", [("b",), ("b",), ("b", chi)])
    O[f"X X a Sigma_odd (chi_a(D)={tag})"] = report(f"X X a Sigma(R-odd), chi_a(D)={tag}", [("b",), ("b",), ("b", chi), ("u", 1, -1)])
O["psi X~ phi"] = report("psi(t) X~(b) phi(u)", [("t",), ("b",), ("u",)])
O["X X s (masses)"] = report("X X s, s plain", [("b",), ("b",), ("b",)])
json.dump(O, open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "toe_pass13023_clifford.json"), "w"), indent=1)
