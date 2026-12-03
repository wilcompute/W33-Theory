# A genuine spin-1 qutrit gauge model: spectral doublet, no bulk photon established

## Local Hilbert space and Hamiltonian

On a periodic cubic lattice put E∈{−1,0,1} on each oriented link, with U=S⁺/√2 a **hard** raising operator of unit matrix element when a raise is possible. No wrapping occurs. On each vertex impose integer divergence zero, and fix all three torus windings to zero unless probing a distinct sector. A signed product R_p of raises/lowers around a plaquette commutes with the full integer Gauss law; so does its adjoint. Let A be the plaquette exchange adjacency, D the number of *oriented* allowed ring shifts, and N_E=ΣE_e². We tested
`H(μ,δ)=(1−δ)D−A+μ N_E`.
At μ=δ=0 this is the RK graph Laplacian. The μ perturbation is a native electric term, not an oscillator. The δ perturbation changes the diagonal plaquette potential. Neither coupling is inferred from the code.

The worm proposes oriented integer current paths by selecting uniformly among the six directions, treating forbidden saturation steps as self-transitions (a blocked first move is null). Reversal of a closed accepted history has the same product probability. Reject any nonzero winding history by undoing its moves. That gives reversible uniform equilibrium sampling on the reached class; no large-L mixing theorem is claimed. At L=2 the independent meet-in-the-middle full sector census establishes **146,343** integer-Gauss zero-winding states, only 16 frozen, and a separate breadth-first search from all E=0 visits **all 146,327 nonfrozen states**. The projected Monte Carlo trial state is the equal-amplitude state over the worm-reached class, which can include other components; the exact matrix calibration uses the active component. The 16 frozen states produce a minute finite-L mismatch, kept separate from sampling error.

## Controlled finite-time projector and two-polarization results

Since −H(0,0) generates the RK Markov ring process, use continuous-time Gillespie paths and the exact finite-graph Feynman–Kac factors
`exp(∫ [δD−μ N_E] dt)`.
Left and right histories start from a common midpoint. For a two-time arrow matrix, insert the two electric probes at the midpoint and time t on the right branch, evolve the right path through t+β and the left through β, and normalize by the same weighted paths without insertions. This estimates a finite-β Euclidean matrix, not a real-time pole. q is axial and s=2 sin(π/L); both local arrow components E_y and E_z are measured at that q, plus k2 for static comparison. At exact cubic symmetry a reflection makes the transverse off-diagonal zero; axis exchange equates diagonal correlations. Those identities alone cannot prove a pole.

Independent L=2 sparse-matrix tests on the full active component (2,472,288 nonzero exchange entries):
- At μ=.02 and δ=0 the first resolved arrow line in each transverse channel is at energy **1.2412502**, weight **.907438**; Ritz residual ≤8.27e−5. The two probe spectra agree and their cross covariance is below 10^−9 (analytically zero by symmetry). No blanket claim about arbitrarily dark lower lines. The RK counterpart first line is **1.2145430**, weight **.907185**.
- At the dynamic Monte Carlo half-projection β=.375, the exact two diagonal entries at μ=.02 are .91951715 at t=.0625 and .71325998 at t=.25. Stochastic averages of the two directions and seeds give .91468 and .71187. Block errors and the negligible active-vs-full mismatch are in the saved table.

Cubes L=4,6,8,10,12 used fixed link dimension. For μ=.02, δ=0 the apparent rate `-log(C(t2)/C(t1))/(t2-t1)/s` on L=4,6,8,10 is about **.461,.336,.273,.191**, not a plateau; βs²=1.5 and t₁s²=.25, t₂s²=1. That is a finite-projection two-time rate, not a pole position. At L10 and βs²=3 static S(k1)/S(k2) is roughly **1.01** versus **.526** for a linear photon-dominated probe. At L12 the stronger off-RK or deeper projections have noticeable between-seed variation and very low weighted effective sample size (e.g. 9 and 84 of 2,200 at μ=.02), so do not fit a linear law using those values.

