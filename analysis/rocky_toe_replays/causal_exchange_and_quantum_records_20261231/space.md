# Native Majorana triality supplies the balanced eight-color companion — with a central-orientation obstruction

The previous fixed-volume global ordinary-frame/FCC selection required eight equal-mass periodic companion colors alongside an eight-color twisted Dirac carrier. The new investigation connects these dimensions and center signs to the actual eight native toroidal geometries and their Majorana/Spin(8) algebra rather than inserting unrelated fields. It builds on [native tetrahedral winding and exchange](https://github.com/wilcompute/W33-Theory/tree/74f4220be225c83d67e88eb7ddf8514d124d98eb/analysis/rocky_toe_replays/tetrahedral_winding_and_exchange_20261231), [native torus-code Majorana triality](https://github.com/wilcompute/W33-Theory/tree/74f4220be225c83d67e88eb7ddf8514d124d98eb/analysis/rocky_toe_replays/torus_code_and_local_clocks_20261231), [quantum frame repair](https://github.com/wilcompute/W33-Theory/commit/72f64eafa8075e404d12c6b4e6f6b52ea1363054), and the latest [Life v0.142](https://github.com/wilcompute/W33-Theory/commit/61cf1f14083d11e496872f0b8b8cdb94dfebb933). This is representation-level co-selection; the physical field realization and spin-structure law remain explicit premises.

Run `OPENBLAS_NUM_THREADS=1 python space.py`; the verifier uses native combinatorics and no previous output files. Numerical orthogonal-basis proposals recover Gaussian dyadic rotor entries; exact SymPy unitarity, Majorana conjugation, parity and group-relation identities independently certify the recovered matrices.

## 1. The central operator exists in the native geometry

Independently reconstruct the Heawood graph from the cyclic Fano incidence, enumerate all 2^14 rotation systems, and retain the eight unoriented toroidal face systems (two opposite global orientations per system). Assign the eight Majorana generators gamma_i to these eight labels, as in the prior native work. Their 28 bilinears generate spin(8). Reconstruct all 28 three-path optical perfect matchings of the eight tori by the graph-equivariant nonincidence/torus-pair dictionary. Each product of its four commuting bilinears i gamma_a gamma_b is exactly ±Omega, where Omega=gamma_0...gamma_7 is the central chirality/parity operator of the even Clifford algebra. All 28 identities are checked on the **full** 16-dimensional Fock representation, not merely on a fixed-parity reduction.

The full Heawood graph automorphism group has 336 coordinate actions on the eight toroidal labels. Its 168 point-line-preserving transformations are even permutations; the other 168, the duality coset, are odd. Thus native orientation duality exchanges the two eight-dimensional chirality spaces of the Majorana register. This is not a count coincidence: for a permutation of Majoranas, Omega transforms by its permutation sign.

The 256 Clifford monomials form an operator basis on the full complex 16D Fock space. A monomial commutes with every gamma_i gamma_j iff its binary subset meets every pair evenly, which forces its subset empty or the full eight. Hence the full Spin(8)-commutant is exactly span{I,Omega}. A mass parent invariant under the bilinear group plus an actual odd native relabeling must be proportional to I, giving equal masses to the two chiralities. The quadratic Spin(8) parent itself has -sum_(i<j)(gamma_i gamma_j/2)^2=7I exactly. Neither the common mass magnitude nor the physical mass parent is derived from symmetry alone.

Ordinary fermion parity cannot be violated by a physical operation. An ancillary Majorana eta, anticommutes with all eight gamma_i, repairs this: U_ij=eta(gamma_i-gamma_j)/sqrt(2) is even under total physical parity. Its conjugation implements the transposition i↔j on the native Majoranas, flips internal Omega, and flips the ancillary parity as compensation. The verifier checks all 28 transpositions and all eight axes (224 exact identities), together with total parity conservation. Products implement any of the native odd permutations. Equal masses follow if this full symmetry with the ancillary degree is actually present and the ancillary energy is symmetric; a fixed isolated parity sector alone does not imply equality. The previous native optical triality-transfer work already uses this type of parity compensation, rather than invoking an impossible bare parity flip.

## 2. Lift the actual K5 Clifford recoupling to Spin(8)

Use the exact real 8x8 K5 frame transformations from the prior frame-selection packet. In this real representation the chosen ordinary recoupling is U_o(S5), with character twice the standard four-dimensional representation. The projective assignment U_p=(0,0,0,5) has involutive generators, disjoint pairs anticommute, and adjacent braid cubes equal +I. All seven half-filled-preferred choices of the preceding occupation scan are tested.

All these matrices lie in SO(8): the negative eigenspace of each ordinary generator has dimension two, that of each tested projective generator dimension four. For a real symmetric involution U with oriented orthonormal negative basis b_1,...,b_2k, an exact Spin(8) lift is

    R = gamma(b_1) ... gamma(b_2k),     gamma(b)=sum_i b_i gamma_i.

Even multiplication gives R gamma(v) R†=gamma(Uv). This also implements an ordinary rotation by pi in each orthogonal paired plane, by native bilinear pulses exp[(pi/2) gamma(b_1)gamma(b_2)] etc. These bilinears are linear combinations of the actual 28 native torus-pair generators, not a new operator alphabet. Their coefficients and pulse sequence are supplied by the tested Clifford maps.

For the real projective lift the exact Spin(8) rotors obey, after generator-sign correction on the adjacent relations,

    R_i²=I,  (R_i R_(i+1))³=I,
    (R_i R_j)² = Omega,     |i-j|>1.

The last equation holds for all three disjoint pairs and all seven half-filled-preferred assignments (21 exact central identities). The full generated group for the representative has order240. Its vector action sees Omega as -I; one half-spin sees +I and the other -I. The positive half-spin is an ordinary S5 representation; the negative half-spin remains projective. Its ordinary character is not the former active two-copy-standard character: it decomposes as the 5-dimensional unordered-pair residual irreducible plus one trivial representation and two signs. Thus the periodic companion is an actual representation of the same exchange operators, not an independent arbitrary eight-state system. The standard mathematical setting of the spin double cover and the vector/half-spin center exchange is established; see [Knus, Notes on triality](https://people.math.ethz.ch/~knus/papers/lens.pdf), [Schur covers](https://web.math.ku.dk/~olsson/manus/BNOT-Schur_covers.pdf), [Majorana Clifford parity](https://arxiv.org/abs/2407.11319) and [the octonions](https://math.ucr.edu/home/baez/octonions/node7.html).

For the ordinary vector lift, directly lifting to the two *usual* spinor representations and adjusting global generator phases gives periodic signs in both, but their S5 representations are 6+1+sign and 4+(4 tensor sign), respectively. Neither usual-spinor representation alone has the earlier two-copy-standard noiseless qubit. This is a useful constraint: simply adding the two chiralities without choosing the representation interface misses the protected logical multiplicity.

## 3. An explicit triality-related physical parity pair, preserving the active qubit

Triality permits choosing the frame vector representation as one physical eight-dimensional half-spin, with one of the other eight-dimensional representations as its companion. Rather than merely citing triality, construct the active-spin inverse explicitly.

Let A_ab=gamma_a gamma_b/2. In the physical even-parity block the invariant real structure is C K, where C is the exact three-qubit Pauli matrix YXY and K is complex conjugation. Set

    T = (I+C)/2 + i(I-C)/2.

Then T T^T=C and T† A_ab^+ T are real skew matrices of squared Frobenius norm 2; they give a complete orthogonal basis of so(8). For a real frame-plane rotation K_0=u v^T−v u^T, form the native full Spin(8) generator

    L=sum_ab [-Tr(T† A_ab^+ T K_0)/2] A_ab.

Its active even block is T K_0 T† exactly. Its complementary odd block obeys L_-²=-I/4, so the plane rotor exp(pi L) is obtained by an exact polynomial on each block: T(I+2K_0²)T† on the active sector, 2L_- on the companion. This gives full native 16x16 rotors for the actual frame generators without a fitted Lie matrix logarithm. The direct construction is evaluated in plane coordinates and the recovered dyadic matrices are certified exactly to be unitary, to implement the active action, and to preserve the real Majorana span under conjugation; since the active action is real in the invariant real form, any global Spin phase ambiguity is ±1.

The real basis has two important orientation choices, T and T diag(-1,1,...,1). Exact direct physical reconstruction of the representative projective generators gives the following centers:

| Real orientation convention | Active physical parity block | Companion physical parity block |
|---|---|---|
| T | -I | -I |
| T diag(-1,1,...,1) | -I | +I |

All three disjoint commutator relators give the displayed signs. Thus the second orientation realizes exactly the previous desired pair: eight frame-sensitive twisted flavors and eight neutral periodic companion flavors. In the ordinary case the companion relative generator phase is adjusted by a parity-controlled scalar, followed by parity-conditional signs to make the adjacent Coxeter relations exact. All those operations preserve total parity. The active block is conjugate to the original ordinary vector recoupling and retains commutant dimension4 (one noiseless qubit), while the full pair has the periodic sign on both. These conditional phases are prescribed frame controls, not generated by bilinears alone; the central disjoint signs are unaffected by them.

This is the most useful connection: the triality-related pair V⊕S+ can be the two physical chirality blocks of **one** native full Majorana spinor carrier. Its projective central sign acts - on the active block, + on its partner. Combined with equal masses forced by the actual native odd orientation symmetry (under the corresponding triality identification), this supplies the representation content of the precisely balanced previous Casimir model. For each winding the pair character is 8[1+(-1)^w] rather than an arbitrary sum of two different species. The positive-sea, fixed-charge spin-structure comparison in the preceding packet therefore has a concrete native operator representation. The promotion of this internal representation to a spatial Dirac field, its conserved charge occupancy, the spatial implementation of relator holonomies as boundary conditions, and an interaction that actually maintains the equal-mass symmetry remain independent physical premises.

## 4. New obstruction: naive unrestricted triality cannot select the stable branch

The first real orientation choice above is physically consequential. It gives both parity blocks antiperiodic for projective holonomy. Its negative Casimir collapse is not prevented by the previous finite charged sector. Thus if these two triality orientations are both free competing physical sectors, the earlier ordinary/FCC global selection cannot directly be claimed; it applies to the balanced orientation or an imposed admissible stable sector.

An abstract version is illuminating. The three eight-dimensional irreducible representations V,S+,S− of Spin(8) carry the three nontrivial characters of its center Z2×Z2. Every nonidentity central element is + on one and − on the other two. Any fixed pair of different triality representations is balanced for two central elements, and both-twisted for the third. All three reps together are worse for the matched-mass stabilizing inequality: for every nontrivial center there are eight periodic and sixteen twisted colors, ratio 1/2. This is below the previously derived strict threshold 7/8. Complete triality symmetry of this fermion species set therefore leaves a collapse channel; at fixed positive equal mass and finite charge it needs at least seven additional center-neutral colors to make 8+n_0 > (7/8)16. Equality at six neutral colors still has the negative subleading energy divergence demonstrated in the preceding packet. This is an exact representation/statistics no-go, not a claim about arbitrary interacting Spin(8) matter.

The native odd orientation swap is an O(8) outer operation interchanging the two *physical* half-spin characters and preserving the original vector character. It can exchange which member of a balanced pair is periodic; it cannot change a central element acting -I on both into one acting with opposite signs. Thus the native parity-exchange symmetry enforces equal masses but does not by itself choose the correct triality frame class.

A genuine selection principle still has to restrict the allowed central holonomy or supply sufficient neutral content. The current work derives the previously missing balanced 8+8 representation from the native Majorana/torus system under an explicit triality identification, shows how the actual protected frame qubit may survive in that realization, and exposes why an unconstrained completion of all triality sectors does not automatically stabilize space.
