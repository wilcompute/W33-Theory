# Whole-time plaquette heat bath moves the spin-1 photon test to larger cubes

The conventional supplied cubic Hamiltonian is H = 0.02 sum E_l² − A (fixed zero integer Gauss law and winding, kinetic plaquette exchange amplitude 1). The new path sampler does not use branching, reptation, path-end pulling, or replica exchange. It resamples one plaquette's entire imaginary-time circulation while keeping all marked events of other plaquettes fixed. All observables below come from this supplied model, not from emergent W33 geometry or a claimed native update law.

## Exact augmented conditional

In the sign-free continuous-time expansion, a trajectory in the link electric basis has weight

  exp(−alpha*(N_E(0)+N_E(T)) − mu*integral N_E(t) dt)

times unit densities for its valid marked plaquette jumps (mu=.02). Marks retain the geometrical plaquette and orientation. Choose one plaquette p, hold the event streams of every other p fixed, and augment the current p event times by an independent rate-2 Poisson process of null marks. The joint density of label assignments on this union is constant per real jump and 2 per null mark (the exp(−2T) factor is common). The only other factors are the cap constraints, integrated electric potential on p's four links and their endpoint weights. Therefore an exact finite transfer calculation resamples all these p marks and the initial p offset conditional on the rest: weight 2 means no jump, unit weight means +1 or −1 jump, and incompatible cap assignments receive zero weight. Non-p marks overlapping p preserve the p-offset state and impose the updated cap. The integrated action is diagonal over every event-free interval. A forward filter normalizes each message, then backward sampling redraws the full trajectory. The offset is recorded relative to the *old trajectory at each time*, so it lies in −2…2 throughout, with at most three allowed values at a given time. This avoids wrongly imposing a fixed cap on the number of cumulative jumps. Old real marks simply enter the union alongside new null marks; no bias or acceptance factor is introduced by forgetting labels. After drawing new labels, discard the auxiliary marks.

