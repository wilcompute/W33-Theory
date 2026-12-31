# Microscopic propagation of the exceptional composite: single-particle hops and loss transparency through split histories

This independently extends photon.md in the present packet. There the composite transfer was supplied as a direct N-body hop. Here ordinary elementary gauge-covariant one-particle hops and a species-blind pair attraction generate the motion. The encoded carrier can split into virtual intermediate particle configurations, and the loss-transparent identity survives such splitting. As before, conversion into a co-moving equally charged flag is a controlled internal loss, not physical loss of total charge or a claim about arbitrary external decoherence. The lattice Hamiltonian uses standard [Kogut–Susskind](https://doi.org/10.1103/PhysRevD.11.395) compact link dynamics, with a distinct model-specific affine memory and binding potential.

## 1. Exact symmetric spatial factorization

At each graph vertex place nine fermion species, labeled by the affine orbital index i. The three-fermion memory lives in a superposition of determinants I of three *distinct* species, each initially colocated. Define the physical invariant subspace with at most one particle per species across the entire graph. Choose the global Fock ordering species first, position second. A determinant of three distinct species can be written as the ordered species list I together with one position per species x=(x1,x2,x3). With only one particle of each species, the CAR sign of transferring a particle between two positions of the same species is positive in this ordering. This is verified on 19,440 actual Fock-basis hop operations.

Use the ordinary charge-one gauge hopping, electric and magnetic Hamiltonian, and a two-particle attractive density interaction,

    H = H_field - t Σ_(<uv>,i) (c†_(v,i) U_uv c_(u,i)+h.c.)
                - J Σ_x N_x(N_x-1)/2.

This is exactly the same operator on the three position slots and the compact field for every species determinant I. It commutes with all slot permutations S3, since the same primitive hop and charge apply to every particle and attraction counts only coincident pairs. Thus the original colocated wavepacket lies in the symmetric spatial/field subspace and remains there. The antisymmetric fermion statistics are carried by the explicitly signed determinant species basis; the positions indexed by the distinct species need not be treated as independent fermion flavors with additional signs in their hopping. Symmetry of the position amplitudes is a dynamical invariant for the chosen initial state, not an assumption about every fermionic state.

In addition, whenever all three particles occupy the same vertex x, apply the prior internal control H3(h_x) to the three orbital species; it is zero on split configurations. These supplied co-location-only internal interactions preserve the affine code at that site, so the whole state lies exactly in the tensor product of symmetric spatial/field states and the four-dimensional code. This does not require factorizing person-specific wavefunctions into product states: noncommuting h_x produces entanglement of the internal register with spatial motion.

The effective joint Hamiltonian on this subspace is exactly

    Hg = H_spatial,field⊗I_4 + Σ_x P_(all at x)⊗h_x.

Unlike the previous direct composite comparator, H_spatial,field now acts on all split configurations as well. There is no postselection that the particles stay bound.

## 2. Exact loss transparency through all virtual configurations

Introduce a tenth charge-one species b, with the same hopping amplitude and attraction. Convert one unknown orbital species a coherently into the flag with

    L_a = Σ_x b_x† c_(x,a).

This respects local Gauss because both objects have the same charge. The remaining two original species occupy the loss-syndrome space of the affine code, and b has exactly one particle. This construction is loss of an encoded original fermion species while its charge remains physically present in the flag; the flag participates in both the primitive hopping and the density attraction.

For each determinant I that contains a in slot r, L_a replaces it by the flag, which is last in the chosen species ordering. Its action is the signed internal annihilation a_a (in the determinant basis), together with the spatial permutation moving slot r to last. Because the spatial/field wavefunction lies in the S3-symmetric subspace, this permutation has exactly no effect. It remains true for an entangled joint logical-spatial state because every spatial coefficient is in the same symmetric subspace. Thus in the encoded factorization

    L_a = I_sym spatial,field ⊗ a_a C

on the specified input sector, with the final flag position implicit in the three object coordinates. The loss map intertwines kinetic motion and the entire reciprocal compact gauge field even when the loss occurs during a split configuration.

In the once-converted sector, impose the prior H2(h_x)=D(I9⊗h_x)D† when the two surviving original fermions and the flag are all together at x, and zero otherwise. It intertwines each loss-syndrome copy to the identical joint Hg. Therefore the loss-time identity holds for arbitrary τ, not just small hopping or approximately bound clusters. The high-body logical controls are still supplied; the spatial transfer is now generated by elementary single-fermion hops and two-body binding. The equal charge and species-blind dynamics of the flag are necessary premises. An escaped particle or an uncontrolled distinguishing record at x is not covered (cf. photon.md).

## 3. The geometrically suppressed composite scale

For two sites and N distinct equally mobile particles, with no evolving gauge field in this control model, a cluster on either site has attraction energy -J binom(N,2). A configuration with k on the other site costs an additional J k(N-k). The elementary Hamiltonian hops one particle at a time. There are exactly N! minimal transfer orderings. The first off-diagonal amplitude between the two bound configurations is generated at order N and equals

    -N! t^N / [J^(N-1) ((N-1)!)²] = -(N/(N-1)!) J(t/J)^N.

Hence the leading symmetric/antisymmetric splitting is

    Delta_N = [2N/(N-1)!] J(t/J)^N + higher order.

For three fermions the amplitude is -3t³/(2J²) and gap 3t³/J². For two particles it is -2t²/J and gap 4t²/J; a unit charge-matched flag restores three-object binding and the order-three scale. This is a second, complementary source for the project's earlier Catalan collective tunneling hierarchy: fixed pair attraction and independent choices of order give factorial denominator products, rather than the boundary-energy paths of the prior cycle-antiferromagnet model. A fluctuating field changes the intermediate denominators, so the displayed coefficient is an exact leading result only for the stated two-site control with trivial gauge background. No continuum pole or physical mass follows.

The program directly diagonalizes the complete 2^N two-site spatial Hamiltonians at N=2,3,4,5 and t/J=.08,.04,.02. Every computed splitting agrees with its leading coefficient within 4.5%, approaching it as hopping decreases. The Hop count required to reach a completely transferred cluster and the charge representation of its product link (U^N for a single link) follow directly from the elementary hopping.

## 4. Reciprocal compact triangle replay

Use an actual triangular graph with three independent nearest-neighbor edges and one compact cycle. The electric basis is E=Σ_i p_(x_i)+B n, n∈Z, neutralized by an opposite static three-unit source at vertex 0; every particle, including the flag, individually moves a unit of electric flux. The truncated physical charge sectors use n=-7,…,7 (open cutoffs with no wrap). For each of the 27 three-position configurations Gauss is checked exactly. Each of the six spatial-slot permutations commutes with the entire spatial and field Hamiltonian. The actual full determinant and position/electric sector dimensions are 34,020 before conversion and 14,580 after conversion. The simulation uses J=2, t=.65, electric coefficient .2, magnetic coefficient 1, noncommuting internal site controls, and total duration 2.

* No-loss physical vs factorized wavefunction maximum amplitude difference: 1.28e−14.
* Physical loss replay at 3 different times, all 9 orbital labels: 27 cases, largest amplitude residual 5.15e−14.
* Maximum loss-time split probability: **.466367273**, so it is not merely approximately confined to the ideal bound sector during the loss audit.
* Worst decoded complete joint-state fidelity: .9999999999999991.
* Final bound position probabilities: (.681701012, .094049519, .084884458); final split probability .139365010.
* Neutral Wilson vacuum expectation .805180584 becomes .826374477 conditioned on final colocated transfer to site 2.

This is finite-graph reciprocal motion and field backaction from single-fermion hopping, not a direct supplied composite hop. Imperfect charge matching, realistic charged emission, split-sector internal perturbations, propagation/dispersion in a refined 3D lattice, multi-cluster scattering and spin/chiral physical interpretation remain untested. The attraction and flag are model choices, as are the logical onsite terms; they have not been derived from native geometry. Replay: `OPENBLAS_NUM_THREADS=1 python photon_binding.py` (imports the affine encoding from the sibling photon.py).
