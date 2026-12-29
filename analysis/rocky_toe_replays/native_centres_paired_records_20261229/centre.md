# Fano/Császár sign-centre selection: exact Hamiltonian, Hamming record, and restoration obstruction

## 1. Native incidence and a centre selected without a designated label

Extend Life v0.35, commit f0c22107, packet analysis/rocky_toe_replays/pascal_signed_flag_dynamics_20261229. There the signed kinetic law of seven coherent metric flags required a supplied centre. Here an auxiliary spin Hamiltonian selects a one-minority sign sector without specifying the point, without a longitudinal field, and without imposing a fixed charge. The construction is deliberately an auxiliary supplied interaction, not a derivation of physical gravitation.

The actual Császár triangulation on Z7 has two seven-face families A_i={i,i+1,i+3} and B_i={i,i+2,i+3}. Each family is a Fano Steiner triple system. Their union has 7 vertices, 21 edges and 14 faces; orient A_i as written and B_i in reverse. Every edge has opposite face orientations and each vertex link is a six-cycle, giving a connected oriented torus triangulation. The Szilassi face adjacency is dual: a triangular face of Császár represents the three dual faces meeting at a Szilassi vertex. Thus complement-of-triangle terms are defined by actual face/vertex incidence, not merely K7 counts. All 42 affine maps x ↦ ax+b mod7, a≠0, preserve the union of faces and act 2-transitively. A and B are exchanged by a suitable multiplier.

Put auxiliary two-state Z_i=s_i∈{±1} on the seven points. Let n be the minority count relative to all +. Define

E_2=Σ_{i<j} Z_i Z_j=((7−2n)^2−7)/2,
E_{4,A}=Σ_{L∈A} ∏_{i∉L} Z_i, and similarly E_{4,B}.

