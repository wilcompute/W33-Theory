# Winding energy, winding entropy, and a mobile confined string

These are controls on supplied simple-cubic hard spin-1 links, not a native W33 Maxwell derivation. Normalize W as the integer electric flux through one transverse section. A canonical isotropic Maxwell phase would have E(W)-E(0)=U W²/(2L)+o(1/L) at fixed W, and a common U with the electric spectral residue. This criterion distinguishes dynamical stiffness from counting flux configurations.

## Conventional Hamiltonian at L=2: full sectors

We separately enumerated each Gauss-law sector in (W,0,0) using meet in the middle; against it, the independent connected search certified the full nonfrozen count. The sectors W=0,1,2 have 146343,111264,50130 states; 16 isolated frozen states occur only at W=0, all with electric norm 24 and thus not energy minima for H=μΣE²−A at tested μ. Sparse diagonalization then gives:

| μ | E(W=1)−E(0) | E(W=2)−E(0) | ratio |
|---:|---:|---:|---:|
| .02 | .834737041 | 3.153464548 | 3.77779396 |
| .5 | .915365421 | 3.567447296 | 3.89729305 |
| 2 | 2.778219074 | 7.044628217 | 2.53566333 |
| 10 | 19.614912843 | 39.551387430 | 2.01639374 |
| 40 | 79.900247654 | 159.881814277 | 2.00101776 |

Largest sparse eigenpair residual below 7.2e−11 (numerical, not interval certification). At μ=.02 the independently measured W=1 and W=2 sectors give the Maxwell consistency products (S_T/q)(L ΔE/W²)=.45948 and .43396 versus c/4=.37385 using the previous L=2 visible line and covariance. No finite-size equality holds, and the q=π mode is not in the infrared. Near-four on the smallest box is not thermodynamic evidence; near two agrees with the cost of two electric strings at large μ. This exact computation tests the conventional rather than the near-RK family, and does not yield a growing-L extrapolation at μ=.02. Use a relative free-energy/energy estimator for that rather than subtraction of independently biased extensive energies.

## Bonus 1: entropic stiffness remains even when quantum stiffness is exactly zero

For the stochastic-matrix-form Hamiltonian H_RK=D−A (μ=0, unit moves), every nonempty Gauss/winding sector has a zero-energy uniform state on each connected component. This follows from graph-Laplacian row sums, even if one does not know component completeness. So W=0,1,2 all have **exactly equal** quantum ground energy for every size, whereas entropy over the *union* of winding sectors can have a Maxwell-like quadratic flux cost.

Run the uniform hard-current worm without rejecting windings. At a uniform random start choose one of six signed steps per proposal; reverse any closed excursion to see equal probability (a blocked attempt at the starting site is a self transition). Moves within the excursion update hard integer links, and rejected intermediate proposals are also paired at identical intermediate configurations under reversal. Every constrained circulation can be connected by conformally decomposing the difference into directed cycles, then applying those simple cycles consecutively without exceeding the cap. Gauss and plane-independent W are checked every 1000 worms. Three runs of 150,000 samples each at L=4,6,8,10,12 (non-independent samples inside runs) yield second moment <W²>/L near .90 at every L; at L=12 .8999–.9047, normalized fourth moment 3.0003–3.0035. This is consistent with an approximately Gaussian *entropic* distribution of variance proportional to L, at precisely zero *quantum* cost. Sampling does not prove Gaussianity or an asymptotic stiffness. For the latter distinction see [Hermele, Fisher and Balents](https://arxiv.org/abs/cond-mat/0305401) on quantum Coulomb and RK physics.

The [parallel SMA pass](../../PASS12785_ROUND.md) provides first-moment divided by equal-time weight. This is a variational **upper** bound on the lowest energy seen by the probe. A near-constant value cannot certify a positive lower gap (one may mix any small positive weight at tiny energy with a compensating high-energy component); a quadratic bound also does not locate a pole. The [parallel gauge dynamics report](../../TOE_20261203_GAUGE_DYNAMICS_BRIDGE.md) already correctly proves that any fixed-speed band contains at most O(q) absolute weight in the RK probe if the first moment is O(q²). The winding-ensemble result here gives a separate false-positive control.

## Bonus 2: a mobile confining string uses the same Catalan count as the native winding calculation

Fix L≥3 before μ→∞. The minimum electric norm in W=1 is L, realized by one straight positively oriented string. A neighboring transverse position can be reached within this minimum manifold only by translating all L occupied x links. Each step in an order-L route must therefore use one plaquette across one x slice, and the shortest routes are exactly all orderings of the single strip. A proper prefix subset S of moved slices consists of r(S) runs on the periodic string, each with two transverse endpoints. Its extra norm is 2r(S). The leading off-diagonal matrix element per neighboring position is

    −t_L = −μ^(1−L) binom(2L−2,L−1) / 2^(L−1).

No folded term connects two distinct strings earlier. Translation-invariant diagonal self-energies can appear at lower orders but do not affect the transverse Bloch splitting. Thus the leading transverse dispersion, after removing a scalar, is −2t_L(cos k_y+cos k_z); its bandwidth is not a photon, and the leading cost at fixed volume is still μL. With W=2 the exact minimal norm is 2L (two straight strings), and the strong-coupling energy ratio tends to 2. At second order an empty plaquette has two intermediates of extra norm 4; an isolated occupied edge replaces these by one of extra norm 2, leaving its diagonal coefficient unchanged. Two parallel adjacent occupied edges block both moves, leading to repulsion +L/(2μ) for neighboring rows compared with separated rows. For L≥3 no inter-row hop occurs at second order. The script checks the denominator count directly on four cubes. No uniform large-L claim is made.

Proof of the count: the cumulative reciprocal-prefix-run weight of a proper S is the product of Catalan numbers C_m for the runs of lengths m, by recursively deleting the last-added slice, which splits a run, and using the Catalan convolution on each run. The final addition closes the loop with no last denominator, giving L C_(L−1)=binom(2L−2,L−1). The [native rectangular Wilson-loop replay](../rectangular_winding_recoil_photon_window/native_rectangular_winding.md) has the same run enumeration but different energy scale and operator meaning. The transfer of a combinatorial count is not transfer of a dynamical phase.

Reproduce from this directory with `BASE=../spin1_spectra_live_regge_native_winding`, `g++ -O3 -std=c++17 "$BASE/spin1_exact.cpp" -o exact`, `g++ -O3 -std=c++17 -I"$BASE" winding_census.cpp -o census`, and `g++ -O3 -std=c++17 -I"$BASE" flux_hist.cpp -o flux`. Run `./census 0`, `./census 1`, `./census 2`, and `OPENBLAS_NUM_THREADS=2 python winding_exact.py ./exact`. To regenerate counts run `./flux L 150000 seed` with L above and seeds 71,673,7103. `python string_hop.py` verifies rational coefficients for L=3 through 12.
