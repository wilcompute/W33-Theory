# Directed toron curvature: first complete native strong-index enclosures

This extends the [native-pencil reduction](../../native_pencil_cofinal_refinement/index/native_pencil_strip.md) and [roundoff-guarded real-toron gap](../../infrared_observable_crosschecks/roundoff/README.md). The model is the amplitude-zero fixed native family, at Wilson parameter 2 and mass 1.5. This is an integer-branch result for the specified family, not a bridge to arbitrary gauge backgrounds or a derivation of chiral matter.

The previous test evaluated a two-dimensional winding representative by Schur/Sylvester arithmetic without reporting errors for the pointwise curvature. Here the existing contour identity eliminates that numerical assumption:

`P = diag(0,I) + average_theta( [zJ; J] D(x,y,z)^(-1) [p, -z^(-1)b] ), z = exp(i theta).`

For either toron derivative insert `-D^(-1) D_mu D^(-1)` in place of (D^{-1}). LU is used only to generate candidate solutions, never assumed accurate. Each solve is verified by an outward guarded bound on its residual and the previously certified inverse norm, including propagated errors in model entries and right sides. Phase representatives use interval arithmetic. The propagated operator-norm radii yield a disk bound on the curvature by telescoping the triple traces. The trace and sum operations are guarded under the same ordinary IEEE binary64/FMA assumptions as the preceding gap certificate; this is not formal verification of the arithmetic libraries.

With an angular strip half-width δ the contour matrix gap is at least g−42(exp(δ)−1). The z-trapezoid tail is bounded separately for each projected contour integral: the majorant is (42 e^delta(1+e^{2delta})/(g-42(e^delta-1))), with one extra factor (10.5/(g-42(e^delta-1))) for a toron derivative. The multiplier for its discarded aliased Fourier coefficients is (2e^{-n_zdelta}/(1-e^{-n_zdelta})). Finally apply the earlier independent x/y strip bound, reevaluated with outward-rounded intervals. The samples here are unshifted; the bound does not require a shift. Exact magnetic covariance reduces the actual x/y mesh; the gap certification supplies the continuity needed by the Chern invariant.

| Charge | Actual x/y mesh | z samples per node | Numerical curvature mean | Guarded mean radius | Outer x/y alias ceiling | Strong index |
|--:|--:|--:|--:|--:|--:|--:|
| +1 | 7² | 128 | −1 | .000362 | .002210 | **−1** |
| −3 | 9² | 128 | −1 | .006108 | .038720 | **−1** |
| +2 | 13² | 128 | −1 | .000807 | 5.636624 | **−1 modulo 8, unique in disk** |

The first two disks isolate a single ordinary integer, with radii below .003 and .045. For q=2, the extra origin solve certifies rank(P)=66 with trace radius <1.20e−5. The rank is constant on the torus by the gap. The magnetic translation congruence from the native-pencil note uses reduced magnetic-cell rank 33 and flux 1/8, so the admissible integers are −1 mod 8. Its radius about −1 is <5.638, selecting −1 uniquely. The larger q=2 outer error saves samples and is not needed for the other two branches. Also reproduced a **single** q=6 contour value at x=y=0 (512 z samples): −1.00000002784−1.04e−8i, radius .012538. This is not a global bound on q=6.

Replay with NumPy/SciPy, SymPy and mpmath, with the pinned native model and the previous roundoff helper on the import path:

```sh
export OPENBLAS_NUM_THREADS=1
export PYTHONPATH=../../spin1_spectra_live_regge_native_winding:../../infrared_observable_crosschecks/roundoff
WORKERS=3 python guarded_contour_grid.py 1 7 128 .20
WORKERS=3 python guarded_contour_grid.py -3 9 128 .15
WORKERS=6 python guarded_contour_grid.py 2 13 128 .18
WORKERS=1 RANK_CHECK=1 python guarded_contour_grid.py 2 1 128 .18
WORKERS=1 python guarded_contour_grid.py 6 1 512 .05
python alias_reduced.py
python check_certificates.py    # checks the archived replay output
```
