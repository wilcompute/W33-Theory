# Fresh-chain photon spectral calibration

The [archived five-probe joint fit](../../joint_spectra_and_compact_gauge_clock/photon/README.md)
could match every individual error corridor with entirely out-of-band weight.
Here we tested two frozen prior models and the spectral classes on **24 new chains**
of the same supplied L6 hard-spin-1 Hamiltonian. At each projection tail (4.4 and
5.6 in the same units), we used 12 separately seeded chains, 500 warm-up sweeps,
1,980 measured draws, 12 archived 165-draw blocks per chain, and six cold/six hot
starts. Both projection series keep the same five probes, four lags and complete
cross-correlations. The unchanged public C++ source takes the new parameters
on its command line. Do not combine these chains with Pass 12795/12796.

## Data that changed the conclusion

The *frozen* single-frequency table and the *frozen* broad-gap table predict 0
and 1, by construction, on one archive-trained scalar contrast. The new
approximate 95% chain-based t intervals are [0.1332,0.4621] at tail 4.4 and
[0.2316,0.5444] at tail 5.6. Thus the exact archived tables are both too far out,
but it does not follow that a whole class was rejected.

There is a stronger model-independent test of spectral weight. At the
earliest lag let D = BB - (a+b) EB + ab EE. Because the measured bare magnetic
operator has B = v E at each spectral speed, D is the positive electric
measure integrated against (v-a)(v-b). If the electric measure has no weight
in [a,b], D must be nonnegative. More generally, for first-lag electric
weight fraction f in [a,b],

    D + [(b-a)^2/4] f EE >= 0.

This yields a lower confidence bound by inverting a one-sided chain-level
t interval on that single linear contrast, retaining covariance even when
combining highly correlated EE, EB and BB measurements. We checked both
bands at both tails, with four-test Bonferroni correction. In the longer
tail, D for [1.10,1.70] is -0.0070280 +/- 0.0020170 chain SE, unadjusted
one-sided p=0.002554. Approximate family-adjusted lower bound:
**24.59% of the electric spectral weight at the earliest measured lag
lies in [1.10,1.70]**. At tail 4.4 it is zero. For the narrower target
[1.15,1.65], the adjusted lower bound remains zero even at the longer
tail. The earlier exact one-common-line family screen also did not reject
in either fresh series. No line width, pole existence, or continuum limit
is inferred.

The units of speed are omega/q. These statements refer only to the
positive stationary spectral model of the controlled system. The early-vs-late
within-chain diagnostic shifted by -0.3104 on the frozen contrast at tail 4.4
(paired approximate 95% interval [-0.5880,-0.0327]), and by -0.1472 at 5.6
([-0.4401,0.1458]). Chain equilibration is not certified. Running at a
longer projection and retaining starts are controls, not rigorous bounds on
systematic errors. The quoted significance uses approximate t sampling of
whole-chain means, not 288 independent blocks or a proven coverage claim.

After adding both support-localizer directions, a **shared matrix fit across
both projections** admits a continuous all-in-[1.15,1.65] witness (70.35%
of the maximum simultaneous corridor) and a v=1.4 pole plus continuum witness
(50.31%; the pole has 98.42% of its earliest-lag electric weight). It even
admits a no-atom continuous witness with no weight in the narrower target,
using bands just beyond both endpoints (99.63% of the simultaneous corridor).
The shared v=1.3654 line with refitted matrix amplitudes also fits (72.90%).
These are explicit compatible models, not confidence intervals on parameters
or model likelihoods. The compatibility of line-shaped and continuous models
is why the broad-band result does not resolve a pole.

See [method.md](method.md) for construction and denominator details.

## Replay

The raw directory contains the whole independent chains as 12 ordered
60-entry blocks per seed, with model and run parameters in each header.
To reproduce the analysis from this directory:

    prior=../../forward_link_clock_and_scale/loop
    archived=../../joint_spectra_and_compact_gauge_clock/photon/witnesses.json
    python holdout.py "$prior" "$archived" .
    python verify_continuous.py "$prior" "$archived" . witnesses.json

To rerun the simulations into a separate directory, use
`bash run.sh ../.. simulation`; substitute `simulation` for the data location
in the commands above. To regenerate witness factors using SciPy,
`python continuous.py "$prior" "$archived" .` prints the new JSON last.
