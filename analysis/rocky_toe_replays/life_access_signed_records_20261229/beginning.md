# A uniform beginning is generically unique on homogeneous nearest-neighbor rings; a local current repairs ill-conditioned time identification

Baseline: master f1a91396 (Pass 13122 reservation; no report at lookup). Compare Pass 13121's numerical uniform-start search and conditional symmetry argument, and Life v0.6 Appendix A's generic independent-link proof. This packet tests the homogeneous-law slice itself. It does not select the initial state's weights or claim experimental tomography.

Replay `OPENBLAS_NUM_THREADS=1 python -B beginning.py` (NumPy) prints the JSON certificate. Exact integer arithmetic modulo the two specified primes is used for §1. Numerical Hermitian eigensolves and analytic small-parameter bounds are used for §2.

## 1. Actual homogeneous nearest-neighbor theorem for each N=3 through 8

Use a periodic N-qubit oriented ring with one common field h and one common real exchange tensor J on every oriented link:
H=Σ_i h_a σ_i^a + Σ_i J_ab σ_i^a σ_(i+1)^b.
For each of N=3,...,8, for almost every (h,J) and almost every one-qubit ray u, the uniform product u^⊗N is the only product ray with its full energy probability distribution. No simplicity assumption is required on the *nonzero* momentum blocks. This is a finite-range-of-N generic theorem, not a claim for every N or every parameter.

A) Let T be the cyclic shift, P0 its momentum-zero projector. Let H0 and Hrest be restrictions to its invariant and complementary subspaces. If their spectra are disjoint, any state with the same energy probabilities as u^⊗N is in P0, since otherwise it would have nonzero weight at an energy outside the support of the target. A product ray in P0 has identical local one-qubit reduced rays (translation fixes the state), hence is itself uniform. This argument accommodates energy degeneracies within Hrest. It also shows why one cannot invoke the previous generic independent-link result directly for this measure-zero homogeneous slice.

B) Uniform ket and bra complexify to x^⊗N and y^⊗N, x,y ∈ P¹. Given H define moment forms F_k=(y^⊗N)^T H^k x^⊗N in bidegree (N,N). On the physical slice y=bar(x) the normalized moments F_k/F_0 fix the energy distribution (spectral theorem and Vandermonde), even if energies away from k=0 repeat. For target x_*,y_* with F_0^*!=0, equal moments imply the bihomogeneous equations F_k F_0^*−F_0 F_k^*=0. The equations include projective base points if any. In bidegree (N+s,N+s), their polynomial multiples lie in the hyperplane of all sections vanishing at the target. If their rank is (N+s+1)^2−1, that hyperplane is exactly spanned. Its common projective zero scheme is the single reduced target: positive bidegree is a very ample embedding, and the intersection with all hyperplanes through a point is that point scheme.

C) Exact certificate: h=(1,2,3), J=((4,5,7),(11,13,17),(19,23,29)), x_*=(1,2), y_*=(1,3). Pauli matrices over F_p use a square root of −1 for i; checked p=257 and 509. In both cases the certificate gives:

| N | dim H0 | shift s | ideal rank / monomials | gcd degree of characteristic polynomials H0,Hrest |
|---|---:|---:|---:|---:|
|3|4|4|63/64|0|
|4|6|4|80/81|0|
|5|8|2|63/64|0|
|6|14|2|80/81|0|
|7|20|2|99/100|0|
|8|36|2|120/121|0|

The invariant block characteristic polynomial is square-free in all twelve checks. Complementary block is computed in an explicit basis of differences of basis vectors within each translation orbit, invariant block in orbit sums; both intertwining equalities are asserted. Characteristic polynomials are exact via Newton identities at p>2^N−dim H0. Rank witnesses are nonzero polynomial minors over Z[i] modulo p and therefore nonzero over C. The disjointness witness likewise makes the resultant a nonzero polynomial. The target parameterization with y=bar(x) and the real-Hermitian parameter family are Zariski dense in the complexification; a nonzero polynomial has a real analytic zero set of measure zero there. Fubini then gives "almost every H and almost every u". No unsupported extrapolation to infinitely many sizes is used.

Comparison: for N=4, Pass 13121 saw a degenerate level and its original argument could not apply. Disjoint momentum-zero spectrum, not global simplicity, is sufficient. This is a real sharpening of the theorem. The symmetry argument does not fix which of the many energy distributions is realized, and exceptionally symmetric laws may still fail.

