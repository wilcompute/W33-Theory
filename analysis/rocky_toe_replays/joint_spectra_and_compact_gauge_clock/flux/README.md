# Doubled projection on the sign-free spin-1 flux control

This experiment concerns the cubic hard-spin control (H=.02sum E^2-A), not W33-native electrodynamics. The earlier endpoint sampler used only selected transfer depths, with (T=I-H/M), (M=3L^3), umbrella (lambda_w), and guide (g=exp(-alpha E^2)). Here we record all five quarter-depth anchors in complete regenerative cycles while doubling depth to 484/948 at L=4/5 (matched nominal projection span (n/(Mlambda_0)simeq1.44)). The physical gaps are estimated without taking the umbrella as the true transfer eigenvalue: with counts (C_{jw}) at adjacent depths, (widehat{ell}_w=lambda_w(C_{j+1,w}/C_{jw})^{1/(d_{j+1}-d_j)}) and (widehat{Delta}_w=M(widehat{ell}_0-widehat{ell}_w)). This is a secant projection proxy, not yet a sector ground-state gap. Nominal time is for comparing volumes, not an exact equality between powers and Euclidean evolution.

The approximate standard errors use complete-cycle outer products with all 15 reward coordinates, including covariance between windings and neighboring depth intervals. The designated regeneration atom is (n=0,w=0,mathrm{dir}=+) with canonical reset. Recorded cycle lengths tile from first to last post-burn hit. Nonlinear ratio error estimates are asymptotic and not simultaneous bounds. At L=2, a deterministic sparse transfer using the same source and guide gives final-window gaps 0.835661744 and 3.154367830; the stochastic estimates are 0.828741(19691) and 3.150627(19759), with similar agreement on the preceding windows.

Two disjoint-seed cohort checks use guide alpha .19 instead of .227, and a bent-start source. In the latter, from every straight source apply the plaquette at origin in the x-z plane (positive at w=0, negative at w>=1). The move preserves winding, and modifies the endpoint normalization by the actual starting electric energy (increase +4 at w=0, +2 otherwise). This changes excited-state overlaps but not the sector Hamiltonian. Independent deterministic bent-start replay at L2 also calibrates the altered sampler: final window exact .835106 and 3.152594, versus stochastic .814814 ± .020054 and 3.126261 ± .019822. The contrast (widehat{Delta}_2-4widehat{Delta}_1) probes a quadratic winding law, but nonrejection is not confirmation. Source sensitivity, uncertainty, and projection stability must all be checked before attempting a thermodynamic stiffness extrapolation.

## Findings

The second winding gap proxy descends through the last three matched quarters at both volumes:

| L | nominal time .36–.72 | .72–1.08 | 1.08–1.44 |
|---|---:|---:|---:|
| 4 | 1.8165 ± .0606 | 1.5016 ± .0680 | 1.3239 ± .0694 |
| 5 | 2.0849 ± .1595 | 1.6352 ± .1630 | 1.3347 ± .1759 |

The correlated first and second differences at L4 are −.3148 ± .0816 and −.1778 ± .0825; the older .36–.72 interval is not a plateau. An independent stretch cohort reaches nominal time 2.16: L4 W2 is 1.3405 ± .1034 and 1.3309 ± .1320 in successive late windows, compatible with the onset of a plateau, not a controlled asymptote. L5 W2 there is 1.4537 ± .1820 then 1.7798 ± .4112, while W1 varies .0394 ± .1945 to .9103 ± .4063; this deeper L5 run does not settle stabilization.

The bent L5 last-window W2 (1.2795 ± .2487) agrees with the straight control at present precision; W1 (.0215 ± .2715) is unresolved and differs from the straight value (.5121 ± .1295) by −.4906 ± .3008. The L5 .19-guide cohort produced no complete regeneration cycles in eight 950,000-step jobs (L4 produced 276). This is a negative sampling result, not a physics result. Main cohorts retained 7679 and 829 cycles at L4 and L5; stretch retained 3325 and 378. No reliable thermodynamic winding coefficient follows. A pilot learning a depth-only umbrella, frozen before an independent production run, could address the observed depth-return bottleneck without changing the fixed-depth target. That would still require tail-overlap tests, not just higher round-trip counts.

## Replay

Use Node 18+ and Python 3 with NumPy. In this directory, put the unmodified sampler source from `analysis/rocky_toe_replays/native_pencil_cofinal_refinement/flux/flux_block_replay.js` at commit `f1405a37161b433f5c1762d553893c4d4a8197c0` in `base.js`. Then run:

```sh
node exact_depth.js > exact.txt
python run.py l2 > l2.jsonl
node exact_depth.js bend > exact_bend.txt
python run.py bend_l2 > bend_l2.jsonl
python run.py main > main.jsonl
python run.py guide > guide.jsonl
python run.py bend > bend_init.jsonl
python run.py stretch > stretch.jsonl
python summarize.py l2.jsonl bend_l2.jsonl main.jsonl guide.jsonl bend_init.jsonl stretch.jsonl
```

Wall/CPU timing is machine dependent. Regeneration counts and cycle moments replay for fixed platform/seed. The reported gap proxies have no W33 interpretation absent a microscopic map.
