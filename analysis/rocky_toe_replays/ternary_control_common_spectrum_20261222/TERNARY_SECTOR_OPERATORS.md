# Rank-one 3+3+1 geometry realizes a flux register, parity-restricted control, and a protected algebraic closure discriminator

Pinned 45fbf44a [recursive seven-point construction](https://github.com/wilcompute/W33-Theory/blob/45fbf44a5c40297c6f8d1c192720b86308c7b858/analysis/rocky_toe_replays/recursive_seven_stable_bundle_20261222/RECURSIVE_SEVEN.md). Prior repository work on temporal gauging and geometry holonomy was searched; this explicit reduction uses the two projective q-point families from the newest recursive geometry. Background odd-field Weyl convention in [Gross](https://arxiv.org/abs/quant-ph/0602001). Construct a two-qudit Weyl representation of the actual symplectic vectors. This supplies the representation and controllable Hamiltonian coefficients, not a derivation of a physical gauge interaction or hardware control.

## 1. Equal sums of the two q-point families form an EXACT magnetic plaquette

In canonical coordinates use symplectic basis u,f,v,g with pairings <u,f>=<v,g>=1. The two families and distinguished singleton are precisely
A_i=f+i u, B_j=g+u+j v, C=u+r v, r!=0.
The pairing between A_i and B_j is -1 for every i,j; within a triple it changes with index difference. Let Z|x>=ω^x|x>, X|x>=|x+1>, and W(a,b)=ω^(-ab/2) Z^a X^b with 2 inverted modulo q. Tensor the Weyl operators on two qudits. Then direct finite Fourier summation gives
F=(1/q) Σ_i W(A_i)= |h+1><h|⊗I,
G=(1/q) Σ_j W(B_j)= Z⊗|h+1><h|,
h=−1/2 in F_q.
The central address operator is W(C)=Z⊗Z^r.

Consider H=F+F†+G+G†. Exactly four computational states with both coordinates in {h,h+1} form one square. Its horizontal hopping is one, vertical hopping is ω^x; the oriented product around the square is ω. The other components are 2(q−2) independent dimers and (q−2)^2 isolated vertices. The four square eigenvalues are ±2 cos(π/2q), ±2 sin(π/2q). Full finite spectra for q=3,5,7,11 were checked against this block decomposition. At q=3: one square threaded by a third-root flux, two dimers and a singleton. This is a 4+2+2+1 decomposition of the nine-state Hilbert space, rather than assuming seven geometry labels are seven independent qutrits. The flux comes directly from the rank-one cross pairing in the selected seven-point set. The input is equal-weight phase-sensitive Weyl hopping, not the projected classical selector Hamiltonian of the preceding pass.

## 2. A four-pulse coherent entangling loop, no imported controlled gate

At q=3, the active indices h=1,h+1=2 are a two-state subspace in each qutrit. Let Ux=e^{-iπ(F+F†)/2}, Uy=e^{-iπ(G+G†)/2}. Each swaps its active coordinate with phases but acts trivially outside that pair. Their group commutator Ux Uy Ux† Uy† returns every computational label unchanged. It is identity whenever a coordinate is zero, and on the active square gives diag(ω^-1,ω,ω,ω^-1), in the ordered (1,1),(1,2),(2,1),(2,2) labels. Exact phase arithmetic mod12 checks every state, and the loop has order three. On independent active |+> states the Schmidt eigenvalues are 3/4 and 1/4, so the resulting pure-state entanglement entropy is 0.811278 bits. This is a conditional continuous pulse construction, not automatic autonomous time evolution or a protected logical gate. Both inverse pulses are supplied.

## 3. How much control does the seven-point algebra actually supply?

Use the Weyl commutator rule: [W(v),W(w)] is a nonzero multiple of W(v+w) exactly when <v,w>≠0, otherwise zero. If independently available real and imaginary quadratures are supplied for each selected axis, complexification includes both W(v) and W(-v). Exact label closure over F3 for every nonempty subset of the seven directions gives:
- all 7 singletons generate 2 nonzero directions;
- all 21 pairs generate 8;
- two triples (the dependent triples) generate 8, 33 other triples generate 24;
- 8 quadruples generate 24, 27 quadruples generate all 80;
- all sets of ≥5 generate 80.
Thus four axes are necessary and sufficient for su(9) control with both quadratures. The 27 minimal bases are exactly quadruples containing neither full dependent triple. Their combinatorial parameterization: choose an omitted index from each triple for the nine type 2+2 bases; choose omitted index from one triple and selected index from the other plus C for the remaining two families of nine. The C3×C3 translation action has three 9-element orbits. This is NOT an equivariant H27 construction: no native symmetry permuting these three families has been obtained.

The equal coherent sums are much more restricted. Exact modular Lie-word elimination over five splitting primes (7,13,19,31,37) proves the following lower bounds over characteristic zero (nonzero minors after reduction of the Z[ω] words certify independent integral Lie words). Corresponding upper bounds follow from invariant blocks:
- Three cosine controls F+F†, G+G†, W(C)+W(C)†: rank 9. The active square splits into two parity sectors of dimension two each (global inversion sends x,y→−x,−y). Each dimer admits only one hopping generator; the isolated state contributes only the common diagonal trace direction. Both square blocks are traceless under hopping, and the cosine diagonal has one common nonzero block-trace pattern. Upper bound 3+3+1+1+1=9.
- Both quadratures of these three summed controls: rank 22. The four-state square can have su4; two dimers su2 each; only the one common trace pattern survives. Upper bound 15+3+3+1=22.
- Seven individually addressable cosine controls: rank 40. All commute with global inversion, because inversion sends W(v)→W(-v); parity dimensions are 5 and 4, so traceless centralizer is s(u5+u4), dimension 25+16−1=40.
- The same seven individual cosine controls plus a SINGLE sine quadrature, on any one of the seven axes: full rank 80, the entire su9. This is a symmetry-breaking control result, not a claim the symmetry breaks spontaneously.

These are exact rank certificates for the supplied control algebras (five modular fields agree), not statements about pulse efficiency or fault tolerance. They separate a natural symmetric exchange gate, an entangling loop, and universal continuous control as different capabilities.

## 4. Small adjacency cross-check prompted by the tetrahedron/Csaszár/Szilassi observation

The [Császár](https://en.wikipedia.org/wiki/Cs%C3%A1sz%C3%A1r_polyhedron) and [Szilassi](https://en.wikipedia.org/wiki/Szilassi_polyhedron) descriptions explicitly distinguish complete vertex adjacency and complete face adjacency, and the tetrahedron has both. These concrete Euclidean polyhedra are important, but the underlying *abstract surface maps* admit more examples than known straight-edged planar-faced realizations. The cyclic quadrilateral map on Z5 with faces (i,i+1,i+3,i+2) has V=F=5,E=10, chi=0 and exactly one edge per pair of distinct faces. All vertex links are circles, all edge orientations cancel. It has both adjacency properties as an abstract map; known toroidal K5 self-dual embeddings appear e.g. [Schluchter–Schroeder](https://ejgta.org/index.php/ejgta/article/download/268/pdf_53). This is not a claimed Euclidean polyhedron. For both complete properties in a simple closed orientable map (each edge shared by two distinct faces, each face pair shares one edge), V=F=n and g=(n−1)(n−4)/4. In contrast the cyclic Császár triangulation has all 21 primal edges and only 21 of 91 possible dual adjacencies; duality reverses these roles for Szilassi. This is a contextual control, not a new focus replacing the other research fronts.

## 5. The 27 minimum generating bases are a new exact basis-switching graph (not H27)
Make each of the 27 minimal four-axis choices a vertex; join when one axis can be exchanged while retaining a minimal generating basis. Its exact characteristic polynomial is
λ^9(λ+3)^8(λ²−3λ−6)^4(λ²−12λ+24).
Nine vertices without the central singleton have degree eight; the eighteen including it have degree ten. The three 9-element families give equitable quotient [[4,2,2],[2,4,4],[2,4,4]]. Therefore this graph is not a Cayley graph of H27 (or any group acting regularly by graph automorphisms): its degrees are not uniform. Nor is it the regular Schläfli or its complement. This is an explicit control-choice graph with a spectral census rather than an H27 claim from the number 27. The translations C3×C3 act in three orbits. It could be used to optimize switching between equally powerful minimal controls; single-axis exchanges are abstract changes of the available axis set, not unitary physical moves.
