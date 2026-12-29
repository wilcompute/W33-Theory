# The seven-flag actuator has a hidden positive kinetic orientation

Follow-up to Life v0.35 / f0c22107 (analysis/rocky_toe_replays/pascal_signed_flag_dynamics_20261229/temporal.md and pascal_flag_geometry.md). The earlier result showed full SU(7) continuous control for axial deletion of two labels in the four-qutrit code; diagonal deletion gives only u(2)⊕u(5). We now distinguish **static joint access to all six pair marginals**, pure-state reconstruction, protected active interrogation, and the signed kinetic form. All results below refer to the reference probe y=0 of the supplied finite chart, not to physical curvature or a single unassisted particle. General marginal reconstruction and controlled quantum observability have extensive precedent: Linden, Popescu, Wootters, https://doi.org/10.1103/PhysRevLett.89.207901; Jones and Linden, https://arxiv.org/abs/quant-ph/0407117; D'Alessandro, https://arxiv.org/abs/quant-ph/0307127. This construction concerns the particular native seven-label geometry rather than generic unconstrained four-particle states.

## 1. Joint access changes the operational choice of seven flags

Use C|x,y> = (1/√3)Σ_a |a,a+x,a+y,a+x+y>, arithmetic modulo three. Index labels by i=3x+y. Retain seven labels S after deleting two. Let F_S map an arbitrary logical 7x7 matrix to the six physical 9x9 pair reduced matrices. Its direct coefficient matrix is integer after multiplying by 3: for logical matrix unit |i><j|, sum over all three affine gauge values a,b with identical erased coordinates. This is actual partial trace, not an information count.

Off-diagonal independent two-local logical Weyls have displacement d≠0 and phase p in a single ray: axial d uses its perpendicular axial p; diagonal d uses p parallel. Their span decomposes into distinct displacements, with one coherence sum over the source level p·z=c per nonempty level. Together with the seven independent diagonals, this supplies a structural upper bound on the density-map rank. The replay builds the 486-by-49 physical partial-trace matrix for each of the 36 deletions and obtains matching exact modular rank witnesses (prime 101). At the uniform pure flag ray, differentiate each matrix unit with respect to the six independent population and six relative phase parameters. Population derivatives are real; phase derivatives imaginary. The resulting rank has the following exact structure:

| deleted labels | count | full 7x7 matrix map rank | flat population tangent | flat phase tangent | flat total tangent | earlier code-preserving two-local control |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| axial | 18 | 29 | 6 | 5 | 11 | u(7) |
| diagonal | 18 | 31 | 6 | 6 | 12 | u(2)⊕u(5) |

The density rank includes trace and is a complex matrix-unit rank, equivalently the real Hermitian rank. The phase rank loss is at the uniform flat reference, not generic. The population upper bound is six; the exact rank witnesses attain it. The upper bound five for axial phase rank follows from the explicit invisible direction below. Diagonal phase rank six attains the dimension bound. Thus choosing the code subspace with full static joint two-share local sensitivity sacrifices full native two-local continuous controllability. This is a precise tradeoff within these 36 choices, not a general theorem for all codes or pulse architectures.

## 2. A globally exact invisible orientation even with all pairs

Delete labels 0=(0,0), 1=(0,1), retaining S={2,3,4,5,6,7,8}. Set T={3,4,6,7} and define uniform population flag states

    |ψ_θ> = (Σ_{i∉T,i∈S}|i> + exp(iθ) Σ_{i∈T}|i>)/√7.

The exact encoded reduced state on EVERY physical pair is identical for θ and -θ. Proof: each entry, scaled by 21, is an integer Laurent polynomial in u=exp(iθ) with powers -1,0,+1. The coefficient of u is exactly the coefficient of u^-1 in every entry; hence all pair matrices are functions of cos θ only. The replay identifies one nontrivial balanced cut (up to complement) for each axial deletion and verifies all 8,748 actual pair matrix-entry identities over the 18 choices. Each cut partitions the seven flags into 3+4. This also certifies the null direction in the linear tangent map. There is no corresponding binary cut for the diagonal deletions and no tangent null direction there.

The full states are distinguishable: squared overlap = 1−(48/49)sin²θ, trace distance = (4√3/7)|sinθ|. Full pure-state phase QFI is 4 Var(Π_T)=48/49. Any three shares recover the state by the original single-erasure code. Measuring all static pair marginals on separate copies, or arbitrary observables of each pair, cannot distinguish ±θ, even with infinite samples. This is an exact sign ambiguity, not a claim that the pair Bures metric vanishes at all θ: rank-deficient output states can change at second order.

Connection to the kinetic form: use any retained flag as signed K7 centre, subtract its phase, and insert the hidden orientation in E=Σ_satellite edges(φ_i−φ_j)²−Σ_spokes φ_i². The 3+4 cut has 12 crossing edges with either three or four negative spokes (depending on centre). Hence E/θ²=12−2(3 or 4) = 6 or 4, positive for EVERY centre assignment. At the isotropic rank-one probe the previous DeWitt form is 2E/[t_frame²(d²−1)] with d=3. Therefore the statically invisible momentum orientation is positive in the supplied signed metric kinetic form. It is not the negative pure-volume direction, nor necessarily pure traceless shear; its trace may be nonzero. This is an information-access obstruction for a candidate canonical variable, not a physical graviton mode selection.

