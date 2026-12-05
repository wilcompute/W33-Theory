# Can swapping depth–winding umbrellas stabilize the L5 gap?

This tests a numerical method on the same cubic hard-spin control, not a W33-derived electrodynamics. Three walkers all retain their actual path and winding label; they exchange **umbrella assignments**, not endpoint sectors. A bare transplant of a winding tag would not generally preserve the space of legal paths. We instead use overlapping ensembles with target weights π_s(x) = π_0(x) exp[s U(n,w)], where U is the frozen negative depth profile used in the preceding tilt replay, and s = (0,.75,1.5). The standard arm has all three walkers at s=1 with no swaps; an auxiliary no-swap ladder separates hardware/ensemble effects from exchange at lower statistics.

Every 64 sweeps on L5, one adjacent pair is selected in alternating order. For states x,y with labels s,t, the exchange accepts with probability min{1, exp[(s−t)(U(y)−U(x))]}; this is the ratio of product weights for exchanged versus original assignment. Every local proposal preserves its current biased measure by the same skew balance as before. Neither U nor the physical umbrella scale is ever learned from the reported runs. For same-alpha replicas there is no need to rebuild a local path cache on swap: the guide, local proposal, and inverse transfer ratios are unchanged; the bias is inserted separately. CPU time includes all three walkers, not just one label.

The data record 15 cells, one per sector and quarter depth, for each replica assignment. On those cells use a conditional multihistogram fit. If the unknown log unbiased cell masses are z_i, then the log probability at label s is z_i+s U_i−log Σ_j exp(z_j+s U_j). Maximize the sum of log probabilities over the observed cells, conditioning on each label's observed count in the 15-cell analysis set. This is an application of the same multi-state reweighting idea as [Shirts–Chodera](https://arxiv.org/abs/0801.1426), using a finite cell model. It does not assume no mass at other depths. The likelihood curvature is not used for errors because consecutive visits and the swapping walkers are correlated. Report delete-one-seed jackknife standard errors where each removed unit is the entire independent three-walker run. Bent-minus-straight uses paired seeds. As in the previous work, slope proxies are built from adjacent differences of fitted z for each sector, then exponentiating and restoring the original transfer scale λ_w. With identical s values, this reconstructs the direct pooled cell counts after removing the shared bias.

A final-depth entry is a physical walker crossing from outside to the maximum depth. It is a mixing diagnostic, not an independent observation. For swaps we separately count accepted pairs whose two start depths differ by at least half the projection range. Even this is not a proxy for the error of a winding gap.

The exploratory all-label exchange draws one of the six assignments in a single exact heat-bath update with probability proportional to exp[Σ_i s_assignment(i) U(x_i)]. It is a stronger conditional label move and averages over otherwise order-dependent neighbor swaps; it does not necessarily improve physical path mixing. Every label reassignment, however large its depth contrast, leaves the unordered set of actual paths unchanged at that instant. It can only improve later physical evolution by changing the umbrellas under which those paths move. The two tracked permutation marginals refer to labels 0 and 1 and count reassignment rather than adjacent accepts.

## L2 exact transfer calibration

Using eight runs per source and the nonzero ladder, the largest residual against the existing deterministic transfer solution over 16 source/sector/window combinations is 2.03 jackknife standard errors (not a simultaneous coverage statement). The last window gives .84953 ± .02574 and 3.15718 ± .01350 for straight, versus exact .83566 and 3.15437; .84797 ± .03359 and 3.19591 ± .02213 for bent, versus exact .83511 and 3.15259.

## Held-out L5 results

Eight independent 480,000-sweep three-walker runs per source and main arm reach nominal projection 2.167. Neighbor acceptance is about 84–85% and 73–75% on the two ladder links, with 9,394 (bent) and 9,431 (straight) exchanges moving umbrella assignments between depths at least N/2 apart. Nevertheless the rates of physical terminal entries per CPU-second are only 0.85× and 0.97× the no-swap, all-at-strength-one control, respectively. Neither entry counts nor acceptance predict last-window precision:

| Last window, nominal time 1.624–2.167 | W1 gap proxy | W2 gap proxy |
|---|---:|---:|
| straight / equal tilt, no swap | .4540 ± .1255 | 1.3276 ± .0820 |
| straight / neighbor exchange | .3348 ± .2285 | 1.1196 ± .2668 |
| bent / equal tilt, no swap | .2068 ± .1919 | 1.1147 ± .1311 |
| bent / neighbor exchange | .2726 ± .1076 | 1.4286 ± .0869 |

Relative inverse variance per CPU (exchange divided by equal-tilt control) is 0.30× / 0.095× for straight W1 / W2 but 3.21× / 2.30× for bent W1 / W2. The tilted bent and straight estimates are individually compatible at current precision; that is not evidence that both source overlaps have decayed. Bent W2 also shifts between swap and no-swap arms by .3139 ± .1573 despite the same stationary estimand. Optimizing exchanges on a single source would have concealed the strong source dependence of the variance cost. Matching the straight uncertainty by running exchange longer is unattractive by these estimates.

The four-seed wall-budget pilots with dissimilar tilts but no swap give W2 1.1417 ± .2799 (straight) and 1.0982 ± .1995 (bent); the exact six-permutation heat bath gives W2 1.0065 ± .1940 (straight) and 1.0834 ± .0859 (bent). These are smaller auxiliary experiments, not comparable estimates of the best population size or update cadence. No treatment establishes a source- and window-stable L5 projection with reliable precision on both gaps, let alone thermodynamic stiffness. The bottleneck worth attacking next is physical deep-path evolution, not faster assignment swaps.

Fixed assignments independently replay all 45 total anchor coordinates of three prior single-lane tilted paths in the same-seed L2 bent-start regression. All reported standard errors are marginal whole-run jackknife estimates from small seed ensembles; the precision ratios themselves are noisy.

## Replay

Requires Node and Python 3 (NumPy, SciPy). Copy the original `native_pencil_cofinal_refinement/flux/flux_block_replay.js` from the repository into `base.js` in this directory. Then run:

```sh
python run.py exact > exact.jsonl
python run.py main > main.jsonl
python run.py none > ladder_noswap.jsonl
python run.py gibbs > gibbs.jsonl
python analyze.py exact.jsonl main.jsonl ladder_noswap.jsonl gibbs.jsonl > summary.txt
```

Run `node --check replica.js` for syntax and `python check.py` for an exact rational swap-flow check and the synthetic reweighting regression. Deterministic L2 values for the exact control are those in the previous doubled/stretched projection replay. CPU cost is machine dependent; configurations and event counts replay at fixed RNG and arithmetic.