The first-moment tensor is separately exact:
`M1_ij(q)=(f_A/2)(|s|²δ_ij−s_i s_j)`,
with the expected oriented exchange per plaquette f_A in a cubic symmetric ground state. Each plaquette makes a rank-one contribution, the squared change of its signed E mode, and D and N_E drop out of the double commutator. The bound f_A≤√2 follows blockwise from a hard path with at most three electric positions per plaquette, where the maximum adjacency eigenvalue is √2. Therefore a linear line's arrow weight is at most O(|s|). The large-box finite-β estimator does not show that a line saturates this weight or excludes a subleading pole. A large-box, ground-state projected scaling collapse in both polarizations remains necessary. [Banerjee–Huffman–Rammelmüller](https://arxiv.org/abs/2201.07171) is a primary thin-tube comparator, not evidence for the tested bulk model.

## Extra independent static-sector controls

The L2 winding test enumerates active components W=0,1,2 containing straight line seeds; the corresponding sizes are 146327, 111264 and 50130. At μ=.02 the excess energies relative to W=0 are about **.000377690** and **.010441608**, not in a 1:4 ratio. Exact RK derivatives of those energies are the difference of the rational averages of N_E (and the connected Laplacian ground state is uniform). These size-two stiffness values cannot distinguish a Maxwell phase from strong finite-volume effects.

Also seed an open +1 string, placing equal and opposite **external** charges. Each RK exchange preserves the two source Gauss charges exactly. At μ=0 each reached component has zero ground energy. At μ=.02, excess ground energies for separations 1, √2, √3 in the primitive chosen net-flux sectors are .000777940, .000716751, .000552767; at μ=.5 the ordering reverses (.040749, .056784, .070860). Both are small-volume checks with fixed external charges and their periodic images. Neither short-distance ordering is evidence of a bulk Coulomb law or confinement; the relevant finite-size question uses many cubic periods and controls the net-flux sector.

Replay:
- `g++ -O3 -std=c++17 spin1_qlm.cpp -o spin1_qlm`, then `./spin1_qlm L 2200 6607` (also 2249; L2 count 8000), or `./spin1_qlm L 1400 3323 dyn` (also 8849; L2 count 8000).
- Columns: tag, L, seed, β, t, μ, δ, two diagonal q1 observations, real symmetric q1 cross observation, two q2 observations, q1 diagonal average, delete-one 20-block error on that average, weighted ESS. For t=0 these are equal-time weights; for t>0 they are Euclidean correlations.
- `g++ -O3 -std=c++17 spin1_exact.cpp -o spin1_exact`; `OPENBLAS_NUM_THREADS=2 python spin1_exact.py ./spin1_exact`; replace the script with `spin1_flux.py` for winding or append `charges` to that invocation for external charges.
- `g++ -O3 -std=c++17 spin1_sector_census.cpp -o spin1_census && ./spin1_census` verifies the full tiny-volume state census independently.

The parallel [Pass 12783 quantum-link calculation](https://github.com/wilcompute/W33-Theory/blob/986c376637efaaf565e3dc8a5adc50d53c3c0c38/analysis/PASS12783_ROUND.md) studies the pure electric-plus-exchange branch (no diagonal flippability, δ=1, and unnormalized spin matrices). Our sector census and connected-component sizes independently agree. The momentum-resolved check at δ=1 and μ=.02 likewise finds a doublet on L2, now at **2.9908236** with weights **.5425542** and Ritz residuals ~7e−12. All bulk stochastic data above are near the RK branch, not evidence for or against the δ=1 thermodynamic phase. The models differ by a specific local diagonal term, not only by notation.

## How to reproduce the independent small-sector checks

Compile `g++ -O3 -std=c++17 spin1_sector_census.cpp -o spin1_sector_census` and run it. It groups the 24 L2 oriented links into 12 opposite pairs; a meet-in-the-middle sum enforces the seven independent vertex Gauss constraints and three total flux constraints before checking frozen configurations. Each signed digit of the matching key is smaller in magnitude than half its radix 32, so a zero key cannot conceal carries from a different constraint. Independently, compile `g++ -O3 -std=c++17 spin1_exact.cpp -o spin1_exact`. Then run `OPENBLAS_NUM_THREADS=2 python spin1_exact.py ./spin1_exact` for spectral/projector outputs, `python spin1_flux.py ./spin1_exact` for winding sectors, or `python spin1_flux.py ./spin1_exact charges` for the fixed external charge sectors. Matrix assembly preserves plaquette edge multiplicity on the two-site periods.
