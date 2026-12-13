"""Pass 12954: two concentrated magnetic Higgs sectors (opposite-sign quartic) with a local
cross-coupling eta*int|H_h|^2|H_k|^2.  eta<0 attracts (co-localisation), eta>0 repels.
Diagnostics: both mass spectra, |V| and Jarlskog, vs the parallel track's +lambda result
(6f5a3d390: no hierarchy at any eta)."""
from pathlib import Path
src = Path(__file__).with_name("toe_pass12954_localized_higgs.py").read_text()
exec(src.split("# 1. Pure maximiser")[0])
import json

def E2(t, eta, b=0.0):
    h = t[:12] + 1j * t[12:24]; k = t[24:36] + 1j * t[36:]
    r, s = np.linalg.norm(h), np.linalg.norm(k); h = h / r; k = k / s
    ph, pk = Hg @ h, Hg @ k
    a, c = np.abs(ph) ** 2, np.abs(pk) ** 2
    val = -np.mean(a * a) - np.mean(c * c) + b * (np.mean(a ** 3) + np.mean(c ** 3)) + 2 * eta * np.mean(a * c)
    gh = Hg.conj().T @ ((-2 * a + 3 * b * a * a + 2 * eta * c) * ph) / n
    gk = Hg.conj().T @ ((-2 * c + 3 * b * c * c + 2 * eta * a) * pk) / n
    gh = 2 * (gh - np.vdot(h, gh).real * h) / r; gk = 2 * (gk - np.vdot(k, gk).real * k) / s
    return float(val), np.r_[gh.real, gh.imag, gk.real, gk.imag]

t = rng.normal(size=48); d = rng.normal(size=48); d /= np.linalg.norm(d)
assert abs((E2(t + 1e-6 * d, .3)[0] - E2(t - 1e-6 * d, .3)[0]) / 2e-6 - E2(t, .3)[1] @ d) < 1e-7

def diag(h, k):
    U, s, _ = np.linalg.svd(ymat(h)); W, u, _ = np.linalg.svd(ymat(k))
    C = (U.conj().T @ W)[::-1, ::-1]
    J = float(np.imag(C[0, 0] * C[1, 1] * np.conj(C[0, 1]) * np.conj(C[1, 0])))
    A = np.abs(C)
    return dict(up=(s / s[0]).tolist(), down=(u / u[0]).tolist(), Vus=float(A[0, 1]), Vcb=float(A[1, 2]),
                Vub=float(A[0, 2]), Vtb=float(A[2, 2]), J=J, overlap=float(abs(np.vdot(h, k))))

rows = []
for eta in [-0.5, -0.2, -0.05, 0.05, 0.2, 0.5]:
    sol = []
    for _ in range(20):
        r = minimize(lambda t: E2(t, eta), rng.normal(size=48), jac=True, method="L-BFGS-B",
                     options=dict(maxiter=2000, gtol=1e-10, ftol=1e-15))
        h = r.x[:12] + 1j * r.x[12:24]; k = r.x[24:36] + 1j * r.x[36:]
        sol.append((r.fun, h / np.linalg.norm(h), k / np.linalg.norm(k)))
    sol.sort(key=lambda z: z[0])
    low = [diag(h, k) for v, h, k in sol if v - sol[0][0] < 1e-6]
    row = dict(eta=eta, E=sol[0][0], n_best=len(low),
               Vtb_range=[min(x["Vtb"] for x in low), max(x["Vtb"] for x in low)],
               Vcb_range=[min(x["Vcb"] for x in low), max(x["Vcb"] for x in low)],
               Vus_range=[min(x["Vus"] for x in low), max(x["Vus"] for x in low)],
               J_absmax=max(abs(x["J"]) for x in low),
               up_s2=sorted(set(round(x["up"][1], 4) for x in low)),
               down_s2=sorted(set(round(x["down"][1], 4) for x in low)),
               s3_max=max(max(x["up"][2], x["down"][2]) for x in low),
               examples=low[:3])
    rows.append(row)
    print({k: v for k, v in row.items() if k != "examples"}, flush=True)
out = dict(rows=rows, scope="Supplied -int|H|^4 per sector (b=0, unit norms) + eta cross density on the 12 charge-2 LLL "
           "modes of the parallel track; finite-grid numerical minima; mixing entries for near-zero singular values are "
           "basis-dependent (degenerate light pair).")
Path(__file__).resolve().parents[1].joinpath("data", "toe_pass12954_two_sector_localized.json").write_text(json.dumps(out, indent=1))
