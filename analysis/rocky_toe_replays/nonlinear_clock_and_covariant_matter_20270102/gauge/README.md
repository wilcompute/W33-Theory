# Degree-seven cubic exchange complex: odd Gauss compensation and exact Gaussian spectrum

This is a new geometric comparator for the prior odd-degree charge compensation construction and the finite spin-half ring-tube results. It avoids introducing a preferred spatial axis. It is not yet a derivation of an autonomous spatial geometry, physical photon, physical fermion spectrum, or an interacting common light cone.

## Odd degree with full cubic symmetry

Take two distinct internal vertices (A_x,B_x) per spatial cell (x\in\mathbb{Z}^3), and seven oriented edges from (A_x) to (B_{x+d}) for (d\in\{0,\pm e_1,\pm e_2,\pm e_3\}). The zero-displacement bond is an internal exchange, not a spatial displacement. Both sites have degree seven. The cubic point group acts on the edge addresses without sacrificing any edges. For binary electric occupation (b_e\in\{0,1\}), the signed divergence of (E_e=b_e-1/2) has half-integer parity. The exact Gauss condition 
nabla·E=n-1/2 is therefore compatible with binary matter occupation on both sites. At (A), the prescribed count is (3+n_A), at (B) it is (4-n_B). A staggered filling (n_A=0,n_B=1) therefore has count three at both ends. A gauge-covariant unit-charge matter hop B->A raises the link occupation 0->1, and the reverse hop lowers 1->0. The number of locally available links for the appropriate direction is four, the previous isolated-star compensation now extended to an isotropic three-dimensional connectivity. This is an arity identity, not a complete cancellation of all many-body self-energy.

## Exact all-momentum Maxwell comparator

Enumerate elementary squares, identifying translated or reverse-oriented copies. There are precisely nine translation classes. Introduce the Fourier cycle matrix (F(k)) and gradient matrix (G(k)), with each row of the latter ((-1,e^{ik\cdot d})). The code checks (FG=0). For (C=F^\dagger F), define

```
a(k)=2 sum_i (1-cos k_i)
b(k)=14-a(k)
```

The exact Laurent polynomial identities are

```
C(C-aI)(C-bI)=0,
tr C=2a+3b,
tr C²=2a²+3b².
```

The script verifies these identities by integer coefficient arithmetic in three formal variables, not momentum sampling. They determine the spectrum (0^{(2)},a^{(2)},b^{(3)}) away from k=0 and the coincidence surface a=b; continuity gives the same multiset there. At k=0 it is (0^{(4)},14^{(3)}). Since 0<a<=12 at nonzero k, no other gauge-curl zero exists. The two zeros are gauge redundancies away from k=0; the three gauge-independent zero directions at k=0 are harmonic. A quadratic canonical electric term (U E^2/2) and plaquette stiffness (K) yield the two exactly degenerate transverse frequencies (\omega^2=UKa(k)) and three optical frequencies (\omega^2=UKb(k)). In particular the acoustic slope is exactly cubic-isotropic, (c=\sqrt{UK}). This is an unbounded Gaussian/rotor linearization, not an inference of quadratic (E^2) on actual spin-half links where (E^2=1/4) identically.

## Geometric mass and matter cone

On an even-period lattice assign the central bond sign +1; set axial forward sign (s_i(x)=(-1)^{\sum_{j<i}x_j}), and axial backward sign ( -s_i(x-e_i)). Every elementary square then has sign product -1 (all pi plaquette flux); the script checks all nine loops and eight parity cells. Signed antisymmetric axial hopping matrices (D_i) satisfy (D_i^T=-D_i) and pairwise anticommutation. The bipartite single-particle Hamiltonian has offdiagonal block (T=t_0 I+t\sum_iD_i). Consequently,

```
T†T=t0² I - t² sum_i Di²,
E²(k)=t0²+4t² sum_i sin² k_i.
```

