"""Pass 12955: full chain = quartic-only radial potential (shape-independent lam0 > 0) with
shape objective max[beta + kap*T] (negative local quartic + top loop), then relative Wilson lines
(up: v1, down: v2, as 60662d1e0) for the third family, on the 7 quark observables.
Parity theorem (from D(-d)=D(d)^T): rank-2 vacuum (1,s2,0) => third singular value O(delta^2)."""
from pathlib import Path
src = Path(__file__).with_name("toe_20261213_magnetic_higgs_vacuum.py").read_text()
exec(src.split("# Check analytic gradient independently.")[0])
import json
n = len(x)
A = np.stack([ymat(np.eye(12)[k]) for k in range(12)], axis=-1)
def obj(t, kap):
    h = t[:12] + 1j * t[12:]; r = np.linalg.norm(h); h = h / r
    phi = H @ h; a = np.abs(phi) ** 2
    b = float(np.mean(a * a)); gb = 2 * H.conj().T @ (a * phi) / n
    Y = np.einsum("ijk,k->ij", A, h); YY = Y @ Y.conj().T
    T = float(np.trace(YY @ YY).real); gT = np.einsum("ijk,ij->k", A.conj(), 2 * YY @ Y)
    val = -(b + kap * T); g = -(gb + kap * gT)
    g = 2 * (g - 2 * val * h) / r
    return val, np.r_[g.real, g.imag]
def sv(h):
    s = np.linalg.svd(ymat(h), compute_uv=False); return s / s[0]
def overlap(delta, v):
    a = sections(x + delta * v, 1, seeds) @ W; b = sections(x - delta * v, 1, seeds) @ W
    return H.conj().T @ np.einsum("ni,nj->nij", a, b).reshape(n, 9) / n
dirs = [np.array([1., 2., -1., 1.]) / np.sqrt(7), np.array([2., -1., 1., -1.]) / np.sqrt(7)]
OBS = np.log10([1 / 290, 1 / 600, 1 / 50, 1 / 20, .225, .042, .0037])
names = ["mc/mt", "mu/mc", "ms/mb", "md/ms", "Vus", "Vcb", "Vub"]
res = dict(shape=[], chain=[])
vacua = {}
for kap in [0.0, 0.1, 0.3, 1.0, 3.0]:
    sol = []
    for _ in range(20):
        r = minimize(lambda t: obj(t, kap), rng.normal(size=24), jac=True, method="L-BFGS-B",
                     options=dict(maxiter=2000, gtol=1e-11, ftol=1e-15))
        h = r.x[:12] + 1j * r.x[12:]; sol.append((r.fun, h / np.linalg.norm(h)))
    sol.sort(key=lambda z: z[0]); low = [h for v, h in sol if v - sol[0][0] < 1e-7]
    s2s = sorted(set(round(float(sv(h)[1]), 5) for h in low)); vacua[kap] = low
    res["shape"].append(dict(kap=kap, n_best=len(low), s2_values=s2s, s3_max=float(max(sv(h)[2] for h in low))))
    print(res["shape"][-1], flush=True)
Ms = {(d, i): overlap(d, dirs[i]) for d in [0.005, 0.01, 0.02, 0.05, 0.1] for i in (0, 1)}
hits = 0; tot = 0; best = None
for kap, low in vacua.items():
    for h in low[:8]:
        for d in [0.005, 0.01, 0.02, 0.05, 0.1]:
            for iu, idn in [(0, 1), (1, 0)]:
                Yu = (Ms[(d, iu)].conj().T @ h).reshape(3, 3); Yd = (Ms[(d, idn)].conj().T @ h).reshape(3, 3)
                U, s, _ = np.linalg.svd(Yu); D, u, _ = np.linalg.svd(Yd)
                K = (U.conj().T @ D)[::-1, ::-1]; Ka = np.abs(K)
                J = float(np.imag(K[0, 0] * K[1, 1] * np.conj(K[0, 1]) * np.conj(K[1, 0])))
                pred = np.log10(np.maximum([s[1] / s[0], s[2] / s[1], u[1] / u[0], u[2] / u[1], Ka[0, 1], Ka[1, 2], Ka[0, 2]], 1e-30))
                miss = np.abs(pred - OBS); tot += 1; hits += int(np.all(miss < 0.5))
                row = dict(kap=kap, delta=d, up_dir=iu, s=[float(s[1] / s[0]), float(s[2] / s[0])],
                           u=[float(u[1] / u[0]), float(u[2] / u[0])], V=[float(Ka[0, 1]), float(Ka[1, 2]), float(Ka[0, 2])],
                           J=J, residuals=dict(zip(names, (pred - OBS).round(3).tolist())), max_miss=float(miss.max()))
                if best is None or row["max_miss"] < best["max_miss"]: best = row
                res["chain"].append(row)
res["P_all7_within_0.5dex"] = hits / tot; res["n_configs"] = tot; res["best"] = best
print("P", hits / tot, "of", tot); print(best)
# delta^2 law for the third family on the rank-2 vacua.
h = vacua[0.0][0]
law = []
for d in [0.005, 0.01, 0.02]:
    s = np.linalg.svd((Ms[(d, 0)].conj().T @ h).reshape(3, 3), compute_uv=False); law.append(float(s[2] / s[0] / d ** 2))
res["third_over_delta2"] = law; print("s3/delta^2", law)
res["scope"] = ("Supplied: shape-independent radial quartic lam0, negative local quartic, top-loop T term (ratio kap), "
                "relative Wilson orientations of 60662d1e0, same Higgs for up/down. Grid N=10 numerical minima.")
Path(__file__).resolve().parents[1].joinpath("data", "toe_pass12955_full_chain.json").write_text(json.dumps(res, indent=1))
