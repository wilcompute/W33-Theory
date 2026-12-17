# Does the exceptional cubic select a particle vacuum?

17 December 2026. Based on be23598cc and [the continuous phase calculation](TOE_20261217_CONTINUOUS_PHASES.md). This study asks which symmetries survive actual minimization of specified effective potentials. It tests one of the 720 three-dimensional families in the full 24-dimensional phase slice. The construction below is a new model assumption. The exceptional cubic alone does not specify a spacetime Lagrangian.

## Gauge and fermion determinants

Use a symmetric cubic order parameter C in a 27-dimensional unitary space. Fix the 45 coefficient magnitudes and vary phases, projecting away the 21 site rephasings. Write D_C(X)=X·C for the infinitesimal action, and use the bosonic monomial norm of the [thermal calculation](TOE_20261217_THERMAL_CUBIC.md). For example, gauging SU(27) gives a gauge mass quadratic form proportional to ||D_C(X)||². The one-site density is a multiple of identity because distinct triples share at most one site and each site has degree five. Consequently the imaginary inner product of the tangent vectors for two compact generators is zero by the vanishing expectation of their commutator. The complex Gram spectrum therefore agrees with the real compact spectrum in a Hilbert-Schmidt orthonormal basis. Drop the trace direction, whose eigenvalue is fixed.

To test a competing sign take an adjoint Weyl fermion and a Weyl fermion dual to the symmetric cube with Yukawa contraction χ D_C(ψ), plus the conjugate pair. Their massive singular values follow the same spectrum. No bare masses are included. This is a vectorlike test sector, distinct from the light chiral matter problem. With M the gauge mass unit, squared masses are M²x for vectors and r²M²x for the two Dirac copies. Absorb normalization conventions into r. Only the 72 magnetic blocks of size six vary. All other states contribute phase-independent constants.

