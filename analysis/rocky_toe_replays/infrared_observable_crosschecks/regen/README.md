# Regenerative error per CPU-second for flux-sector ratios

This is the same finite hard-spin link transfer ensemble as the [previous flux packet](../../native_pencil_cofinal_refinement/flux/flux_block_notes.md), not a new physical Hamiltonian. It replaces sampler round trips as an efficiency proxy with an estimator for the variance of the endpoint flux-sector free-energy estimates. No posterior error bar is computed from a count of round trips.

## Exact atom and reward ratios

The state is a canonical sector tag, legal plaquette/wait word, and lift direction. Revisit the specific atom (tag = 0, length = 0, direction = +) after transitions. Its physical state is the empty word rooted at zero flux. Reset the deterministic rate cache at the atom, preventing floating Fenwick accumulation from carrying past history across a return. Future random draws are treated as independent uniforms in the Markov model (seeded pseudorandom draws in the replay). Consecutive visits give valid length-one cycles. For any fixed lattice and maximum length the target support is finite; there is positive probability of reaching the atom through valid prunes, turns, and root tag updates. The independent cycles then have finite second moments at each fixed lattice. Discard the initial part up to the first complete-collection atom after a 10% warmup and the right-censored last cycle. Cycle durations are not held fixed; in a fixed-run experiment the number of observed cycles is stochastic.

Let each cycle have duration $T_i$, and reward $R_{iw}$ equal to the count of post-transition observations at the maximum depth $n_*$ and sector $w=0,1,2$. Each stationary probability is $\mathbb E R_{iw}/\mathbb E T_i$. The common cycle duration cancels in the ratio, so the sector correction from [the earlier transfer derivation](../../native_pencil_cofinal_refinement/flux/flux_block_notes.md) gives
$$
\widehat{\ell}_w = \log\frac{\sum_i R_{iw}}{\sum_i R_{i0}} + n_*\log(\lambda_w/\lambda_0).
$$
The regenerative delta-method variance is estimated by
$$
\widehat{\mathrm{Var}}(\widehat{\ell}_w)
=\frac{N}{N-1}\sum_i\left(\frac{R_{iw}}{\sum_jR_{jw}}-\frac{R_{i0}}{\sum_jR_{j0}}\right)^2 .
$$
In particular one cannot use two independent binomial error bars: both sector counts in a cycle can fluctuate together and visit lengths vary. The estimator is asymptotic, not an exact finite-sample confidence interval. See [Glynn and Iglehart's regenerative CLT conditions](https://web.stanford.edu/~glynn/papers/1993/GI93.html).

Efficiency is the inverse of CPU seconds times this variance, normalized to the one-slice lifted baseline. The cost includes all post-warmup CPU time in the decorated Node process, even an uncompleted pre- or post-cycle tail; timing includes the same instrumentation across methods and is not a server-independent constant. To show between-run sensitivity we also resample complete seed-paired histories (4,096 draws, just eight seed pairs); those percentiles are diagnostics, not calibrated coverage. Summary files archive the cycle counts, exactly integer first/second reward moments, and longest cycles, sufficient to rerun the analysis. The replay also measures tours for comparison and independent-seed standard errors.

## Reproduce

With Node and Python 3, run the following from this directory:
```
python benchmark.py --run ../../native_pencil_cofinal_refinement/flux/flux_block_replay.js
python benchmark.py
```
The first command replaces the records with new CPU timings; the second summarizes the committed records. Each method and volume uses eight fixed seeds and 400,000 updates. The wrapper injects only diagnostics and the deterministic atom cache rebase into the pinned source. The Python validator checks that cycle lengths exactly tile the observed interval and that every terminating atom is at zero depth rather than counted as an endpoint reward.

At $L=2$ the two anchor methods coincide (their anchor sets are identical), so they are not independent replication. Useful as a physics sanity check, the exact endpoint log-ratios at $L=2,n=32$ are $-0.976802132$ and $-3.111111242$. Agreement here does not remove projection-energy/overlap ambiguity at larger volume. The measured variance is for endpoint log ratios at the existing guide, projections, and source, not for a fitted ground-state stiffness or every observable.

## Results

| L | Anchor16 depth tours per CPU vs. single | Anchor16 precision per CPU W1 / W2 | Anchor64 precision per CPU W1 / W2 |
|---|---:|---:|---:|
| 2 | 2.64× | 0.891× / 0.890× | 0.862× / 0.862× |
| 4 | 3.13× | 1.97× / 1.99× | 1.16× / 1.39× |
| 5 | 5.11× | 5.63× / 3.65× | 4.09× / 2.32× |

The small-lattice result is a direct reversal: more depth trips buy **less** precision for these two observables. At L4, the stride-16 sampler buys about twofold precision per CPU (seed-paired bootstrap [1.68, 2.21] and [1.75, 2.13]), not the threefold gain indicated by tours, and stride 64 is worse despite more depth trips. At L5 the larger estimated advantage is promising but poorly determined: the baseline has just 33 complete cycles, one history lacks any complete-cycle rewards in the two nonzero sectors, and the 8-seed bootstrap is broad ([1.24,13.5] and [1.04,8.31]). These are not finite-volume stiffness uncertainties. With and without canonicalization at the atom, all 72 seeded runs reproduced the same non-timing cycle summaries and endpoint rewards exactly.

A useful next test is a pivot martingale control: at each endpoint tag proposal subtract the observed tag indicator minus its conditional expected indicator under that proposal's acceptance probability. The difference has conditional mean zero, even when summed to an integrable regeneration time. Fit its control coefficient on separate seed histories and verify out-of-sample variance per CPU. This uses the existing pivot acceptance calculation; it is not guaranteed to cut the long-run variance.
