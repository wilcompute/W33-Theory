# Four exchange directions, routed matter and a conditional selection theorem for spatial dimension

## Context and novelty

Commit [eabe97f](https://github.com/wilcompute/W33-Theory/commit/eabe97f750978eda81818d42c1fd4aecb90e8c86), Life L1571, found that filled adjacency hopping on a variable degree-six graph did not prefer a cubic lattice. Its preceding L1560–L1563 give four protected affine/projective directions and a tetrahedral stiffness relation; neither imposes a spatial dimension. Parallel [8bcb7c74](https://github.com/wilcompute/W33-Theory/commit/8bcb7c74d982bf90916d3a5b8c920b9e7c78bc6b), pass 13162, improves growing Regge worlds but its gauge-flow lattice simulation explicitly sets three spatial directions. This independent test starts instead from an arbitrary matching graph: no lattice coordinates, Euclidean dimension or translation symmetry are in its definition. It borrows the previous native dart-fermion selection mechanism (fbe2842e5) but routes through three different exchange labels rather than supplied faciality. The repository search for diamond lattice colored-hexagon commutation returned no matching excerpt; broad "diamond" results include earlier Q4-diamond and causal-diamond work, which concern other constructions. This does not establish historical nonduplication.

The mathematical setting is related to established crystallography. Sunada's [Topological Crystallography](https://doi.org/10.1007/978-4-431-54177-6) describes standard realizations and maximal abelian covers; the diamond net is the maximal abelian cover of the graph with two vertices and four bonds. Thus identification of that cover with diamond is established, not a new crystallographic discovery. Benjamini and Ellis, [On the structure of graphs which are locally indistinguishable from a lattice](https://doi.org/10.1017/fms.2016.30), show local-to-global rigidity for lattices. The contribution here is an exact variable-matching matter vacuum selector, a matching-quotient theorem, and a finite-volume entropy and spectral comparison using the four native labels.

## 1. A purely combinatorial exchange model

Take two families A and B of n sites each and four exchange species. Each species is a perfect matching between A and B, a permutation P_i:A→B for i=0,1,2,3. Matchings are disjoint so the graph is simple, and we require connectedness. There is no preassigned spatial coordinate. Four species are supplied as motivated by the protected four-direction geometry; no derivation of their cardinality or bipartiteness is claimed. A change of B indexing puts P_0=I. Define T_i=P_0^{-1}P_i, i=1,2,3.

For each unordered triple of distinct species i,j,k, follow its three colors twice, alternating between A and B. From A, the word i,j,k,i,j,k is the permutation
R_{ijk}=P_k^{-1}P_j P_i^{-1}P_k P_j^{-1}P_i.
For triples containing 0, the condition R=I is exactly pairwise commutation of T_i,T_j. Conversely all four triple routes close if the three T commute. Rotating or reversing a triple generates conjugate/inverse route permutations, so the three-color closure energy can be defined symmetrically under all four labels.

**Flatness theorem.** On a connected four-matching graph, closure of these local six-step routes is equivalent to the graph being the two-sublattice diamond cover associated to a finite quotient Z^3/L. Indeed the commuting T_i give a transitive Z^3 action on A by connectivity. Every stabilizer equals L because the acting group is abelian, so A is identified with Z^3/L; B is identified by P_0. The four neighbors of x∈A are x,x+e_1,x+e_2,x+e_3 in B. Conversely this graph obeys all route closures. The rank-three *infinite cover* arises as three relative translations among four exchange matchings. In general q exchange species give Z^{q−1}/L: this calculation does not select q=4 among arbitrary possibilities. Degenerate finite quotients can remain thin or effectively lower-dimensional.

## 2. Matter selects local route closure without a completed-loop projector

For each unordered triple supply an internal six-stage routing label. Stage s→s+1 moves along its next color matching, in alternating A/B direction, cycling the three colors twice. Forward routing X is a permutation on 6n one-particle modes. Its permutation cycles have lengths 6m exactly when R has cycles of lengths m. The fixed diagonal Γ is +1 on even stages, −1 on odd stages, so Γ anticommutes with X+X†. Use a local microscopic matter Hamiltonian on this enlarged graph,
H = Δ Γ − h(X+X†), Δ,h>0.
There are four independent copies, one for each unordered triple. Each hop needs only its internal stage and the neighboring colored exchange; no operator explicitly recognizes whether a completed hexagon closes. The internal six-stage route register and filled fermionic vacuum are supplied and count as real resources.

By diagonalizing the square on one sublattice, the occupied negative-band energy on a cycle 6m is
E_{6m}=−Σ_{k=0}^{3m−1} sqrt(Δ²+2h²+2h² cos(2πk/(3m))).
For any m>1 this obeys E_{6m}>m E_6. Here is an all-coupling proof. Factor
s+Δ²+2h²+2h² cosθ=C_s(1+2ρ_s cosθ+ρ_s²), 0<ρ_s<1
for s>0. The log determinant for 3m modes, apart from 3m log C_s, is 2log[1−(−ρ_s)^{3m}]. Per mode this is strictly less than the m=1 case when m>1: bound the numerator by 2log(1+ρ_s^{3m}) and note log(1+ρ_s^{3m})/m < log(1+ρ_s³). The representation
sqrt(λ)=(1/(2π))∫_0^∞ s^{−1/2} log(1+λ/s) ds
converts that strict inequality of averaged log determinants to the asserted negative vacuum energy inequality. Hence the absolute minimum on graphs admitting at least one flat configuration occurs exactly on the flat graphs, at every positive h and Δ. This is a static ground-energy selection, not an autonomous birth or annealing proof.

At weak hopping, the first defect penalty appears at sixth order. Set D(P)=Σ_{triples} #{x:R(x)≠x}. The trace-two and trace-four terms are constant; trace-six gains 12 per fixed route (an oriented six-ring counted in both directions with six starts). Since the coefficient of Tr(X+X†)^6 in the filled energy is −h^6/(32Δ^5),
V(P)−V_flat = 3h^6 D(P)/(8Δ^5)+O(nh^8/Δ^7).
Unlike the failed adjacency occupation comparison, matter here senses relational *order*, not just undirected adjacency.

Executable census (fixed P0=I): n=4 has 24 simple graphs, all flat; n=5 has 1,344 simple connected variable matching graphs, 144 flat, 960 with D=14, 240 with D=20. The first excited matter gap at h=.43, Δ=1 is 0.015729676. Actual dense one-particle diagonalization on random matchings (5,7,11 sites per sublattice, three h values, 180 total) agrees with the cycle formula to 2.85e−14. A sample flat n=61 graph has 4,941 legal single-matching transpositions; all leave the minimum (549 have D=11, 4,392 have D=12). This proves one-switch stability in this test, not a barrier extensive in n or a kinetic mixing guarantee.

## 3. Entropy distinguishes extended from thin flat sectors

Even flat matching graphs can be thin. At prime n=p, any index-p subgroup L of Z^3 is the kernel of a nonzero linear form a modulo p, up to nonzero scaling. All connected marked flat quotient types correspond to the p²+p+1 points of the projective plane over F_p. Simplicity requires 0,a_1,a_2,a_3 distinct, so there are exactly (p−2)(p−3) simple marked quotient types (normalize a_1=1). Each has exactly (p−1)! realizations on a labeled A set with the P0-fixed B labeling: the centralizer of its regular p-cycle action has size p. Thus, *conditional on choosing uniformly over the simple labeled flat minimum graphs*, the quotient types are equiprobable.

On one sublattice a two-hop move is an A3 root step e_i−e_j in four-coordinate sum-zero representation. The word norm of v∈Z³ is r(v)=(|v_1|+|v_2|+|v_3|+|v_1+v_2+v_3|)/2; the ball size in the infinite cover is
B(R)=1+Σ_{j=1}^R(10j²+2) = 1+(10/3)R³+5R²+(11/3)R.
The shell formula follows by selecting positive and negative support among four entries and composing their equal total j. It is the graph of nearest neighbors of the FCC root lattice on one diamond sublattice.

An A-sublattice ball of radius R embeds without vertex identification precisely if L contains no nonzero vector of norm ≤2R (difference of two radius-R vectors). For each such vector not zero modulo p, the annihilating forms are a projective line containing p+1 points. For 2R<p, a union bound over opposite vector pairs gives
Pr(ball fails to embed | simple flat) ≤ [(B(2R)−1)/2]*(p+1)/[(p−2)(p−3)].
In particular any R=o(p^{1/3}) has failure probability →0. This is a conditional statistical selection of increasingly large regions with *three-dimensional volume growth* from local matching rules, without assuming prior positions. It is not true for each individual graph, nor does the proof establish the uniform equilibrium distribution or the mixing needed to attain it dynamically. The coefficient in an R proportional to p^{1/3} must be sufficiently small to get a useful bound.

Exact enumeration of prime flat sectors gives:
- p=31: 812 sectors, median shortest relation norm 3;
- p=101: 9,702 sectors, median 4;
- p=401: 158,802 sectors, median 5;
- p=1601: 2,555,202 sectors, median 9; 92.9370% contain an injective radius-two FCC ball of 55 vertices (union lower bound 90.3449%).
All counts use primitive integer vectors; for shortest relation radius below p dividing by their gcd preserves the congruence. The radius-two ball here means an injective vertex map, not necessarily an induced graph on its outer boundary (which would require excluding norm 2R+1 relations).

## 4. Independent dynamical spectral discriminator

In a flat quotient, the nearest-matching combinatorial Laplacian has Fourier eigenvalues
λ_±(k)=4±|1+exp(ik_1)+exp(ik_2)+exp(ik_3)|.
The abstract infinite-cover acoustic branch is quadratic, λ_−=k^T(4I−11^T)k/8+O(|k|^4). If one installs the unique label-permutation-invariant centered unit frame (a regular tetrahedral Gram matrix), its physical edge vectors δ_i obey Σδ_i=0, Σδ_iδ_i^T=4I/3; in physical reciprocal coordinates λ_−=(2/3)|q|²+O(|q|^4). Hence a supplied harmonic nearest-edge dynamics ω²=Kλ has a common isotropic sound cone at low momenta. The restoring law, time and energy scales, and physical interpretation are additional inputs.

At prime p the momenta are k=2πj(1,x,y)/p. The thin flat comparator x=2,y=3 has λ_gap∼10π²/p². For a typical uniformly sampled simple flat sector the natural gap scale is p^{-2/3}; this can be justified without numerical fitting. Let r be the centered integer representatives of j(1,x,y) modulo p. Then λ_- ≥2||r||²/p², from 16−|Σe^{ik_i}|²=2Σ_{i<j}(1−cos(k_i−k_j)), with k_0=0. The chance some nonzero r lies in [-M,M]^3 is at most ((2M+1)^3−1)/[2(p−2)(p−3)] because each such vector specifies at most one projective line of momenta, identifying opposite vectors. Thus λ_gap is not o(p^{-2/3}) in probability. An upper bound O(p^{-2/3}) is universal by partitioning the p momenta into floor((p−1)^(1/3))³ boxes and taking the difference of two in one box, using λ_-≤4π²||r||²/p². The thin sectors are exceptional, not excluded.

150 sampled sectors at each size gave median gap times p^(2/3) of 5.8434, 6.1053, 5.8367, 5.7749 for p=101,401,1601,6421. Thin gap×p² tends to 98.6960=10π². These diagnostics distinguish spatial dimension through finite-volume dynamics as well as ball counts, despite exact degeneracy of the static matter selector.

## Boundaries and replay

Run python space.py to regenerate space.json (NumPy, SciPy). The route Hamiltonian selects an abelian cover when four globally distinguished species and their six-stage routing matter are supplied. Those are major physical assumptions: no derivation of four species, frame gauge synchronization, closed quantum graph growth, relaxation/mixing, actual gravity, spatial manifold in every ground state, Lorentz symmetry, or TOE is claimed. A high-value next step is local S4 frame links with nontrivial holonomy and their explicit coupling to the four-direction protected code, then entropy/kinetics of graph-changing dynamics rather than a static graph-weighted ensemble.
