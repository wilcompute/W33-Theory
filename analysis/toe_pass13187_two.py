"""Pass 13187 D: two family fields.  A, B = two curves of third degree, each at rest (Hesse form, m1 and m2), turned against each other by a family rotation R.  tables: up = A.h1 , down = A.h2 + B.h3 (h = three Higgs amplitudes each).
 (1) can quark masses and mixings be fitted, and how special is the point (smallest change of an input that spoils it)?  (2) does a fixed step between families appear: fitted |m| and singular values?  control: B switched off must fail as in 13186."""
import json, sys, time
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.linalg import expm
from scipy.optimize import least_squares
import toe_pass13186_cubic as C
GM = []
for a in range(3):
    for b in range(a): x = np.zeros((3, 3), complex); x[a, b] = x[b, a] = 1; y = np.zeros((3, 3), complex); y[a, b], y[b, a] = -1j, 1j; GM += [x, y]
GM = np.array(GM + [np.diag([1, -1, 0]).astype(complex), np.diag([1, 1, -2]) / 3 ** .5])
def tables(z, on=1.):
    c = lambda i, n=1: z[i:i + n] + 1j * z[i + n:i + 2 * n]; R = expm(1j * np.einsum("a,aij->ij", z[4:12], GM)); A = C.hesse(c(0)[0]); B = np.einsum("ai,bj,ck,ijk->abc", R, R, R, C.hesse(c(2)[0])); return A @ c(12, 3), A @ c(18, 3) + on * B @ c(24, 3)
def obs(z, on=1.):
    U = [np.linalg.svd(y) for y in tables(z, on)]; s = [np.log(u[1][::-1] / u[1][0] + 1e-30) for u in U]; W = U[0][0][:, ::-1].conj().T @ U[1][0][:, ::-1]; g = np.angle(-W[0, 0] * np.conj(W[0, 2]) / (W[1, 0] * np.conj(W[1, 2]))); return np.array([s[0][0], s[0][1], s[1][0], s[1][1], abs(W[0, 1]), abs(W[1, 2]), abs(W[0, 2]), abs(g)])
def run(a):
    seed, on, sec = a; t = time.time(); b = []; r = np.random.default_rng(seed)
    while time.time() - t < sec:
        z = r.normal(size=30); z[:2] *= 10 ** r.uniform(-4, 0); z[12:] *= 10 ** r.uniform(-2, 0, 18); s = least_squares(lambda y: (obs(y, on) - C.OBS) / C.SIG, z, x_scale="jac", max_nfev=200); b.append((float(2 * s.cost), s.x.tolist()))
    return b
def special(z):                                                          # largest log-derivative: d ln(obs) / d ln(input)
    z = np.array(z); J = np.array([(obs(z + h) - obs(z - h)) / 2e-6 for h in np.diag(1e-6 * abs(z))]); q = C.OBS.copy(); q[:4] = 1; return float(abs(J / q).max())
if __name__ == "__main__":
    with ProcessPoolExecutor(6) as ex: R = list(ex.map(run, [(i, 1., 40) for i in range(5)] + [(9, 0., 40)]))
    A = sorted(sum(R[:5], []), key=lambda x: x[0]); ok = [x for x in A if x[0] < 1]; off = min(x[0] for x in R[5]); sp = [special(x[1]) for x in ok[:40]]; r = np.random.default_rng(77); D = np.array([obs(r.normal(size=30)) for _ in range(4000)])
    o = dict(starts=len(A), good=len(ok), best=A[0][0], without_second=off, starts_without=len(R[5]), sensitivity=dict(smallest=min(sp) if sp else None, median=float(np.median(sp)) if sp else None), fitted_m1=[float(np.hypot(*x[1][:2])) for x in ok[:40]], random_middle=np.median(D, 0).tolist(), random_share_as_steep=float(((D[:, 0] < C.OBS[0]) & (D[:, 5] < .05)).mean()), values=obs(np.array(A[0][1])).tolist(), wanted=C.OBS.tolist(), example=A[0][1], sizes_Higgs=[[float(np.hypot(x[1][i + k], x[1][i + 3 + k])) for i in (12, 18, 24) for k in range(3)] for x in ok[:10]])
    print({k: v for k, v in o.items() if k not in ("example",)}); json.dump(o, open("../data/toe_pass13187_two.json", "w"), indent=1)
