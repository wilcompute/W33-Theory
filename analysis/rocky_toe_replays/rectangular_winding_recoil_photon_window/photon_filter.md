# An imaginary-time finite-speed window, without analytic continuation

At fixed nonzero lattice momentum magnitude q (use the norm of the lattice derivative), take a matrix of ground-state connected correlators C(t)=∫exp(−tω) dS(ω) for real transverse probes, with positive semidefinite matrix-valued spectral measure dS. Set x=ω/q, dν=x dS/q, and M=∫dν=m1/q². A bounded M follows from the spin-1 plaquette double commutator in the previous packet. No assumption about total static spectral weight is needed.

For s>0 measure the following combination at Euclidean times proportional to the wavelength:

    F_s = [C(2s/q) − 2 C(3s/q) + C(4s/q)] / q
        = ∫ b_s(x) dν(x)
    b_s(x) = (e^(−s x) − e^(−2s x))² / x.

The estimator is a Gram matrix of differences of Euclidean-evolved vectors, hence positive. Its kernel also kills exactly zero frequency. Outside a finite candidate speed window [a,b], let B_out be the maximum of b_s on the two tails; let B_in be its maximum in the window. Positivity gives an operator lower bound

    ν([a,b]) ⪰ (F_s − B_out M) / B_in.

If B_in>B_out, subtract the outside budget using ∫outside dν=M−ν([a,b]); this sharpens the denominator to B_in−B_out. The right-hand matrix need not be positive. If it has two positive eigenvalues on the transverse subspace, the window has rank-two spectral weight at this momentum. Also S([a q,b q]) ⪰ (q/b)ν([a,b]); a persistent lower bound proves order-q or larger *window* weight. This detects weight at ω proportional to q, not a sharp pole, dispersion isotropy, or Maxwell universality. A multi-particle continuum at finite x can pass; measure more windows/times and demonstrate concentration around a common slope. In Monte Carlo the inequality needs covariant error bars (and a ground-state projection check), not separately rounded positive eigenvalues.

For a pure z=2 contribution with bounded m1/q², b_s(x)=O(x) at small x, so its F_s falls as O(q), even when S(0) tends to a nonzero constant. A fixed-gap contribution falls exponentially. More generally, x≤a contributes at most s² a M and x≥b at most exp(−2sb)M/b. A finite-speed line with residue proportional to q can survive both suppressions. A z=2 branch can coexist with a finite-speed signal; don't use this test to exclude coexistence.

## Reproducible checks

* Equal-first-moment synthetic controls give F_s≈.0355920 for a two-channel v=1.5 line at s=.3 while z=2 drops .008226→.0005593 and the gap control .0002238→1.27e−44 over q=.1→.00625.
* Exact finite-volume sparse matrices built from the 146,327-state active zero-winding component at L=2 (q=2) give two lower eigenvalues both .36317091 for ν([.3,4]) at conventional spin-1 μ=.02, δ=1. The narrower [.6,3.25] window still passes at .25245856 each; [.9,2.2] is inconclusive with the chosen s. At near-RK δ=0, the broad window passes at .23599370 each. L=2 gives a useful calibration but no evidence by itself for thermodynamic propagation.
* Reproduce with `g++ -O3 -std=c++17 ../spin1_spectra_live_regge_native_winding/spin1_exact.cpp -o /tmp/spin1-window-exact` from this directory, then `OPENBLAS_NUM_THREADS=2 python photon_filter.py --ed /tmp/spin1-window-exact`.

## Parallel commit cross-check

[Pass 12784](https://github.com/wilcompute/W33-Theory/blob/66a8f2d0b32432ed90503b65b53cad840854810a/analysis/PASS12784_ROUND.md) sampled equal-time, fixed-winding loop-gas correlations. Its transverse structure factor near K=1 is essentially L-independent, consistent with a classical Coulomb-correlated regime. If that constant behavior persists and m1≤C q², then for every fixed a>0, spectral weight above a q is at most C q/a, so the constant static signal must come predominantly from still softer frequencies. A separate order-q finite-speed contribution remains possible. It did not measure quantum frequencies or flux-sector energies, and it explicitly does not claim a linear photon at the stochastic-matrix point. The test here pinpoints what a dynamics measurement would need to add. Matching cold/hot ensembles is a useful sampling check, not by itself proof of a continuous transition. For a constructive comparison use [Hermele, Fisher & Balents](https://arxiv.org/abs/cond-mat/0305401), where the Coulomb phase and the linear collective photon are distinguished from the special solvable point.

## Independent Maxwell cross-check: a three-observable identity

With the electric probe normalized to the *same quantized winding charge* as the flux sector, one isotropic canonical Maxwell effective Hamiltonian is H=(U/2)∫E²+(K/2)∫B². Its plane wave oscillator has c=√(UK) and S_T(q)/q→c/(2U) per transverse channel. One unit of electric winding through a cubic face fixes the uniform field to 1/L², so L[E(W=1)−E(0)]→U/2. The product must tend to c/4. More generally the flux cost has W² and the product should not change when using W=2 and dividing by four. This gives a no-extra-fit cross-check between a dynamical slope, a static residue, and a distinct topological-sector energy. The claim requires the stated Maxwell normalization and IR isotropy; a differently normalized electric probe must first be matched to the flux operator. Neither the previous L=2 flux costs nor the classical fixed-sector loop gas establish this limit.
