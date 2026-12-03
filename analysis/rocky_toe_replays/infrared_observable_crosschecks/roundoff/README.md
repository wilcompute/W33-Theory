# Roundoff-guarded native Schur gap and strip alias

This certifies the real toron Schur gap inputs in the [preceding native pencil test](../../native_pencil_cofinal_refinement/index/native_pencil_strip.md), for the same amplitude-zero symbol, mass 1.5 and Wilson parameter 2. It also encloses the strip alias evaluated from those inputs. It does **not** enclose the Schur–Sylvester point evaluations used to estimate the integral. Thus the previously observed strong index −1 for all five charges still relies on ordinary floating-point curvature data, but not on ordinary floating-point SVD values for the global gap or on an empirical grid-convergence claim. No arbitrary gauge-field homotopy is tested.

## Gap verification

- Rebuild the harmonic coefficients over exact rationals from the pinned model's integer incidence data and rational harmonic periods. All three seam rows are verified as the rows of exactly $80I_3$ and have disjoint endpoint pairs. Use explicit Gaussian-integer chiral eigenvector columns of squared norm two. Build the exact rational chiral interior and boundary matrices by forming scaled Gaussian-integer numerators before final componentwise division. The numerator arithmetic remains within binary64's exact range. The complex magnetic phases and midpoint toron phases use interval sine and cosine on dyadic multiples of an interval π.
- Invert the 148×148 interior block by a numerical candidate $Z$, then use an **upper bound** on $|I-CZ|$ including exact-input error and dot-product floating-point error. This gives $\|C^{-1}\|\le \|Z\|/(1-\|I-CZ\|)$ by a Neumann series, without trusting LAPACK solve accuracy. Validate the Schur complement similarly by verifying the residual of the 148×12 interior solve and bounding its effect on the boundary. The resulting common absolute operator norm error bound for Schur formation is below $1.044\times10^{-7}$.
- At every adaptive midpoint, choose a candidate Cholesky factor $L$ for the shifted Gram matrix. Verify directly that
  $$
  \big\|D_{\mathrm{exact}}^\dagger D_{\mathrm{exact}}-t^2I-\rho I-LL^\dagger\big\|_2<\rho,\qquad\rho=2^{-9}.
  $$
  The floating-point Cholesky routine can return any candidate and does not need a backward-accuracy guarantee. The test is a residual certificate, not an SVD confidence margin. The shift $t$ is the wanted global floor plus the outward-rounded maximal norm drift across the dyadic box. The drift is the **maximum**, not the sum, because the different seam blocks act on disjoint endpoint pairs. All successful boxes together cover the full toron cube.
- Matrix products assume conventional real/complex binary64 dot products or FMA, round-to-nearest with a standard unit roundoff of $2^{-53}$, and no overflow (all model values and factors are moderate). A conservative $\gamma_{16n}$ complex dot-product envelope times an absolute coefficient sum allows reassociation, plus an underflow floor. Bounds and scalar shifts use outward `nextafter`; observed factorization success is never used without its residual check. This is a numerical certificate under these specific arithmetic/library assumptions, not formal verification of BLAS or mpmath.

## Result

| Charge | Certified floor on $\sigma_{\min}$ | Gap-cover nodes | Outward-rounded analytic alias ceiling |
|---:|---:|---:|---:|
| 1 | 14 | 4095 | 0.002210 |
| −4 | 8 | 6889 | 0.038406 |
| 2 | 11 | 2527 | 0.058785 |
| −3 | 10 | 2303 | 0.038720 |
| 6 | 3.59375 | 7119 | 0.244659 |

The largest verified Gram residual is below $8.69\times10^{-5}$, over 22 times smaller than the shift margin. The alias numbers use the same effective grids as the preceding calculation but dyadic strip widths and interval arithmetic. These errors leave the −1 branch unchanged **provided the average curvature sample error is less than 0.2553** in the hardest charge (or a weaker margin if using its known magnetic-translation congruence). The next numerical target is a residual enclosure of those curvature means, preferably using the contour-resolvent formulation and structured perturbation bounds rather than assuming eigenvector accuracy.

## Replay

Use the pinned `wilson_wall_reference.py` from `analysis/rocky_toe_replays/spin1_spectra_live_regge_native_winding/` on PYTHONPATH. Requires NumPy, SciPy, SymPy and mpmath. Set `OPENBLAS_NUM_THREADS=1`, serve the files from this directory, and run `python native_gap_roundoff.py CHARGE FLOOR` at each of the five rows. Run `python guarded_alias.py` for the interval alias table. Positive-definiteness residual methods: [Rump (2006)](https://www.tuhh.de/ti3/paper/rump/Ru06c.pdf).
