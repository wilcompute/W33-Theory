# Choose a winding sampler by actual late-gap variance

Previous replica swaps moved bias labels often but did not consistently improve the physical path estimates. This pass tests a **single-path additive late-depth tilt** on the same positive-transfer L5 hard-spin comparator, not native W33, and decides which ramp to test on fresh data solely by its observed variance of the two late winding gap estimands per CPU. There is no change to the Hamiltonian or projection-depth support.

Let b_old(n,w) be the fixed original strength-one umbrella. Freeze
`b_a(n,w) = b_old(n,w) + a clip(4n/N-2,0,1)`
for a=0,1,2, preserving the old bias up to half depth and smoothly favoring the last quarter. At the endpoint this adds exp(a) to the relative stationary weight. Each grow/prune log Metropolis ratio adds the difference in b_a with the correct reverse sign (a sector move at fixed depth keeps the common bump). Since each accepted flow is the minimum of the two opposite proposal flows, this preserves lifted skew balance after reweighting. Revert bias exactly when computing the finite-window sector rates:
```
ell_w = lambda_w exp([log(C_(b,w)/C_(a,w)) - (b_a(b,w)-b_a(a,w))] / (b-a)).
Delta_w = 3 L^3 (ell_0-ell_w).
```
The window indices a,b here are projection depths, not the ramp amplitude. N=1422, anchors are integer quarters, and the last nominal projection window is 1.624–2.167. The source and guide are separate concepts: source is straight or one-plaquette bent; the guide is unchanged within both.

Each complete canonical root-return cycle contributes its 15 occupation rewards. The archived first and uncentered second moments reconstruct the full 15x15 cycle covariance, including the off-diagonal terms between sectors and consecutive windows. Delta method propagates it to the late gap vector; whole-independent-seed jackknife estimates are shown separately as a check on the small number of productive cycles. Coverage is not guaranteed by either. The loss is CPU-seconds times the sum of the two marginal late-gap variances at the same energy units. This is a deliberately narrow comparison between profile candidates, not an optimizer over all ensembles or over finite-projection errors. CPU timing varies across machines.

A disjoint 24-run pilot (4 seeds per arm/source) selects among the two nontrivial ramps, with the unmodified tilt as comparator. Bonus 2 won among ramps on both sources: straight joint variance×CPU 2.185 vs 11.798 (bonus 1) vs 3.734 (baseline); bent 5.771 vs 8.037 vs 2.420. The selected profile was unchanged when the pilot finished; no held-out values entered selection. The full holdout uses eight new seeds per arm/source, 470,000 updates each. The exact-control group is at L2 with maximum projection depth 64, 8 other seeds per source and the bonus-2 umbrella. Independently known L2 gaps are in the preceding [straight and bent transfer calculation](../../joint_spectra_and_compact_gauge_clock/flux/README.md). Across all sixteen L2 source/sector/window contrasts, the largest observed discrepancy is 2.293 marginal SE. Seed jackknife and cycle errors are sampling diagnostics, not exact intervals.

## Held-out result

All 32 main runs completed. The stronger late-depth bias fails to deliver a source-robust improvement, and changes the relative precision of the two observables.

| L5 source / bonus | late W1 gap proxy | late W2 gap proxy | joint variance × CPU |
|---|---:|---:|---:|
| straight / 0 | .13886 ± .28218 | 1.13969 ± .20792 | 5.4742 |
| straight / 2 | .19062 ± .24094 | .68434 ± .40685 | 10.0118 |
| bent / 0 | .34472 ± .36016 | 1.10407 ± .34106 | 10.6168 |
| bent / 2 | −.16679 ± .24292 | .83031 ± .22519 | 4.5953 |

Relative complete-cycle precision per CPU (ramp divided by baseline) is 1.365×/0.260× for straight W1/W2 and 2.265×/2.363× for bent. The joint ratio is 0.547× straight and 2.310× bent. Whole-seed jackknife changes that apparent bent gain to about 0.87× (straight about 0.71×), so there is no reliable claim of a bent efficiency gain either. Counts of cycles falling to 1,499/1,603 from 6,147/5,798 and productive cycles falling to 161/155 from 367/336 explain why a stronger endpoint occupancy prior need not improve estimating a contrast of nearby late-time slopes. The ramp spends more time in individual long excursions. No arm establishes the late-time ground-sector gap: multiple window shifts exceed one marginal SE, and the negative bent W1 point has uncertainty larger than its magnitude. No infinite-volume stiffness follows.

Methodological comparison: [Sakai and Hukushima](https://arxiv.org/abs/1601.04286) develop the skew-detailed-balance framework for irreversible simulated tempering. Unlike a label mixing benchmark, this test ranks independent estimands by observed costs and propagates within-cycle correlations.

## Reproduce

Copy the unchanged `../../native_pencil_cofinal_refinement/flux/flux_block_replay.js` to `base.js` in this directory (used at master `5494515621a927e2074d1cd6ae64fab9cd4aab4c`). Use Node and Python with NumPy.

```
python run.py pilot > pilot.jsonl
python study.py pilot pilot.jsonl
python run.py exact > exact.jsonl
python study.py exact exact.jsonl
python checks.py
python run.py holdout selection.json > holdout.jsonl
python study.py holdout holdout.jsonl
```
