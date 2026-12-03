# Native 4×4 magnetic gap and local admissibility test

Setup: the W33 native 80-site cell, 4×4 transverse deck, unit xy flux, spatial Wilson coefficient r=2 and mass m=1.5. Use compact z/time torons. A stripe places added x-link phase (a/2)(−1)^y; a checkerboard uses (a/2)(−1)^(x+y). Both give eight plaquettes at B+a and eight at B−a, B=π/8. No y or z potentials are changed, and the added x-link phases have zero harmonic mean.

## Counterexample to plaquette histogram criteria
At common amplitude a=.1275, the adapted toron calculation gives:
- stripe: windings (1,−4,2,−3,2), full SM first Chern +144, whole toron gap >.0004834474;
- checker: windings (1,−4,2,−3,6), full SM first Chern 0, whole toron gap >.0003748876.
Identical maximal plaquette, histogram, moments, and total principal flux in every irrep; max charge-6 phase is 3.12119449<π. Thus the histogram cannot classify the admissible Chern component. This does not rule out local admissibility sufficient conditions with stricter thresholds or tests sensitive to spatial arrangement. The lower four charges persist from the earlier certified .13 anchors of both patterns: changing .13 to .1275 alters crossing Schur norm by at most .21 and their safety margins there exceed 7.70.

## Four numerical closing locations and certified brackets
At charge q=6, the two patterns preserve magnetic translations by two cells in x/y, which anticommute at B_q=3π/4. Their commuting with the kernel gives two equivalent magnetic sectors, so all winding changes are even. The rank-reduced polynomial pencil detects roots crossing |z|=1: with D(z)=d+z Dp+z^-1 Dm, a nonsingular reference and two finite-rank correction matrices A,C yield z·R(z)=A z²+(I−z0 A−z0* C)z+C. Generalized eigenvalues are merely locators; adaptive angular Schur singular-value/Weyl margins and the determinant phase derivative bound independently certify the windings on bracket ends.

| Pattern | Root amplitude | Charge-z angle | Winding change | Certified parameter bracket |
|---|---:|---:|---|---|
| stripe | .120964374456998 | .00820957902275 | 6→4 | [.120939374456998, .120989374456998] |
| stripe | .126756291899016 | .00476884202265 | 4→2 | [.126731291899016, .126781291899016] |
| checker | .128306988274097 | −.00497791937787 | 6→4 | [.128281988274097, .128331988274097] |
| checker | .128948960502703 | .01896232130106 | 4→2 | [.128923960502703, .128973960502703] |

Endpoint lower q6 whole-torus gaps in row order exceed 1.6325e−5, 1.6286e−5, 1.1445e−5, 1.1484e−5. No claim here that an additional ultra-narrow paired transition is excluded away from these brackets. The doubled singular zeros of numerical root candidates are below 5.3e−13. Lifted critical-kernel participation sizes for the two stripe roots are 892.3 and 849.3 of 1280 sites, with 7.01% and 7.07% weight at chord endpoints versus their geometric share 7.5%. Mean row weights (.2668,.2332,.2668,.2332), then (.2025,.2975,.2025,.2975). Checker participation ~1118 sites. Hence the closures are extended in this diagnostic, not localized to a marked link.

## Tested sufficient criteria
1. The three marked deck chords have six distinct endpoint types, so transverse perturbations are jointly disjoint dimers. At q6 the op norm is ≤252 max(∥δAx∥∞,∥δAy∥∞) (not 252 times their sum). The exact 4×4 curl-convolution inverse previously computed has ℓ¹ norm 1 in each direction. Therefore arbitrary zero-mean fixed-harmonic plaquette sup amplitude <.01842 around uniform preserves full topology, twice the earlier sufficient bound. Half radius holds full gap >.03239. Arbitrary profile changes around obstructed .13 stripe up to sup .000293 preserve its obstruction and principal branches.
2. More targeted, at equal-amplitude stripe/checker define X(θ)=D_uniform(θ)^−1 ΔD. Since X'=−D^-1 D'X, a 256-point mesh maximum multiplied by exp(42π/(256·4.64332782)) bounds the sup on the compact spatial toron. At a=.06 the q6 upper bound is .91155061<1; other charges pass the simpler Weyl criterion. In this family all changed x-link phases have the same magnitude and the chord is a disjoint matching, so the exact relative norm is a fixed constant times |sin(qa/4)| and is unaffected by stripe/checker phase pattern (the difference is a diagonal unitary on columns). Thus the sufficient criterion certifies both paths throughout |a|≤.06. It cannot distinguish the differing topology at a=.1275, where it is simply inconclusive. This uses the Schur resolvent and is not a universal local plaquette criterion.

Principal statements: floating singular-value evaluations with analytic interpolation/error margins, not interval-certified floating algebra. Replay wilson_stripe_critical.py, OPENBLAS_NUM_THREADS=2. Earlier inhomogeneity and curl replay complement this program. Primary context: Lüscher https://arxiv.org/abs/hep-lat/9811032 and Fujiwara–Suzuki–Wu https://arxiv.org/abs/hep-lat/0001029. Only static finite mixed families are resolved.

