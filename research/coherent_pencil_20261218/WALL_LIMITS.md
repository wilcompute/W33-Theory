# Warped wall stability, scattering and the helicity budget

20 December 2026. Uses the action and conventions of [Warped response](WARPED_RESPONSE.md). See [the discrete sector](RULINGS_AND_FLAVOUR.md) for the fermion labels. Couplings and momenta are dimensionless in inverse-width units except in the final plasma test.

## A localization obstruction

For a five-dimensional fermion mass μ tanh y the decaying solution after rescaling the original spinor by exp(2A) is sech(y)^μ. Its four-dimensional kinetic norm is ∫ exp(−A) sech(y)^(2μ) dy. Because A approaches −2g|y|/9 plus a constant, localization requires μ>g/9, strictly.

Exact equality of the tensor and gauge Sturm–Liouville weights up to a constant requires f proportional to exp(2A). Assume f is nonnegative and twice continuously differentiable in the original scalar coordinates near either vacuum and has no explicit coordinate dependence. It must vanish there with zero gradient. The kink approaches the vacuum as exp(−2|y|), hence f=O(exp(−4|y|)). The matched weight instead decays as exp(−4g|y|/9), requiring g≥9. Thus the unit fermion μ=1 and exact smooth kinetic matching cannot coexist on this infinite wall. At g=9 the explicit matched weight exists, but the fermion norm grows linearly with box size. [warped_stability.py](warped_stability.py) checks four couplings. Larger μ or unequal transverse profiles remain possible. This obstruction is about exact equality of weights, not mere simultaneous localization.

## Scalar channels

For the unpinned classical scalar system the two rank-one blocks have a straight trajectory. Use u=a+b, v=a−b in the radial directions with kinetic coefficient 1/2. The background has u=1 and v=−tanh y. The u spectator has W_u=0, W_uu=−3W along the solution. Its mass potential is 4+4gW², positive. The tangential Jacobi operators in proper distance have quadratic form ∫exp(4A)(|δ′|²+U|δ|²) dy. Their positive zero solutions are a or b by symmetry. Writing δ=aψ or bψ reduces the form to a nonnegative derivative square up to endpoint terms. The six real rank-normal channels per side gain 8a² or 8b² since the warp deformation depends only on the norms. These arguments cover 31 directions transverse to the velocity for ordinary finite-energy boundary conditions.

Gravity changes the tangent count. The factors a,b are now normalizable with exp(2A) weight. Before gauging there are 18 independent endpoint rotations. Twelve are common group directions. The optional positive alignment quartic has restricted Hessian eigenvalues zero twelve times and four six times at unit endpoint representatives, verified from the original 32 coordinates. Along the wall its angular cost carries a²b². Thus it lifts the six relative flat directions. This does not count physical Goldstone particles after gauging.