Each step is an auxiliary-variable Gibbs transition for the same quantum path measure. Caps and Gauss/winding constraints are preserved; full event-stream replays test them periodically. The heat bath can in principle remove the globally earliest event (move the starting configuration to just after it while leaving its suffix intact), and iterate; active constant paths communicate by the available plaquette moves. This is a support statement within a plaquette-connected sector, not a quantitative mixing proof. Zero-winding component completeness at large L is not assumed. For the parent technique in a different setting see [Rao and Teh, JMLR 2013](https://www.jmlr.org/papers/v14/rao13a.html); here the transfer is for a weighted quantum coordinate whose feasible states change at externally fixed overlapping marks.

## Observable and uncertainty

Full path samples provide the two transverse modes at each of three axial momenta of magnitude q=2sin(pi/L). We measure G_j collaboratively on each path using (C((2s+jh)/q)−2C((3s+jh)/q)+C((4s+jh)/q))/q, with s=.3, h=.5, j=0,1,2. Correlations use symmetric times about each selected center. The longer runs use seven centers with offsets {−.9,−.6,−.3,0,.3,.6,.9}/q; nearby centers on the same path are **not independent samples**. Each independent chain is batched in contiguous draw blocks; error bars use the larger of the nominal 95% between-chain t half-width and the pooled blocked estimate. These bars are not interval-certified and do not include residual finite-projection error. The spectrum bound uses M=m1/q² from the marked-jump count over a common central interval divided by 6 L³ times its length. The factor 6 averages six axis/polarization channels: every real plaquette transition contributes to two channels, and the double commutator contributes the other factor 1/2. The raw matrix off-diagonal and the smallest eigenvalue of the moment block are retained rather than coned onto the expected PSD region.

## Results

Four independently initialized hot/cold chains per size through L6, then six independent chains at L8, for the main seven-center suite (16,000/6,000/3,200/2,600 draws per chain at L2/4/6/8):

| L | S(q)/q | G0 | G1 | G2 | Broad [.3,4] normalized lower-bound statistic |
|---:|---:|---:|---:|---:|---:|
| 2 | .27564 | .014488 ± .001126 | .007017 ± .000634 | .003433 ± .000647 | .3510 ± .0678 |
| 4 | .27005 | .013606 ± .000995 | .006977 ± .000680 | .004048 ± .000924 | .3512 ± .0584 |
| 6 | .26478 | .013496 ± .001431 | .006938 ± .001620 | .003120 ± .002021 | .3457 ± .0861 |
| 8 | .26202 | .013069 ± .000801 | .006635 ± .001473 | .003383 ± .001031 | .3201 ± .0487 |

Exact sparse transfer at L2 and the central T=3.5 path gives G=(.0146533944,.0068783466,.0032461533), S=.5504623, common filtered mean speed 1.512587 and variance .00118997. The outermost time center at shifted t=.45 changes those exact moments by only (−2.65e−8,+7.03e−9,+2.22e−8). Thus all three sampled mean moments overlap their exact L2 benchmarks, and averaging time centers does not substantially change the exact small-cube target. Nevertheless, at L2/L6 the *sampled* raw moment-block eigenvalue is slightly negative. L6's nominal scalar variance is negative, and the jackknife error is much larger than the narrow-concentration target. We do not claim a controlled common speed or a sharp pole.

For L6 specifically, about 15.2% of individual plaquette heat baths change the central offset, 22.5% change the initial offset, and 5.1% change both boundaries even in the pilot. Hot/cold chains agree far better in static covariance and marked-jump moments than the preceding reptation paths with rare full excursions. L6 M=.377651±.000816 and S=.264781±.002852 in the main runs. There are no descendant or replica trace identities to preserve: these are independent Monte Carlo chains. Increasing total projection T from 7 to 8.2 at L6 gives S/q=.263187±.00536, M=.377727±.00292 and broad statistic .30882±.12505. Two short L8 exploratory chains mixed locally but violated the spectral cap in their mean F. Six longer production chains agree much better; T≈9.146, S=.200542±.004227 and M=.377406±.000509. Their raw moment block is still mildly negative (−.000277); scalar z variance .001102±.137 is unresolved. Positive broad-window statistics and near-constant S/q support finite-speed weight on the four tested sizes, but do not by themselves rule out a multi-particle continuum, certify asymptotic scaling, establish common speed/direction, or solve the TOE.

## Reproduce

Copy spin1_qlm.cpp from the prior spin1_spectra_live_regge_native_winding packet at 3ad5d3aa0812a32e114f5831581f13d6d4446577. No private inputs are needed. Build `g++ -O3 -std=c++17 worldsheet.cpp -o worldsheet`. Arguments are L, warm sweeps, draws, sweep stride, blocks, scaled minimum tail (before time-centering), alpha, and seed. A sweep randomly orders all 3L³ plaquettes. Omit WORLD_CENTERS for the single-center versions. For example:

    WORLD_CENTERS=1 ./worldsheet 6 500 3200 1 20 2.4 .22701767 101
    WORLD_CENTERS=1 ./worldsheet 8 500 2600 1 20 2.4 .22701767 101
    OPENBLAS_NUM_THREADS=1 python summarize_worldsheet.py 'centers_L2_*.txt' 'centers_L4_*.txt' 'centers_L6_*.txt' 'production_L8_*.txt'
    OPENBLAS_NUM_THREADS=1 python worldsheet_ed.py /path/to/spin1_exact_executable

Each raw header gives all settings needed to rerun it (the even seeds have gauge-valid hot starts, the odd seeds have cold starts). The scaled minimum tail is reconstructed from Tq=4s+2h+2tail. Raw blocks store G0, G1, G2 each as six-channel directional-average yy,zz,yz components, then static S, three C lags for G0, M, jump density, endpoint occupation, and a single unsymmetrized covariance. See prior moment_concentration.md for the window inequality and assumptions.


Independent [finite-window countermodels](sharper_spectral_band.md#the-l6-and-l8-data-do-not-force-a-narrow-line) explain why the measured marginal errors do not yet force a narrow line.
