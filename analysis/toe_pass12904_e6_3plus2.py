"""Pass 12904 (Claude track): chiral thresholds of the 27 + 27bar pairs in the other track's "3+2" E6 vacuum (minimal coupling).
 Vacuum as in Pass 12903 (rebuilt from the other track's toe_20261201_pure650_hessian_remote.py): x = e_10, y = e_11 (27 VEVs),
 A = diag(W . (2,2,2,-3,-3,0,0,0)/2) (78 VEV). Minimal SUSY coupling of each VEV-carrying pair to the 78:
     W ⊃ xbar (M_x + h_x A) x + ybar (M_y + h_y A) y,  with F_xbar = 0 at <x> = e_10  =>  M_x = -h_x a_10 (x is an A-eigenvector, a_i = A_ii).
 The pair components (dx_i, dxbar_i) then get Dirac masses h_x |a_i - a_10|; those with a_i = a_10 stay massless at this order (they include the
 would-be Goldstones that mix with the A sector; their SM content is printed). Computed here:
   (a) the A-spectrum on the 27 and the SM content of each eigenvalue (Y, SU(2), SU(3) Casimirs of the Pass 12903 unbroken algebra);
   (b) the massless (a_i = a_j) components of each pair and whether they are complete SU(5) multiplets;
   (c) delta = 0.26 + vector part (Pass 12903, scale rho = |x|^2/|A|^2) + 27-pair part (h_x, h_y), GUT scale fitted on all heavy states,
       on a log grid rho in [1e-2, 1e2], h_x, h_y in [0.03, 3] (units of g; masses relative to |A|).
 Not included: the 650 and the 78's own non-Goldstone chiral states (their masses need the other track's mediator superpotential).
usage: py -3 analysis/toe_pass12904_e6_3plus2.py   (~1 min)"""
import json, math, os, time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent; ROOT = HERE.parent; T0 = time.time(); res = {}
src = (HERE / "toe_pass12903_e6_3plus2.py").read_text(encoding="utf-8")
src = src[:src.index("rows = []")]
G = {"__file__": str(HERE / "toe_pass12903_e6_3plus2.py"), "__name__": "p12903e6"}
exec(compile(src, "toe_pass12903_e6_3plus2_head", "exec"), G)
T, A, cY, su2, su3, gx, gy, gA, sidx_ad, GG, DELTA0 = (G[k] for k in ("T", "A", "cY", "su2", "su3", "gx", "gy", "gA", "sidx", "GG", "DELTA0"))
# Casimirs on the 27
tY = np.einsum("a,aij->ij", cY, T)
C1 = np.real(tY @ tY); C2 = np.real(sum(np.einsum("a,aij->ij", v, T) @ np.einsum("a,aij->ij", v, T) for v in su2))
C3 = np.real(sum(np.einsum("a,aij->ij", v, T) @ np.einsum("a,aij->ij", v, T) for v in su3))
s27 = np.stack([np.diag(C1), np.diag(C2) / 3, np.diag(C3) / 8], 1)
assert np.allclose(s27.sum(0), 3), s27.sum(0)
for M_ in (C1, C2, C3): assert np.allclose(M_, np.diag(np.diag(M_)))          # weight basis diagonalises the SM Casimirs
a = np.real(np.diag(A)); nA = math.sqrt(np.trace(A @ A).real)
Ysm = np.real(np.diag(tY)) / math.sqrt(3 / 5)


def content(idx):
    out = {}
    for i in idx:
        key = (round(float(np.diag(C3)[i]), 3), round(float(np.diag(C2)[i]), 3), round(float(Ysm[i]), 3))
        out[key] = out.get(key, 0) + 1
    lab = lambda k: f"(C3={k[0]},C2={k[1]},Y={k[2]})"
    return {lab(k): v for k, v in sorted(out.items())}


levels = {}
for i, ai in enumerate(a): levels.setdefault(round(ai, 9), []).append(i)
print(f"(a) A on the 27 (|A| = {nA:.3f}): {len(levels)} eigenvalues")
for v, idx in sorted(levels.items()):
    print(f"      a = {v:+.3f}: {len(idx)} states {content(idx)}")