Thus the internal stationary exchange supplies a gap (t_0) without adding a diagonal mass. Three finite periodic full real-space calculations verify the spectrum. The axial hopping speed is (2|t|); a common continuum cone with the quadratic Gaussian gauge comparator would require (UK=4t^2), which has not been microscopically deduced. At finite k the two dispersion laws are related by replacing gauge momentum with 2k, not identical at fixed physical momentum. The pi background is supplied, not selected by the previous positive ring Hamiltonian; the ordinary staggered fermion has additional nodes/tastes as t0->0, no chiral or doubler claim.

Order-two sign flux on this lattice has a parity obstruction: on an odd torus the rank of the augmented all-pi face system exceeds rank of the face incidence matrix by one (checked L=3; even L explicit solution above). One cannot silently choose a globally uniform pi background at odd period.

## Relevance to autonomous exchange and gravity

The new zero-displacement central link contributes to the count of microscopic events and Gauss arity but not to spatial displacement. It therefore discriminates clock/event rates from metric or matter speed response. If all effective couplings were homogeneous under the same lapse weight, the common-cone condition could remain invariant under scalar lapse rescaling; the mere fact of degree seven or exact gauge redundancy does not enforce it. In the previous per-hop/per-denominator arity language the gauge virtual fourth-order rate and charge virtual fifth-order rate scale differently unless numerator and denominator respond homogeneously. The exact geometry removes the coordination-parity obstacle without resolving this dynamical one.

## Literature and verification

