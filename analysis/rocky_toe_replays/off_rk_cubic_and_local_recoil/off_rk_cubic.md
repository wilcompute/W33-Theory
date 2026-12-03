# Off-RK cubic quantum ice: suppression without confirmed photon scaling

Use the existing L³ two-state oriented link model at exact integer Gauss zero and zero winding. The local Hamiltonian is `H(v)=v D−A`, where A is the symmetric unit-rate elementary plaquette ring exchange and D counts active plaquettes. Reuse the existing size-independent link dimension; no oscillator, Maxwell term or continuous field is added. Write `δ=1−v`, so H(v)=H(1)−δD. The earlier fixed-link replay is linked in the root README. The RK-point graph Laplacian supplies an exact Markov generator for sampling, not an assumption that off-RK states are classical.

For `|u>=N_config^(-1/2) Σ_config |config>`, define projected equal-time weight
`Sβ(q)=<u| exp(-βH) |e_y(q)|² exp(-βH) |u>/<u|exp(-2β H)|u>`.
A Feynman–Kac identity on the finite configuration graph gives two independent RK jump histories of length β from the same uniform midpoint configuration, with joint scalar weight `exp(δ ∫(D−.78L³)dt)`, and with the measured modes on the midpoint. The .78 constant cancels between numerator and denominator. Average the six transverse axis/polarization choices using the true x,y,z coordinates. Report k=1,2 along each axis (k=2 used when L≥6); `s=2 sin(π/L)` is the k=1 discrete wavenumber. Run βs²=.5,1.5,3, including at fixed v=.99,.98,.96 and the RK control. Use log-offset accumulators and 20-block delete-one jackknife for the measured static observable. The worm is reversible on its sampled class; no thermodynamic mixing bound is claimed. The projection formula targets an equal-amplitude trial state's finite-β observable, not independently established β→∞ convergence.

For imaginary time t, use a left arm of β and a right arm of β+t, insert the arrow at the midpoint and at time t, and divide by the same path normalization. This is the exact finite-β expression `<u|e^-βH O† e^-tH O e^-βH|u>/<u|e^-(2β+t)H|u>` in expectation, not analytic continuation of classical trajectories. The dynamic data use one transverse component, with βs²=1.5 and ts²=.25,1. At finite β, the changing denominator with t matters. A two-time apparent decay from these numbers is not a ground-state pole. All samples have exact projected kinematics because every Markov hop flips an oriented plaquette.

## Independent validation and measured comparison

The L=2 case is separately enumerated with 880 exact gauge-allowed zero-winding configurations. Sparse matrix exponentiation on their entire configuration graph validates the finite-β normalization and both dynamical windows. At β=.375 and δ=.02 the exact dynamic C values at t=.0625 and .25 are 1.536688 and 1.165889; the two Monte Carlo means averaged over seeds are 1.548902 and 1.171692. Exact static S at δ=.02 and β=.75 is 1.684894; the two stochastic values are 1.668 and 1.657 with block errors ~.020 each. The latter small discrepancy should not be used to claim sub-block precision.

At fixed v=.98, βs²=3, averaged equally over two seeds:

| L | Sβ(k1) | Sβ(k1)/Sβ(k2), mean of per-seed ratios | simple linear photon ratio s1/s2 |
|---:|---:|---:|---:|
| 6 | 1.449 | 1.003 | 0.5774 |
| 8 | 1.378 | 0.948 | 0.5412 |
| 10 | 1.315 | 0.900 | 0.5257 |
| 12 | 1.168 | 0.803 | 0.5176 |

At L12 the two static estimates are 1.093, 1.243, compared to RK 1.392, 1.389. At v=.96 the corresponding weights fluctuate heavily across runs; the largest β has only about 11–22 effective weighted samples out of 3600 per seed. Do not fit an exponent from that regime. Weighted ESS is a weight-concentration diagnostic, not a count of independent samples. The robust statement is a suppression at v=.98, not a validated linear static law. The dynamic estimator at v=.98 gives apparent `−ln(C(t2)/C(t1))/(t2−t1)/s` .449, .337, .258, .213 on L=4,6,8,10; no plateau emerges in this projection window. Neither diagnostic excludes a smaller-residue line or a crossover at longer wavelengths.

## Bonus: an extrapolation and variance falsifier

If the unresolved oscillator really had the simple crossover form `ω²=c² s²+κ² s⁴`, then `(ω/s)²` would approach a positive intercept instead of staying proportional to s². Do not substitute an uncontrolled two-time finite-β decay for ω. Use the measured ESS and two projection times to reject misleading curves first; for example the nominally closer-to-linear small value at v=.92, L12 is carried by order-one effective trajectories. Fitting it would be an overlap artifact. A proper next step is a controlled projector run with explicit population/genealogy convergence and several t windows in large cubic boxes, calibrated against the exact L2 matrix. Compare [Benton, Sikora and Shannon's Green-function Monte Carlo benchmark](https://arxiv.org/abs/1204.1325); it is a distinct pyrochlore model, not evidence for this lattice.

Replay: compile `g++ -O3 -std=c++17 ice_fk.cpp -o ice_fk`, then `./ice_fk 12 3600 3345` (also seed 1977; L=2 uses 12000), or `./ice_fk 10 1800 3391 dyn` (also 2851; L=2 uses 12000). Static output columns: L, seed, β, δ, S1, block error, S2, ESS, S1/S2. Dynamic columns: L, seed, β, t, δ, C, block error, left-end equal-time moment, ESS. Compile `ice_exact.cpp` in the same directory and run `python fk_calibrate.py ./ice_exact` for the sparse-matrix comparison.

At L=12 and v=.98, Sβ(k1) averaged across seeds changes 1.337 → 1.245 → 1.168 across β=1.866,5.598,11.196. That explicitly flags the unresolved ground-state projection; ESS simultaneously falls from about 2,100 per seed to 123–216. A plateau in volume at one projection time or an apparent exponent from the deepest noisy point is not enough.
