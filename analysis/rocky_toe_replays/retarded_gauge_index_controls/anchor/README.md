# Select transfer-depth anchors by independent sector precision

This is an exact-target sampling comparison for the same sign-free spin-one control and projected transfer ratios as the previous papers. It changes neither the Hamiltonian nor its guide, sector umbrellas, tag kernel, or end projection. Ten candidate schedules are tested at L=4 and L=5. Uniform spacing caps 8, 16, 24 and 32 use the original grid construction. Six alternatives divide the projection range into quarters, keep all five boundary anchors, and subdivide each quarter uniformly with maximum step lengths (8,8,24,24), (24,24,8,8), (24,8,8,24), (8,24,24,8), (12,12,12,12), and (20,20,20,20), labeled anchor101 through anchor106. The neighboring-anchor proposals remain inverse along the opposite lifted direction. Hence these restricted-depth chains all have the same sector/path law conditional on the shared endpoint depth, even if their unrestricted depth distributions differ.

The designated root atom is sector zero, depth zero, forward direction. We reset the Fenwick cache there and retain complete returns only. Each cycle contributes the three sector visit counts at the common endpoint. The endpoint log ratio delta-method variance uses the full three-way cycle reward covariance, rather than independent count errors. We multiply this asymptotic variance estimate by process CPU seconds, and choose a schedule separately for each L minimizing the geometric mean of the two sector variance-cost products. Both log ratios are reported without selecting by their values. The pilot uses four seeds of 140,000 sweeps per schedule. The held-out run uses eight disjoint seeds of 400,000 sweeps per retained schedule (winner, original anchor16 and anchor64, deduplicated). Bootstrap ranges resample whole seed records with their costs and are sensitivity summaries, not formal finite-sample confidence intervals. In particular this optimization is among stated schedules only; it does not show that the winner is globally optimal or improve the bulk-stiffness error bar directly.

Replay with Node/Python 3, starting in this directory:

```sh
python tune.py pilot ../../native_pencil_cofinal_refinement/flux/flux_block_replay.js ../../infrared_observable_crosschecks/regen/regen_flux.js 4 > pilot.txt
python tune.py test ../../native_pencil_cofinal_refinement/flux/flux_block_replay.js ../../infrared_observable_crosschecks/regen/regen_flux.js 4 > summary.txt
python tune.py
```

The first two commands replace the committed JSONL records with fresh CPU timings. The last command reanalyzes existing records without running a simulator. The original benchmark timed process CPU, and this replay uses the same units. Absolute CPU and relative performance can vary by machine; comparing independent held-out jobs matters because the pilot itself optimizes noisy cost estimates.

## Validation and results

The original anchor16 sampler and the updated wrapper give identical non-timing output, including every full cycle reward, in an L=2, 10,000-update check with seed 117. All simulation records additionally check that full cycle lengths tile the span from the first to last observed root. Logs contain counts and complete-cycle first/second moments, enough to regenerate the efficiency comparison; they do not contain every path.

At L=4 the pilot winner is anchor101, which concentrates fine steps in the first half. On the eight unseen seeds it improves endpoint precision per CPU by 1.175× and 1.094× relative to anchor16 for the first and second winding sectors, respectively. Paired-seed sensitivity ranges are [1.045,1.332] and [1.028,1.162]. However, its observed round trips per CPU are slightly *lower* (561 versus 571). Thus optimizing the trip counter would have pointed in the wrong direction even between these two very similar schedules.

At L=5 the pilot winner is uniform anchor24. On unseen seeds it gives 0.876× and 1.005× the precision per CPU of anchor16, with sensitivity ranges [0.704,1.106] and [0.876,1.230]. Its trip rate is higher (59.7 versus 54.2 per CPU-second), but the measured precision gains do not generalize. The L4 fitted schedule is supported only within the tested model, source/guide and endpoint; the L5 result argues for retaining stride16 as a conservative default, not extrapolating the L4 schedule. Phase-space or control-variate changes should be compared on genuinely held-out seeds at the projection depth of the physical estimate.
