# Coherent networks of tetrahedral ports: scalar frustration, a six-spin repair, and native intercell transport

Baseline master 10baf78eb0721ad1d76a6df8858dc31c5e8c9466 (Life 0.117), previous clock.md on two-tetrahedron shape matching via virtual spin syndromes. Full Bell matching of a single intertwiner with many neighbors has a monogamy issue. Here we show an independent frustration even for partial scalar matching; construct an economical multiport geometry with two independent tetrahedral clock qutrits in six spin-one legs; derive actual positive intercell Heisenberg contacts with local self-energy counterterms; and test information transport between the ports. This is an encoded coarse-cell model, not established Regge gluing of a physical manifold.

## 1. Even scalar metric matching is frustrated if incompatible ports share one qutrit

For an ordinary four-spin-one tetrahedral singlet, let A=J0·J1, B=J0·J2. Both have eigenvalues −2,−1,1. A single metric link can be produced by two physical matching contacts on the chosen leg-pair: the previous second-order formula gives −2I/3−A⊗A'/6. Adding the two local biquadratic terms with coefficient 1/12 yields (A⊗I−I⊗A')²/12 up to scalar. Unlike full Bell matching, any shared pair of eigenvalue labels suffices; there is no entanglement requirement on this individual edge.

Now allow a center tetrahedron to use metric A for one edge and incompatible B for another. Since the two separate exterior labels commute, the wedge spectrum is the union of the nine 3×3 matrices

    W_(a,b)=(A−aI)²+(B−bI)²,  a,b∈{−2,−1,1}.

All nine matrices are strictly positive; numerical minimum μ=.4457842845. A rational exact bound μ>2/5 follows from the explicit integer invariant-pairing matrices A,B and their Gram matrix G (diagonal 9, off-diagonal 3): for each pair a,b, every leading principal minor of G(W_(a,b)−(2/5)I) is positive. The code outputs all exact cubic polynomials and checks these rational determinants. Thus a single qutrit cannot simultaneously satisfy these two scalar ports even though each separately has product zero-energy states. This is not a Bell monogamy argument.

On any even cyclic chain using alternate A-metric and B-metric edges with strength one in the above convention, each center has such a wedge. Summing wedges counts every edge twice. The total ground energy therefore obeys

    H_chain ≥ N μ/24  > N/60.

The bound is extensive for all even ring lengths, not merely a numerical finite example. Complete 3^4 and 3^6 logical Hamiltonian calculations yield ground energies .101054 and .153147, respectively, above their corresponding bounds .074297 and .111446. Full exact multi-direction scalar matching on a single tetrahedron is consequently already obstructed.

## 2. Two independent tetrahedral ports in only six physical spin-one legs

Instead of duplicating all four physical spins per logical tetrahedron, group six spin-one irreps into two triples L,R. Three spin-one irreps contain total-spin-one with multiplicity three (the first pair may have spin 0,1 or2). Restrict both triples to total spin one and couple these two total spins into the unique global singlet. The residual Hilbert space is exactly

    C³_L ⊗ C³_R,

dimension nine. Each triple behaves as a tetrahedron with three physical exposed legs and a fourth effective spin-one leg, furnished by the opposite total triple. The two effective legs are internally fused into a singlet. This is a concrete shared-face-like coarse encoding, though not a complete metric identification of physical faces.

A positive supplied parent is

    H_cell = C_total + [(C_L−2)²+(C_R−2)²]/4,

where C=J_total² and the two local Casimir selectors are allowed three-spin-cluster interactions. These commute. Three-spin multiplicities for j=0,1,2,3 are (1,3,2,1), so the exact full spectrum follows by adding the total Casimir L(L+1) to the two selector values. The unique nine-dimensional zero-energy band has gap two in the full 729D six-spin Hilbert space. The next total singlet with both triads in j=0 also costs two. A direct full physical parent check confirms H_cell P=0.

