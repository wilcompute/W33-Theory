# Does flattening a depth umbrella improve the deep L5 winding measurement?

The prior cubic spin-1 control used a lifted path sampler with depth (n), winding (w), and a straight or one-plaquette bent start. At L5 the first winding energy was unstable through the last nominal interval 1.62–2.17. This pass tests a fixed bias (b_w(n)) on the logarithm of the path measure. At the five analysis depths the bias is minus a fraction of the observed prior log visitation ratio relative to the root (no bias at zero); use an exponential rise in the first quarter and piecewise linear continuation. The bent fit uses the straight depth-1422 profile plus the differences between bent and straight at matched quarter fraction in the old depth-948 runs. This extrapolative shortcut is not presumed accurate. Fits are frozen before the fresh pilot and both fresh production cohorts, and the effective bias is explicitly stored in every record.

An accepted upward transition gains (b_w(n+k)-b_w(n)) in its log acceptance, with the exactly opposite shift for the inverse downward transition. At fixed depth the sector-pivot acceptance similarly gains (b_{w'}(n)-b_w(n)). This multiplies sector-depth stationary weights by (e^{b_w(n)}), leaving every fixed-sector/fixed-depth path law unchanged. In the lifted move proof the Metropolis edge flow equals the minimum of the two paired unlifted edge flows; rejected proposals flip direction. These operations therefore preserve the same skew detailed balance with the tilted target. Root w switches are unchanged because all biases vanish at zero. For analysis, a finite-window transfer eigenvalue proxy is computed via
```
ell_w = lambda_w * exp((log(C_bw/C_aw) - (b_w(b)-b_w(a)))/(b-a)).
```
Here (a,b) in the denominator denote transfer depths. The umbrella scales (lambda_w) are not physical. The physical gap proxy remains (3L^3(widehat{ell}_0-widehat{ell}_w)).

All reported stochastic errors use complete cycles, including covariance between the sector counts and adjacent windows. A cycle is productive if it hits the final depth. Relative inverse variance per CPU is evaluated on the target gaps rather than simple return counts. A paired leave-one-seed jackknife for bent-minus-straight comparisons uses the shared seeds; it is a sensitivity estimate, not a formal coverage guarantee. Pooled cycle asymptotics do not guarantee accuracy with sparse, long productive cycles. Negative or varying finite-window proxies can result from source overlap, Monte Carlo uncertainty, or both; these are not direct estimates of a negative energy.

## Validation

At strength zero, a same-seed 100,000-update L5 bent-start run is identical to the predecessor in every full cycle reward and ordinary depth summary. The stronger test is deliberate nonzero reweighting on the exact L2 transfer graphs: use the L5 bias curves as arbitrary imperfect umbrellas at L2, then remove them analytically. Across both sources, both windings, and four time windows, the largest absolute exact-versus-stochastic difference is 1.65 marginal standard errors. Last-window tilted straight estimates .8053 ± .0493 and 3.1479 ± .0488 compare with exact .83566 and 3.15437; tilted bent estimates .8348 ± .0551 and 3.1844 ± .0500 compare with exact .83511 and 3.15259.

## Held-out result

Each arm/source uses eight fresh 900,000-update trials at depth 1422. Full tilt versus baseline multiplies complete cycles by 28.0× straight and 32.8× bent, but productive cycles only 3.09× and 3.59×. The measured inverse variance per CPU changes by 2.91× / 1.31× (straight W1 / W2) and 0.95× / 1.67× (bent W1 / W2). Thus rank sampler designs by the target variance: the raw return gains overstate the gain on every tested gap and even point in the wrong direction for bent W1.

| Last window, nominal 1.624–2.167 | W1 gap proxy | W2 gap proxy |
|---|---:|---:|
| straight, no tilt | .2437 ± .2954 | 1.3212 ± .2641 |
| straight, full tilt | .7268 ± .1733 | 1.0450 ± .2312 |
| bent, no tilt | .7260 ± .2565 | 1.2241 ± .2490 |
| bent, full tilt | −.0220 ± .2639 | .7355 ± .1928 |

For full tilt, the straight W1 changes by +.4722 ± .2078 between the last two windows, and bent W2 by −.4363 ± .2047; bent-versus-straight W1 in the final interval is −.7487 with paired seed-jackknife SE .3207. Bent W1 also differs between the two bias arms by -.7480 ± .3680 despite their exact same stationary target, which is a finite-sample diagnostic. The gap projections are not demonstrably stable across source, window, and bias. In particular the bent W1 point estimate is statistically compatible with zero, not negative evidence for a winding energy. There is no controlled infinite-volume stiffness extrapolation. Partial tilt, tested only in the pilot, is not ranked by production evidence.

## Replay

Obtain `base.js` from `analysis/rocky_toe_replays/native_pencil_cofinal_refinement/flux/flux_block_replay.js` at commit `f1405a37161b433f5c1762d553893c4d4a8197c0`. Use Node and Python with NumPy. The exact control is the prior deterministic L2 replay for the same depths and sources, with values listed below. Zero tilt, bent source, seed 7211, 100000 sweeps, gave exact equality of all completed cycles and all uncorrected depth records versus the prior replay.

```sh
python run.py pilot > pilot.jsonl
python run.py trial 1 > strong.jsonl
python run.py trial 0 > zero.jsonl
python run.py cal > cal_l2.jsonl
python summarize.py cal_l2.jsonl pilot.jsonl zero.jsonl strong.jsonl
python compare.py zero.jsonl strong.jsonl
```

The skew-balanced lifting structure is related to [Sakai and Hukushima's irreversible simulated tempering](https://arxiv.org/abs/1601.04286). That work is background for the sampling method, not evidence for the winding observables here.