## 3. Generic recovery is nevertheless possible by explicit phase reconstruction

The invisible pair is exceptional, but near the flat chart generic unequal populations can restore static uniqueness on the PURE-state manifold. Write z_i for the seven amplitudes in the canonical axial deletion, p_i=|z_i|². The seven diagonals are known exactly from two-local observables. Fix global phase z_3>0. Independent singleton coherence groups give z_6 conj(z_3), z_7 conj(z_3), z_7 conj(z_4), reconstructing core z_3,z_4,z_6,z_7 provided nonzero. Two available directed level sums give

    Y1 = z_3 conj(z_2) + z_8 conj(z_4)
    Y2 = z_4 conj(z_2) + z_8 conj(z_3).

The determinant in unknowns (conj z_2,z_8) is p_3−p_4. If unequal, solve exactly. The remaining sum z_6 conj(z_5)+z_2 conj(z_7) recovers z_5. Thus any full-support pure state with p_3 ≠ p_4 is uniquely reconstructed among pure states from all static pair data. In fact a competing positive semidefinite logical density matrix with these same data is also forced to be the reconstructed pure state: the three singleton core coherences saturate Cauchy–Schwarz, forcing core Gram vectors 3,4,6,7 to be collinear. The two linear sums determine projections of vectors 2,8 on that line, and the last sum determines vector 5. The known diagonals equal the recovered squared projection norms of the pure solution, forcing every orthogonal residual to vanish. Thus generic uniqueness holds among PSD states in the specified logical subspace, despite the linear map's nullity 20. This is not a claim outside the code. Translations of logical labels and axial coordinate reflections/swaps give the analogous scheme for all axial deletions. At equal core populations the linear inversion is singular; alternate procedures are not ruled out, but the explicit ±θ family is genuinely indistinguishable. The 255 deterministic random full-support pure-state reconstructions (excluding a small denominator below 0.002) attained maximum amplitude residual 1.01e-14. Conditioning can deteriorate as |p_3−p_4|→0.

## 4. Minimal direct readout needs three shares, or one protected active interrogation

A static physical Weyl supported on three shares is
    X(1,1,0,0) Z(2,0,1,0).
On the code it maps to the logical X_y^-1 Z_y. Exact gauge path counts give its expectation on ψ_θ as (2/7)(ω² exp(-iθ)+ω+exp(iθ)), ω=exp(2πi/3). For ±θ the expectation difference has magnitude 4√3 |sinθ|/7. Thus three is the minimum static support needed to distinguish this family when sinθ≠0. At θ=0 the three eigenoutcomes of this order-three Pauli are equiprobable; their classical Fisher information is 24/49, exactly half the full pure-state QFI. All paths here are verified directly on physical affine codewords.

A simpler active alternative uses only the existing pair controls and one pair measurement. Apply the supplied pulse exp(iπ P_3) (logical label 3=(1,0)). The projector identity P_z=(Σ_r δ_{r·logical,r·z}−I)/3 decomposes into commuting pair difference projectors. This pulse leaves the full code and seven-state subspace invariant and retains single-erasure protection. It flips only z_3. Then measure the imaginary quadrature O=(T−T†)/(2i), where T is the physical conditional shift on shares (0,3): on local pair basis (a,b), if b−a=2, shift to (a+2,b+1), else map to zero. The source and target levels are disjoint; O has eigenvalues ±1/2,0. Its logical directed source edges are 2→3,4→8,6→1 (the last target is outside the retained subspace). This last edge is allowed for destructive measurement, not asserted to be a code-preserving seven-state control pulse.

After the phase flip, the true physical pair reduced state yields

    P(O=+1/2) = 5/14 + (2/7) sinθ
    P(O=-1/2) = 5/14 − (2/7) sinθ
    P(O=0)    = 2/7.

The mean is (2/7)sin θ; the Fisher information at flat is 16/35, which is 7/15 of the full QFI. This actually detects sign linearly near the reference. The replay checks the projector decomposition on every participating codeword, then constructs the full physical four-qutrit amplitudes, partial-traces shares 1 and 2, and evaluates these probabilities for eight phases. Thus static absence of oriented pair records does not imply absence of dynamic information. A supplied protected phase pulse opens readout access without requiring a three-qutrit final measurement. It does not mean that a single pair can reconstruct all six canonical coordinates or that an erased complementary pair can be recovered.

## Limits
This is a finite protected probe analysis. Every allowed premeasurement control is supplied; readout may be destructive; no fault-tolerant hardware implementation, autonomous physical clock, or physical gravitational coupling is claimed. The hidden coordinate is specific to reference y=0, so carrier-dependent records at nonzero probe coordinates might reveal further information. The static rank theorem concerns the collection of independently measured marginal density matrices, not joint access to four physical shares. Exact integer rank/phase-polynomial identities and the signed quadratic calculation are distinguished from floating-point numerical recovery and interrogation checks. Reproduce with node temporal.mjs.