For the active scalar and metric, use the single-field gauge-invariant equations of [Giovannini](https://doi.org/10.1103/PhysRevD.64.064023). In conformal distance z with dz/dy=exp(−A), the metric partner potential is θ″/θ, where θ is proportional to exp(−3A/2) (t−t³/3)/(1−t²), t=tanh y. Differentiating twice in z gives

    exp(−2A) θ″/θ = 2(1+t²) + g(13t⁴−18t²+21)/18 + g²t²(t²−3)²/108.

It extends positively through the center. For the regular metric partner there is no negative or normalizable zero mode on the full line. The reciprocal candidate for the canonical scalar diverges at the center. These statements concern the straight, classical, ungauged background. Nonlinear stability, quantum backreaction and a complete constrained gauge-matter system remain open. The parent polynomial still needs large-field control.

## Outgoing waves and a gravitational check

[wall_scattering.py](wall_scattering.py) continues the spacelike response to outgoing waves. For r=u′/u in proper distance, propagate r′=−r²−D r−m² exp(−2A) from the positive tail. D=4A′ for tensors and D=2A′−4 tanh y for the original gauge weight. For k=2g/9 the outgoing tail has r=k x H^(1)_{ν−1}(x)/H^(1)_ν(x), x=m exp(−A)/k, with ν=2 or 1+2/k respectively. The test moves the matching point from 10 to 12. The odd-channel derivative response Im r has a peak over the 1.1–2.1 scan.

| g | peak position | peak height | even response Im(−1/r) there |
|---|---:|---:|---:|
| 0.5 | 1.64570 | 21.86 | 0.0440 |
| 1 | 1.61096 | 7.20 | 0.1243 |
| 2 | 1.65865 | 3.91 | 0.2273 |

An even centered source misses the odd mode. These are real-axis peaks, not a determination of complex pole widths.

For the tensor let N=∫exp(2A)dy. At small m the unit-amplitude core solution has Re r approximately m²N/2 by integrating the wave equation. Matching the constant mode to x²H₂ with amplitude iπ/4 yields outgoing conserved flux πm⁴/(8k³) by the Hankel Wronskian. Hence Im(−1/r) tends to π/(2k³N²). At g=1 this predicts 5.02837 and the direct value at m=0.001 is 5.02786. The two-sided propagator has half this discontinuity. The continuum spectral weight per unit mass is asymptotically m/(2k³N²), compared with pole weight 1/N. Integrating against exp(−mR) gives a relative tensor Green-function correction 1/(2k³NR²), about 8.54/R² at g=1. Polarization, brane bending, source extent and matter couplings are needed for a full Newtonian observable. Einstein gravity was an input here.

## Signed heat traces

[loop_supertrace.py](loop_supertrace.py) asks a restricted representation question. Assume factorized four-dimensional background operators with identical transverse profiles per block, common representation dimension and gauge index. In real scalar units the gauge-running weights are (1,1,8,−22), curvature weights (1,0,2,−4), and vacuum weights (1,1,−4,2) for minimally coupled real scalars, conformally coupled real scalars, Dirac fields and gauge vectors with ghosts. The curvature count includes the vector contact term, see [Solodukhin](https://arxiv.org/abs/1502.03758). These coefficients cannot automatically be used for a massive Kaluza–Klein vector without its scalar and ghost completion.

Without conformal scalars, equal gauge and curvature moments imply D=3V, leaving the common weight S+2V nonnegative. Thus a negative middle coefficient is impossible at equal normalization. Including conformal scalars gives a formal simultaneous solution for transverse operators H₂,H₁,H₀ respectively.

| Block | Minimal | Conformal | Dirac | Vector | Gauge | Curvature | Vacuum |
|---|---:|---:|---:|---:|---:|---:|---:|
| H₂ | 0 | 0 | 3 | 1 | 2 | 2 | −10 |
| H₁ | 0 | 30 | 1 | 2 | −6 | −6 | 30 |
| H₀ | 0 | 0 | 6 | 2 | 4 | 4 | −20 |

All three columns of moments are proportional to the same (1,−3,2) profile. The formal curvature moment doubles to 12 log 3. The vacuum moment still diverges. This integer solution supplies neither a consistent five-dimensional action nor a symmetry enforcing equal spectra. In particular a single kink Dirac operator generally pairs different transverse Hamiltonians.

## Can one passing wall produce the helical source?

[Pass 13019](../../analysis/toe_pass13019_light.py) used the instantaneous conducting-plasma growth rate. [helicity_budget.py](helicity_budget.py) integrates it with fixed T and σ. Put c=α_Y/π and θ=φ/f. For duration τ the amplitude exponent at wave number k is

    N=(c k Δθ−k²τ)/σ.

With the repository survival requirement k≤√(σH), even dropping diffusion gives N≤c√(H/σ)|Δθ|. At T=300,000 GeV a full 2π transit gives at most 1.73×10⁻⁹ e-folds. One e-fold requires at least 3.63×10⁹ radians. Over one Hubble time it requires 7.25×10⁹ radians, recovering the earlier instantaneous speed of 918 GeV. Ten e-folds in that interval require about 3.99×10¹⁰ radians. A rapid finite phase excursion does not replace sustained rolling in this model. A pure translation of an odd wall field with a comoving even kinetic weight also integrates to zero by parity.

These bounds are conditional on a linear conducting plasma, fixed coefficients, surviving wave numbers and the assumed anomaly coupling. They do not constrain a pre-plasma production era or transfer between scales. The required amplification depends on seed fields. See [wash-in after axion inflation](https://arxiv.org/abs/2210.06412).

## Replay

Run each of the four linked new scripts with Python, NumPy and SciPy from this directory and capture standard output to the JSON file of the same stem. The scattering and collective-mode tests use the existing graph and wall conventions. The physical interpretation requires additional inputs described above.
