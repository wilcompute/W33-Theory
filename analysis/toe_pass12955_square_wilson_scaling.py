"""Pass 12955: relative-Wilson splitting of perfect-square (rank-1) vacua, generic psi and directions.
Tests whether the singular values scale as (1, delta, delta^2) [FN-like] or (1, delta, delta) [degenerate]."""
from pathlib import Path
src = Path(__file__).with_name("toe_20261213_magnetic_higgs_vacuum.py").read_text()
exec(src.split("# Check analytic gradient independently.")[0])
import json
n = len(x)
def overlap(delta, v):
    a = sections(x + delta * v, 1, seeds) @ W; b = sections(x - delta * v, 1, seeds) @ W
    return H.conj().T @ np.einsum("ni,nj->nij", a, b).reshape(n, 9) / n
def square(psi):
    h = H.conj().T @ ((P @ psi) ** 2) / n; return h / np.linalg.norm(h)
rows = []
for trial in range(12):
    psi = rng.normal(size=3) + 1j * rng.normal(size=3)
    v = rng.normal(size=4); v /= np.linalg.norm(v)
    h = square(psi)
    r = dict(trial=trial)
    for delta in [0.005, 0.01, 0.02, 0.04]:
        s = np.linalg.svd((overlap(delta, v).conj().T @ h).reshape(3, 3), compute_uv=False); s = s / s[0]
        r[str(delta)] = [float(s[1]), float(s[2])]
    a1, a2 = np.array(r["0.01"]), np.array(r["0.04"])
    r["exponent_s2"] = float(np.log(a2[0] / a1[0]) / np.log(4)); r["exponent_s3"] = float(np.log(a2[1] / a1[1]) / np.log(4))
    r["s3_over_s2_at_0.01"] = float(a1[1] / a1[0])
    rows.append(r); print({k: (np.round(v_, 5) if not isinstance(v_, int) else v_) for k, v_ in r.items()}, flush=True)
e2 = [r["exponent_s2"] for r in rows]; e3 = [r["exponent_s3"] for r in rows]; q = [r["s3_over_s2_at_0.01"] for r in rows]
out = dict(rows=rows, exponent_s2_median=float(np.median(e2)), exponent_s3_median=float(np.median(e3)),
           s3_over_s2_median=float(np.median(q)), s3_over_s2_range=[float(min(q)), float(max(q))],
           scope="random psi in H1 (rank-1 vacuum proj(psi^2)) and random unit relative Wilson direction; parallel-track sections.")
print({k: v for k, v in out.items() if k != "rows"})
Path(__file__).resolve().parents[1].joinpath("data", "toe_pass12955_square_wilson_scaling.json").write_text(json.dumps(out, indent=1))
