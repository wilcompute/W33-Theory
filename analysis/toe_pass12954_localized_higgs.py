"""Pass 12954 (Claude track): the opposite-sign magnetic Higgs potential.

Parallel 6f5a3d390 minimised +lambda*int|H|^4 on the 12 charge-2 LLL modes and found
democratic Yukawas (1, .73, .58).  Here: lambda<0 stabilised by a sextic,
V = -int|H|^4 + b int|H|^6 at unit norm (b scanned), which favours concentrated
vacua.  Because Sym^2 H1 -> H2 is an isometry (35192561d), an exact square psi^2
gives an exact rank-1 Yukawa.  We measure how close the vacua come.
Reuses the parallel track's basis code verbatim (exec, as their own scripts do).
"""
from pathlib import Path
import sys
src = Path(__file__).with_name("toe_20261213_magnetic_higgs_vacuum.py").read_text()
exec(src.split("# Check analytic gradient independently.")[0])
import json

Hg = H  # (n,12) charge-2 sections on training grid
n = len(x)


def Lp(h, p):
    phi = Hg @ h
    a = np.abs(phi) ** 2
    val = float(np.mean(a ** (p // 2)))
    g = (p // 2) * Hg.conj().T @ (a ** (p // 2 - 1) * phi) / n  # d/dh*
    return val, g


def energy(t, b, sgn=-1.0):
    h = t[:12] + 1j * t[12:]
    r = np.linalg.norm(h)
    h = h / r
    v4, g4 = Lp(h, 4)
    v6, g6 = Lp(h, 6)
    val = sgn * v4 + b * v6
    g = sgn * g4 + b * g6
    p = 4 * sgn * v4 + 6 * b * v6  # Euler: <h,g>*2 = p-weighted
    g = 2 * (g - (p / 2) * h) / r
    return val, np.r_[g.real, g.imag]


t = rng.normal(size=24); d = rng.normal(size=24); d /= np.linalg.norm(d)
num = (energy(t + 1e-6 * d, .3)[0] - energy(t - 1e-6 * d, .3)[0]) / 2e-6
assert abs(num - energy(t, .3)[1] @ d) < 1e-7, (num, energy(t, .3)[1] @ d)


def sv(h):
    s = np.linalg.svd(ymat(h), compute_uv=False)
    return s / s[0]


def coupled(h):
    return float(np.linalg.norm(M.conj().T @ h) ** 2 / 1.5526809921384737)


def solve(b, starts, sgn=-1.0):
    out = []
    for _ in range(starts):
        r = minimize(lambda t: energy(t, b, sgn), rng.normal(size=24), jac=True,
                     method="L-BFGS-B", options=dict(maxiter=1500, gtol=1e-10, ftol=1e-15))
        h = r.x[:12] + 1j * r.x[12:]
        out.append((r.fun, h / np.linalg.norm(h)))
    out.sort(key=lambda z: z[0])
    return out

# 1. Pure maximiser of int|H|^4 (b=0) and the square-of-coherent-state comparator.
res = {}
sol = solve(0.0, 48)
best = sol[0]
res["L4_maximiser"] = dict(L4=-best[0], minimiser_L4_parallel=1.379425112427752,
                           yukawa_rel_singular_values=sv(best[1]).tolist(),
                           coupled_fraction=coupled(best[1]),
                           count_within_tol=sum(abs(v - best[0]) < 1e-6 for v, _ in sol))
# Best perfect square: maximise L4 of normalised projection of psi^2 over psi in H1.
def sq_state(c):
    psi = P @ (c[:3] + 1j * c[3:])
    h = Hg.conj().T @ (psi ** 2) / n
    return h / np.linalg.norm(h)
def negL4sq(c):
    return -Lp(sq_state(c), 4)[0]
bsq = min((minimize(negL4sq, rng.normal(size=6), method="Nelder-Mead",
                    options=dict(maxiter=4000, xatol=1e-9, fatol=1e-12)) for _ in range(16)),
          key=lambda r: r.fun)
hsq = sq_state(bsq.x)
res["best_perfect_square"] = dict(L4=-bsq.fun, yukawa_rel_singular_values=sv(hsq).tolist(),
                                  coupled_fraction=coupled(hsq),
                                  overlap_with_L4_maximiser=float(abs(np.vdot(hsq, best[1]))))
print(json.dumps(res, indent=1), flush=True)

# 2. Sextic-stabilised scan: V = -L4 + b L6 at unit norm.
scan = []
for b in [0.02, 0.05, 0.1, 0.2, 0.3, 0.5, 1.0]:
    sol = solve(b, 24)
    low = [h for v, h in sol if v - sol[0][0] < 1e-6]
    svs = np.array([sv(h) for h in low])
    row = dict(b=b, E=sol[0][0], n_best=len(low), sv_min=svs.min(0).tolist(), sv_max=svs.max(0).tolist(),
               coupled=[coupled(h) for h in low][:1])
    scan.append(row); print(row, flush=True)
res["sextic_scan"] = scan

# Validation grid for the maximiser.
x2 = np.array(list(it.product(np.arange(12) / 12, repeat=4)))
HH = sections(x2, 2, seeds2) @ V
res["L4_maximiser"]["validation_L4_N12"] = float(np.mean(np.abs(HH @ best[1]) ** 4))
res["scope"] = ("Supplied opposite-sign local potential -int|H|^4 + b int|H|^6 on the parallel track's 12 "
                "charge-2 LLL modes (6f5a3d390 basis, reused); finite-grid numerical minima, not certified global; "
                "single sector; no SM gauge quartics or running.")
(Path(__file__).resolve().parents[1] / "data" / "toe_pass12954_localized_higgs.json").write_text(json.dumps(res, indent=1))
