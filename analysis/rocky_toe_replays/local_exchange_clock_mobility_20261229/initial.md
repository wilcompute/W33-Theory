# Can a law select its own beginning? Exact obstructions and a quiet-start parent Hamiltonian

Baseline master 12e68c4a (Life v0.7); Claude Pass 13122 had been reserved but no report available at the first lookup. Compare the preceding homogeneous beginning packet and Life v0.6 Appendix A. Replay: `OPENBLAS_NUM_THREADS=1 python -B initial.py`. NumPy only. No actual universe state, physical clock, or experimental data enter these tests.

## 1. The flattest energy weights are impossible for generic homogeneous starts

Let H be the same oriented homogeneous nearest-neighbor qubit ring used in the beginning packet. Let H0 denote the momentum-zero block of dimension d0. The flat energy distribution on that block, with zero weights elsewhere, maximizes spectral Shannon entropy at log(d0). The earlier exact spectral-separation test permits one to reduce any product rival with this support to uniform product rays. Can this maximum-entropy distribution even be produced by one uniform pure beginning?

Use the same uniform bra/ket moment forms F_k(x,y)=(y^⊗N)^T H^k x^⊗N. The proposed distribution requires
```
d0 F_k − (tr H0^k) F_0 = 0, k=1,...,d0−1.
```
For the explicit homogeneous witness h=(1,2,3), J=((4,5,7),(11,13,17),(19,23,29)), these equations' polynomial multiples span the ENTIRE positive-bidegree section space, not merely a codimension-one hyperplane. Hence they have no projective solution at all, including base points. Exact modular checks at 257 and509 (both with i represented by a square root of −1):

| N | d0 | bidegree per variable | rank / monomials |
|---|---:|---:|---:|
|3|4|9|100/100|
|4|6|8|81/81|
|5|8|9|100/100|
|6|14|10|121/121|
|7|20|11|144/144|
|8|36|12|169/169|

The H0-vs-complement characteristic resultant is nonzero and H0's spectrum is simple in all twelve modular checks. Polynomial nonzero minors lift to characteristic zero and give generic full rank in the real Hermitian parameter family. Thus for almost every such law on each of N=3,...,8 there does not exist any product beginning with the flat distribution supported in momentum zero. This is not an extrapolation to all N. It does not address a product beginning with a flat distribution across ALL momentum sectors, which is not the proposed homogeneous start.

Even the weaker rule "maximize spectral entropy among uniform pure beginnings" does not generally select quiet origins. Take h=(0,0,3N) and J=diag(0,0,1). The homogeneous quiet quartic is 4x²y², so the only quiet directions are ±Z (each double). Each is an isolated exact eigenstate and its energy entropy is zero. The equatorial state |+>^⊗N gives binomial magnetization probabilities. Distinct magnetization clusters have separated energy bands because the field spacing is 6N while the interaction energy within a band lies in [−N,N]. Grouping by those clusters gives strictly positive entropy, even when energy levels inside a cluster are degenerate. Under sufficiently small perturbations, the quiet polynomial roots remain near the two poles, and their spectral leakage from the isolated extreme energies tends to zero. Their entropy is bounded above by h₂(ε)+ε log(2^N−1) and tends to zero, while the equatorial cluster entropy tends to the strictly positive binomial entropy. This proves an OPEN SET of failure for every fixed N≥3, not an isolated exact-symmetry counterexample. Tested 54 deterministic small generic perturbations (N=3..8, perturbation amplitudes .1,.03,.01, three seeds per case); the entropy of one nonquiet equatorial competitor exceeds all four quiet roots by at least .851722887 nats. No inference of a global entropy maximum is needed.

Spectral entropy H(w) is the entropy of the dephased pure state, not the entropy of the pure beginning itself. All pure products have actual local blankness N log 2, and hence blankness alone does not distinguish them. For a fixed H, every moment and energy weight commutes with H, so a reversible history cannot dynamically move to the selected distribution under that law. Unitary dynamics also preserves distances and cannot have a single globally attracting pure state without conditioning, discarding information, or changing the description. These obstructions distinguish initial-state selection from existence and uniqueness of a state compatible with GIVEN weights.

## 2. A relational beginning selected by rotation symmetry, without absolute direction

There is nevertheless an exact constructive counterpart to the no-selection statement. Average uniform product rays over the SU(2)-invariant probability measure on the Bloch sphere. Irreducibility of Sym^N(C²) and Schur's lemma give
```
ρ_S = ∫ |u><u|^⊗N dμ(u) = P_sym/(N+1).
```
The ensemble has entropy log(N+1), each site has entropy log 2, and the Life budget gives B=0, I=N log 2−log(N+1). The SU(2)-symmetric ensemble is separable but has extensive total correlation. A completely unspecified shared direction does not represent an unconditioned pure blank beginning. In the energy basis its mean probabilities are <E_i|P_sym|E_i>/(N+1), not generally uniform over momentum zero (d0>N+1 from N=4). At N=3 the symmetric and momentum-zero sectors coincide: the ensemble does have flat mean weights there, yet no individual uniform product branch does for generic laws by §1.

