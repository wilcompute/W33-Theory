# Native N=4 inhomogeneous hypercharge flux at r=2, m=1.5

32 transverse deck-chord directions encode the 4×4 cell's compact XY magnetic field. In the unit physical flux sector write B=π/8. A stripe multiplies each transverse X link at y by exp(i(a/2)(−1)^y), so its 16 plaquette angles are B±a with unchanged total 2π. Standard Model charges q=(1,−4,2,−3,6) enter by raising each U(1) link to power q. Continue to wind z and temporal compact torons, orientation dz∧dt. The even-time crossing chiral Schur-block winding ν0 gives each irrep Chern −q²ν0, because the odd-time crossing is contractible to constant by positive rΔ+(2−m)I.

## Two certified stripe anchors
| Plaquette amplitude a | Charge-phase windings | Family Chern | Whole mixed-torus gap lower estimate |
| --- | --- | ---: | ---: |
| 0.100 | (1,−4,2,−3,6) | 0 | .01381081705 |
| 0.130 | (1,−4,2,−3,2) | +144 | .00214112926 |

At a=.130 the charge-6 maximum plaquette angle =6(π/8+.130)=3.13619449019, below π by .00539816340; all lesser |q| also remain on the same principal sheet. Every charge thus has unchanged integer plaquette flux compared with the uniform anchor. The two gapped patterns have different determinant-line topology nevertheless. Interpolating them must close the overlap kernel gap somewhere, even though the plaquette branch does not change. This does not assert violation of Lüscher’s stronger small-field admissibility, only insufficiency of integer-flux/branch preservation and a gap at the endpoints.

The lower bounds use floating singular-value evaluations and analytic angular interpolation, not interval-rounded computational linear algebra. Adaptive bisection retains a charge-z arc only if the midpoint Schur singular value minus 42 times the half-width is positive and the determinant-phase bound rank(D')×42/σ_min integrated on that arc is <.94π. At a=.13 q6 used 1869 accepted arcs and its zero-time Schur lower bound .14815638 is strictly positive. Full gap inference uses K² block diagonal: for distance δ to nearest temporal sine zero, a_t=1−cosδ≤1, gap²≥2a_t−a_t²+[g−a_t]_+²≥g², g=min(zero-time lower gap,2−m,1). The positive margins imply open neighborhoods of both endpoints; the .13 flux branch also has a finite margin.

## Arbitrary-profile ball near uniform
For any mean-zero plaquette vector δB on the periodic 4×4 deck, take added transverse link phases with no harmonic component from the coexact curl inverse. An X kernel numerator is
[ [45,−45,−11,11], [11,−11,−5,5], [5,−5,−3,3], [11,−11,−5,5] ]
with denominator 192, and Ky=−Kx^T. Their discrete curl is δ_00−1/16, and each convolution kernel has ℓ¹ norm 1, so ∥δAx∥∞ and ∥δAy∥∞ are each ≤∥δB∥∞. The changed chords only touch the Schur boundary, so the eliminated interior and its dressing factor remain unchanged. Within either transverse direction the chords are disjoint dimers of norm 42; summed two-direction q-weighted perturbation of the Schur block is ≤504∥δB∥∞. The previously verified uniform lower bound 4.64332782 for the crossing Schur block hence proves the all-profile ball ∥δB∥∞<.009212 at zero added harmonic component, without assuming translation symmetry of the perturbed field. Half that amplitude retains full gap >.03239. For stripe/checkerboard, the cost instead ≤126|a|, giving a direct uniform-centre interval |a|<.03685. This ball is sufficient, not sharp.

Replay inhomogeneous_flux.py, run OPENBLAS_NUM_THREADS=2 python inhomogeneous_flux.py stripe .13 (or omit args for all endpoint examples). Primary context: Fujiwara–Suzuki–Wu https://arxiv.org/abs/hep-lat/0001029 and Lüscher https://arxiv.org/abs/hep-lat/9811032. This tests static spatial flux profiles and toron surfaces, not an interacting or arbitrary four-dimensional measure.


Independent robust neighbourhood around the anomalous .13 stripe: arbitrary zero-mean plaquette perturbation of max amplitude at most .000146 in the same zero-added-harmonic gauge preserves +144 and a toron gap >.00107056. This also stays below the charged principal plaquette branch threshold.