res["A_levels"] = {str(v): dict(n=len(idx), content=content(idx)) for v, idx in sorted(levels.items())}
for lab, j in (("x", 10), ("y", 11)):
    zero = [i for i in range(27) if abs(a[i] - a[j]) < 1e-9]
    sz = s27[zero].sum(0)
    print(f"(b) {lab}-pair: a_{j} = {a[j]:+.3f}; massless components (a_i = a_{j}): {len(zero)} {content(zero)}; summed indices {np.round(sz, 3)} "
          f"({'universal: complete multiplets' if np.ptp(sz) < 1e-9 else 'NON-universal'})")
    res[f"{lab}_pair_massless"] = dict(n=len(zero), content=content(zero), index=sz.tolist(), universal=bool(np.ptp(sz) < 1e-9))


def delta_total(rho, hx, hy, xy=1.0):
    gram = 2 * GG ** 2 * (rho * (xy * gx + gy / xy) + gA)
    mu2, V = np.linalg.eigh(gram); hv = mu2 > 1e-9 * mu2.max()
    sv = -2 * sidx_ad(V[:, hv]); Lv = 0.5 * np.log(mu2[hv])
    bs, Ls = [sv], [Lv]
    for h, j, vev in ((hx, 10, math.sqrt(rho * xy)), (hy, 11, math.sqrt(rho / xy))):
        m = h * GG * np.abs(a - a[j]) / nA                                  # pair masses (units |A|), massless ones excluded (light, as in the reference)
        ok = m > 1e-12
        bs.append(2 * s27[ok]); Ls.append(np.log(m[ok]))
    b = np.vstack(bs); L = np.concatenate(Ls)
    lns = -((b[:, 0] - b[:, 1]) @ L) / (b[:, 0] - b[:, 1]).sum()
    Dl = (b * (L + lns)[:, None]).sum(0) / (2 * math.pi)
    return DELTA0 + float(Dl[2] - Dl[0]), float(Dl[1] - Dl[0])


grid = []
for lr in np.linspace(-2, 2, 17):
    for lx in np.linspace(math.log10(0.03), math.log10(3), 9):
        for ly in np.linspace(math.log10(0.03), math.log10(3), 9):
            d, _ = delta_total(10 ** lr, 10 ** lx, 10 ** ly); grid.append((lr, lx, ly, d))
g_ = np.array(grid)
f05 = float(np.mean(np.abs(g_[:, 3]) < 0.5))
print(f"(c) delta with vectors + both 27 pairs over the grid: median {np.median(g_[:, 3]):+.2f}, range {g_[:, 3].min():+.2f} to {g_[:, 3].max():+.2f}; "
      f"|delta| < 0.5 on {f05:.0%} of the grid")
for lr in (-2, -1, 0, math.log10(3), 1, 2):
    d, _ = delta_total(10 ** lr, 1.0, 1.0)
    print(f"      rho = {10 ** lr:7.3g}, h_x = h_y = g: delta = {d:+.3f}")
dv = [delta_total(10 ** lr, 1.0, 1.0)[0] for lr in np.linspace(-2, 2, 81)]
res["scan"] = dict(frac_abs_lt_0p5=f05, median=float(np.median(g_[:, 3])), min=float(g_[:, 3].min()), max=float(g_[:, 3].max()),
                   h_equal_g_curve=dict(log10_rho=np.linspace(-2, 2, 81).tolist(), delta=dv))
res["meta"] = dict(note="27-pair thresholds from the minimal coupling xbar (M + h A) x; massless components treated as light; 650 and 78 chiral "
                        "remnants not included (need the mediator superpotential)", source_vacuum="other track, 2026-12-01")
json.dump(res, open(ROOT / "data/toe_pass12904_e6_3plus2.json", "w"), indent=1, default=float)
print(f"wrote data/toe_pass12904_e6_3plus2.json ({time.time() - T0:.0f} s)")
