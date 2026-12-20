"""Pass 13011, part 10.  Join with the parallel track (GRAPH_RECONSTRUCTION.md, f12c514e2: P, B, T and 6Y = B + 3T from one graph vacuum).
 Independent check with plain Pati-Salam matrices: right-handed block = C^4 (colour+lepton) x C^2, vacuum v = e_4 x w of rank one.
 (a) P = 1 - 1_4 x (reduced density matrix of v on C^2) = 1/2 + T3R, exactly, because a rank-one vacuum has a pure reduced state; what a rank-two admixture would do to the up quarks.
 (b) the central generator of the stabiliser of v gives (u, d, N, e) = (-4, 2, 0, 6).   (c) sign of det M_u det M_d (theta = 0 or pi) for linear coupling to it."""
import itertools, json, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
def su(n):
    G = []
    for i, j in itertools.combinations(range(n), 2):
        a = np.zeros((n, n), complex); a[i, j] = a[j, i] = 1; b = np.zeros((n, n), complex); b[i, j] = -1j; b[j, i] = 1j; G += [a, b]
    return G + [np.diag([1.] * k + [-k] + [0.] * (n - k - 1)).astype(complex) for k in range(1, n)]
def vacuum(w, e=None):
    e = np.eye(4)[3] if e is None else e; v = np.kron(e, w / np.linalg.norm(w)); Z = v.reshape(4, 2); rho = Z.T @ Z.conj(); return v, np.eye(8) - np.kron(np.eye(4), rho)
def center(v):
    G = [np.kron(a, np.eye(2)) for a in su(4)] + [np.kron(np.eye(4), b) for b in su(2)]; M = np.array([g @ v for g in G]).T; u, s, h = np.linalg.svd(np.r_[M.real, M.imag]); K = [sum(c * g for c, g in zip(r, G)) for r in h[(s > 1e-9).sum():]]
    A = np.array([[(a @ b - b @ a).ravel() for b in K] for a in K]).reshape(len(K), -1); u, s, h = np.linalg.svd(np.r_[A.T.real, A.T.imag]); Z = [sum(c * g for c, g in zip(r, K)) for r in h[(s > 1e-9).sum():]]; return len(K), Z
def detsign(o):
    from toe_pass13011_fit import herm, sh
    y, sg = np.array(o["y"]), o["sg"]; m = np.exp(y[:3]); S = m * np.array([1, *sg]); d = np.linalg.eigvalsh(herm(S + sh(y[3]) * m[0], sh(y[4:7]) * m[0])); return int(np.prod(np.sign(-S)) * np.prod(np.sign(d))), int(np.prod(np.sign(S)) * np.prod(np.sign(d)))
if __name__ == "__main__":
    w = np.array([1, 0.]); v, P = vacuum(w); n, Z = center(v); c = np.diag(Z[0]).real; c = c / c[0] * -4   # order: colours x (w, w_perp), lepton x (w, w_perp)
    print("stabiliser in SU(4)xSU(2)_R:", n, "+ 3 of SU(2)_L; centre", len(Z), "charges (u, d | N, e):", c[0], c[1], c[6], c[7], " P:", np.diag(P).real[[0, 1, 6, 7]])
    print("mixed state with weight q on the other direction: up quarks get k = q/(1-q); limit |k| < 0.004-0.01 -> q < about 0.01")
    O = [o for o in json.load(open(os.path.join(ROOT, "data", "toe_pass13011_hyper.json"))) if o["r0"] == .5]; D = sorted({(tuple(o["sg"]), *detsign(o)) for o in O}); print("(signs of S, sign det with linear charge -4:2, with |charge|):", D)
    json.dump(dict(dim=n, charges=[c[0], c[1], c[6], c[7]], P=np.diag(P).real[[0, 1, 6, 7]].tolist(), detsigns=D), open(os.path.join(ROOT, "data", "toe_pass13011_vacuum.json"), "w"), indent=1)
