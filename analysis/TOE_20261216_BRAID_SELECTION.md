# When optimal transfer forces the braid equation

16 December 2026. The starting point was the failure of the [bare adjoint switch](TOE_20261216_EXCHANGE_FRONT.md) on 3,118,080 phase-sensitive triples. This note keeps the phase as a state variable and tests what the same pulse does to the E6 cubic and to propagating doublets. The proofs are for specified finite systems. They make no priority claim.

## 1. A selection principle for reversible exchange

Take a finite connected layered graph from a single source to a single sink at distance d, with links only between consecutive layers. Put a strictly positive unit flow through it. Write m_x for total flow at a vertex and f_xy for a forward edge flow. Attach equal k-dimensional data spaces at the vertices. Give each forward edge from layer j the block

\[
 H_{yx}=\sqrt{(j+1)(d-j)}\,\frac{f_{xy}}{\sqrt{m_xm_y}}\,U_{yx},
\]

with U unitary. Reverse edges carry adjoints. Use zero onsite terms and hbar=1. The flow is a supplied allocation of resources. It can be the marginal of any full-support measure on directed paths.

**Theorem.** Perfect transfer of every input in time pi/2 occurs exactly when every directed source-to-sink path has the same ordered unitary, including its phase. The dimension that can transfer perfectly at this time equals the dimension of inputs on which all path products agree.

**Proof.** The scalar matrix replacing every U by 1 has a radial chain on the layer vectors with components sqrt(m_x), by flow conservation. Its couplings are the displayed square roots, hence its top eigenvalue is d with strictly positive eigenvector proportional to sqrt(m_x binomial(d,j)). This is the Perron eigenvalue. For any data vector the Rayleigh quotient is bounded above by the scalar one on the vector of block norms. Bipartiteness gives the lower bound -d. Equality at d requires the Perron norm profile and exact parallel transport of normalized vectors along every link, by equality in each real Cauchy inequality. Thus the top eigenspace is isomorphic by source evaluation to the subspace of consistent inputs. Every vertex has a continuation to the sink, so endpoint agreement implies agreement at each vertex.

Conversely a consistent input carries a copy of the radial chain and transfers with phase (-i)^d. If an input transfers at pi/2, the [spectral moment bound](TOE_20261216_TRANSFER_RIGIDITY.md) forces spectral endpoints -d and d with masses 2^-d. Projection onto the top eigenspace has squared norm 2^-d times the squared norm of the input's component in the consistent subspace, by the normalized Perron profile. That component must exhaust the input. This proves both statements, even for one input and for coherent superpositions with a reference.

Applied to the hypercube with uniform path flow this forces square consistency. Applied to the weak order on permutations, direct an adjacent swap toward increasing inversion number and stop at the reverse permutation. Every reduced path has length d=n(n-1)/2. For a common two-register gate R, disjoint operations commute automatically. The remaining condition is precisely

\[
 R_{12}R_{23}R_{12}=R_{23}R_{12}R_{23}.
\]

Necessity is already visible for n=3. Sufficiency uses the reduced word property of Coxeter groups, or induction sorting the last strand to one side by commuting distant swaps and applying the three-strand relation. Thus the demand for fastest all-input transport on this architecture selects a law of exchange. It does not select a unique R. Identity and ordinary swap are controls. Every flat family is gauge equivalent to the scalar clock with a changed endpoint frame.

[Clock replay](toe_20261216_braid_clock.py) uses uniform reduced paths. Forward and backward dynamic counts give f_xy and m_x. It checks a test word at every incoming edge and evolves the scalar clock for n=3 through 8. For n=8 there are 40320 vertices, 141120 edges, 48608795688960 paths and d=28. Scalar transfer error is below 2e-15. This is a compressed verification, not a simulation of 240^8 data amplitudes. For n=3 the bare switch discrepancy phases 1,i,-1,-i give probabilities 1,0.510051,0,0.510051. The mean over basis triples is 0.8855222. This follows by gauging all phases to one link on the two-arm loop. [Data](toe_20261216_braid_clock.json).

## 2. A phase label in place of a correction table

