# Tetrahedral projective geometry from integral toroidal winding lattices

## Earlier work and established mathematics
BT805 (analysis/bt805_pg32_tetrahedron_model.py) already identifies the 15 nonempty subsets of four vertices as the points of PG(3,2), adding by symmetric difference: 4 vertices, 6 edges, 4 faces and the cell. Its 35 projective lines are triples {a,b,a+b}. It also enumerates the 30 Steiner triple systems on seven labels and finds exactly two invariant under the chosen seven-cycle; their union gives the 14 triangular faces of the Császár map. Pass295 (analysis/w33_pass295_tetrahedron_the_middle.py) establishes the tetrahedron hinge: it has both vertex and face complete adjacency, while the Császár and Szilassi distribute those conditions. The uniqueness requires strict polyhedral intersections (see analysis/TOE_20261204_TOROIDAL_OSCILLATOR_ARCHAEOLOGY.md, which includes a non-strict abstract counterexample). That report already contains the eight distinct torus flat spaces with pairwise trivial intersection; the previous pass added phase-sensitive tomography.

The 8-fold action on the unoriented Heawood face systems was previously corrected in analysis/w33_heawood_toroidal_orbit_correction.py: GL(3,2) of order 168 alone acts transitively, and the graph group of order 336 contains the bipartition-exchanging duality coset. The standard Klein correspondence of PG(3,2) and three-qubit Pauli space, including the Fano flags/antiflags split 35=7+7+21 and 28, is established in [Lévay et al., 2008](https://arxiv.org/abs/0808.3849). This packet does NOT claim those general finite geometries as new. Other relevant work: analysis/MARCELIS_DEEP_CRAWL_2026_09_09.md, analysis/w33_20261029_conwell_k8_erasure_radon_selector.py, and [Ceballos–Doolittle generalized Heawood tori](https://arxiv.org/abs/2307.11859). The additional object is the actual integral winding lattice and its Smith-defect classification, giving an explicit equivariant identification independent of count coincidences.

## 1. Integral rank and torsion
Using actual six-cycles from the 16 flat Heawood rotation systems, group opposite rotations into eight distinct face systems T_i. Fix a spanning tree, giving the free integral link-angle coefficient lattice Z^8. For each torus, define L_i=ker_Z(F_i), with its seven oriented face rows F_i written in the eight chord coordinates. Exact Smith invariants of every F_i are six ones; row reduction gives a primitive rank-two integral null basis. Thus L_i is the full flat winding lattice for that face system, not a selected pair of modes.

For every nonempty subset S, form L(S)=sum_{i in S} L_i in Z^8. Compute the full Smith normal form of the matrix of integral generators, all 255 cases. The census is:

| Number of tori | Number of subsets | Rank / nonunit Smith factors |
|---|---:|---|
|1|8|2, none|
|2|28|4, none|
|3|56|6, none|
|4|70|42 rank 7 saturated; 28 rank 8 index seven|
|5|56|8, none|
|6|28|8, none|
|7|8|8, none|
|8|1|8, none|

Four versus four is the unique obstruction threshold. Complementing S preserves its type. Of the 35 unordered equal partitions, exactly 21 have rank-seven saturated lattices on both sides; exactly 14 have rank-eight lattices of index seven on both sides. The rank classification holds over every finite field except characteristic seven, where ALL 70 four-subsets have rank seven. This is not a sampled field pattern: the integer Smith factors are 1^7 or 1^7,7. In characteristic seven the 70 annihilator lines are all distinct; complementary normals are independent. For the 42 integer rank-seven halves the primitive annihilator is a physical cycle chain (lifted back across the tree); all 42 have sixteen nonzero link entries, with absolute coefficients 0,1,2. Each of the two chains for an edge-type partition is zero on the distinguished edge, and they share twelve nonzero support positions.

Hence the quotients Z^8/L(S) are respectively Z and Z/7. With shifts reduced modulo N the quotient is Z/N or Z/gcd(7,N). If allowed exchanges are shifts generated only by these four torus windings, those quotients are exact conserved labels. The integer seven emerges as a determinant, not as an assigned clock dimension. This is conditional on restricting allowed shifts; allowing a fifth torus kills the quotient.

## 2. All 35 PG(3,2) lines from toroidal dynamics
Construct all 168 Fano collineations and the 168 bipartition-exchanging automorphisms of the Heawood graph. Act on the eight actual face systems by cycles, then on their 35 complementary partitions. The full group has orbit sizes 21 and 14; the collineation subgroup has 21,7,7. The rank-seven partition orbit has identical point stabilizers to the graph-edge action, and the index-seven orbit has identical stabilizers to the graph-vertex action. Explicit equivariant maps are verified for 336*35 cases (not merely orbit-size matching).

Now represent PG(3,2) by the tetrahedral 4-bit cells. Fix a Fano plane H=F2^3 and a point r outside it. Points and lines of H model the two sublattices of Heawood. Every line of PG(3,2) either is in H (7), passes through r (7), or is of the form {p,r+x,r+x+p} for a unique flag p contained in the line spanned by p,x in H (21). This partitions the 35 projective lines exactly as the preceding lattice calculation. Map the fourteen vertex-type partitions to the seven through-r lines and seven in-H lines; map the edge-type partitions to these 21 flag lines. ALL 595 distinct pair comparisons agree:
    two four-versus-four partitions are polar-orthogonal (even overlap between chosen halves)
    if and only if their projective lines meet.
Complementing a half does not change this parity. The computed correspondence agrees with Plücker coordinates p_ij=a_i b_j+a_j b_i (mod 2). On the six tetrahedral edge coordinates the Klein quadratic form is q=p12 p34+p13 p24+p14 p23. The map extends linearly from the singular four-versus-four partitions of the even subset quotient F2^8_even/<11111111> to all 64 binary vectors. All 4096 polar evaluations agree exactly; the quadratic form is preserved as q([S])=|S|/2 mod2. This invokes the well-known exceptional orthogonal description, but supplies its concrete realization by torus winding lattices.

The 14 full-rank partitions each specify two separate four-element packets of torus realizations. At the selected Heawood vertex, its stabilizer is S4 (24). Its index-two subgroup A4 acts transitively on each half, and the stabilizer of any member in one half fixes precisely one in the other. Matching those members gives four paired labels. Every even S4 permutation preserves the halves, every odd one exchanges them. All 24 induced permutations on the four labels are distinct. This is a literal two-tetrahedral orientation action embedded IN the eight torus geometries. It is a vertex-stabilizer representation, not an assertion that arbitrary permutations of four tetrahedral coordinate axes in PG(3,2) preserve the chosen graph. The same argument applies equivariantly at each of 14 vertices.

## 3. An operator realization: 28 pair exchanges, 35 four-body directions
The 28 unordered pairs of torus realizations (as opposed to four-versus-four partitions) are explicitly equivariantly identified with the 28 nonincident point-block pairs of the Heawood graph: the three-path qutrit interferometry tests from the preceding pass. The stabilizer dictionary agrees for all 9408 comparisons. In the even subset quotient each of these pairs is nonsingular, q=1. Together with the 35 four-versus-four partitions, they are all 63 nonidentity classes, the standard three-qubit Pauli label space.

For a physical comparator, assign eight Majorana operators γ_i to the eight torus labels, and fix even fermion parity of the four complex-fermion modes. The even sector dimension is eight. Products over even subsets are identified up to signs by complementation; representatives give 64 orthogonal Hermitian operators, each squares to I. Their commutation is exactly (-1)^|S∩T|, the same polar form as the Klein map. All 4096 pairs verified in actual 16-dimensional Jordan–Wigner matrices compressed to the dimension-eight even sector. The 28 bilinears generate the 28-dimensional spin(8) algebra there; any one quartic with all bilinears generates all 63 directions of su(8) by Pauli-label commutators. This is a supplied fermionic implementation and known Lie-algebra principle, NOT a derivation that toroidal geometries intrinsically ARE Majorana fermions, nor that the three-path photonic observables equal the bilinears. It identifies a well-defined algebra to test by an actual interface between the photonic phase experiment and a protected parity register.

## 4. Quantum update spectrum from the integer lattice
A translation-invariant comparator acts on the cyclic flux register (Z/N)^8. For each enabled torus j include all N² shifts of its two-dimensional winding module with equal weight in a positive Hamiltonian sum over I-T_a. Because inverse shifts occur with equal coefficient the Hamiltonian is Hermitian. Its Fourier eigenvalue is N² for each active torus (character nontrivial on L_j) and zero otherwise. For a fixed four-subset, counts of characters annihilating any k prescribed modules are N^(8-2k) for k<=3; for all four the number is N for edge type and gcd(7,N) for vertex type. The binomial inversion of these counts gives the entire spectrum, confirmed by direct Fourier census of all 3^8 characters. For N=3:
| E | edge-type count | vertex-type count |
|---|---:|---:|
|0|3|1|
|9|24|32|
|18|396|384|
|27|2040|2048|
|36|4098|4096|
For N divisible by seven both types retain a nontrivial seven-valued residue if N=7, but differ for other N, e.g. N=14. In Z^8 the conservation distinction is infinite versus finite. All five selected modules together generate the full integer lattice. Uniform shifts of entire winding modules are supplied global controls, not derived local propagation. This model connects topology selection to explicit logical constraints, not a new particle mass or physical gauge coupling.

Replay: python tetra.py (NumPy, SymPy); all results printed as JSON. The script reads no prior frozen certificate. Parallel pass 13163 reservation and current Life v0.127 were checked. The established prior 8-fold flat-space result is deliberately credited.
