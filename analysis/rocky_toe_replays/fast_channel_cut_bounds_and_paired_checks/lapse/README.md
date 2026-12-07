# Flat metric generators do not determine the nonuniform lapse–strain response

## Exact ambiguity

Use the same covariant baseline action for both models, then add to one

    ΔS = λ ∫ sqrt(-g) F(φ) R² d⁴x.

At a prescribed flat metric this term, its matter variation, and its first metric variation all vanish identically, for arbitrary smooth scalar profiles. Hence all fixed-Minkowski scalar generators coincide, and even arbitrary infinitesimal metric-source insertions about the flat metric do not see the difference at first order in the action. This claim does **not** identify the two actions' quadratic gravitational kernels, their full gravitational phase spaces, or their flat-space graviton dynamics.

The ambiguity respects diffeomorphism covariance. On a patch with λ F nonzero an exact auxiliary representation replaces the added integrand with A R − A²/(4λF), where varying A yields A=2λ F R. It is the usual scalar–tensor argument for covariance and the kinematical refoliation algebra when all canonical degrees are retained, not a claim of equality of reduced generators or quantized brackets. See [Sotiriou, f(R) gravity and scalar–tensor theory](https://doi.org/10.1088/0264-9381/23/17/003). The source is the same operational metric by definition; an off-shell coefficient can shuffle under field redefinitions if the metric coupling also changes. No on-shell response or scattering equivalence is inferred. Curvature-squared terms can also be treated as perturbative [gravitational EFT operators](https://doi.org/10.12942/lrr-2004-5); no UV completeness claim.

In fact the sequence of ambiguities is unbounded: λ F R^m has zero flat curvature-source jets of total order less than m and its m-th polarized response is m! λ ∫ F ∏_j δ_j R. Thus even demanding equality of the quadratic metric kernels does not identify nonlinear sources (choose m=3 and prestrain the sample).

## A reciprocal two-knob discriminator

Prescribe the same static periodic physical metric in both models,

    ds² = −N(x)² dt² + dx² + b(x)²(dy²+dz²),
    N = 1+η n(x),  b = 1+ε s(x).

Keep the scalar profile fixed and the knobs independent; this is an off-shell source protocol, not propagation of initial data. The curvature is R=R₃−2 (b²N')'/(Nb²) with R₃=−4b''/b−2(b'/b)². Both variations at flat are invariant under linearized diffeomorphisms because the background scalar curvature is zero. Therefore

    ∂η∂ε ΔS / (transverse area × time)
       = 2λ ∫ F (−2 n'')(−4 s'') dx
       = 16λ ∫ F n'' s'' dx.

The centered four-corner source rectangle measures this mixed derivative by subtracting the lapse response at opposite strains, or vice versa. The true oriented circulation of the reciprocal action gradient is zero; the measured quantity is a symmetric susceptibility, not an oriented curvature holonomy. Nonzero response requires actual curvature, not two pure relabelings of the same flat data. The mathematical result explains why passing the normal and mixed gauge-closure loops does not pin the strain-dependent physical generator.

## Held-out response and operator identification

Normalize by one longitudinal period and take F=1+.25 cos x+.2 sin 2x, readily obtained from a held scalar background (e.g. F=1+φ and the displayed φ profile). With n=cos kx and k≥2, the response divided by λ is exactly:

| Strain mode | Predicted mixed susceptibility |
|---|---:|
| cos kx | 8 k⁴ |
| cos (k+1)x | k²(k+1)² |
| sin (k+2)x | .8 k²(k+2)² |
| cos (k+3)x | 0 |

For instance the (5,6) and (5,7) responses are 900 and 980, whereas the (5,8) channel is exactly absent to mixed linear order. These tests use nonuniform F and distinguish momentum transfer, not just an overall amplitude rescaling. The replay uses the exact nonlinear metric curvature, analytic mode derivatives, periodic quadrature, and shrinking four-corner rectangles. At h=.00025, (5,6) gives 900.00002745 and the forbidden (5,8) residual is below 2e−12.

For the two-operator comparator R² versus R_{μν}R^{μν}, use independent y,z warps and add a pure transverse shear–shear rectangle (first derivatives of y and z warps equal and opposite). At flat the normalized responses (divide by the same mean F n''s'') are:

| Readout | R² | Ricci² |
|---|---:|---:|
| normal lapse × common transverse strain | 16 | 4 |
| transverse shear × transverse shear | 0 | 4 |

Proof: the linear mixed-index Ricci components in (x,t,y,z) order for perturbations (n,s_y,s_z) are (−n''−s_y''−s_z'',−n'',−s_y'',−s_z''). Taking their scalar trace and pairwise inner products gives the table, whose determinant is 64. At h=.0001, the replay retrieves (16.00000008,4.00000001) and (.00000091,4.00000054). This rank-two certificate isolates these specified coefficients only; a larger operator basis (e.g. additional nonminimal curvature or gradients of F) needs more profiles. The Ricci² comparator is a source control, not a claim that an exact higher-derivative dynamical model is ghost-free.

Run `python replay.py` (NumPy); `results.txt` records the focused check.