Purify with an internal reference spin j=N/2. The unique SU(2) singlet in two fixed spin-j registers is, in a Dicke basis labelled by k,
```
|Ω> = 1/√(N+1) Σ_(k=0)^N (−1)^k |D_k^N>_S |D_(N−k)^N>_R.
```
Its system marginal is ρ_S; the necessary purifying reference dimension is N+1 (rank), and the entanglement is log(N+1). The supplied two-register Hamiltonian (J_S+J_R)^2 has this unique ground state with a gap 2 in its chosen units. A coherent-state POVM on R, with density (N+1)|u^⊥><u^⊥|^⊗N and u^⊥=(−bar y,bar x) for u=(x,y), gives conditioned system state exactly |u>^⊗N. Contracting Dicke coefficients proves this because the two factors (−1)^k cancel and the remaining coefficient is sqrt(binomial(N,k))x^(N−k)y^k. Outcomes are Haar-uniform. Replay verifies 110 such contractions over N=2..12. This constructs homogeneous conditional beginnings without choosing an absolute direction. It does NOT pick one weight distribution or force quietness; for generic J the four quiet rays have Haar measure zero. The reference and spin sector are supplied, not generated by the original exchange.

## 3. An exact all-N parent Hamiltonian for the quiet beginnings of the native exchange tensor

The homogeneous exchange quietness equation is the binary quartic
```
f_J(x,y)=u(x,y)^T J u(x,y),
u=(x²−y², i(x²+y²), −2xy).
```
Write f_J=Σ_j c_j x^(4−j)y^j. For nonzero f_J, define the symmetric four-qubit covector by its computational-basis row entries c_(weight)/binomial(4,weight). Then <q_J|(x,y)^⊗4>=f_J(x,y). This is the usual coherent-state/Majorana polynomial representation in an explicit Pascal basis. Scale its ket to unit norm. Use a translationally invariant nonnegative parent Hamiltonian on a qubit ring, N≥4:
```
P_J = Σ_i P_antisymmetric(i,i+1) + Σ_i |q_J><q_J|_(i,i+1,i+2,i+3).
```
The first group of terms forces symmetry under all adjacent swaps and hence full permutation symmetry. On Sym^N, the four-site term acts through a contraction A: Sym^N→Sym^(N−4). In the normalized Dicke bases,
```
A_(ℓ,k) = c_(k−ℓ) √[binomial(N−4,ℓ)/binomial(N,k)] (0≤k−ℓ≤4), else 0.
```
A is surjective: its transpose, after invertible diagonal binomial rescalings, is multiplication by the nonzero degree-four polynomial in the ordinary binary polynomial ring, with no zero divisors. Hence dim ker A=(N+1)−(N−3)=4. If the four roots z_a are distinct, the four corresponding uniform quiet product rays v_a^⊗N lie in the kernel and are independent by Vandermonde (N≥3). They therefore span the entire ground space of P_J. Identical argument works for an open chain with N≥4. The ground space includes coherent superpositions as well as the four pure products; it is not a unique state. If the quartic vanishes identically all products remain quiet; if roots repeat the ground dimension remains four but generalized derivative vectors replace redundant coherent products.

**Optimality within this type of selector.** A positive frustration-free selector annihilating all four distinct quiet products cannot distinguish any other uniform product using only ≤3-body terms. On m≤3 sites the four restrictions span the full symmetric subspace, so every such term must annihilate every local uniform product. At least one four-body term is necessary for this class. The construction saturates that minimum locality; it does not exclude non-frustration-free lower-body selection, effective interactions through ancilla, or a Hamiltonian choosing a SINGLE quiet ray by extra data.

For the generic exchange witness J=((4,5,7),(11,13,17),(19,23,29)), the exact polynomial coefficients are (−9+16i,−52−80i,82,52−80i,−9−16i). Dicke contraction matrices through N=14 have the predicted ranks, with numerical residual for four coherent solutions <2e−14. For the more separated diagonal example J=diag(−1,0,1), f_J=−x⁴+6x²y²−y⁴, the four quiet Bloch directions are the diagonals in the xz plane. Full physical matrix checks N=4,..,9 show four zero modes and fifth gaps 1,.690983,.5,.577449,.471168,.471391.

### The unperturbed quiet parent has a volume-independent gap

This is a self-contained application of product-vacuum parent-gap/martingale reasoning. Let r=max_{a≠b}|<v_a|v_b>|<1. Partition long rings into contiguous blocks of size L through 2L−1, with L≥3. On a concatenated pair of adjacent blocks AB define G_AB as projection onto span{v_a^⊗|AB|}. On overlapping pairs AB,BC the exact intersection is G_ABC (with identities elsewhere). To see this, the vectors v_a^⊗|B| are independent, so applying their duals to an equality of expansions in AB and BC forces each outer vector to carry the same label.