For each port its three internal pair scalar operators are exactly the tetrahedral A_i metrics on that port multiplicity, with sum −2 and spectrum −2,−1,1. The oriented triple volume operator i[M01,M12]/sqrt(3) has spectrum −1,0,1. Each port operator acts as identity on the other multiplicity, verified directly by full 729D compression. Thus a coarse cell has two independent native ternary shape/volume clocks rather than forcing two incompatible measurements of one qutrit into adjacent links. Every global singlet has one physical spin maximally mixed and cross-reduced matrix elements scalar. All 54 one-site matrix units have exact compression to tolerance 5.6e−16. Hence the combined two-qutrit code corrects any one known physical spin erasure. It is not a claim of protection against loss of an entire port or arbitrary unknown-site faults.

## 3. Native coupling and a sharp leakage theorem for the interior connection

For a physical constituent j in one spin-one triple let L_j be the multiplicity matrix of its projected vector operator. By SU(2) covariance the vector compresses to J_triple^a⊗L_j, and

    L_j = −(1/2) M_(opposite pair),  Σ_j L_j=I.

The identity follows by contracting with J_triple: J_triple·J_j=2+sum incident pair scalars=−M_opposite on the j=1 triple. The full cell's two effective spin-one legs are a singlet, so a real physical cross-triple Heisenberg interaction has compression

    P_cell (J_Li·J_Rj) P_cell = −2 L_i⊗L_j
                              = −(1/2) M_opp(i)⊗M_opp(j).

All nine physical pair contacts were verified, not simply assumed logical couplers. The full six-spin static Hamiltonian H_cell+g J_L0·J_R1 has a dressed nine-state low band; at g=.05 its exact numerical gap is1.90, worst bare overlap .99917275, and canonical effective Hamiltonian error relative to the leading interaction is O(g²). These tests diagonalize the 729D parent plus actual spin contact.

There is also an exact structural obstruction. Define leakage map of the nine cross-Heisenberg weights w_ij as Q_cell V(w) P_cell. In the 15-dimensional global spin singlet (Cartesian invariant pairings of six vector indices), pair dot acts by swap minus contraction, an integer matrix. The triad-j=1 selector in that invariant space is P=C_L(C_L−6I)(C_L−12I)/80. It has rank nine. Direct rational trace computation of every pair of leakage maps gives the exact Gram matrix

    G_leak = (207/20) Π_3⊗Π_3,
    Π_3=I−J_3/3.

Here J_3 is the all-ones matrix. This is an exact rank-four certificate. Leakage vanishes iff w_ij=a_i+b_j (the five-dimensional additive weight subspace). Such weights compress to a sum of one-port local operators, since Σ_i L_i=I, and therefore cannot entangle the two ports. Equivalently the unequal contacts' doubly centered 3×3 weight matrix completely controls the leakage Hilbert-Schmidt norm. A genuine native pairwise entangling interior coupling must use virtual departures from the fixed cell code. This strengthens the previous scalar first-order singlet theorem by characterizing the entire exact no-leak cross-contact family for the economical multiport geometry.

## 4. Actual positive intercell spin links admit perfect independent port matching

Place two coarse cells next to one another and connect their selected facing triads by three corresponding physical positive Heisenberg exchanges, with strength t. Retain both cell parents. A physical spin vector can take its triad from j=1 to j'=0,1,2 while the spectator triple stays j=1. The full cell total spin is then one. Its three possible excitation costs under the parent are

    Δ_r = 3,2,6 for r=0,1,2.

Within the spin-one triple multiplicity space define the real matrices M_ik^r as the restriction of the rotational scalar Σ_a J_i^a Π_r J_k^a, with Π_r the triad total-spin projector. The resulting actual cell covariance is

    P_cell J_i^a Π_r J_k^b P_cell = (δ_ab/3) M_ik^r ⊗ I_spectator.

The verifier builds those objects in the physical 27D triple and independently checks the covariance with projectors and site vectors on the full physical 729D coarse cell. The sum over r gives the preceding metric M_ik (or 2I when i=k). The leading intercell physical contact has zero first-order compression, and exact second-order interaction

    K_contact = −Σ_(i,k,r,s) M_ik^r⊗M_ik^s /[3(Δ_r+Δ_s)].

This includes *all* spin selectors and true excitation denominators; replacing them by one cost would give a different model. It acts only on the two facing ports, not the spectator port factors. In a chain different contact bonds' second-order cross terms vanish because an outer endpoint is touched only once and its singlet one-site vector compresses to zero.