For the [one-loop determinant](https://arxiv.org/abs/0705.2425) the invariant first and second spectral moments remove renormalization-scale and subtraction constants from phase differences. Define

    W = Σ x² log x − 72 × 180 log 6
    ΔV₀/M⁴ = (3 − 8 r⁴) W / (64π²).

The subtraction is the E6 value. Each block has spectrum inside [0,10], trace 30 and squared trace moment 180. The function x² log x extended by zero has third derivative 2/x>0. Interpolate it at zero and doubly at six. The remainder has sign x(x−6)², giving the lower bound. Interpolation doubly at four and once at ten gives an upper bound by the sign of (x−4)²(x−10). These comparisons extend to zero by continuity. Equality requires block spectra (0,6,6,6,6,6) or (4,4,4,4,4,10) respectively. For the second case, the shifted block minus 4I must be a rank-one outer product with unit diagonal, so every triangle has the opposite phase to the first case. Grid faithfulness then fixes each endpoint modulo rephasing.

Thus the pure vector determinant prefers the exceptional point. Sufficiently strong matched fermions prefer the all-positive cubic with only the diagonal torus. Exact cancellation leaves this entire potential flat. Neither sign gives an isolated Standard Model minimum. [Source](toe_20261217_cw.py) and [data](toe_20261217_cw.json). The earlier three-boson entropy is a different model. Combining that free energy with negative W at β=0.1 found apparent minima on the three-phase torus with eight roots, all saddles in 24 dimensions. The best unrestricted trials had no roots. See [multistart test](toe_20261217_vacua.py) and [records](toe_20261217_vacua.json).

## A transient local minimum from thermal populations

Set ε=(8r⁴−3)/(64π²)>0, t=T/M. In units εM⁴ the free energy used here is

    −W + t⁴/ε Σ [3 B(√x/t) + 8 F(r√x/t)].

B and F integrate p² log(1−exp(−E)) and −p² log(1+exp(−E)) respectively with E=√(p²+z²) and measure dp/(2π²). This is an ideal gas one-loop benchmark. Scalar loops, thermal screening, ring resummation, interactions with additional fields, running and the potential fixing magnitudes and support are absent. This calculation cannot establish the stability of an unrestricted SU(27) scalar theory.

The leading small-mass terms are z²/24 and z²/48 per bosonic and fermionic degree of freedom. For a balanced magnetic block the smallest eigenvalue begins at the sum of triangle flux squares divided by 36. The eight surviving root blocks give a mass Hessian B₀ of rank 21 on the phase quotient, with kernel exactly the three chosen coordinates. The verifier obtains this Gram matrix from the grid rows and checks it by spectral differentiation.

At angles π+(−a,0,a), a≈1.062826598, the zero-temperature −W gradient vanishes numerically. Restricted curvatures are 1.32753, 64.76758, 141.63519. There are **21 negative directions** outside that slice. The minimum eigenvalue of Hess(−W)+c B₀ crosses zero at c≈61.59061. At low t the relevant coefficient is (3/24+8r²/48)t²/ε. The massive states supply additional terms that matter for the upper crossing.

[Full thermal calculation](toe_20261217_trapping.py) and [spectrum data](toe_20261217_trapping.json). Solve the reflection-symmetric stationarity equation, check the entire phase gradient, then diagonalize the projected 24 by 24 Hessian using two step sizes and extrapolating the leading linear step error from the bosonic cubic. Positive curvature concerns these 24 directions only. The thermal sum uses Bessel functions for z≥0.05 and small-mass expansions otherwise. [Independent reconstruction](toe_20261217_independent.py) of the tangent Gram followed by direct momentum integration matches stationary free energies to 9e−11 in scaled units across 16 tests. That check covers values. It is not an independent interval proof of the eigenvalues.

At fixed ε=10⁻⁶, r=0.7825834782, the sampled branch has the following minimum curvatures.

| t | minimum |
|---:|---:|
|0.010|−77.767|
|0.016|−6.920|
|0.017|1.3275|
|0.020|1.3271|
|0.030|1.2005|
|0.035|0.6452|
|0.040|−1.1306|

At t=0.020 the full gradient norm is below 10⁻¹⁰. Eight roots and the rank-six torus survive, giving A2+A1 plus three Abelian generators. Symmetry reduction to hypercharge still requires the neutral sector. In scaled units the candidate has free energy −544.166, while the torus-only competitor has −1342.465. There is no claim of global selection or a calculated tunneling lifetime.

[Continuation](toe_20261217_cooling.py) and [crossings](toe_20261217_cooling.json) bracket local stability changes near t=0.0164693 and 0.0374423. At t=0.020 the fermion-dominance boundary is r=0.78254229. The nearby upper curvature crossing is 0.78260303. This separation is about 78 parts per million of r. The lower number is a sign boundary, not a solved thermal root. Higher loops could overwhelm the small residual, so this is a sensitivity warning. At T=0 the proposed vacuum fails.

## Gravity of the candidate branch

If entropy is conserved with fixed relativistic content the cooling interval spans log(t_high/t_low)≈0.8213 e-folds. The radiation-only result in the continuation file is a control. Normalize the lower T=0 endpoint to zero energy, and hold the zero-temperature excess ρ_v/M⁴≈0.000799703 fixed for this estimate. The flat Friedmann equation is

    H² = M⁴ [ρ_v/M⁴ + π² g* t⁴/30] / (3 M_Pl²)

with reduced Planck mass. Integrate dt/(t H) in absolute value. [FRW check](toe_20261217_frw.py) and [data](toe_20261217_frw.json). At t=0.02 vacuum/radiation ratios are 151.9 for g*=100 and 1.47 for g*=10332. The second count includes the many unpaired fermions of the toy determinant and uses three bosonic modes per unbroken generator as in the ideal-gas prescription. It is not a realistic thermal particle inventory. Durations are approximately 49.7 and 30.8 in units M_Pl/M², compared with 449 in the radiation-only g*=100 control. With phase kinetic scale F the lightest curvature mass at that sample is 0.001152 M²/F. Its ratio to H in the large bath is 0.0544 M_Pl/F. Even local tracking needs additional dynamical justification.

This estimate ignores the detailed temperature derivative of heavy particle pressures, reheating, motion along the branch, nucleation, and interactions that could remove the thousands of light states. It supplies no solution to the cosmological constant problem.
