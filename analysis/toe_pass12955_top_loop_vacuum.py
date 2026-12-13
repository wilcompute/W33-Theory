"""Pass 12955 (Claude track): top-loop selection of the magnetic Higgs shape + relative Wilson lines.

Parallel 60662d1e0 s6 showed: with a dynamical norm and a LOCAL sextic the shape objective is
beta^3/gamma^2 and the diffuse vacuum wins (refines Pass 12954's fixed-norm result).
Here the radial potential is quartic only: V = a r + q(h) r^2 with
q(h) = lam0 + lam*beta(h) - kap*T(h),  beta=int|Hh|^4,  T = Tr(YY^dag)^2 = sum s_i^4
(lam0: shape-independent zero-mode gauge quartic; kap: top-loop Coleman-Weinberg quartic,
-N_c/(8pi^2) Tr(YY^dag)^2 log).  For a<0, V_min = -a^2/(4 q(h)), so the shape objective is
exactly min q(h) <=> min (lam*beta - kap*T), independent of lam0 (needs q>0).
Exact: at unit norm T <= (sum s^2)^2 <= c^2 with equality iff Y rank 1 AND h in range(M),
i.e. h = proj(psi^2) (isometry of 35192561d).  So kap/lam -> inf selects perfect squares.
Then relative Wilson lines (parallel e765f218f/60662d1e0 code, reused) split the rank-1 Yukawa.
"""
from pathlib import Path
src = Path(__file__).with_name("toe_20261213_magnetic_higgs_vacuum.py").read_text()
exec(src.split("# Check analytic gradient independently.")[0])
import json

n = len(x)
A = np.stack([ymat(np.eye(12)[k]) for k in range(12)], axis=-1)  # Y = A @ h (linear)
assert np.allclose(np.einsum("ijk,k->ij", A, (h0 := rng.normal(size=12) + 1j * rng.normal(size=12))), ymat(h0))
c = 1.5526809921384737


def obj(t, lam, kap):
    h = t[:12] + 1j * t[12:]; r = np.linalg.norm(h); h = h / r
    phi = H @ h; a = np.abs(phi) ** 2
    b = float(np.mean(a * a)); gb = 2 * H.conj().T @ (a * phi) / n
    Y = np.einsum("ijk,k->ij", A, h); YY = Y @ Y.conj().T
    T = float(np.trace(YY @ YY).real); gT = np.einsum("ijk,ij->k", A.conj(), 2 * YY @ Y)
    val = lam * b - kap * T; g = lam * gb - kap * gT
    g = 2 * (g - 2 * val * h) / r
    return val, np.r_[g.real, g.imag]


t = rng.normal(size=24); d = rng.normal(size=24); d /= np.linalg.norm(d)
assert abs((obj(t + 1e-6 * d, 1, .7)[0] - obj(t - 1e-6 * d, 1, .7)[0]) / 2e-6 - obj(t, 1, .7)[1] @ d) < 1e-7


def sv(h):
    s = np.linalg.svd(ymat(h), compute_uv=False); return s / s[0]


def solve(lam, kap, starts=24):
    out = []
    for _ in range(starts):
        r = minimize(lambda t: obj(t, lam, kap), rng.normal(size=24), jac=True, method="L-BFGS-B",
                     options=dict(maxiter=2000, gtol=1e-11, ftol=1e-15))
        h = r.x[:12] + 1j * r.x[12:]; out.append((r.fun, h / np.linalg.norm(h)))
    out.sort(key=lambda z: z[0]); return out


res = dict(T_bound_c2=c * c)
scan = []
for kap in [0.0, 0.05, 0.1, 0.2, 0.3, 0.5, 1.0, 2.0, 5.0, 20.0]:
    sol = solve(1.0, kap)
    low = [h for v, h in sol if v - sol[0][0] < 1e-7]
    S = np.array([sv(h) for h in low])
    Ts = [float(np.sum(np.linalg.svd(ymat(h), compute_uv=False) ** 4)) for h in low]
    row = dict(kap_over_lam=kap, q_shape=sol[0][0], n_best=len(low), s2=[float(S[:, 1].min()), float(S[:, 1].max())],
               s3=[float(S[:, 2].min()), float(S[:, 2].max())], T_over_c2=max(Ts) / c ** 2,
               beta=float(np.mean(np.abs(H @ low[0]) ** 4)))
    scan.append(row); print(row, flush=True)
res["shape_scan"] = scan

# Asymptotics: s2 vs lam/kap for large kap (perturbation of the perfect-square manifold).
asym = []
for kap in [5.0, 10.0, 20.0, 50.0, 100.0]:
    sol = solve(1.0, kap, 16); h = sol[0][1]
    asym.append(dict(kap=kap, s2=float(sv(h)[1]), s3=float(sv(h)[2]), s2_times_kap=float(sv(h)[1] * kap)))
    print(asym[-1], flush=True)
res["large_kappa"] = asym

# Relative Wilson lines on the top-loop vacuum (kap -> large: use kap=20 vacuum and also exact best square).
hv = solve(1.0, 20.0, 16)[0][1]
dirs = [np.array([1., 2., -1., 1.]) / np.sqrt(7), np.array([2., -1., 1., -1.]) / np.sqrt(7)]
def overlap(delta, v):
    a = sections(x + delta * v, 1, seeds) @ W; b = sections(x - delta * v, 1, seeds) @ W
    prod = np.einsum("ni,nj->nij", a, b).reshape(n, 9)
    return H.conj().T @ prod / n
def yuk(Mw, h):
    return (Mw.conj().T @ h).reshape(3, 3)
OBS = np.log10([1 / 290, 1 / 600, 1 / 50, 1 / 20, .225, .042, .0037])
wil = []
for delta in [0.0, 0.002, 0.005, 0.01, 0.02, 0.05, 0.1]:
    Yu = yuk(overlap(delta, dirs[0]), hv); Yd = yuk(overlap(delta, dirs[1]), hv)
    U, s, _ = np.linalg.svd(Yu); Dd, u, _ = np.linalg.svd(Yd)
    K = (U.conj().T @ Dd)[::-1, ::-1]; Ka = np.abs(K)
    J = float(np.imag(K[0, 0] * K[1, 1] * np.conj(K[0, 1]) * np.conj(K[1, 0])))
    pred = np.log10(np.maximum([s[1] / s[0], s[2] / s[1], u[1] / u[0], u[2] / u[1], Ka[0, 1], Ka[1, 2], Ka[0, 2]], 1e-30))
    row = dict(delta=delta, up=(s / s[0]).tolist(), down=(u / u[0]).tolist(), Vus=float(Ka[0, 1]), Vcb=float(Ka[1, 2]),
               Vub=float(Ka[0, 2]), J=J, max_dex_miss=float(np.max(np.abs(pred - OBS))))
    wil.append(row); print({k: (np.round(v, 6) if isinstance(v, float) else np.round(v, 6).tolist() if isinstance(v, list) else v) for k, v in row.items()}, flush=True)
res["top_loop_vacuum_plus_relative_Wilson"] = wil
res["scope"] = ("Supplied quartic-only radial potential (shape-independent gauge quartic + positive local |H|^4 + top-loop "
                "-kap Tr(YY^dag)^2) on the parallel track's 12 charge-2 LLL modes (basis code reused); relative Wilson "
                "orientations as in 60662d1e0; same Higgs shape for up and down; finite-grid numerical minima.")
Path(__file__).resolve().parents[1].joinpath("data", "toe_pass12955_top_loop_vacuum.json").write_text(json.dumps(res, indent=1))