Each collection of seven quadrangle complements plus zero is the binary simplex [7,3,4] code (known finite-geometry fact, see [Ganter and Laures's Hamming/Fano discussion](https://doi.org/10.1112/blms.12624)). The sum of all eight corresponding characters is eight on the dual Hamming [7,4,3] code and zero elsewhere. Hence E_{4,A} (or B) equals 7 exactly on its Hamming kernel and −1 elsewhere. A nonzero single-point syndrome has four odd parity outcomes. In particular both weight-one/two states and their complements have E4=-1, while all-equal states have E4=7.

Define the label-symmetric Hamiltonian

H_S = −J E_2 + (K/2)(E_{4,A}+E_{4,B}), J>0.

Using just one Fano family and coefficient K gives the same selection theorem. For K>3J/2, the classical diagonal ground space consists of exactly the 14 one-minority spin configurations (seven centres and two global polarities). Their energy is −9J−K. The all-equal states cost Δ_0=8K−12J above this minimum; two-defect states cost Δ_2=8J; the remaining configurations cost at least 12J. Therefore the exact sign gap is min(8K−12J,8J). At K=3J/2 the two fully aligned states join the ground space; below that threshold they win. No centre label or magnetization sector is supplied. Every one-minority branch has Z_iZ_j=−1 on its six spokes, +1 on its 15 remaining bonds. A globally flip-invariant diagonal two-body Hamiltonian invariant under a 2-transitive point group must be affine in E2, which can select only all-equal or the minimum-|Q| sector; body orders odd are excluded by flip symmetry. Thus quadratic plus Fano fourth-order parity is minimal in this ancilla-free diagonal symmetry class. The quartic frustration is supplied; it is not determined by the graph alone.

## 2. Centre as an information syndrome

The seven quadrangle parity bits are the values of all nonzero linear functionals of the three-bit Hamming syndrome. In the one-minority ground sector this syndrome labels the centre, and global spin reversal is invisible because all complements have even weight. Thus three independent parity checks read the centre while retaining a coherent polarity qubit. Reading all seven redundant checks gives a [7,3,4] syndrome codeword: one arbitrary classical check-bit error or any three erased outcomes can be corrected. This is a property of syndrome *readout*, not of spin errors. A single physical spin defect leaves the ground sector; one must separately check energy or minority count. Measurements of the sign centre need not be put in by hand: coherent syndrome extraction can correlate an observable record to it, but a symmetric closed system still need not choose a classical outcome.

## 3. Actual joint flag Hamiltonian: a deeper stability obstruction

For the flag Hilbert space C^7 define B_ij=(|i>−|j>)(<i|−<j|) and

H_joint=H_S⊗I + λ Σ_{i<j} Z_iZ_j⊗B_ij, λ>0.

The conditional flag operator for arbitrary spin vector s is L(s)=Q diag(s)−ss^T, Q=Σs. For p plus and q minus spins with p,q>0, its eigenvalues are Q (p−1), −Q (q−1), 0 and −7 (one); for all-equal spins its spectrum is zero and +7 (six). Indeed the within-sign-group mean-zero subspaces yield Q and −Q, and the groupwise constant mean-zero difference yields −7. All mixed spin configurations have the same minimum flag energy −7λ, so at zero transverse field the one-minority ground selection remains exact for **any λ>0**.

This does not make the uniform phase/amplitude record a stable unconstrained physical vacuum. In the branch centred at c the true lowest flag vector is v_c=(7e_c−1)/sqrt42, with central population 6/7, others 1/42. Equal-centre entangled ground records give flag density (I−11^T/7)/6 and entropy ln 6 when the sign register is ignored. The uniform flag vector is a null eigenvector of every L(s), but is higher energy by 7λ in every mixed sector. If the metric probe chart is calibrated with that selected centre as its baseline, the lowest flag populations give an isotropic but rescaled probe metric (1−5t/21)I; the conditional phase difference is π rather than a small perturbation. The signed kinetic construction is a constraint comparator, *not* automatically a stable matter vacuum. The population/phase chart calibration itself must be controlled by the selected centre.

## 4. Transverse quantum dynamics and separating centre from polarity

Use H(h)=H_S−h Σ_i X_i. The exact finite 128-state Hamiltonian is real irreducible stoquastic for h>0. Perron–Frobenius gives a unique positive symmetric ground state, and 2-transitivity implies that all edge correlations are equal. At h→0 its weight on the one-minority sector tends to one, but the conditional centre is uniformly random. Consequently the unconditional signed edge response tends to +3/7, not to a chosen signed star. In this case the true quantum model has an exact global complement symmetry. The even/odd complement sectors each have 64 states and are explicitly diagonalized in the replay.

Distinct centres within a polarity differ by two bits. The second-order ground-space Hamiltonian has offdiagonal −τ where

τ=h²(1/Δ_0+1/Δ_2).

The two intermediate possibilities are zero minority or two minorities. The common diagonal is −h²(1/Δ_0+6/Δ_2), and the centre excitation gap is 7τ+O(h^4). Opposite global polarity with different centre needs at least five flips (same centre opposite polarity needs seven). For the five-flip histories along the path from centre c to opposite polarity centre d≠c, intermediate minority weights are 2,3,4,5. The weight-3/4 energy is 12J above ground if no Hamming line condition, and 12J+8K with one Fano family if the special line condition holds. The shortest-path counts for neither special, only first, only second, both special are 72,24,24,0 for one Fano family. With both actual face families those counts become 36,36,36,12, with special cost 12J+4K (A and B have distinct face triples). For J=1,K=2 the fifth-order matrix element is −9h^5/896 (single), or −29h^5/3200 (both), for every ordered distinct centre; generally the magnitude in the two-family case is

t_5 = h^5/(8J)^2 [36/(12J)^2 + 72/(12J(12J+4K)) + 12/(12J+4K)^2].

There is no lower-order inter-polarity process. At this order the two uniform centre polarity states split by 12t_5. Perturbative coefficients are derived from shortest paths, not a uniform convergence theorem. Centre discrimination thus emerges on a parametrically different scale from the redundant global polarity.

At h=.03, J=1,K=2, full two-family diagonalization gives centre probability .99943846, even-sector centre gap .00236102154 (ratio .9993742 to order two) and odd-even splitting 2.63887934e−9 (ratio .9985826 to order five). At h=.4, centre probability still .9224691, unconditional edge response +.4479633. All tested eigenpair residuals <8e−15. These are numerical eigenvalues, not interval proofs.

## 5. Adiabatic sign relaxation suppresses the negative kinetic mode near symmetric vacuum

Fix phases φ with Σ_i φ_i=0. In the one-centre projected space, the conditional graph phase energy is exactly

E_c(φ)=Σ_{i<j} s_i s_j(φ_i−φ_j)^2=5||φ||²−14φ_c².

The effective centre comparator H_C=−τ A(K7)+κ diag(E_c) has unique uniform centre ground at φ=0 and gap 7τ. Its lowest value relative to −6τ has expansion

3κ ||φ||² − (28κ²/τ) Var_c(φ_c²) + O(||φ||^6),

where Var_c is the uniform variance. In particular finite τ restores a positive quadratic form. At τ=0, relaxing the centre gives the lower envelope κ[5||φ||²−14 max_c φ_c²] rather than a single quadratic kinetic form, and is generally nondifferentiable across ties. This is an explicit order-of-limits obstruction.

The ray φ=r(6,−1,−1,−1,−1,−1,−1)/sqrt42 gives special-centre cost −7x, other centres 14x/3, x=κr². The exact lowest energy in the centre comparator comes from the two-dimensional invariant matrix

[[-7x, −sqrt6 τ], [−sqrt6 τ, 14x/3−5τ]].

The other five eigenvalues are 14x/3+τ. The ground energy relative to −6τ crosses zero exactly at x=9τ/14, since the shifted determinant is x(21τ−98x/3). Thus small phases have positive stiffness even along what would be a negative direction if the centre were pinned. Negative response only appears beyond a finite scale or by retaining conditional orientation. The selected centre is relational, not an autonomous negative-energy graviton ground state.

## 6. Exact local gadget alternatives

One may generate the supplied four-spin frustration rather than inserting a primitive four-body product. For each quadrangle choose a pairing, define commuting parity signs P=Z_iZ_j and Q'=Z_kZ_l. A mediator qubit H_a=−Δ X_a−h Z_a(P−Q') has exact lowest energy C+K_a P Q' where C=−(Δ+sqrt(Δ²+4h²))/2 and K_a=(sqrt(Δ²+4h²)−Δ)/2>0. This is a sum of three-body terms and the relative antialignment of the two channels is supplied. Include all three pairings of each quadrangle with coefficient K_a=K/6 for the double-Fano parent, retaining face permutation symmetry (exchange of pair order is accompanied by an ancillary unitary). The exact energy formula holds in each fixed-spin sector; adding transverse dynamics changes dressed overlaps and tunnelling.

An exact two-local diagonal realization uses two four-level ancillas per pairing. Each stores both spin signs of its pair, with penalty Λ for each mismatch to parent spin via a two-system term. An ancilla-ancilla term k times the product of the two internal parity signs induces +k times the four parent signs whenever aligned. For Λ>2k every misaligned assignment has energy at least Λ−2k above the aligned one. Sum all pairings and use k=K/6 for the 14 complements (84 four-level ancillas). This keeps label symmetry on the enlarged graph and selects the same projected sign ground. The larger Hilbert space and auxiliary tuning are explicit resources; two-body minimality statement above is only for the ancilla-free diagonal spin family. This static gadget is not a derivation of the transverse exchange coefficient.

## Replay and scope

Run node centre.mjs. Checks 128 sign configurations, both Fano systems, all 42 affine maps and 5376 energy symmetries; 24 (J,K,one/two-family) parameter configurations, 7056 conditional sign checks; 10,080 shortest-path and 12 exact finite-sector numerical diagonalizations; 343 phase identity tests; 128 joint signed-Laplacian spectra, syndrome and auxiliary gadget checks. The primary Fano/Hamming identity is established math; the new result is the application to the native complete adjacency, the exact centre parent, joint stability and conditional versus averaged phase kinetic response. Related primary references: Hamming/Fano relation [Ganter & Laures, Codes, vertex operators and topological modular forms](https://doi.org/10.1112/blms.12624); actual quantum perturbative context [Boixo et al., Nature Communications 4,2067 (2013)](https://doi.org/10.1038/ncomms3067). Repo search for "Fano"+"one minority" returned no hits; prior Fano/Ising work and signed frame packet are acknowledged. This is not a full repo historical audit. Neither the selector frustration, the centre-conditioned record map, nor spatially local gravitational constraints are derived from a universal fundamental law. No physical TOE, gravity field equation, or spontaneous symmetry breaking of the finite isolated quantum system is claimed.