## 2. Quiet beginnings: cubic energy-data difference, but a linear local current

At a quiet product p, use the product path p(t) of exact unit vectors whose first derivative agrees with −iH p up to global phase. Such paths exist precisely because H p has no multiple-site flip beyond the vacuum: H p=ε p+Σ_i η_i e_i with e_i the one-site orthogonal excitation. Choose the phase convention so that p'(0)=−iΣ_i η_i e_i.

The two product rays p(t),p(−t) differ in tangent by 2t p'(0), so their distance is Θ(|t|) if some η_i≠0. Since [H,P_E]=0, the derivative of every energy probability at t=0 is zero, and the even terms cancel in the difference, giving O(t³). Let q_E(t) be energy probabilities. Squared Hellinger H²(t)=1/2 Σ_E(√q_E(t)−√q_E(−t))² is O(t⁶) at fixed finite system, even if some q_E(0)=0: for positive q_E(0) this follows by smoothness of √; for zero q_E(0), the projection of p and p' onto that eigenspace vanishes, so both projected amplitudes start with the same t² term and their norms differ by O(t³) via the triangle inequality. Hellinger affinity multiplies over independent repetitions, so m samples give H²_m=1−(1−H²)^m≤m H². Total variation ≤√(2H²_m), yielding m=Ω(t^−6) to discriminate with a fixed nontrivial success advantage using only these independent energy measurements. This is a statistical statement, not a bound on general measurements of the quantum state. It does not assume energy eigenbasis degeneracies are split arbitrarily.

**Local remedy.** Let A_i=|p_i><p_i| at a candidate's site, and form C_i=i[H,A_i]. It is Hermitian, supported only on the site and its neighbors, and ⟨C_i⟩_p=0. Its derivative on the selected product path is the physical derivative
d⟨C_i⟩/dt = −⟨[H,[H,A_i]]⟩ = −2|η_i|².
Indeed A_i p=p, A_i e_j=e_j for j≠i and A_i e_i=0. Therefore ⟨C_i⟩_t−⟨C_i⟩_−t=−4t|η_i|²+O(t³). The binary POVM (I±C_i/||C_i||)/2 has probability contrast Θ(t) and squared Hellinger Θ(t²) if η_i≠0. O(t^−2) samples then suffice via a bounded-variable concentration bound, and the matching lower order follows from the product-state overlap. At fixed degree and bounded couplings C_i is bounded independently of N. The observable is specified by the law and a candidate's local projector, so transforms covariantly under local changes of representation; no separately chosen clock phase is necessary. Physical realization still needs a noncommuting measurement/reference and access to the repeated prepared states, plus an approximately known candidate. One can estimate it through a calibrated change of A_i under small ± signed Hamiltonian steps. It is not encoded in energy populations alone and cannot by itself select a cosmological state.

Numerical test on N=3,...,7 using the same homogeneous h=(-15,-20,3), J=((2,3,5),(-3,2,7),(11,13,17)). Quiet p=|0>^⊗N, η_i=1 exactly, p(t)=(cos t |0>−i sin t |1>)^⊗N. Full matrix confirms H p−⟨H⟩p is exactly the sum of one-site flips. Numerical tests resolve energy weights in the momentum-zero block; other momenta have zero probability exactly. C_i operator norm is 52.0538364555. The local probe's Hellinger² coefficient is 2/||C_i||²≈0.00073811581236. Near t=0 the numerical slopes for energy probability-vector difference are 2.99999965–3.00003792, energy Hellinger² slopes 5.99246–5.99599, and current Hellinger² slope 1.99998844. Independent Taylor coefficients of the product state yield the limiting energy Hellinger² coefficient (e.g. 302898.00087 for N=5), agreeing with small-t data within 2% in each case. At t=0.000625 (N=5), energy Hellinger²=1.77577e-14 vs current probe Hellinger²=2.88319e-10, 16,237× the one-sample squared statistical distance. Larger t can favor the energy readout because its coefficient is much larger; this is an asymptotic scaling result.

## Related primary sources and boundaries