Write s_a for root reflection and p(a,b) for the exponent of i in the old switch on root b. Roots here have norm squared two. The old H_a is ad(E_a)-ad(E_-a). Rotate it by the Cartan diagonal D_a(k) acting on b by exp(i pi k (a,b)/4), fixing the Cartan subspace. The rotated pulse has exponent

\[
 p_k(a,b)=p(a,b)-k(a,b)\pmod 4.
\]

The sign comes from comparing the final weight s_a b with the initial b. For odd k=1,3 this is even on every b, since the old parity equals (a,b) modulo two. The two Hamiltonians are opposite quadratures in the sense of opposite signs of the same imaginary hopping generator. The new register holds (a,k). Exchange acts by

\[
 (a,k)\triangleright(b,l)=(s_a b,\ l+p_k(a,b)\bmod 4),
 \qquad R(x,y)=(x\triangleright y,x).
\]

To see why, the rotated pulse carries E_b to i^p_k E_{s_a b} and transports its opposite with conjugate phase. Conjugating the next generator thus updates its angle l. At the group level this is conjugation of the switches. On oriented labels the signed action also composes exactly, as checked directly. No per-pair inverse phase table appears. This uses the standard conjugation rack mechanism, see [Yang-Baxter operators](https://arxiv.org/abs/1610.05999).

**Encoding cost.** The oriented lift has 480 labels. Squaring a left action preserves the root and toggles the bit exactly for odd inner product. Consequently there is no closed one-sheet section retaining every oriented root. Opposite roots with the same bit act identically, so forgetting orientation instead gives 120 root lines times two bits, a 240-element idempotent conjugation quandle. Its left translations have order four. The original root permutations have order two. These encodings differ. The control bit is a physical label. An unobservable global sign of a single isolated ray cannot automatically write a bit. For example a target bit in its Fourier basis can use the signed pulse in one branch and its unsigned permutation in the other to implement a controlled toggle. The controlled operations and reference path are additional resources.

[Exhaustive verifier](toe_20261216_switch_lift.py) checks 110592000 ordered lifted triples, 13824000 quotient triples, both pulse matrices at one generator, and the exact intertwining equations. [Quotient table](toe_20261216_switch_lift.json).

## 3. Eight binary degrees of freedom and a D4 obstruction

[Schreier-Sims and linear tests](toe_20261216_switch_group.py) on eight simple generators give the following orders. Negate the final triple root if a simple system with nonpositive off-diagonal products is desired. The Coxeter diagram is unchanged.

| Action | Order |
|---|---:|
| 120 lines | 348364800 |
| 240 ordinary roots | 696729600 |
| 240 switches | 89181388800 |
| 480 lifted labels | 178362777600 |
| Subgroup of simple switch squares | 256 |

For a lattice vector v mod 2 let t_v toggle the bit on b by (v,b) mod 2. Then n_a^2=t_a, and conjugation sends t_v to t_{s_a v}. The Gram determinant is one, so the eight simple squares are independent. The computed orders imply they exhaust both kernels. Additional root switches belong to the same groups by transitivity on roots and conjugation, using squares to change the bit. This is a concrete Tits-type extension. Compare the [Tits extension literature](https://pure.mpg.de/rest/items/item_3374112_6/component/file_3558204/content).

**Why a section fails.** Work over the binary lattice. A candidate lift of a simple reflection i has form t_{v_i} n_i. Being an involution requires (v_i,i)=1. Nonadjacent generators commute before adjustment, so commuting adjusted lifts require (v_i,j)=(v_j,i)=0. For adjacent i,j the unadjusted product has cube one, verified on labels. Its action on the lattice is order three on span(i,j) and identity on the orthogonal complement. Cubing the adjusted product therefore requires v_i+v_j in span(i,j).

Take a central root c with three mutually orthogonal leaves. For each leaf i write v_c+v_i=A_i c+B_i i. Pairing with the other leaves shows their two values (v_c,j) both equal A_i. All three values are thus equal. Pairing with i gives (v_c,i)+1=A_i, a contradiction. This D4 fork already obstructs a section in the eight-bit kernel. It works for the action on lines too, since the same involution, commutation and cube relations are necessary. The independent linear systems have ranks 24 versus 25 on D4 and 56 versus 57 overall. Of the subsets of this simple system, the fork is the only failing four-generator subset and all smaller ones pass. [Results](toe_20261216_switch_group.json).

## 4. Recovering the exceptional cubic two ways

The previous [E6 signs study](PASS12655_E6_SIGNS_UNIQUE_TITS_GROUP_KCOPY_GRASSL.md) obtained a signed cubic from the adjoint identity. Here we start with the E8 switch phases. Select the six generators orthogonal to the last-coordinate A2. On each of the three 27-weight sectors they give a permutation group of order 51840 and signed group of order 3317760. Determine coefficients of the 45 allowed monomials by transporting the sign of one triple around its orbit. The linear sign constraints are consistent and transitive, so the remaining freedom in this fixed basis is an overall sign.

[Exact integer check](toe_20261216_switch_cubic.py) recovers 17 negative coefficients in the chosen gauge in each sector and verifies grad N(grad N(x))=N(x)x coefficient by coefficient. The count of negatives is gauge dependent. For a separate check identify the other two sectors with the first by A2 switches interchanging the first distinguished coordinate with the other two. Include their signs. Each of the 270 ordered trilinear evaluations of the E8 bracket paired with the third root gives the negative of the recovered cubic coefficient. The minus is global. Omitting the A2 transport signs gives mixed ratios. This is a direct correspondence between a control convention and the invariant tensor in the same model. It is not evidence for three physical generations or measured couplings. [Weights and signs](toe_20261216_switch_cubic.json).

## 5. The same pulse selects a common propagation cone

Consider a Hermitian linear principal symbol A(n)=sum n_i A_i in three momentum coordinates. Normalize the mean trace of A(n)^2 divided by matrix size m over the unit sphere to one. The smallest possible peak operator norm is at least one. Equality forces every eigenvalue squared to be one in every direction by continuity. This is equivalent to the Clifford relations. They attain the minimum in even dimension. For a quantitative check set D_i=A_i^2-I and C_ij=A_i A_j+A_j A_i. The mean squared Frobenius defect per mode is

\[
 \frac{\|\sum D_i\|_F^2+2\sum\|D_i\|_F^2+\sum_{i<j}\|C_{ij}\|_F^2}{15m}
 \ \le\ \max_n\|A(n)\|^2-1
\]

by the fourth moments on the unit sphere and the normalization. Thus a common cone is selected by a peak-speed minimization at fixed mean-square speed. That optimization is a hypothesis.

Use the original real switch X, the diagonal root pairing Z and Y=[Z,X]/(2i). These form the root su(2) triple. Its Casimir C has eigenvalues 0,3,8 on dimensions 133,112,3. The pulse U=exp(-i pi X/2) has

\[
 (I-U^2)/2=C(8I-C)/15.
\]

The image consists of exactly the 112 roots with odd pairing. The bit change after two lifted operations therefore tests the same projector that selects the doublets. For each middle root, the old braid parity obstruction counts ordered pairs from this sector, explaining 240 times 112 squared.

On this image X,Y,Z satisfy the exact Clifford relations. With the additional linear momentum coupling H=v(p_x X+p_y Y+p_z Z) they give 56 Weyl doublets of one chirality with one speed. The 126 centralizing root operators commute with all three, as does the seven-dimensional orthogonal Cartan. This agrees with the standard [E7 times SU2 branching](https://www.iitg.ac.in/cet/gian/2017/ppoulose/gian_ksb/Slansky_GT.pdf). The uniqueness of a common scale also follows if one imposes this irreducible E7 internal symmetry and rotational covariance on the doublets. The spin-one and singlet sectors fail the Clifford test. The product -iXYZ is identity on the 112 modes, so no nonzero complex linear matrix anticommutes with all three there. An opposite copy permits a block-exchange mass. No claim about all possible antilinear masses is made.

[Verifier](toe_20261216_switch_cone.py) and [data](toe_20261216_switch_cone.json) include a two-speed counterexample with normalized defect 0.221453. Distinct sector scales are allowed without the selection principle. The momentum interpretation, dimension, projection, absence of other couplings and absolute speed are not derived. In particular this does not resolve the earlier [homogenization obstruction](TOE_20261214_UNIVERSAL_CAUSALITY_HIGHER_GAUGE.md).


[Clock gravity, error protection and replay](TOE_20261216_CLOCK_TESTS.md)
