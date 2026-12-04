# Direct martingale control of sector log ratios

Test a control variate on projected spin-one flux-sector ratios, before changing projection time. Use the same lifted stride-16 anchor kernel at L=4 and L=5, the same fixed-depth target, sector umbrellas, and exact root atom (tag zero, depth zero, forward direction). No ground-state energy fit.

For an attempted sector change from a to b with current plaquette word fixed, the existing sampler computes a Metropolis probability p (zero for invalid new words). Let A be the zero-or-one acceptance. Then (A−p)(e_b−e_a) has conditional mean zero given the current state and proposal. Its coordinates sum to zero. Accumulate its two independent sector components within each of two predictable depth windows: the endpoint and the high interior (at least half depth, excluding endpoint). No extra candidate-word replay is needed. Each completed root excursion carries ordinary endpoint rewards and four control totals. Optional stopping gives zero expectation for cycle totals: in this finite irreducible lifted chain the expected root return time is finite, and these increments are bounded. Incomplete cycles are discarded. This certifies the control mean, not exact finite-sample unbiasedness of the logarithmic ratio.

For each of the two log ratios, linearize it against cycle rewards using the pooled ratio influence. The pilot fits the four-vector control coefficient using ridge equal to 10% of the diagonal control covariance and an additional factor 1/2 shrinkage. Freeze that coefficient before holdout. Subtract its dot product with the measured mean control vector from the log ratio, and evaluate the residual variance using the full centered cycle covariance. Controls cannot change the trajectory: the extra computation is deterministic and uses no new random bits. The held-out run explicitly checks agreement between the ordinary and instrumented ratio and raw variance from identical random seeds. It also measures each process CPU cost separately. Bootstraps resample entire matched seed histories and are sensitivity diagnostics rather than rigorous interval estimates.

Training: six seeds at 220,000 sweeps per volume. Holdout: eight disjoint seeds at 400,000 sweeps per volume and instrumentation mode. The archived JSONL files contain sufficient first and second cycle moments, not raw simulation paths.

Replay from this directory with Node and Python/NumPy:

    OPENBLAS_NUM_THREADS=1 python run.py ../../native_pencil_cofinal_refinement/flux/flux_block_replay.js > summary.txt
    OPENBLAS_NUM_THREADS=1 python run.py

The first command replaces the archived records; the second only reanalyzes them. CPU results are machine dependent.

## Result

On the locked holdout the raw-to-corrected variance factors were 1.00479 and 1.00293 at L=4, and .99898 and 1.00082 at L=5, for winding sectors 1 and 2, respectively. With measured process costs, the estimated precision-per-CPU factors were .9769/.9751 and .9990/1.0080. Changes in on/off CPU at L=5 are on the scale of timing variation. The corrected projected logs moved by less than 0.005 in all cases; these are not new ground-state energies or infinite-volume stiffness.

Even deliberately fitting on the held-out covariance (optimistic in-sample diagnostic, not a deployable estimate) gives variance factors only 1.00958/1.00615 and 1.00618/1.00551. That strongly limits the usefulness of this *particular* four-channel control on these histories. It doesn't rule out extra information from alternative tags' conditional weights or from depth-motion innovations. The best next sampler choice is not to accumulate these acceptance residuals just to save CPU on the present two sector ratios.
