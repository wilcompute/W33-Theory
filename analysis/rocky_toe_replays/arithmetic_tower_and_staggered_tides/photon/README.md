# Longer-warmup narrow-band replication and real-time pulse design

This is the same supplied compact L6 hard-spin-1 control as the
[previous two-projection pass](../../interacting_clock_and_causal_tides/photon/README.md),
not an emergent W33 photon calculation. The main question is narrower than
the earlier broad-band screen: does the estimate on [1.15,1.65] replicate in
fresh chains after 1,650 rather than 500 warm-up sweeps? The single primary
contrast and tail length were chosen before opening these data; see
[the fixed plan](plan.md). Both the sample and statistical scope differ
from the prior adjusted four-screen survey.

For a stationary positive spectral model, the bare magnetic row satisfies
B=v E at each v=omega/q. At earliest measured lag, write

    D = BB - (a+b) EB + ab EE.

This is the electric spectral mass integrated against (v-a)(v-b). If f is
the EE-normalized mass fraction in [a,b], positivity implies
D + ((b-a)^2/4) f EE >= 0. Inverting the one-sided t bound on the combined
chain statistic keeps its covariance, yielding a conditional lower
weight bound. It does not require a spectral ansatz, but the t calibration
assumes approximately normal independent, equilibrated chain means.
Finite projection errors are not certified. Band weight at a finite L and
q is not line width, a resolved pole, or a continuum-limit measurement.

## Result

The 12 new chains gave D = -0.00604824 +/- 0.00246371 chain SE on the
fixed narrow-band test. The one-sided t p value is 0.01598, and the upper
95% bound is -0.00162371. Inverting the same t contrast gives a conditional
lower bound of **31.27% of the first-lag electric spectral weight in
[1.15,1.65]**. This is a confirmatory narrow-band statistic on this new
ensemble; it does not retroactively change the older adjusted zero lower
bound. It is not a bound on the unfiltered total residue of a pole.

The first/second half paired difference was -0.00156 (95% t interval
[-0.01172,0.00860]); the new versus older D comparison gave Welch p=.703.
Neither is an equilibration certificate. Leaving out any one chain gives
a positive lower bound (minimum 11.04%, maximum 75.25%, descriptive);
the sign-only zero-median diagnostic did not clear 5% (p=.073).
A positive systematic D correction of 0.001624 would erase the nominal
exclusion, so comparing independent projection tails and wider
equilibration sweeps is still important.

The separate [resonant-pulse design](pulse.md) asks how to distinguish
previously compatible spectra by measuring something different. A
rectangular envelope at qT=128 has predicted normalized returns
0.000663, 0.207186, and 0.984241 for the outside-target continuum, inside-band
continuum, and pole-plus-continuum comparisons respectively. This is
calculated for existing witness spectra rather than measured on a live or
simulated real-time prepared state.

## Replay

    prior=../../interacting_clock_and_causal_tides/photon
    python narrow.py raw --earlier "$prior/raw56"
    python pulse_design.py "$prior/witnesses.json"

The raw logs preserve all 60 observables in every ordered block.
`bash run.sh ../.. simulation` recompiles the unchanged public simulator and
regenerates them into a separate directory. The chain logs are the entire
new deterministic seed panel, not a selected subset.