Let tilde G_AB be the sum of the four rank-one normalized product projectors. Their Gram difference from I has norm ≤3r^L; the exact projector differs from tilde G_AB in norm by at most d=3r^L. Replacing both projectors in G_AB G_BC costs ≤2d+d²; the diagonal products of the two approximate projectors give tilde G_ABC, and their twelve cross terms each have norm at most r^L. Replacing the triple projector costs at most d. Thus
```
ε=||G_AB G_BC−G_ABC|| ≤ 21r^L+9r^(2L).
```
Choose any finite L with r^L≤1/64, giving ε<1/2. For adjacent pair complement projectors Q_i=I−G_pair, the standard two-projection decomposition bounds their anticommutator below by −ε(Q_i+Q_(i+1)): on each nontrivial principal-angle plane this follows by diagonalizing Q_i+Q_(i+1) whose nonzero eigenvalues are 1±cosθ, with cosθ≤ε; intersections and mutually orthogonal sectors obey the inequality too. Disjoint terms commute and have positive product. Therefore H_coarse² ≥ (1−2ε)H_coarse, so its nonzero eigenvalues are at least 1−2ε. Its kernel is the span of the four products by repeated intersection.

On each open adjacent block pair of length between 2L and 4L−2, the original parent has the same kernel and a strictly positive finite nonzero spectral gap. Let γ be the minimum of those finitely many gaps. Summing the open pair inequalities P_pair≥γ Q_i counts each original term at most twice, so P_J ≥ (γ/2)H_coarse, and kernels agree. Hence the original parent has gap at least γ(1−2ε)/2 independent of total N. The finitely many small N without three such blocks can be absorbed into the positive minimum. This is an existential lower bound, not a numerical estimate of γ. For the diagonal example r=1/√2 and L=12 suffices by the bound; the exact reduced-block overlap norm is numerically .015625 already at this L. The MPS/product-state parent gap mechanism is established mathematics, e.g. [Nachtergaele 1994](https://arxiv.org/abs/cond-mat/9410110); the exchange-quartic identification and minimal-locality certificate are this application.

### A tie-break using the actual exchange, not a fitted orientation

Inside the four-dimensional quiet ground space, project the *original* native H. Let n_a be the four corresponding Bloch directions. Its diagonal entries in the nonorthogonal quiet coherent basis are N e_a, where e_a=h·n_a+n_a^T J n_a. The off-diagonal entries are
```
H_ab=N [h·<a|σ|b> <a|b>^(N−1) + Σ J_ij <a|σ_i|b><a|σ_j|b> <a|b>^(N−2)].
```
Thus H_ab/N=O(r^(N−2)) for a≠b and the coherent basis Gram matrix differs from I by O(r^N). Symmetric orthogonalization makes the normalized projected Hamiltonian diag(e_a)+O(r^(N−2)). For generic h all e_a are distinct; with a fixed positive smallest separation, its unique lowest state approaches the coherent ray of smallest e_a, with infidelity O(r^(2N−4)) by elementary eigenvector perturbation. The actual ground of ΛP_J+H tends to this projected ground as Λ→∞ at each fixed N by finite-dimensional spectral separation. No coefficient needs to fit a target orientation. For diagonal J=diag(−1,0,1) and h=(1,2,3), energies per site are ±√2,±2√2. Numerically the projected lowest-state fidelity with the lowest native-energy quiet product is .99076436 at N=8, .99996319 at N=16 and .999999999438 at N=32. This is purely a conditional preparation scheme, not a derivation that the original H itself implements P_J. At finite Λ there are corrections, and a uniform-in-volume theorem for the *perturbed* native selector at fixed nonzero H coupling has not been established here.

## Bottom line

The initial information weights do not become selected merely by imposing reversibility, homogeneous laws, quietness or maximal spectral entropy. There is now a rigorous alternative *mechanism*: build a minimum-locality, uniformly gapped quiet parent from the native exchange tensor's own binary quartic, and use the original energy as a branch tie-break. Or use a rotationally invariant singlet reference to obtain conditionally homogeneous rays. Both proposals are falsifiable and make their additional microscopic premises explicit. Neither proves the universe uses them, nor produces a TOE from initial conditions.

Primary mathematical context: [Majorana polynomial representation in symmetric qubits](https://arxiv.org/abs/1101.2828); [generic algebraic phase retrieval](https://arxiv.org/abs/1402.4053); [product-vacuum spectral gap](https://arxiv.org/abs/cond-mat/9410110). Project comparisons: [Pass 13121](https://github.com/wilcompute/W33-Theory/blob/042c780a2488a29bc31896556ebc0e0ce45a437b/analysis/PASS13121_ROUND.md), [Life v0.7](https://github.com/wilcompute/W33-Theory/commit/12e68c4a0dfdde62b3900bd0b1658010c7309ed1).

