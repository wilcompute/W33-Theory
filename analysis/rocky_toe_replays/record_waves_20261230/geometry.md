# Mixed pointer geometry: exact Spin(5) completion, tomography and collision update

**Scope.** This extends the December 30 midpoint and parallel record-polar calculations beyond their clean Clifford pointers. It is a finite quantum-record model on a four-dimensional Hilbert space, not a derivation of a physical metric, graviton, Ricci tensor, or the TOE.

## 1. A native ten-coordinate geometry

Take the four Hermitian Clifford matrices G=(X⊗I,Y⊗I,Z⊗X,Z⊗Y), so {G_i,G_j}=2δ_ij. Clean rank-two pointers are ρ_n=(I+n·G)/4 for unit n in R⁴. The clean comparison P_m=(I+m·G)/2 reads Tr(P_mρ_n)=(1+m·n)/2. Previous work established the exact partial-swap rule

    Φ_(σ,t)(ρ) = (1−t)ρ + tσ + i sqrt(t(1−t))[σ,ρ],

for the first marginal of U=√(1−t)I+i√t SWAP applied to ρ⊗σ. A collision between clean pointers generically generates the six Hermitian bivectors B_ij=iG_iG_j, invisible in an ordinary vector comparison. No rank-two projection is needed to evolve the record.

Let C=G_1G_2G_3G_4, and γ_i=iG_i C (i=1,…,4), γ_5=C. These are five mutually anticommuting Hermitian involutions. For a real 5×5 skew matrix J define

    H(J)= sum_(a<b) J_ab T_ab,    T_ab=iγ_aγ_b.
    ρ(J)=(I+H(J))/4.

T_i5=−G_i and T_ij=B_ij (i,j≤4). Thus J_i5=−x_i, J_ij=b_ij, where x_i=Tr(ρG_i) and b_ij=Tr(ρB_ij). The ten T form an orthogonal operator basis with Tr(T_ab T_cd)=4 δ_(ab),(cd). They satisfy

    [H(J),H(K)] = 2i H([J,K]).

This is the spinor representation of so(5), with conventional generator scale. It is not an assertion of a fifth physical direction: the original four vector coefficients become a distinguished four-dimensional slice of a ten-dimensional real antisymmetric representation.

A real skew matrix J is SO(5)-conjugate to a pair of skew blocks with nonnegative radii λ₁,λ₂, and one null axis. The spin lift implements these rotations by conjugation of H. In canonical form H=λ₁T₁₂+λ₂T₃₄, with commuting traceless involutions and traceless product, so its four eigenvalues are ±λ₁±λ₂, each sign pair occurring once (including repetitions from degeneracies). Consequently,

    ρ(J)≥0 iff λ₁+λ₂≤1.

Equivalently the exact state region is the skew-nuclear-norm ball ||J||_*≤2. Its boundary consists of rank-two or rank-three density matrices, with pure rank-one states excluded. This is not the four-dimensional ordinary Bloch ball: the second skew radius detects non-simple geometry. Purity is

    Tr ρ² = (1+λ₁²+λ₂²)/4
          = (1+sum_(a<b) J_ab²)/4.

The two squared radii sum to the squared Euclidean coefficient norm; their product squared equals the sum of squares of the five maximal Pfaffians, by the coefficients of the skew-matrix characteristic polynomial. Clean pointers have radii (1,0); convex mixtures or coherent collision histories can be represented in the full ball. These are exact algebraic identities.

## 2. Dynamics within the physical region

For two independently prepared states ρ(J), ρ(K), the first marginal obeys

    J' = (1−t)J+tK−(sqrt(t(1−t))/2)[K,J].

The other marginal has the opposite commutator. The vector and hidden bivector coefficients therefore form a closed ten-dimensional exchange law for any sequence of fresh pointers. Positivity follows from the actual completely positive partial trace of the unitary. The two marginals also conserve J+K exactly for each collision, even though they become correlated; applying the same reduced update repeatedly to previously correlated partners is not justified.

For a fixed fresh clean pointer K (λ₁,λ₂)=(1,0), the difference between two evolving states obeys

    Δ' = ((1−t) I − (sqrt(t(1−t))/2) ad_K) Δ.

In the 10-dimensional coefficient Euclidean metric, ad_K is skew-adjoint, has zero eigenvalue with multiplicity 4 (rotations within the pointer plane or its orthogonal 3-space), and ±i each with multiplicity 3 (mixed rotations). These follow directly by putting K=E₁₂−E₂₁ in matrix form. The first sector decays by (1−t); the mixed sector rotates and decays with exact modulus

    q(t) = sqrt((1−t)²+t(1−t)/4)
         = sqrt((1−t)(1−3t/4)).

