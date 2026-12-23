# Shared Maxwell–Dirac Hodge exchange with onsite taste selection

Continuation of [finite_mixed_coulomb/prop.md](https://github.com/wilcompute/W33-Theory/blob/master/analysis/rocky_toe_replays/finite_mixed_coulomb_20261222/prop.md). Repo searches for taste/Wilson, Hodge–Dirac/spinor, taste/Clifford located `analysis/TOE_20261213_COMMON_DISPERSION_E6_SM_VACUUM.md`, which constructs a 16-component four-direction BCC Hodge exchange with four vectorlike tastes, and `analysis/toe_20261211_six_direction_clifford_complex.py`. Prior work already gives the six-generator four-band exact UV obstruction and polynomial four-band dispersion approximants. The present cubic result takes a different route: retain the exact cochain exchange for both sectors, but gap one taste with an onsite native Clifford term rather than selecting independent hoppings or increasing range. Established flavored-mass context: Hoelbling, [Single flavor staggered fermions](https://arxiv.org/abs/1009.5362), Adams/Hoelbling taste spectra and improvement [Phys. Rev. D 87 114501](https://doi.org/10.1103/PhysRevD.87.114501). The construction below is a particular finite spatial Hamiltonian comparator, not a claim of priority over staggered-Wilson theory.

## 1. Photon and matter use the same primitive Hodge exchange

Set spatial spacing to 1 and take the cubical cochain space C*(k) of dimension eight (one scalar, three edges, three faces, one volume per primitive cell). Let c_j† be creation of exterior basis j and c_j its adjoint. They obey complex CAR so the local oriented discrete differential is d(k)=Σ_j (exp(ik_j)−1)c_j†. The Hermitian Hodge exchange D=d+d† obeys

    D² = Σ_j |exp(ik_j)−1|² I = Ω² I.

For k ≠ 0, the divergence-free Maxwell subspace consists of E ∈ C¹ with d†E=0 and B ∈ C² with dB=0. It is preserved by D: on this subspace D only transfers between E and B by d and d†; d²=0 ensures constraints. Both spaces individually have dimension two, yielding the usual two propagating transverse modes (complexified electric and magnetic variables, with conventional phase conversion). This is exactly the ordinary cubic Maxwell chord dispersion Ω²=2Σ_j(1−cos k_j). The long-wave unit speed is fixed by the single supplied primitive exchange coefficient. No separate matter hopping magnitude has been introduced.

Write s_j=sin k_j, w_j=1−cos k_j≥0. The six Hermitian matrices α_j=i(c_j†−c_j), β_j=−(c_j†+c_j) mutually anticommute and square to I. They furnish the unique complex irreducible Cl6 representation, so a constant unitary change of basis puts them in the following Pauli form:

    α_j = σ_x ⊗ σ_j ⊗ I,
    β_j = σ_z ⊗ I ⊗ τ_j.

Here σ_x (first factor), σ_j (second) and τ_j (third) refer to independent two-dimensional factors. Then D=Σ α_j s_j+Σ β_j w_j. At k=0, the eight-component fermion has two vectorlike Dirac tastes, as expected. Exact local scalar square roots alone do not select a single taste.

## 2. Onsite Clifford mass selects one taste without modifying hopping

Define a nonnegative real unit direction n, β_n=Σ n_jβ_j and B=−iβ_1β_2β_3=σ_z⊗I⊗I. In the third factor let P−=(I−τ·n)/2. Supply a positive onsite coefficient M and use

    H = D + M/2(β_n−B)
      = D − M σ_z ⊗ I ⊗ P− .

The perturbation is built entirely from the onsite Clifford factors of D; no longer-range hopping or new velocity parameter is added. In the Pauli basis the mass block is

    H = σ_x ⊗ (σ·s) ⊗ I
        + σ_z ⊗ I ⊗ (τ·(w+Mn/2) − M I/2).

Diagonalizing the last 2×2 block gives exact dispersion with two positive and two negative states in each taste:

    m_light = |w+Mn/2| − M/2,
    m_heavy = |w+Mn/2| + M/2,
    E_light² = Σ s_j² + m_light²,
    E_heavy² = Σ s_j² + m_heavy² .

The anticommuting σ_y on the first factor guarantees symmetric positive/negative energies. For n_j>0, m_light≥n·w≥0 and equality to zero occurs only when w=0, at the unique reciprocal origin. m_heavy≥M. A positive M independent of lattice spacing a gaps the heavy taste at physical energy ≥M/a in units of the common hopping speed, and all unwanted corners stay at cutoff energy even when M grows. Near the origin, E_light²=|k|²+O(|k|⁴): the common infrared cone is an algebraic consequence of H and D sharing exactly the same α kinetic matrices and their coefficients. This still requires supplying the same primitive coefficient in the bosonic and fermionic copies, and the onsite taste selection itself must ultimately be justified.

Contrast: an alternative onsite heavy mass MΓP− with Γ=σ_y⊗I⊗I orthogonal to all six generators gives m_light²=w_parallel²+(sqrt(M²/4+|w_perp|²)−M/2)². This also produces a unique zero for M>0, but the corner gap can collapse as 1/M if a corner w lies perpendicular to n. Our aligned mass term avoids that failure.

## 3. Equal direction is an exact minimax optimum, not merely aesthetic

For all nonnegative unit n and w≥0,

    n·w ≤ m_light ≤ |w|,
    Ω²−E_light²
      = M (sqrt(|w|²+M n·w+M²/4) − n·w − M/2)
      = M |w_perp|² / (|w+Mn/2|+n·w+M/2).

Thus at n=(1,1,1)/sqrt(3) there is a universal bound

    Ω²/3 ≤ E_light² ≤ Ω² ,

and the smallest nonzero corner gap is ≥2/sqrt(3), independent of M. Proof: n·w=(Σw_j)/sqrt(3)≥|w|/sqrt(3) on the positive octant. At all eight body-diagonal directions |k_1|=|k_2|=|k_3|, w is parallel to n so the energies agree *exactly for every M and momentum on those diagonals*.

The squared-error function is convex in w on [0,2]^3, being M times a norm minus an affine function, hence its maximum is attained at a cube corner. At a corner with r active axes the equal-direction residual |w_perp|²=4r−4r²/3 equals 8/3 for r=1 and 2 and zero for r=3. The denominator increases with r; the worst is an axis corner. For any other nonnegative unit vector n, at least one n_i≤1/sqrt(3), making the corresponding axis-corner error at least as large (the error decreases monotonically with n·w for fixed |w|). Equal n therefore minimizes the worst absolute squared dispersion error among all nonnegative taste directions, and simultaneously maximizes the minimum corner gap by the same monotonicity. Its exact worst squared error is

    Δ_max(M)=M[sqrt(M²/4+2M/sqrt(3)+4)−M/2−2/sqrt(3)].

As M→∞, the heavy taste decouples and the light effective four-band Hamiltonian becomes the Wilson form with mass (Σw_j)/sqrt(3), giving the particular coefficient r=1/sqrt(3) fixed by this minimax problem. The all-zone squared error saturates to 8/3; there is no claim of exact full-zone identity in a single taste. In the small-momentum expansion at fixed M>0, the leading mismatch is

    Ω²−E_light² = (1/12) Σ_{i<j}(k_i²−k_j²)² + O(|k|⁶).

The diagonal exact equality and residual axis anisotropy are a measurable regulator discriminator. Equal n selects a permutation-symmetric free spectrum; the onsite taste matrix need not respect every orientation or staggered lattice symmetry of the parent cochain exchange. It is not an autonomous symmetry-breaking proof.

## 4. Reciprocal gauge transport and exact curvature bound

Anchor the full cochain carrier at each coarse base cell x; replace translations by gauge-covariant compact shift operators T_j (parallel transport times translation). Then S_j=(T_j−T_j†)/(2i), W_j=I−(T_j+T_j†)/2. Since S_j,W_j are functions of the same unitary T_j, they commute and S_j²+W_j²=2W_j. The matter Hamiltonian uses D(U)=Σ(α_j S_j+β_j W_j) and the same onsite taste mass. Under local U(1) transformations all cochain factors rotate at the common anchor; the Clifford term acts only internally. Quantum link shifts implement the reciprocal electric-field change on each CAR hopping path, so Gauss's law remains conserved. This is a gauge-preserving lift on the supplied coarse anchor model, not proof that positive/negative energy branches persist at arbitrary interacting fields.

For arbitrary compact Abelian links define δ=max_p|1−U_p|. A signed pair of covariant translations has commutator norm ≤δ, because the two paths differ by a single oriented elementary plaquette. Every cross-direction commutator among S_j,W_j is a sum of four signed-shift commutators weighted by 1/4 in absolute value; its norm is ≤δ. Expanding D(U)² and using anticommutativity yields twelve cross-direction commutators. Consequently

    ||D(U)²−2Σ_j W_j|| ≤ 12 δ

uniformly in base volume. In a flat connection this square is exactly scalar covariant Laplacian. At nonzero field curvature the cross-commutators encode the expected spin/field response; no uniform interacting photon–matter dispersion equivalence is implied. The onsite term adds its own mass cross terms and the bound specifically controls the bare shared D(U), not H(U)².

## 5. Replay and boundaries

Run dec22ab_prop.js (standalone Node); all tests executed in V8. 29,478 scalar momentum cases (six M values, 17³ grid), 120 independent 8×8 matrix trace/minimal-polynomial/chiral checks (max normalized residual 2.44e−15), cochain square identity residual 1.78e−15, exact generator anticommutators, 4,000 positive taste-direction minimax tests, and signed plaquette covariance controls (phase residual 3.33e−16). Worst squared error agrees exactly with axis-corner expression at each M; for M=1,2,10,1000 respective light corner gaps 1.82480118,1.70359040,1.36765305,1.15736105. Uniform analytical inequalities control all unsampled momentum points.

This gives a common local parent hopping law for a free Maxwell block and a unique massless vectorlike Dirac taste, overcoming the previous nearest-neighbor exact four-band obstruction by retaining a massive auxiliary taste. It does not derive why photon and fermion copies share a primitive scale, why the taste term or particular projection is realized, why the matter is fermionic, or why interacting renormalization maintains equal velocities. Taste mass breaks microscopic chiral symmetry and radiative additive mass counterterms may be needed. The supplied cubic base geometry, coarse anchoring, field statistics and taste coefficient are explicit modeling choices, not a derived chiral Standard Model or TOE.

## 6. Exact four-band common dispersion by modifying the Maxwell differential: a decisive mobility obstruction

The M→∞ light spinor has squared dispersion Σ sin²k_i+(Σw_i)²/3. One can produce exactly the same bosonic dispersion by setting d'_i=i sin k_i−Σw_j/3. Commuting translation stencils imply d'^2=0, unique zero, and two Maxwell polarizations. Multiplying by 6 gives an integer cochain gradient g_i=3(z_i−z_i^{-1})+Σ_j(z_j+z_j^{-1}−2), allowing compact gauge transformations and local integer curl. But an elementary matter hop by displacement d with net charge Q must have a finite-support integer Wilson operator whose divergence is Q(z^d−1) in the Laurent ideal generated by g_i. This is impossible for any nonzero charge and any nonzero d. Let r=(3+sqrt(17))/2, so r²−3r−2=0. At the common complex zero (r,−1/r,−1/r) and its permutations, each g_i=2r−4/r−6=0. Evaluating the required endpoint Laurent polynomial then forces |r|^(2d_i−Σd)=1 for every i. Summing these equations yields Σd=0 and each d_i=0. Thus no finite-support ordinary point-charge motion can be gauged in this exact-match modified gradient, even allowing real coefficients. A separate compact obstruction at z_i=−1 modulo 3 gives an alternating Z3 gauge transformation on even tori that leaves all gauge fields unchanged but prohibits a unit charge crossing parity. Nonlocal volume-dependent dressing or different charged composites are not ruled out. The theorem is specific to this chosen changed gradient, not all possible common-dispersion models.

## 7. Escape: exact Maxwell dispersion from a local positive metric, keeping ordinary charge mobility

Do not change the ordinary cubical gradient. In real staggered Bloch phases set p_i=2 sin(k_i/2), Ω²=Σp_i². Define diagonal G with entries

    G_i=cos²(k_i/2)+Ω²/12 = 1−w_i/2+Σw/6.

All G_i lie in [1/3,5/3]. They are nearest-neighbor Laurent symbols and satisfy p^T G p=Σ sin²k_i+(Σw_i)²/3, exactly the projected single-taste Dirac dispersion. Let C(p) denote real cross product with p (the ordinary curl in staggered phases). The polynomial local quadratic Maxwell Lagrangian is

    L=(E^T G E−B^T adj(G) B)/2,
    E=dot A−d A0, B=C A.

The ordinary Gauss law p^T G E=0 leaves two propagating transverse physical modes. The identity

    C^T adj(G) C = (p^T G p)G−G p p^T G

gives both modes exactly ω²=p^T Gp. Hence the *complete* free photon and one four-band Dirac dispersion match at every momentum without doubling, and ordinary nearest-neighbor point-charge Wilson transport is available. This uses a supplied local positive metric rather than the canonical equal-weight Hodge action, and the normalized coefficient is inherited from the taste minimax construction. In canonical Hamiltonian form the electric energy is Π^T G^-1 Π/2, exponentially but not strictly finite-range: since ||I−G||≤2/3 and I−G has nearest-neighbor support, the inverse kernel beyond distance R is bounded by 3(2/3)^R via its convergent geometric series. The action itself has strictly finite spatial range. Compact interacting and exact microscopic finite-depth implementation of the metric remain unresolved. This is a distinct successful route around the modified-gradient charge mobility obstruction.
