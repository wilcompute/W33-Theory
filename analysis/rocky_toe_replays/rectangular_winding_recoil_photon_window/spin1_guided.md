# Conventional spin-1 projector: calibration succeeds, large-cube lineages do not

This is a supplied simple-cubic gauge model, not a W33-native construction. We fix kinetic strength 1 and \(\mu=0.02\) in \(H=\mu \sum_\ell E_\ell^2-A\), with \(A\) the adjacency from allowed oriented four-link plaquette shifts on hard spin-1 links. Every shift conserves integer Gauss law and net winding. This is the **conventional** Hamiltonian, without the Rokhsar–Kivelson flippability diagonal. No t-step approximation to the single walker dynamics is used; the finite dt controls the population selection cadence, not the continuous-time transition law.

## Projector and check

For positive guide \(\psi_T=e^{-\alpha N_E}\), a move \(x\to y\) has rate \(A_{xy}\psi_T(y)/\psi_T(x)\), and an interval accrues log weight \(\int [r(X_s)-\mu N_E(X_s)-1.4V]ds\). The Feynman–Kac semigroup is a similarity transform of \(e^{-t(H+1.4V)}\). Five bins count exact rates for \(\Delta N_E\in\{-4,-2,0,2,4\}\); one event only changes local bins. Systematic resampling normalizes weights, and descendants count prior observations at a user-specified lag. As projection and lag grow at infinite population, diagonal observables approach the ground-state (not mixed) measure. Timing and equations follow [Casulleras and Boronat's forward-walking estimator](https://arxiv.org/abs/cond-mat/9501078). As a separate published physics control, [Shannon et al.](https://arxiv.org/abs/1105.4196) studied a Maxwell-like regime of another quantum ice Hamiltonian; that finding cannot be transferred here by analogy.

The exact diagonalization (146,327 states connected to the empty-current state, 2,472,288 adjacency nonzeros) gives \(E_0/V=-2.491196873\) for L=2 at the same coupling. Its transverse static covariance is 0.550454591 in both channels and zero cross covariance. At \(\alpha=.1\) the *exact mixed* value is instead 0.689530448 and the exact finite forward-lag values are 0.557040126 at lag .5, 0.550803500 at lag 1, and 0.550455744 at lag 2. These are calculated by matrix exponentiation against the exact ground vector. Three 2,500-walker runs with dt=.05 and lag 1.5 gave average ground energy estimates from -2.492224 to -2.490404 and lagged transverse variances 0.54005 to 0.54503. The residual low covariance relative to ED is not erased by formal exactness of the walker kernel; population/time correlation and finite-run uncertainty are real.

## Larger volumes

Basic runs: 700 walkers, length 6, burn 2, dt .1, \(\alpha=.10\), lag 1, three seeds.

| L | mean step ESS/N range | distinct ancestors at end, labeled at burn | transverse S(q1)/S(q2), by seed |
|---:|---:|---:|---:|
| 2 | .928–.931 | 88–93 | zero q2 by winding, not applicable |
| 4 | .590–.603 | 2–6 | .779, .518, .642 |
| 6 | .265–.276 | 1–2 | .534, 1.130, .932 |
| 8 | .117–.118 | 1 | 3.598, .875, .576 |

Covariances use the transverse y/z channels at momentum \(q_j=(2\pi j/L,0,0)\) and separately record their real cross covariance as a polarization symmetry control. Neighboring forward measurements share ancestry; ESS is instantaneous and not a statistical error bar. The 2,100-walker dt=.05 runs at L4 improved instantaneous ESS to .866–.868, but yielded 11–21 ancestors and ratios .570, .715, .698. The clean free-photon ratios are \(1/[2\cos(\pi/L)]\) (0.707, 0.577, 0.541 at L4,6,8), assuming the leading electric weight scales as \(\hat q\) and dominates. Individual matches are not a scaling test. Individually varying the population or the interval at L4 confirms that energy-only convergence checks hide much larger errors in covariance. The L6 smaller-dt controls also show how a good-looking ESS can coexist with genetic drift. These calculations neither establish nor rule out a Coulomb phase, or prove larger winding-sector component completeness. They do not provide a controlled two-polarization energy measurement at large L.

## Extra diagnostic: a better guide, not new dynamics

At L2, optimize the variational RMS local-energy spread from the exact sparse adjacency. Alpha .10 (guide above) yields sigma 3.27777 and squared overlap .76781; optimizing just \(N_E\) gives alpha .22702, sigma 2.43462 and overlap .87206. A small flippability-correlated guide \(\exp(-0.0598864 N_E+0.0901850 D)\) gives sigma 1.66358 and overlap .95158. Uniform has sigma 4.35302 and overlap .58689. This supports trying a better trial guide; it is **not** proof that these L2 coefficients extrapolate or that the L6/8 mode is Maxwell. The stronger alpha-only guide was transferred without refitting to the L4/6/8 pilots (1,400 walkers, dt=.05, two seeds each). At L4, ESS/N=.942 and 39–46 ancestors give inferred S1/S2=.694 and .725. At L6, ESS/N=.817 conceals 2–5 ancestors and ratios .477, .586; at L8, ESS/N=.630–.641 conceals only 1–2 ancestors and ratios .681, 1.289. This directly shows why instantaneous ESS and apparent L4 agreement are insufficient. In the untuned L8 pilot the energy was approximately −2.18/site, versus −2.23/site in the tuned pilot, another explicit nonconvergence signal (several control settings changed together).

## Reproduction

Take `spin1_qlm.cpp` and `spin1_exact.cpp` from sibling directory `spin1_spectra_live_regge_native_winding` at commit 3ad5d3aa0812a32e114f5831581f13d6d4446577 and place beside these sources. Use:

```sh
g++ -O3 spin1_guided.cpp -o guided
g++ -O3 spin1_exact.cpp -o exact
OPENBLAS_NUM_THREADS=1 python spin1_guided_exact.py ./exact
OPENBLAS_NUM_THREADS=1 python spin1_guide_variance.py ./exact
./guided 6 700 6 2 .1 .02 .1 703 10
```

Arguments are L, number of walkers, total time, burn time, resampling interval, mu, alpha, nonzero RNG seed, forward lag in steps. Columns in each of mixed, half-lag, and forward blocks are S1_y, S1_z, S2_y, S2_z, real cross S1_yz, and electric occupation per site. L2 q2 lies at zero momentum. No random terminal data is used.

