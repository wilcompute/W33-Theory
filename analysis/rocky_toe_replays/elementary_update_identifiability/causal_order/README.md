# Causal order, calibrated event abundance, and a curvature resolution threshold

This independent outside-W33 test uses exactly solvable 1+1-dimensional null diamonds. It asks whether an exchange count fixes a physical metric, and which limit a reconstruction actually needs. Background: [Bombelli et al., *Space-Time as a Causal Set*](https://mathweb.ucsd.edu/~dmeyer/research/publications/SpacetimeCausalSet/SpacetimeCausalSet.pdf) distinguishes causal order from volume; [Benincasa and Dowker](https://arxiv.org/abs/1001.2725) study intrinsic causal-set curvature using a different, nonlocal operator. The specific calibrated four-diamond stencil and its noise/control comparison below are not claims about that operator or its optimality.

## What the exchanges cannot identify

On a null-coordinate domain with ds² = −F(u,v) du dv and F>0, causal order is coordinatewise order, independent of F. The volume form is F du dv/2. With the convention R = 4 F^−1 ∂u∂v log F, F=1 is flat whereas F=e^(κuv) has R=4κ e^(−κuv), including R(0)=4κ.

If exchange events form a Poisson process at proper-volume rate ρ(u,v), their coordinate intensity is λ=ρF/2. Flat F=1 and rate ρ0 versus curved F=e^(κuv) and rate ρ0 e^(−κuv) have identical λ and hence identical point-process law, even with coordinates revealed. They can be coupled to exactly the same points, yielding identical causal posets and interval counts for every realization. Thus causal order + event abundance cannot recover curvature unless exchange density is independently fixed or constrained. This is stronger than a finite simulation: all measurable counts and order statistics agree. For known uniform rate, curvature can instead be recovered; an unknown global rate limits the count-only estimator to dimensionless R/ρ.

## A four-diamond estimator with calibrated density

Subdivide the diamond [−h,h]² into four adjacent intervals, the null boxes labelled ++, −−, +−, −+. Exact marked box corners are supplied; selecting intrinsically from an unmarked noisy causal set is not solved. Set C = log(V++ V−−/(V+− V−+)), with proper box volumes V. At a smooth positive F, the centered expansions give C=h² ∂u∂v log F(0)+O(h⁴), and the volume sum is 2F(0)h²+O(h⁴). Thus
    R_hat_vol = 8 C / Σ V = R(0)+O(h²).
With counts N, use R_hat = 8ρ log(N++ N−−/(N+− N−+))/Σ N (defined only for nonempty boxes). The dimensionless C is a cross ratio of observed counts, not a ratio of external clock units. In the special analytic control F=e^(κuv) the exact volume formula in same-sign boxes is h²/2 Σ_j ((κh²)^j/(j! (j+1)²)), with −κ in the opposite-sign boxes. For κ=.7, continuum stencil outputs 2.795834, 2.799739, 2.799984, 2.799999 as h halves from .5, tending to 2.8. Separable F=A(u)B(v) makes volume cross-ratio exactly one at any size; a nonconstant density profile is not automatically curvature.

The four counts are independent Poisson variables with means asymptotic to ρF(0)h²/2. At leading delta-method order the log cross-ratio variance is 8/(ρF(0)h²); the resulting curvature variance is 128/(ρF(0)^3 h⁶). For shrinking h with ρh⁶→∞, finite stencil bias and statistical fluctuations vanish; ρh²→∞ alone is insufficient. The nonempty-box convention then affects a vanishing-probability set. At fixed microscopic density, shrinking to arbitrarily small boxes is not the intended limit.

## Why no better local statistic beats the scaling

Even if every event coordinate inside the shrinking diamond is revealed, the calibrated Poisson laws for F=e^(κuv) and F=1 have
    KL(Pκ || P0) = (ρ/2) ∫_[−h,h]² [ e^x x − e^x + 1 ] du dv
                  = ρ κ² h⁶/9 + O(ρ κ⁴ h^10),  x=κuv.
Odd powers integrate to zero. Thus if ρh⁶→0, total variation tends to zero by Pinsker; order/count-only observation cannot improve it. More generally, if ρh⁶ is bounded along a subsequence, a sufficiently small fixed nonzero κ keeps KL low along that subsequence and rules out consistent discrimination of both parameters. This bound is on a single shrinking observation window, not joint inference from larger windows, multiple locations, or repeated independent worlds.

At κ=0 the fully observed-coordinate Fisher information for R=4κ is ρh⁶/72. A direct calculation from the four Poisson means gives ρh⁶/128 for the marked-box counts, retaining 72/128=56.25% of that information. None of these formulas selects dynamics: the chosen metric and stochastic protocol are controls, and turning measured curvature into a gravitational field equation still needs physics beyond event counts.

## Replay

Run `OPENBLAS_NUM_THREADS=1 python check.py` (NumPy). Samples 32,000 independent diamonds per setting. For h=.5,.25,.125,.0625 and ρ=32 h^-8, empirical standard deviations are 1.0040,.5005,.2496,.1237, following the predicted 1,.5,.25,.125 to leading order. For ρ=32 h^-4 the sparsest mean count at each size grows from 61 to 4093, yet the deviations rise 4.104,8.040,15.995,31.760, matching leading 4,8,16,32. The flat/curved equal-intensity coupling is additionally checked on a reproducible 500-point conditional sample, whose strict order includes 61,021 ordered pairs. The mathematical identical-law result does not depend on that finite sample.
