"""Pass 13071: is the family rotation the modular data of a Z3 topological phase?  Families = three lowest modes of a three-flux torus
(boundary phases 1/2,1/2) = ground states of U(1)_3-type Chern-Simons on the torus.  The 120-degree rotation R3 (computed from the mode
functions, Pass 13037) is compared, up to phase, with words (S T)^k, S^a T^b ... built from S = DFT/sqrt3 and several candidate T matrices
T_c = diag(exp(2 pi i c j^2/6)) and shifted versions diag(exp(2 pi i c (j+1/2)^2/6)) (the 1/2 boundary phases)."""
import json, math, itertools, numpy as np
w = np.exp(2j * np.pi / 3)
def vec3(p, a1=.5, at=.5, K_=7):
    x, y = p; out = []
    for a in range(3):
        s = 0
        for k in range(-K_, K_ + 1):
            m = k + (a + a1) / 3; s += np.exp(1j * math.pi * 3 * w * (m + y) ** 2 + 2j * math.pi * 3 * (m + y / 2) * x - 2j * math.pi * m * at)
        out.append(s)
    return np.array(out)
rng = np.random.default_rng(2); rows = []
for _ in range(60):
    p = rng.random(2); A = vec3(p); B = vec3(np.array([-p[1], p[0] - p[1]]) % 1)
    rows.append(np.kron(np.outer(A, A.conj()).T, np.eye(3)) - np.kron(np.eye(3), np.outer(B, B.conj())))
_, s, vh = np.linalg.svd(np.vstack(rows)); R = vh[-1].conj().reshape(3, 3, order="F"); R /= abs(np.linalg.det(R)) ** (1 / 3)
def same(A, B):
    c = np.vdot(B.flatten(), A.flatten()) / np.vdot(B.flatten(), B.flatten()); return np.abs(A - c * B).max() < 1e-8
S = np.array([[np.exp(2j * np.pi * i * k / 3) for k in range(3)] for i in range(3)]) / math.sqrt(3)
hits = []
for c, shift in itertools.product(range(1, 6), (0, .5)):
    T = np.diag([np.exp(2j * np.pi * c * (j + shift) ** 2 / 6) for j in range(3)])
    for word in itertools.product(["S", "s", "T", "t"], repeat=3):
        M = np.eye(3, dtype=complex)
        for g in word: M = M @ {"S": S, "s": S.conj().T, "T": T, "t": T.conj().T}[g]
        if same(R, M): hits.append(dict(c=c, shift=shift, word="".join(word)))
O = dict(residual=float(s[-1] / s[0]), n_hits=len(hits), hits=hits[:8])
print(json.dumps(O, indent=1)); json.dump(O, open("data/toe_pass13071.json", "w"), indent=1)
