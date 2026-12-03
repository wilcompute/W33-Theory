# Exact small-box variance budget for the independent-half photon observable

This independent control quantifies where the noise in the split-path measurement can be removed. In the finite active Gauss sector let positive ground amplitudes be g and shift E₀ to zero. The exact reversible ground-state (Doob) transition is `Q_t f = g⁻¹ exp[−t(H−E₀)](g f)` and equilibrium is g². Conditional on the central electric configuration x, past and future are independent. Use Y=E(t₁)−E(t₂) on either half, t₁=(s+jh/2)/q, t₂=(2s+jh/2)/q. For each x compute

    μ(x) = (Q_t₁ − Q_t₂)E
    v(x) = Q_t₁(E²) + Q_t₂(E²) − 2 Q_t₁(E Q_(t₂−t₁)E) − μ(x)².

The exact filtered moment is ⟨μ²⟩/q. Average m genuinely independent halves on each side, then multiply the two side means divided by q. One sample per side is the raw split-product estimator; the earlier three-lag subtraction has the same mean but generally a different variance. All m give the same mean. By conditional variance, per independent outer state its variance is

    V(m) = [Var(μ²) + 2⟨μ²v⟩/m + ⟨v²⟩/m²] / q².

Only the first term is irreducible from half resampling; using one side squared would instead add a positive bias. The expression is exact for independent inner draws from exact conditional distributions and independent center configurations. Local Monte Carlo sweeps need their own decorrelation/mixing check. Normalized variance at fixed work is proportional to (c_outer+2m c_half)V(m), not simply V(m).

For conventional L2, μ_electric=.02, s=.3, h=.5, the sparse exact-matrix control gives moments .01465340184, .00687834718, .00324615105 and variance contributions:

| Moment j | Outer floor | Coefficient of 1/m | Coefficient of 1/m² | Best matched-cost SD gain (outer cost=4 half draws) |
|---:|---:|---:|---:|---:|
| 0 | .000413967 | .00576714 | .0350986 | 2.788× at m=12 |
| 1 | .0000929765 | .00276112 | .0379017 | 4.145× at m=23 |
| 2 | .0000212576 | .00131151 | .0392602 | 6.094× at m=46 |

Thus the highest moment has the most variance removable in principle. The actual measured speedup can be less or absent if inner solves are not effectively independent, if hot/cold equilibration is incomplete, or if costs scale differently with L. This is a benchmark for resource allocation, not a report of wall-clock gain. The nested idea is related to [Lüscher and Weisz's multi-level local sampling](https://arxiv.org/abs/hep-lat/0108014); the difference product, state-dependent conditional variance and benchmark here use the spin-1 spectral filter.

Replay with `OPENBLAS_NUM_THREADS=2 python conditional_variance_benchmark.py /path/to/spin1_exact`; compile the same prior `spin1_exact.cpp` as in the photon-window packet.

## Target concentration directly

To estimate the residual D=G₂−2z*G₁+z*²G₀ at a prespecified z*, use the per-half difference of differences

    W = (E((s+h)/q)−E((2s+h)/q)) − z* (E(s/q)−E(2s/q)).

The cross product of the two conditionally independent means estimates exactly the same scalar D. For comparison the replay uses all three G_j estimates on the *same* trajectories and computes their cross-covariances via Q_min(E Q_gap E); it does not artificially treat moments as independent. At z*=.47, both exact means are 1.74411649e−5. The coefficients of (1,1/m,1/m²) are approximately (4.14e−8,3.932e−3,.07493) for the moment combination and (4.48e−9,9.74e−6,.07369) for the direct difference. The direct estimator cuts the 1/m part by about 400× but barely changes the dominant 1/m² coefficient. That is only 1.20× standard-deviation improvement at eight truly independent halves, growing to 2.10× at 64 before wall-clock costs. Tuning z* on the very same noisy evaluation sample can bias a minimum; fix it with a pilot, or use joint uncertainty. The measured Monte Carlo gains in the main packet are separate from this ideal benchmark.
