# One reciprocal compact link carries both gauge flux and CAR parity

The preceding signed-interface packet established a leading equal-cost vectorlike Wilson hopping regulator from protected singlet/triplet orbitals, with optimal but nonzero residual color contacts. Its exchange hexagon on the physical Y tree proved that ordinary tensor-product protected triplet hopping is bosonic, not CAR, even when the one-particle Wilson dispersion matches: no choice of static one-particle Wilson phases repairs that closed exchange sign. The prior repair used a separate Bravyi–Kitaev superfast (BKSF) parity-edge qubit per orbital link. Here we show that the **existing reciprocal integer compact electric link already has the parity needed for this encoding**, provided that the magnetic plaquette shifts are dressed consistently. This removes the additional independent parity-edge register in the graph-resolved orbital Gauss model, including dynamical gauge loops, exact CAR sign frustration and arbitrary complex Wilson hoppings. We also clarify a separate no-go about normalized photon interactions and the neutral Dirac vacuum polarization.

Background and novelty: electric-field-dependent fermion sign elimination and bosonization of local gauge theories are established research, notably [Zohar–Cirac, Eliminating fermionic matter fields in lattice gauge theories](https://arxiv.org/abs/1805.05347), [Removing staggered fermionic matter](https://arxiv.org/abs/1905.00652), and [Chen–Kapustin–Radičević, Exact bosonization in two spatial dimensions](https://www.sciencedirect.com/science/article/pii/S0003491618300873). We do not claim to invent fermionic gauge bosonization. The project-specific advance is the explicit graph-local integer-shift version of the previous protected-orbital BKSF repair, a diagonal-holonomy proof that retains all compact electric and magnetic dynamics with the actual finite record cutoffs, and its application to constrained colored Wilson orbitals without a second parity memory.

## 1. Physical Hilbert space and the shared parity identity

Let G be a finite connected oriented orbital graph, vertex i carrying occupation n_i in {0,1}. It may be a hard-core triplet orbital with one of three colors when occupied. Let each actual compact U(1) electric link e carry an integer record E_e in Z; B is its oriented incidence (tail positive). Supply integer background b_i and enforce

    B E = b − n.

A matter transfer i→j along oriented link e_ij carries a compensating +1 electric shift on that oriented link, or −1 if it traverses the reverse orientation, preserving the displayed Gauss equation. A plaquette shift translates E by its signed face boundary around a physical cycle, also preserving Gauss. Hard electric cutoffs are allowed by retaining only transitions with both endpoints in the physical range; as in the previously studied compact Hamiltonians, loop diagonal costs are retained even when an off-diagonal move is blocked.

Reduce the exact integer Gauss condition modulo two. Define Z_e=(-1)^E_e. Then

    (-1)^n_i = (-1)^b_i ∏_(e incident i) Z_e.

The right side is **precisely** the vertex-parity product required for a BKSF representation (with the necessary background-charge sign). Thus a separately supplied BKSF parity qubit reproduces a piece of information that is already in the physical electric register. This is stronger than a numerical dimension coincidence. The same integer E also has its actual shift operator T_e|E>=|E+1>; T_e Z_e=−Z_e T_e. Modulo two, each unit electric shift flips the parity bit. In the unbounded integer representation T_e is unitary but not an involution. One must not simply pretend that T_e is Pauli X on the entire link Hilbert; its full integer shifts matter for dynamical flux and for the proof below.

There is one hard-core orbital per **Gauss vertex** in this construction. The total integer divergence determines n_i, so no independent occupation bit is necessary on the strictly constrained physical subspace, although color and the original protected-orbital degrees are retained if needed for their physical implementation. If instead four Wilson spinor orbitals share one coarse spatial Gauss vertex, their total parity does **not** determine each occupation parity; a refinement with local internal flux constraints or additional records is necessary. The exact result below is for the orbital graph with separate resolved Gauss charges and independent links. Identifying all orbital U(1) gauge phases with one electromagnetic field is a further dynamical/coarse-graining problem.

## 2. Local dressed CAR matter shifts using the same gauge link

Use a fixed orientation of all edges and, at each vertex, order its incident edges. In ordinary Fock algebra take one Majorana γ_i per site (the real part of c_i) and A_ij=−iγ_i γ_j, an oriented Hermitian Majorana bilinear. B_i=1−2n_i. These satisfy:

* A_ji=−A_ij and A_ij²=I;
* two distinct A operators anticommute if they share precisely one vertex, otherwise commute;
* the ordered loop product i^ell A_(i1,i2) A_(i2,i3)...A_(iell,i1)=I;
* the actual forward transfer on an allowed occupied-to-vacant configuration has matrix element of −i A_ij, with the parity/occupancy projectors selecting that transfer.

The standard local parity representation uses, for a positively oriented edge e=(i,j), Pauli X_e times Z on all earlier incident edges at i and j. Write this parity string as

    D_e = ∏_(e'<e incident i or j) Z_(e').

The global increasing ordering used in the executable is just a convenient consistent local choice; the formula is local on a bounded-degree graph. It excludes e itself. Define the following **integer** operator on electric registers,

    Atilde_ij = ε_ij T_e^σ D_e,

where σ=+1 for the reference edge orientation and −1 otherwise, ε_ij=σ, and T_e shifts positive reference electric flux. Thus Atilde_ji=−Atilde_ij†. In the parity projection of integer registers it acts exactly as the oriented BKSF A: Pauli X toggles the electric-parity bit, and D_e is the standard incident-edge parity string. On the full integer space it retains a directed electric shift.

Now use the local operator

    (−i) Atilde_ij

for the charge transfer from occupied i into vacant j, with the appropriate occupancy projectors and its Hermitian adjoint. The physical complex hopping coefficient (for example a ±1 or ±i Wilson orbital phase) can multiply this operation without any change to the sign proof. The term changes the actual charge and the actual electric field together, preserving Gauss at the endpoint. Its extra phase depends only on the parity of the incident electric records, not on a nonlocal Jordan–Wigner string through unrelated vertices. A color-preserving transfer transports the occupied color into the destination and resets/returns the empty color convention; the CAR sign depends only on occupied sites for this constrained single-occupancy model.

This repairs the earlier Y-junction exchange sign without introducing the separate edge-parity memory. On a tree there are no magnetic plaquettes, and the repair is already complete. But on a genuine gauge lattice the parity information changes when a magnetic plaquette shifts integer electric links. Therefore the matter proof alone is insufficient.

## 3. Magnetic gauge dynamics must be dressed as well

For an oriented plaquette cycle γ=(i1,...,iell,i1), define the actual integer operator

    Mtilde_γ = i^ell Atilde_(i1,i2) Atilde_(i2,i3)...Atilde_(iell,i1).

This is a signed electric translation along γ: it shifts every actual loop link by ±1 and preserves integer Gauss. Its complex scalar sign is determined by local incident-edge parities (and selected orientations) at the loop. The chronological convention is that the rightmost factor acts first. It is local on the plaquette and its incident star, not a global stabilizer constraint. The corresponding ordinary Fock Majorana product is exactly I, while the electric translation is the genuine physical magnetic shift.

Use magnetic Hamiltonian K_γ[1−(Mtilde_γ+Mtilde_γ†)/2] in the fused representation. This is unitarily equivalent to the ordinary rotor magnetic term with bare integer translation, as proved below. It must **not** be replaced with the naive undressed shift while using dressed matter parity phases. Nor should one impose the loop product =1 as an extra BKSF stabilizer on the electric Hilbert space: doing that would constrain a physical magnetic translation and remove dynamical gauge degrees. The loop parity information is now part of the gauge register, rather than an unused independent parity-sector degeneracy. Individual factors in the magnetic product need not themselves be legal matter transfers; the displayed operator is one gauge-invariant multi-link plaquette update. In a hard cutoff retain the allowed final transition. For elementary simple loops with each link shifted once, the endpoint bound also suffices for the intermediate integer-link bounds, but no intermediate matter occupancy condition is imposed on this loop algebra.

## 4. Exact diagonal phase equivalence to ordinary reciprocal CAR + compact gauge

We prove the equivalence on the actual physical configuration graph, including the magnetic shifts and every integer winding. Take the target Hilbert basis consisting of ordinary CAR occupations (with fixed site order) and their Gauss-compatible electric values. The fused basis has the same occupation/electric labels, with local matter and magnetic terms from Sections 2–3. For every allowed directed transition let the ratio of fused to ordinary target phase be d(e→e') in the fourth roots of unity. The directed graph may include arbitrary edge hopping coefficients and magnetic coupling constants; these common factors cancel from the ratio. The inverse transition has the conjugate ratio.

Consider any closed sequence of **full physical configurations** (same matter occupation and *same integer electric fields* at the end). Replace each magnetic transition by the formal oriented A-symbol product used in Section 3, or its adjoint for reverse shift. Replace each matter hop by its single oriented A symbol and the common scalar factor −i (selected by its initial occupation). In ordinary Fock space these formal products reproduce every correct CAR transfer sign and replace a magnetic loop by identity. In the fused representation the parity action of each Atilde exactly equals the ordinary edge-Pauli BKSF A action on the electric parities. During this symbolic expansion intermediate occupations may not be valid as physical hard-core matter transitions; the expansion is an operator phase calculation and magnetic products are exactly the allowed endpoint maps.

Because the full integer electric history closes, each oriented edge has net shift zero, hence it appears an even number of times in the expanded A-symbol word. The products of edge Pauli A's and Fock Majorana A's obey exactly the same pairwise commutation/anticommutation signs, and their oriented inverses have the same negative orientation convention. Thus the word may be reordered so that occurrences of each individual edge pair up, with A_e²=I in both parity representations. The resulting scalar sign is identical in both representations. (We have used pairing on the **parity** projection only; on the integer variables the net shift is already known to be zero.) All common scalar factors in the original matter and loop definitions agree as well. Therefore the ratio holonomy on every closed full physical history is 1.

It follows that on each connected component there is a diagonal phase map W, obtained by integrating these ratios along any paths from a reference configuration, satisfying

    H_fused = W H_CAR+gauge W†

on the full actual configuration basis. This is an exact operator equality, not just coincident spectra or low-energy approximation. The diagonal map preserves every occupation/flux probability and every function of the diagonal occupation or electric operators. It maps all corresponding gauge-dressed elementary transition observables, including magnetic sine/cosine probes, by conjugation. Although the integrating phase W need not be a shallow local circuit, the resulting Hamiltonian terms themselves use only local electric-parity strings and physical neighboring link shifts. The proof works at any positive or negative supplied real contact terms diagonal in occupation/electric basis, arbitrary complex Wilson kinetic coefficients, arbitrary finite or infinite electric ranges, and either global fermion parity sector with the matching background.

The result includes true fermionic sign frustration rather than erasing it. It does not imply stoquasticity of H_fused; the local parity phases encode the same fermionic flux obstructions proved in the previous compact ring work. Fermion statistics is therefore implemented exactly but not derived spontaneously from a population of commuting protected triplet excitations. The local phase ordering and dressing are model inputs.

As a corollary, when both plaquette translations are legal in either order, their dressed phases commute: under W they are ordinary integer shifts. Finite hard boundaries may block one order and not the other; we explicitly test only common-interior paths for the commutation relation.

## 5. Exact finite experiments with independent orbital color and complex Wilson phases

The executable `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python paritygauge.py > paritygauge.json` constructs the actual integer Gauss basis by a spanning tree and enumerates every allowed matter and magnetic transition. It uses no previous frozen matrices. Reference CAR signs are independently computed in the conventional site-ordered occupation basis. Fused signs come from the incident-link parity formula and direct oriented magnetic products. It integrates phases on each connected configuration component and verifies the diagonal intertwiner across **every** nonzero transition, with nontrivial supplied complex hopping phases, electric costs and residual diagonal contact terms. It compares full spectra for the smaller cases and the six lowest sparse eigenvalues for the two larger cases. It also checks color-major mode ordering explicitly for all tested colored hard-core transfers, and verifies loop commutation on common-interior integer paths.

| graph | particles | cutoff | states | forward matter | forward magnetic | bare-magnetic phase inconsistencies in chosen spanning traversal |
|---|---:|---:|---:|---:|---:|---:|
| Y tree | 2 | 2 | 6 | 6 | 0 | 0 |
| Y tree | 1 | 2 | 4 | 3 | 0 | 0 |
| square | 2 | 2 | 24 | 30 | 18 | 7 |
| square | 1 | 2 | 17 | 16 | 13 | 4 |
| square | 3 | 2 | 17 | 16 | 13 | 4 |
| two-face ladder | 2 | 2 | 222 | 390 | 315 | 137 |
| two-face ladder | 3 | 2 | 290 | 574 | 408 | 201 |
| cube | 2 | 1 | 1217 | 2660 | 3010 | 1371 |
| cube | 3 | 1 | 2168 | 5914 | 5155 | 2924 |

Totals 3965 physical states, 9609 forward matter shifts, 8932 magnetic loop shifts, 19,821 explicit colored site-major CAR comparisons. All dressed configurations have zero phase inconsistencies and exact diagonal phase intertwiner residual zero; the maximum numerical spectrum discrepancy is 4.45e-14. The 7400 common-interior magnetic commutation checks all pass. Cases include odd fermion number as well as even (the background parity identity is essential). The counted bare-magnetic inconsistencies are for the code's fixed spanning traversal, not asserted independent cohomology generators; even one inconsistency proves the impossibility of a consistent diagonal phase map with that naive choice.

For one explicit square witness (edge order (0,2),(0,1),(1,3),(2,3), face (0,2,3,1), background b=(1,1,0,0)), the following allowed closed history exhibits a −1 ratio if the magnetic translations are left bare:

    occ {0,1}, E=(-2,2,2,-2)
    matter 0→2   : occ {1,2}, E=(-1,2,2,-2)
    positive loop: occ {1,2}, E=(0,1,1,-1)
    matter 1→0   : occ {0,2}, E=(0,0,1,-1)
    inverse loop : occ {0,2}, E=(-1,1,2,-2)
    matter 0→1   : occ {1,2}, E=(-1,2,2,-2)
    matter 2→0   : occ {0,1}, E=(-2,2,2,-2).

The dressed first loop has phase +1 and the dressed inverse has phase −1, canceling that discrepancy. All electric records remain inside R=2. This is a concrete dynamical gauge/statistics compatibility constraint, not the previous static one-particle phase on a graph cycle.

## 6. What this does not repair in the signed protected Wilson band

The previous eight-link optimal signed-interface motif has nonzero residual color contacts V6/T=1/6 and Vbar3/T=−1/3 at leading virtual order. The representation above preserves these interactions (for diagonal occupation-dependent controlled terms directly; other observables must be transformed consistently), rather than making the Wilson theory a free Dirac gas. Moreover each protected cluster admits at most one triplet/color. Four such hard-core orbital clusters per cubic translation cell therefore hold at most four charges. Three independent unconstrained color copies of a four-spinor Wilson band would fill **six** negative-energy orbitals per cell at half filling (two per color). That free neutral Wilson sea is not even a state of the original constrained cluster architecture at the required density. This exact occupation-budget obstruction has to be addressed before interpreting the prior free-vacuum polarization with three colors as a prediction of that native protected model. One color's half-filled sea fits the occupancy bound, but residual interactions and higher-order virtual excitations remain.

The fused phase map supplies exact statistics for the resolved orbital graph with dynamical compact links; it does not generate the integer Wilson coefficients, their sign controls, the imposed SU3 twirl, relativistic physical clock normalization, or a coarse gauge-locking architecture in which all four spinor orbitals share a single site gauge group. In particular it does not derive chirality or remove a mirror sector.

## 7. Proper photon normalization in the prior neutral Dirac vacuum: exact tradeoff

The preceding Wilson neutral-vacuum calculation gave, at fixed v and in the ordered m->0, external k,ω=o(m) regime,

    χ_E = log(v/m)/(6π² v)+O(1),
    χ_B = v log(v/m)/(6π²)+O(1).

Within the specified reciprocal quadratic response, let the **positive bare** electric inertia be U^-1 and magnetic stiffness be K. For supplied physical charge q (which may depend on m), the effective electric and magnetic coefficients are

    A_eff=U^-1+q²χ_E,
    K_eff=K+q²χ_B,
    c_eff²=K_eff/A_eff.

The raw magnetic probe √λ A has residue per |k| approaching 1/(2 c_eff A_eff). It vanishes when radiative electric inertia diverges; that was the previous raw-residue obstruction. But the physically canonical field is a_c=√(A_eff) A, and its magnetic residue per |k| is 1/(2 c_eff), which remains nonzero if the cone remains positive and finite. The corresponding **canonically normalized matter charge** is

    q_R=q/√(A_eff),
    q_R²=q²/(U^-1+q²χ_E) <= 1/χ_E.

Thus independently of any positive bare U(m) or arbitrarily varying q(m), whenever the unrenormalized free vacuum logarithm diverges, the canonically normalized reciprocal interaction tends to zero in this closure. For fixed U,K and distinct bare c0²=UK and matter v², exact cone-locking requires X=q²χ_E->infinity, giving a finite canonical photon residue but zero q_R. If X stays bounded, one avoids complete raw-residue loss but does not exactly lock the two cones; the conditional inequality q_R²<=1/χ_E still drives the normalized charge to zero. The actual renormalized combination also obeys

    c_eff²−v² = Z(c0²−v²)+q_R²(χ_B−v²χ_E),
    Z=U^-1/A_eff,

and the last response difference is O(1), so its correction vanishes with q_R². This is a quantitative triviality-type obstruction for the specified positive-bare **quadratic free-fermion response model**: canonical normalization repairs the pole residue, but not a fixed nonzero reciprocal interaction in the divergent-log limit. A genuinely interacting fixed point, nonlinear matter response, changed ultraviolet architecture, or a counterterm requiring a careful stability law is needed to escape. This is not a theorem of nonperturbative compact QED or a derivation of measured electric charge.

The auxiliary executable table evaluates the leading model at log scales 10 through 10^6 for fixed q², q² inversely proportional to log, and q² inversely proportional to its square root. It illustrates all three outcomes without pretending such enormous logarithms were numerically simulated in the native gauge lattice. The parity-gauge operator result above remains exact independently of this response approximation. A fixed-compact-coupling interacting photon pole, a true chiral fermion continuum, and a solved TOE remain open.

## 8. Gauge-center compatibility selects a parity carrier beyond ordinary electromagnetism

The fused electric parity formula has a charge arithmetic limitation. For a particle transferring integer charge Q, Gauss reads B E = b−Q n. If Q is odd, the electric parity still determines occupation parity and a Q-unit gauge shift flips the relevant link parity, so the phase argument extends (with fixed odd Q across the encoded graph and genuine target Q-shifts). If Q is even, electrical parity does not change under that motion and the divergence parity no longer determines n. Thus the mechanism cannot simply be applied to every charged fermion using the electromagnetic U(1) link normalized to all integer charges (e.g. the normalized up-quark charge is even). A neutral fermion is of course also invisible to such a Gauss law.

More generally elimination of an independent statistics marker needs a central gauge element that acts as −1 on every fermion representation and +1 on bosonic matter, rather than merely an arbitrary gauge center. This criterion is closely related to the group-conditional fermion elimination in the cited Zohar–Cirac work. The Standard Model gauge center itself fails that universal criterion even without adding a right-handed neutrino. In the usual integer hypercharge normalization Y6, take left-handed u^c,d^c both color antifundamental and weak singlet, with Y6=−4 and +2. A central element (omega^a, (−1)^b, exp(iθ)) multiplies their phases by the same color factor; their phase ratio is exp(i6θ). Making both phases −1 requires exp(i6θ)=1. But e^c is color/weak singlet with Y6=6, so its phase is then +1, contradiction. A right-handed neutrino represented by a neutral left-handed conjugate is an additional immediate obstruction. Quotienting the gauge group by its usual common Z6 cannot create a central element with these contradictory representation phases. The executable enumerates all 36 central candidates satisfying the e^c phase requirement and none marks all five charged Weyl types odd.

There is a precise possible repair: the integer generator 3(B−L) assigns charges (1,−1,−1,−3,3,3) to Q,u^c,d^c,L,e^c,nu^c, respectively, making all sixteen left-handed Weyl modes in a family odd, while ordinary Higgs B−L is zero. With the right-handed neutrino included, this gauged generator is anomaly-free at the usual perturbative arithmetic level: its linear and cubic sums, mixed Y6²*B and Y6*B² sums, and twice-index SU3²*B and SU2²*B sums all vanish exactly in the verified charge table (where B denotes integer 3(B−L)). The element exp(iπ*3(B−L)) is then a universal matter parity. A scalar of even 3(B−L) charge, such as a supplied charge-six breaking associated with the Majorana bilinear, can leave that discrete parity unbroken. Alternatively, the established Spin(10) central order-two element acts −1 on its spinor16 and +1 on vector10, which supplies the same representation-level criterion before symmetry reduction.

These are compatibility and anomaly-arithmetic facts, not derivation of a dynamical B−L sector, its discrete gauge remnant, all Higgs charge assignments or the full Standard Model. They connect the current statistics/gauge fusion to the ongoing exceptional unification programme: ordinary electromagnetism cannot carry universal fermion parity by itself, but a retained unified/B−L parity marker or additional local parity records can in principle repair that algebraic obstruction.