For the genuine spin-half Coulomb-phase mechanism on a distinct three-dimensional magnetic lattice, see [Hermele, Fisher and Balents, Phys. Rev. B 69, 064404 (2004)](https://doi.org/10.1103/PhysRevB.69.064404) and [preprint](https://arxiv.org/abs/cond-mat/0305401). The new degree-seven comparator has not been proved to lie in that phase. Relevant project comparator: Jan1t gauge odd-star compensation, alternating odd paths, finite pure-ring and reciprocal tubes.

Replay: `python odd_cubic.py`; `OPENBLAS_NUM_THREADS=1 python odd_spin.py` (small thin tori only; retained link degrees are exact but not a 3D volume-uniform test).

## Finite-spin common-cone scaling obstruction

For a genuine spin-half pure ring Hamiltonian (H_\gamma=\lambda R) with fixed dimensionless ring operator (R), *all* frequencies scale linearly with (\lambda\). This is different from the formal `sqrt(UK)` Gaussian law with independently supplied electric inertia. Suppose the pure ring model has a nonzero thermodynamic photon velocity (v_*\) in units of its coefficient. Then its physical velocity is (v_\gamma=v_*\lambda\).

The previous decorated-path construction has a heavy ring coefficient of order (J\epsilon^4), (\epsilon=t/J), and a single-carrier hop of order (J\epsilon^N) for odd path length (N); even lengths are blocked by the symmetry in that construction. For fixed dimensionless (R\) and a stable nonzero (v_*), no odd (N) gives the same weak-exchange exponent. In particular for (N=5) the ratio (v_m/v_\gamma\) vanishes at least as (O(\epsilon)\). The position-current bound in a finite coordination carrier model makes the upper bound independent of whether the carrier is coherently dressed: for shift terms (T_{xy}\) of norm at most one and amplitude (t_{\rm eff}), the series of matrix block row sums bounds (\|i[H,X_i]\|\leq2|t_{\rm eff}|\) when the only displacements along axis i are ±1. Internal exchange does not contribute. Bare charge and field coefficients cannot simply be compared by their numerical ratio at a selected `epsilon` to establish a continuum common cone. Escapes include a photon critical point making (v_*\) vanish with `epsilon`, a new path rule with an even fourth-order nonzero transfer, or a distinct primitive heavy/light scaling dynamically selected by the exchange process. No such escape is established here.

## Constructive escape: phase frustration of an even mediator path

The preceding exponent obstruction applies only to the earlier *untwisted* paired wire. An elementary counterexample retains equal ±14 detuning (as in the previous odd-arity half-background star) and equal hopping moduli, but reverses the sign of the filled negative branch's terminal hop. Its relative internal orbital-loop flux is pi. Each isolated tree/star can remove this phase by a local rephasing, so the isolated-star spectral balance and local second-order compensation do not see it; a complete two-branch wire does. This changes the destructive virtual interference to constructive interference at even path length:

```
untwisted: t_eff(N even) = 0 (leading order)
twisted:   t_eff(N even) = +2 J (t/J)^N / 14^(N-1)
```

Signs depend on endpoint phase convention. Exact reciprocal fermionic Fock and spin-half electric histories verify N=2,4,6,8 through 4,374 physical states. In particular N=4 has coefficient +1/1372, at the same fourth order as the previous heavy ring. The twisted Hamiltonian retains a reflection composed with a rephasing of every filled negative-branch intermediate orbital. The script constructs the full signed Fock reflection and verifies its exact commutation with both gap and hopping matrices. This repairs endpoint symmetry without reinstating the prior particle-hole obstruction. Full sparse low-energy diagonalizations at three hopping strengths verify the finite splitting in addition to the exact leading series. The internal branch flux does *not* imply physical spatial pi flux through even coarse Wilson loops: the signs on spatial links are separate. Its microscopic selection and completed many-body network remain open.

This phase repair is promising because it replaces a difference in perturbative order by a difference in internal orientation, invisible to the local star-energy balance. A common cone is now compatible with common homogeneous weak-exchange scaling, rather than asymptotically ruled out by even/odd virtual-history order. Equality of numerical velocities, a thermodynamic compact photon, and spontaneous phase selection have not been established.

## Actual finite spin-half test

`odd_spin.py` enumerates all exact Gauss states in thin periodic quotients of the degree-seven complex, retaining parallel labeled links when dimensions collapse. These are lower-dimensional finite controls, not volume-uniform tests. The real ring Hamiltonian has 525, 7,625, 77,177, and 120,625 states at shapes 2x1x1, 3x1x1, 2x2x1, and 4x1x1. The first probe-visible transverse poles in ring units are respectively 2.928718, 2.874098, (3.360139 in-plane and 3.089857 out-of-plane), and 2.560606. Transverse directions of equal extent match as required by symmetry. The zero winding sector contains the global ground energy at every tested shape; lowest unit axial winding costs are 2.670375, 2.591963, 2.129002 and 3.586757 in ring units. The 2x2x1 in-plane difference is 2.129002. The spectra do not establish a vanishing gap. The source Lanczos test probes the actual finite ring Hilbert space, not the Gaussian symbol. Disconnected components and finite winding energies are recorded explicitly.

Repository cross-check: searches at master d128f73b8 found the immediate paired-wire comparator in [autonomous_clock_mass_rank_20270101/gauge/README.md](https://github.com/wilcompute/W33-Theory/blob/d128f73b8cf3970df39f3260c0c49a172c83af7e/analysis/rocky_toe_replays/autonomous_clock_mass_rank_20270101/gauge/README.md); the present phase-twisted even-wire test deliberately changes that comparator's equal-branch-sign assumption. Search queries also included doubled cubic, odd-degree, and internal branch flux. This is not an exhaustive repository novelty audit.

## Additional dimensional control

The doubled construction extends directly to spatial dimension d with degree 2d+1 and d² translation classes of squares. The companion `dimension.py` checks 384 random momenta across dimensions 1 through 6. In every case the numerical spectrum is 0 with multiplicity 2, a(k) with multiplicity d−1, and 2(2d+1)−a(k) with multiplicity d; maximum discrepancy 2.49e−14. This all-d formula is a numerical extension, unlike the exact d=3 Laurent certificate. Odd Gauss-charge arity and an isotropic acoustic cone do not themselves select d=3; that requires a genuinely different dynamical or topological selection rule.

For clarity, the finite spin-half tests use negative off-diagonal ring flips of unit magnitude; where an all-pi sign character exists globally this is gauge-phase equivalent to positive ring flips via link rephasing. The odd-length torus does not admit that identification; it is specifically a negative-ring control.
