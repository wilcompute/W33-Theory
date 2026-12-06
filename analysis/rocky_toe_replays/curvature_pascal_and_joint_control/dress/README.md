# Magnetic-defect dressing of Wilson matter: an exact mixed-order correction

A large magnetic-flux penalty controls curvature, rather than demanding that the evolving state remain exactly flat. The result below is for a continuous-time finite-volume Hamiltonian, not for a Floquet quasienergy window. In particular it neither proves a massless photon nor treats anomaly inflow at fixed coupling in the thermodynamic limit.

Let the quantum link angles be Z3-valued. Penalize each plaquette by M whenever its flux differs from a prescribed background. Use the gauge-invariant sector; choose a fixed reference connection and the trivial relative-holonomy component P of matching-curvature connections. If there are other matching-curvature holonomy sectors, retain all of them in the low-energy projector for the perturbative gap argument; through the order below the calculation is block diagonal in the reference sectors. Let B(A) be a Wilson matter Hamiltonian with onsite terms independent of A and one-link Peierls hoppings h_l+h_l^†. Work in a finite matter sector and put B=max_A ||B(A)||. Drop the scalar part of the electric energy and write the perturbation as -(e/3) sum_l (T_l+T_l^†), where T_l changes exactly one link angle by 1. Assume all signed single-link shifts produce distinct nonzero relative plaquette flux signatures, as verified for the open Singer slab in the parallel report. Write Δ_l=M times the number of plaquettes incident to l. The perturbed low-energy projector for fixed finite size is analytic near e=0 if the entire matching-curvature spectrum is separated from other sectors, e.g. M>2B. We use the canonical near-identity block rotation.

Gauge fixing or the gauge-dressing isometry identifies the matter space of each shifted link background with the reference matter space. Then the reference-to-single-defect blocks of the electric perturbation are -(e/3)I. For B0 in the reference sector and B_l± in the two shifted sectors, the second-order effective Hamiltonian is B0-(e²/18) sum_{l,±}(X_l±+X_l±^†)+O(e³), where
    Δ_l X_l± + B_l± X_l± - X_l± B0 = I.
Indeed, in the two matter eigenbases the off-block equation divides each electric matrix element by its corresponding unperturbed energy difference. The two denominators in the effective block are the Hermitian symmetrization of those differences. For Δ_l>2B one obtains
    X_l± = I/Δ_l - (B_l±-B0)/Δ_l² + R_l±,
    ||R_l±|| ≤ (2B)²/[Δ_l²(Δ_l-2B)].
This follows from the Neumann series in the operator map X ↦ B_l± X - X B0, whose norm is at most 2B. Because the two Peierls phases are inverse third roots of unity, B_l+ + B_l- - 2B0 = -3(h_l+h_l^†). Consequently
    H_eff = B0 - (2e²/9)∑_l I/Δ_l - (e²/3)∑_l(h_l+h_l^†)/Δ_l²
            + O(e²∑_l B²/[Δ_l²(Δ_l-2B)]) + O(e³).
The first matter-dependent coefficient is not a constant: it suppresses Wilson hoppings while leaving onsite terms alone. It preserves Gauss exactly, by deriving the block inside the physical sector. The leading single-link defect probability in the canonically dressed state is 2e²/(9Δ_l²), with corrections from B/Δ_l and higher electric orders. It is a local probability per selected link defect, not a nonperturbative bound on total flat-state overlap. Distinct signatures are essential; if they alias, one must sum amplitudes before taking the virtual return.

At the next inverse-magnetic order this interaction stops being one-body. With Y_l± = B_l±-B0, the second power of the nonconstant Sylvester map on I is [B0,Y_l±]+Y_l±². The commutator is anti-Hermitian and cancels in the effective block. Thus the e²Δ_l^-3 coefficient on a link is
    -e²/(9Δ_l³)∑_±Y_l±²
      = -e²/(3Δ_l³)[h_l²+(h_l^†)²+2(h_lh_l^†+h_l^†h_l)].
The discarded per-inverse remainder is bounded by (2B)^3/[Δ_l³(Δ_l-2B)]. A spinless fermion link h_l=t c_i^†c_j has h_l²=0 and h_lh_l^†+h_l^†h_l=t²(n_i+n_j−2n_i n_j). The new term contains **positive density-density interaction** +4e²t²/(3Δ_l³)n_i n_j along with an onsite chemical shift. For multiorbital Wilson links the same square formula allows other processes; it should not be replaced by the scalar one-orbital interaction.

For a uniform bulk with the same Δ_l on every link, retaining this mixed order multiplies every hopping by η=1-e²/(3Δ²), leaving the Wilson onsite term m+4 alone. The resulting translationally invariant Wilson symbol after an overall factor η has mass m_eff=(m+4)/η-4. For m=-1/2, η>7/8 keeps the approximation in the unit-charge phase -2<m_eff<0; the m=+1/2 side stays trivial for 0<η≤1. This tests the *leading one-body dressed symbol*, not arbitrary phases of the perturbed many-body gauge system. A finite-volume analytic interval depends on e, size and B; higher orders can generate new terms, and geometry-dependent denominators need not act uniformly. Strong magnetic Z3 dressing is not evidence for a photon pole.

## Executable six-state control

Use a gauge-fixed plaquette with one dynamical chord angle q=0,±1, the other links in the supplied reference configuration, and a charged two-site hopping mode with a compensating static charge. The two matter states have B_q=t(cos(2πq/3)X+sin(2πq/3)Y). Add Δ to the q=±1 sectors and -e/3 times the cyclic electric shift plus its adjoint. For x-polarization s=±1, direct inversion of the 2×2 intermediate blocks gives the exact electric Taylor coefficient
    [e²]E_s = -(2/9)(Δ-st/2)/[Δ(Δ-2st)].
The dressed splitting is 2t[1-e²/(3(Δ²-4t²))]+O(e³). The probability of nonzero curvature in each perturbed eigenstate starts at e² times
    (2/9)[(Δ-st)²+t²+(Δ-st)st]/[Δ²(Δ-2st)²].
In the spinless empty and doubly occupied active sectors the hopping is blocked and the coefficient is in each case -2/(9Δ). These sectors can be compared at fixed total charge by filling the complementary number of electrically inert spectator orbitals and adding a fixed neutralizing charge. The combination of the empty and doubly occupied energy shifts minus the trace of the one-particle shifts gives an exact positive interaction coefficient at second electric order:
    [e²](E_empty+E_full-E_+-E_-) = 4t²/[3Δ(Δ²-4t²)].
This reproduces the positive Δ^-3 density interaction including the exact one-link higher inverse-gap corrections. The replay builds the Hamiltonian, checks all these coefficients numerically by centered finite differences, then checks the asymptotic energy splitting renormalization and the Weyl-branch phase criterion. It is a finite toy realization of reciprocal matter–curvature coupling rather than a substitute for a full four-spatial-dimensional quantum slab.

References: [Bravyi, DiVincenzo and Loss, Schrieffer–Wolff transformation for quantum many-body systems](https://arxiv.org/abs/1105.0675); [Kaplan, A method for simulating chiral fermions on the lattice](https://arxiv.org/abs/hep-lat/9206013).