The denominator is the positive kernel 1/(Δ_r+Δ_s)=∫_0^∞ exp[−(Δ_r+Δ_s)u]du. Let F_ik(u)=Σ_r exp(−Δ_r u) M_ik^r and supply on each facing triad the local positive self-energy operator

    S = (1/6) Σ_(i,k,r,s) (M_ik^r)^T M_ik^s/(Δ_r+Δ_s).

It is physically a triad-local SU(2)-invariant polynomial: replace each M by Σ_a J_i^a Π_r J_k^a on the physical triple, and multiply the resulting operators and spectral projectors. The physical three-spin term is supplied with coefficient t²; no independent intercell logical projector is inserted. Completing the square using real matrices and M_ki^r=(M_ik^r)^T gives

    H_port/t² = K_contact + S⊗I + I⊗S^T
              = (1/6)Σ_(i,k)∫ (F_ik⊗I−I⊗F_ik^T)†(F_ik⊗I−I⊗F_ik^T) du.

The unique port ground is the maximally entangled qutrit Φ. In fact the zero-energy condition holds for every u; at u=0 the sums over selectors recover all noncommuting pair metrics, whose common commutant is exactly scalar in this three-dimensional intertwiner representation. Thus the matching kernel is exactly one-dimensional, not merely selected by numerical diagonalization. The explicit spectrum of this native virtual-contact bond has numerical gap .14346949377156 (in units t²); it is not the previous single-tetra gap1/3 because the physical parent and virtual denominators differ.

For an open chain of coarse cells, match R of one to L of the next. Each port belongs to only one such bond, so the leading intercell Hamiltonian is an exact sum of commuting disjoint bond operators, with tensor product of perfect Bell port bonds and free end ports. On a ring every port is used exactly once and the matching ground is unique. Both volume orientations on a bond are opposite (same exact relation as for the ordinary tetrahedron); a cell can nonetheless correlate independently with both of its neighbors. This concrete doubling of internal multiplicity repairs monogamy and scalar frustration without claiming that one qutrit is maximally entangled with two others.

## 5. Interior contact turns independent bonds into a transport network

Independent intercell Bell bonds are not yet a propagating medium. Add the native interior cross-Heisenberg coupling from section 3. In the leading projected model this couples the two different ports inside a coarse cell. Test two adjacent bond links (four active ports), with the middle two ports belonging to the same coarse cell. Both outside bonds use the actual intercell K_port derived above, and the central interaction is the projected −2L_0⊗L_1 with strength .05 in units of the leading intercell scale.

The complete 81D four-port projected Hamiltonian has coupled ground overlap .94080294 with the product of ideal Bell port bonds and gap .13060109 (uncoupled gap .14346949). More importantly, an oriented-volume operator on the leftmost port develops a nonzero commutator with the rightmost port's volume. Its first two nested commutator orders vanish exactly by tensor locality; the third order is nonzero, normalized Frobenius norm .00306008. Time evolution gives normalized endpoint commutator .0000636277 at t=.5, .000506029 at t=1, .00395081 at t=2 and .02842877 at t=4. This is explicit coherent operator spreading across two geometric bond matches and one physical interior connection, beyond isolated two-tetra entangled states. It does not establish a continuum wave speed or an extended many-body mixing rate. Ground-state perturbation and higher-order microscopic terms were tested separately at the local cell level, not a full dense 18-spin chain evolution.

The multiscale architecture thus admits coherent geometric correlations across many cells with enough internal port multiplicity, and a physical native route to communicate between the port clocks. The additional triad selectors, self-energy operators and coupling scales are supplied. Exact bare one-spin erasure recovery is retained at the encoded level; finite coupling induces virtual leakage, so active error recovery and scalable fault tolerance remain open.

Primary context: quantum polyhedral Bell-network gluing https://arxiv.org/abs/1805.05856 and quantum shape matching constraints https://arxiv.org/pdf/2011.14468. Standalone clock.py passes with NumPy/SciPy/SymPy; no full microscopic multi-cell continuum or physical TOE claim.
