# Frozen analysis and simulation settings

The L6 hard-spin-1 probe model is unchanged from master
[764496c](https://github.com/wilcompute/W33-Theory/commit/764496c8f5db7a1936fd02294b61116cd78e25da).
Run 12 fresh separately initialized chains with seeds 75610–75621, projected
tail 5.6 (T=14.1), 1,650 warm-up sweeps and 1,320 measured sweeps archived
as 12 ordered blocks of 110 sweeps per chain. Even/odd seeds use the
simulator's hot/cold choice. Keep all completed chains, not blocks as
independent units. No acquisition-dependent stopping or old-chain pooling.

The analysis specified before opening new output has one primary test:
earliest lag qτ=.90, electric spectral support in [1.15,1.65], one-sided
α=.05 Student t interval using the 12 whole-chain means and paired EE, EB and BB
statistics. Infer a lower bound on earliest-lag electric band fraction by
inverting the same covariance-preserving contrast. Compare each chain's
halves and the hot/cold strata only as diagnostics. Wider band and later lag
screens are descriptive and are not substitutes for the narrow primary
test. The previous 500-warm-up chains remain a separate diagnostic cohort.

The inferential interpretation needs approximately normal unbiased chain
means and the positive stationary spectral model. Warm-up does not prove
equilibration and longer projection does not provide a systematic-error
certificate. Report the estimated sign, chain-based uncertainty, p value,
and the weight lower bound even if the result does not confirm. The
companion pulse calculation is a design comparator on existing compatible
models, not another primary test or a fresh real-time measurement.