This is the sharp contraction of the difference map in Hilbert–Schmidt distance, attained by physical small perturbations about the center. At t=3/4 it equals √7/8≈0.330719 rather than the direct (1−t)=1/4 damping. For arbitrary fixed admissible K the same expression is an upper bound, since the adjoint eigenfrequency maximum is λ₁+λ₂≤1 (check the two skew blocks). This establishes a finite collision mechanism for memory and oriented rotation, not irreversible physical time or gravitational dynamics. The loss is a result of tracing out fresh environments.

## 3. Active reconstruction versus a strict blind sector

Four direct comparison probabilities p_j(ρ)=Tr[(I+G_j)ρ/2] identify x_j=2p_j−1. Let a controlled probe collision with σ_i=(I+G_i)/4 use t∈(0,1) and phase +. Its final j-th comparison, i<j, obeys

    p_ij^+ = (1−t)p_j+t/2 − sqrt(t(1−t)) b_ij/4.

Therefore six further binary settings identify all hidden bivectors:

    b_ij = 4[(1−t)p_j+t/2−p_ij^+]/sqrt(t(1−t)).

If both signs of the control phase are available, p_ij^+−p_ij^−=−sqrt(t(1−t)) b_ij/2. All ten independent real record coefficients can be identified with ten probability settings in the noiseless ensemble sense; sign-paired readout needs no subtraction of a calibrated baseline. This is not one-shot tomography. Ten binary probabilities are also a dimension lower bound for affine identification of the full-dimensional ten-coordinate family.

Exact orientation witness: collide clean e₁ and e₂ at t=1/2 with opposite phase signs. Their two first marginals have identical vector coefficients (1/2,1/2,0,0) and b₁₂=∓1/4. All single passive comparisons are identical. Apply a second + collision using e₁ at t=1/2, then compare with e₂. The result is 21/32 versus 19/32, a contrast exactly 1/16, with no chirality measurement or explicit bivector detector. The phase of the second collision acts as orientation reference; if both signs are reversed, the contrast is unchanged.

For arbitrary density matrices, the full traceless Hermitian space is the direct sum of the ten T_ab and the five γ_a. The latter are orthogonal to all vector observables, and commute under the action of the former in the precise representation sense: [T_ab,γ_c] lies in i-times span{γ_d}. Hence any difference D in that five-dimensional complement remains there under any sequence of fresh vector pointer swaps. Every final vector comparison is blind to it. Conversely the ten reconstruction measurements identify every component in the T space. This proves the invisible subspace is exactly five-dimensional for the specified protocol (fresh independent probes, one final binary measurement, ensemble repetitions). For example (I±ε C)/4 are distinct for ε>0 but invisible. A new measurement of C could expose this extra sector, while adaptive intermediate selective-measurement protocols have not been analyzed.

For the clean-to-mixed passage, the operational conclusion is that the previous Gram/polar metric cannot by itself close under exchange. Four vector coordinates determine the original pairwise comparison geometry; the six oriented coordinates are necessary for the next exchange prediction. The displayed affine bracket and tomography are a concrete closure with an experimentally testable two-collision discriminator, not a physical Einstein equation.

## Verification and literature

geometry.py is an independent NumPy replay with seed 33073; it checks all 100 Lie bracket identities, singular-value positivity/spectrum on 1,000 sampled real skew matrices (including 410 nonphysical candidates), the exact two-ququart swap and affine bracket agreement, ten-setting reconstruction, contraction singular values and 1,000 random depth-four blind sequences. geometry.json is the actual emitted JSON. The code was executed directly via Python and NumPy; proof of positivity and the blind-space characterization is analytic, not a random sampling inference.

Established partial-swap collision formalism: M. Ziman et al., *Quantum homogenization*, https://arxiv.org/abs/quant-ph/0110164; M. Ziman and V. Bužek, *Open system dynamics of simple collision models*, https://arxiv.org/abs/1006.2794. General observability by dynamical control and measurement: D. D'Alessandro, *On Quantum State Observability and Measurement*, https://arxiv.org/abs/quant-ph/0307127. These are prior theory; the Spin(5) record-coordinate identification, exact skew-norm state domain, sharp mode-selective memory coefficient and ten-setting tomography are derived above for this particular repository pointer comparator. They are not claims of historical priority.

## Additional exact rank-four geometry witness

Starting at clean e₁, collide with e₂ and then e₃, both at t=1/2 with positive phase. One obtains x=(1/4,1/4,1/2,0), b₁₂=b₁₃=b₂₃=−1/8 with other bivectors zero. The Pfaffian on (1,2,3,5) is 1/16; hence J has rank four rather than being one decomposable bivector. Its two skew radii are (√35±√19)/16 ≈ (0.64218617,0.09732380), using λ₁²+λ₂²=27/64 and λ₁λ₂=1/16. A single collision between two clean vectors stays within their common three-dimensional extended linear subspace, so cannot generate skew rank four. Two successive collisions suffice. The rank-four witness is independently tested in geometry.py.