- [Király and Ehler, algebraic approach to phase retrieval](https://arxiv.org/abs/1402.4053): establishes the broader generic-identifiability methodology, not this homogeneous nearest-neighbor ring witness.
- [Carmeli et al., tasks and premises in quantum state determination](https://arxiv.org/abs/1308.5502): state constraints change measurement identifiability and stability.
- [Carmeli et al., efficient pure-state tomography from five orthonormal bases](https://arxiv.org/abs/1604.02970): generic quantum tomography with other measurement bases can recover phases; the specific local law-commutator probe above is a tailored comparator, not a claim of general measurement novelty.
- [Pass 13121](https://github.com/wilcompute/W33-Theory/blob/042c780a2488a29bc31896556ebc0e0ce45a437b/analysis/PASS13121_ROUND.md), [Life Appendix](https://github.com/wilcompute/W33-Theory/blob/042c780a2488a29bc31896556ebc0e0ce45a437b/papers/life/sections/A_proofs.tex).

This front distinguishes exact beginning identifiability, operational conditioning, and a phase-sensitive extra observable. Neither generic homogeneity uniqueness nor the current probe determines the energy weights, establishes the uniqueness of all product states, or demonstrates that a single static universe supplies repeated measurements.

## 3. The quiet-start subset itself: an exact double point, not a second beginning

The generic result of §1 does not directly cover quiet starts, a measure-zero subset for each generic H. The same exact method resolves it for N=3,...,8.

Fix p0=|0>^⊗N. The homogeneous law is quiet there iff J_xx=J_yy and J_xy+J_yx=0; h is unconstrained. For a generic point of this real linear parameter subspace the one-site tangent is nonzero and identical at each site. The product tangent in §2 defines a nonzero direction on the uniform complexified ray space P¹×P¹, and every fibre equation has zero value and derivative along it. Thus their polynomial multiples in positive bidegree have rank at most (N+s+1)^2−2, not the reduced-point rank in §1.

The quiet-probe law from §2 furnishes an explicit rank witness with target x=y=(1,0). At both p=257 and 509 and for both s=4 and s=7 we get precisely rank (N+s+1)^2−2 in all 24 cases. The momentum-zero complementary resultant is again nonzero and the momentum-zero characteristic polynomial square-free in every case. For s=4:

| N | rank / monomials | defect |
|---|---:|---:|
|3|62/64|2|
|4|79/81|2|
|5|98/100|2|
|6|119/121|2|
|7|142/144|2|
|8|167/169|2|

The rank is an exact lower bound in characteristic zero and hence an equality for generic quiet law parameters, by the automatic tangent null direction. The degree component thus spans all sections vanishing in value and tangent at the target. Its common projective base scheme is a double point, not two points: in local affine coordinates (x,y) centered at the target, the full section system contains x², xy, y² and the single linear combination transverse to the nonzero tangent. This leaves a length-two curvilinear scheme. At any other projective point at least one nonzero coordinate x_1 or y_1 can be raised to the positive bidegree d≥2 and multiplied by any nonzero opposite coordinate to produce a section nonzero there while vanishing to first order at the target. There are no other projective points. Hence the uniform energy probability fibre generically has only one geometric point but is nonreduced exactly to order two. By spectral separation, no nonuniform physical product competitor exists either.

Finally rotate p0 to any physical ray u; global identical local conjugations preserve the homogeneous oriented law family and the argument at p0. The incidence space (H,u with u quiet) is a smooth real vector bundle over the Bloch sphere: two real independent linear constraints on the nine exchange coefficients plus three arbitrary fields give total dimension 2+(9-2)+3=12, the same as the homogeneous law space. For each u the exceptional law set has measure zero by the exact witness and rotation. Fubini in local trivializations makes the exceptional set null in the twelve-dimensional incidence space, and the smooth projection to the twelve-dimensional law space maps null sets to null sets (locally Lipschitz). Consequently for almost every homogeneous law on each of these six ring sizes, **every uniform quiet start individually has a unique product beginning for its own distribution**. Distinct quiet starts cannot share that distribution. This is stronger than generic-product identifiability because it covers precisely the quiet exceptional subset, and it also explains why a local inverse Jacobian alone will miss it.

This theorem still does not explain which distribution is chosen. The exact fibre multiplicity is not a measurement error or a duplicate universe; it is the singular conditioning responsible for why nearby opposite product rays can have such similar energies. The local current in §2 supplies an independent, orientation-sensitive observable rather than forcing the singularity closed by adding a fitted energy constraint.

