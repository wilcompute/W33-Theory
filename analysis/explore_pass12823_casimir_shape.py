r"""Pass 12823c -- can fermion zero-point energy select extended, isotropic space against the compactification bias?
Parallel f0b84eeca: bosonic exchange loops make a thin torus C_W x C_W x C_8W cheaper than the cube C_2W^3 (same N),
first at winding order W.  Continuum Casimir lore: periodic bosons -> negative energy for short cycles (favour compact);
periodic fermions -> opposite sign (favour extended); antiperiodic fermions -> negative (favour compact).
Lattice test with one common doubler-free dispersion w(k) = 2 sqrt(sum sin^2(k_i/2)) on both tori:
   per real boson dof        E_b = +1/2 sum_k w(k)          (periodic)
   per real fermion dof      E_f = -1/2 sum_k w(k)          (filled sea; periodic or antiperiodic k-grid)
Report Delta = (E_thin - E_cube)/N per dof and the critical ratio N_f^P/(N_b + N_f^A ...) for which the cube wins.
"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def S(L, anti=False):
    ks = [2 * np.pi * (np.arange(n) + (0.5 if anti else 0.0)) / n for n in L]
    K = np.meshgrid(*ks, indexing="ij")
    w = 2 * np.sqrt(sum(np.sin(k / 2) ** 2 for k in K))
    return w.sum()
rows = []
for W in (2, 3, 4, 5, 6, 8):
    thin, cube = (W, W, 8 * W), (2 * W,) * 3
    N = 8 * W ** 3
    dP = (S(thin) - S(cube)) / N; dA = (S(thin, True) - S(cube, True)) / N
    rows.append(dict(W=W, N=N, boson_per_dof=0.5 * dP, fermion_periodic_per_dof=-0.5 * dP, fermion_antiperiodic_per_dof=-0.5 * dA,
                     ratio_fP_needed_per_boson=float(-dP / dP) if dP else None))
    print(rows[-1])
# continuum check: ratio of antiperiodic to periodic Casimir magnitude in the thin limit
res = dict(rows=rows,
           summary="sign(boson)<0 favours thin; periodic fermions >0 favour cube; antiperiodic fermions <0 favour thin")
# with N_b bosonic and N_f fermionic real dof: cube favoured iff N_b*db + N_fP*dfP + N_fA*dfA > 0
last = rows[-1]
res["antiperiodic_over_periodic_magnitude_W8"] = abs(last["fermion_antiperiodic_per_dof"] / last["fermion_periodic_per_dof"])
# light SM-like content below a high SUSY-breaking scale: 96 fermion dof (48 Weyl incl nu^c), 28 boson dof (12 gauge x2 + 4 Higgs)
for spin in ("periodic", "antiperiodic"):
    dfer = last[f"fermion_{spin}_per_dof"]
    tot = 28 * last["boson_per_dof"] + 96 * dfer
    res[f"SM_like_light_content_{spin}_spin_structure"] = dict(Delta_per_site=tot, favours="cube (extended)" if tot > 0 else "thin (compact)")
# explicit Z3 model if SUSY unbroken: N_b = N_f exactly -> cancels (periodic, Ramond) ; record
res["susy_periodic"] = "N_b = N_f with common spectrum: Delta = 0 exactly (Ramond spin structure)"
print(json.dumps({k: v for k, v in res.items() if k != "rows"}, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12823_casimir_shape.json"), "w"), indent=1)
