"""Pass 13207 I: which masses must the heavy partners of the neutrinos have?   m = Y M^-1 Y^T.  three partner combinations couple (the three rows of Y);  X = the 3 x 3 inverse mass table they need:  X = y^-1 m y^-T with the measured mixing and masses (normal order, lightest mass m1 free, unknown phases random).
 result: the ratio of the inverse masses and how much the order of X mirrors the order of the couplings.  second: partner masses ordered like the couplings squared with random factors: is the fit then typical?"""
import json
import numpy as np
import toe_pass13206_complex as C
import toe_pass13206_nu as NU
A12, A23, A13 = np.arcsin(np.sqrt([.307, .56, .022])); D = np.array([0, 8.6e-3, .0502])
def pmns(d):
    c, s = np.cos, np.sin; a = np.array([[1, 0, 0], [0, c(A23), s(A23)], [0, -s(A23), c(A23)]]); b = np.array([[c(A13), 0, s(A13) * np.exp(-1j * d)], [0, 1, 0], [-s(A13) * np.exp(1j * d), 0, c(A13)]]); e = np.array([[c(A12), s(A12), 0], [-s(A12), c(A12), 0], [0, 0, 1]]); return a @ b @ e
def need(Y, E, r, n):
    B = np.linalg.svd(E)[2].conj().T[:, ::-1]; u, s, v = np.linalg.svd(Y, full_matrices=False); o = []          # B: e mu tau
    for _ in range(n): U = pmns(r.uniform(0, 6.28)) * np.exp(1j * r.uniform(0, 6.28, 3)); m1 = 10 ** r.uniform(-4, -2); m = np.sqrt(D ** 2 + m1 ** 2); W = B.conj() @ (U * np.exp(1j * r.uniform(0, 6.28, 3))[:, None]); X = (u.conj().T @ (W * m) @ W.T @ u.conj()) / s[:, None] / s; x = np.linalg.svd(X, compute_uv=False); o.append([x[1] / x[0], x[2] / x[0], *np.abs(np.diag(X)) / x[0]])
    return np.array(o), s
def ordered(Y, E, r, n, p):
    """inverse masses scaled by coupling^-p in the directions that couple"""
    u, s, v = np.linalg.svd(Y, full_matrices=False); q = []
    for _ in range(n): a = r.normal(size=(3, 3)) + 1j * r.normal(size=(3, 3)); k = s ** (-p / 2); Xi = (a + a.T) * k[:, None] * k; m = (u * s) @ Xi @ (u * s).T; B = np.linalg.svd(E)[2].conj().T; W = np.linalg.svd(m)[2].conj().T; d = np.linalg.svd(m, compute_uv=False); U = np.abs(B.conj().T @ W) ** 2; e3 = U[2, 0]; q.append((d[1] / d[0], d[2] / d[0], e3, U[2, 1] / (1 - e3), U[1, 0] / (1 - e3)))
    q = np.array(q); return np.median(q, axis=0), float(np.mean((q[:, 0] > .1) & (q[:, 0] < .4) & (q[:, 2] < .045) & (q[:, 3] > .2) & (q[:, 3] < .45) & (q[:, 4] > .35) & (q[:, 4] < .65)))
if __name__ == "__main__":
    o = []
    for y in json.load(open("../data/toe_pass13206_evolve.json")):
        s = C.member(np.array(y["power"]), np.array(y["dice"])); T = C.tables(s); Y, k = NU.coupling(s, T); r = np.random.default_rng(2); x, sv = need(Y, T["E"], r, 2000); a = {p: ordered(Y, T["E"], r, 3000, p) for p in (0, 1, 2)}; o.append(dict(Y=(sv / sv[0]).tolist(), inverse=np.exp(np.median(np.log(x), axis=0)).tolist(), fit={str(p): dict(median=v[0].tolist(), near=v[1]) for p, v in a.items()})); print("Y", np.round(sv / sv[0], 3), "needed inverse masses 1 :", np.round(o[-1]["inverse"][:2], 3), "near", {p: round(v[1], 4) for p, v in a.items()}, "median p=2", np.round(a[2][0], 3), flush=True)
    r = np.random.default_rng(0); print("control: free random light table", ordered(np.eye(3), np.eye(3), r, 20000, 0)[1]); json.dump(o, open("../data/toe_pass13207_partners.json", "w"), indent=1)
