# Local coherent motion with both spin-two Gauss constraints

Baseline: master 12e68c4a0dfdde62b3900bd0b1658010c7309ed1, Life v0.7. Its [signed record response](https://github.com/wilcompute/W33-Theory/tree/12e68c4a0dfdde62b3900bd0b1658010c7309ed1/analysis/rocky_toe_replays/life_access_signed_records_20261229) treated conserved c-number sources. This pass tests actual quantum mobility and reciprocal backreaction with exact local finite-field Gauss constraints. Run the accompanying standalone Node verifier (no dependencies).

## 1. Exact tensor gauge algebra

On the integer lattice take commuting skew-adjoint local differences D_i=T_i−T_i^{-1}, D²=ΣD_i². There are six qutrit tensor coordinate registers h=(hxx,hyy,hzz,hxy,hxz,hyz), with conjugate canonical momenta π=(pxx,pyy,pzz,2pxy,2pxz,2pyz). All Weyl exponents are in F3. We keep integer representatives for the polynomial identities. Define the linear scalar constraint R and vector constraints L:

    R(h)=Σ_i D_i² h_ii+2Σ_{i<j}D_iD_j h_ij−D² tr h,
    L_j(p)=Σ_i D_i p_ij.

In the six canonical coordinates the vector check coefficients are represented by 2L to avoid fractions. The scalar and vector Gauss operators are respectively products of Z and X with these coefficients; they commute exactly because R (2L)^*=0, using skew adjoints of D_i (the adjoint is transpose with reversed shifts). This is checked as an integer Laurent polynomial identity, not merely on sampled source states. Neutral gauge eigenvalues are chosen +1. A compatible stabilizer vacuum exists because the X-type and Z-type generators commute and each group is internally Abelian; one may use the equal superposition of vector-gauge shifts of h=0.

These operators are a discrete linearized-gravity comparator of the Gu-Wen tensor-gauge type, not a derivation of the constraints from native exchange. The central derivative has near-doublers under refinement; no acoustic dispersion claim follows. The algebraic identities hold on any periodic quotient, including the existing generalized-Heawood skew coordinate covers, by imposing its periods. Our finite motion test is on a local Cartesian coordinate window (not a full native many-cell simulation).

## 2. Derive actual local source dressing

A signed quadrupole packet is encoded by a position x on one x-direction row and a velocity v=±1. Let s_x be the unit lattice occupancy at (x,0,0). Let δs=s_x−s_{x−v} be the incoming occupancy difference. Supply the scalar label and vector label

    ρ=D_x² s_x,     j_x=−D_x δs,     j_y=j_z=0.

Integer lift of ρ consists of +1 at the two sites displaced by ±2 and −2 at its center; it is not positive mass. It has zero total charge and dipole. The source current is a signed flow record, not independently the mechanical momentum of massive particles.

Take local geometrical dressing

    h_s=diag(s_x,−s_x,−s_x),    p_s,xx=δs, all other p_s,ij=0.

Direct identities give R(h_s)=2ρ and L(p_s)=−j. Thus the combined gravitational-strength convention is the earlier canonical one with g=1. A Weyl displacement W_s=Z^{π_s} X^{h_s} carries the neutral Gauss sector into precisely the joint source-dependent sector. Source labels are commuting occupation observables at one instant, so averaging conditional sector changes does not break the constraint. For one or several packets, use total h_s and π_s, sums of these finite-support dressings.

A local velocity coin followed by conditional nearest-neighbor streaming maps such packets coherently. Dress each walk update by W U_walk W†; this is an actual unitary acting on the joined source and field register, preserving both Gauss constraints exactly. The controlled X displacements use only the occupation at a site; controlled Z displacements use the site and its incoming nearest neighbor, so W itself can be a bounded-depth local circuit. On a one-particle occupation encoding the inverse pair of directional shifts can also be effected with onsite and neighbor channel swaps. Multiple packet dressings use a fixed ordering (all X before all Z) so overlapping Weyl phases are well-defined. The construction does not rely on infinite-support dressing for these zero-moment packets.

For every nonzero transition from (x,v) to (y,w) with y=x+w one has

    ρ_new−ρ_old + D_x j_new =0,
    j_new−j_old + D_x S_xx=0,
    S_xx=(δs)_new−(δs)_old, other S_ij=0.

The second is a discrete momentum continuity identity, with stress defined as the time difference of the constrained longitudinal momentum displacement. Since these are equalities for every matrix element of the transition, they hold as Heisenberg operator identities for an arbitrary quantum superposition, including a field-dependent phase between moves. The replay checks all 124 allowed source-position/velocity transitions on a 31-position periodic row, including endpoints, and integer scalar/vector checks (source transforms taken modulo the periodic length). These conservation statements also hold for sums of independently streaming packets. In the 12 simulated steps there is no spatial wrap from either initial site; the local polynomial support fits inside a native cover with transverse periods at least 13.

The stress is an operational (source-flow) stress record derived from the discrete current difference. We have not shown that it is the metric variation of a Lorentz-covariant matter action, nor that ρ is a local matter Hamiltonian density. These distinctions are central to the TOE test.

## 3. A nontrivial, local neutral tensor mode

Let a=(D_y,−D_x,0) and b=(D_xD_z,D_yD_z,−D_x²−D_y²). Both are transverse and orthogonal under the polynomial dot product. Define symmetric field displacement

    V=D² aa^T−bb^T.

Then tr V=0, D_i V_ij=0, and R(V)=0 identically. V is a nonzero local shift of the neutral tensor field with radius four in coordinate steps. Its finite support and identities are checked exactly. To show it is not pure gauge, take local curvature

    Q(h)=D_y² hxx+D_x² hyy−2D_xD_y hxy

at the origin, radius two. It annihilates vector gauge shifts (Q(2L)^*=0). Pairing with V gives

    Q(V)=D²(D_x²+D_y²)²;   [Q(V)]_origin = −152 ≡ 1 mod 3.

Consequently physical Z^Q and X^V form a noncommuting Weyl pair. X^V commutes with every scalar and vector Gauss operator; Z^Q does too. Choose the neutral gauge vacuum with Z^Q=1. The three states (X^V)^n |Ω⟩ are orthogonal since their Q eigenvalues differ, and the two physical operations act as exactly a qutrit Z and X. No oscillator assumption or global dense field operator is introduced. This is one protected local curvature mode, not a propagating physical graviton.

## 4. Reciprocal bare field pulses and moving sources

Now apply two supplied, gauge-invariant bare field pulses

    U_Q=exp[-iλ (Z^Q+Z^−Q)/2],
    U_V=exp[-iτ (X^V+X^−V)].

They have no explicit particle-source terms. Their actions in the W-dressed physical subspace nevertheless depend on the local source by exact Weyl conjugation:

    W_s† Z^Q W_s=ω^{Q(h_s)_origin} Z^Q,
    W_s† X^V W_s=ω^{−<π_s,V>} X^V,  ω=exp(2πi/3).

Thus their reduced three-state matrix is conditional on both local scalar dressing and the incoming vector current. There are no direct pair pulses. With two packets, exponents add, because h_s and π_s add; both packets couple to the same physical field operators. The process is unitary, and both Gauss constraints hold after every bare pulse and every dressed source move. Curvature pulses are local integer Weyl products; the X pulse is a local finite-support operation rather than a sum over the whole lattice. Supplied pulse durations λ,τ and the coin sequence are not selected by the geometry. A genuine autonomous model must derive them or replace them with native causal eligibility events.

The numerical check uses a 31-position, two-velocity, one neutral qutrit register (186-dimensional physical isometry), field initially |+⟩, one walker at x=0, v=+1, with a Hadamard coin per tick. Each tick applies both physical field pulses followed by the dressed coin-stream. λ=.7, τ=.4 in dimensionless phase units. Exact finite unitary pulse formulas use a three-point discrete Fourier transform for U_V. No simulation of an unconstrained gauge-nonphysical state is needed. The source-position marginal is physical because source coordinate readout commutes with W; field purity refers to the reduced **dressed neutral mode** after W†, not a gauge-dependent bare field partition. The numerical normalization error is below 1e−12.

| 12 ticks | Value |
|---|---:|
| Free field purity | 1 |
| Coupled neutral field purity | .4168793292 |
| Source total variation distance from free walk | .2545404068 |
| Source TV from curvature pulse alone (τ=0) | .2662065152 |
| Largest TV from free over ticks 0–12 | .2936405011 |

The change in source position statistics distinguishes curvature/current backreaction from a mere global phase, and the loss of neutral-mode purity certifies entanglement in the dressed bipartition.

A two-packet test uses the same shared physical field, independent coins and streams for each packet, at x=0 moving right and x=2 moving left. The reduced physical dimension is 31²×2²×3=11,532. There is no direct source-source phase or collision law. Comparison is with each packet's own single-packet run under the same field pulses, and with both field pulses zero.

| 12 ticks | Value |
|---|---:|
| Left packet TV distance from its independent run | .1544929811 |
| Right packet TV distance from its independent run | .1625944448 |
| Position mutual information with shared field | .0872803986 bits |
| Position MI in free control | 0 within rounding |

The shared local field mediates reciprocal statistical dependence. This is a real finite quantum source/field transport example with both exact Gauss constraints, not just assigned attractive pair potential or an isolated static susceptibility. It does not establish an attractive long-range force, a graviton pole, particle masses or Einstein source normalization. The source motion is restricted to a single row and quadrupole charge, and no full arbitrary-momentum six-channel matter sector is yet constructed.

## 5. The non-Abelian matter stress obstruction

The present success uses same-time commuting labels ρ,j. There is a severe limit to extending this by simply substituting generic quantum stress operators. A scalar Gauss constraint of the form R_x(h)−2gρ_x, with independent commuting coordinate-only R_x and matter-only densities, has commutator 4g²[ρ_x,ρ_y]. Hence physical states satisfying both must be annihilated by that commutator. If it is invertible there are no such states. Exact finite qutrit example: take two scalar check operators A=Z^{R_x}⊗X_m and B=Z^{R_y}⊗Z_m on an overlapping matter qutrit. The commuting geometrical factors cannot cancel the nontrivial central Weyl phase between A and B; there is no common +1 state. This is a simple algebraic obstruction to exact independent linear constraint stacking with arbitrary overlapping quantum matter. In full gravity the constraints contain nonlinear metric/momentum terms and obey a non-Abelian hypersurface-deformation algebra, so the result does not rule that out. A local conjugation using compensating clock/rod degrees could restore exact commutation but would change the constraints and their physical source interpretation.

## 6. What now counts as a breakthrough?

The previous packet's Pauli–Fierz comparator reproduces all six source signatures and the retarded conserved-source amplitude, while this packet supplies actual local reciprocal mobile quantum sources and a nontrivial Weyl gauge field, with an explicit continuity/stress certificate. The two advances are not yet one model: this packet uses a finite qutrit gauge algebra, signed quadrupoles and an engineered Floquet walk rather than the canonical quadratic action. It demonstrates that exact constraints do not force every reversible source to be frozen. What remains is deriving an honest energy-momentum tensor, a source stress coupling and a continuum positive-TT dispersion in the same dynamics; the noncommutative-source obstruction explains why this requires more than simply replacing c-numbers by operators.

Primary context: [Gu and Wen, Emergence of helicity ±2 modes from qubit models](https://arxiv.org/abs/0907.1203); [Pretko, The fracton gauge principle](https://doi.org/10.1103/PhysRevB.98.115134); [Donnelly and Giddings, Gravitational dressing and obstructions to locality](https://doi.org/10.1103/PhysRevD.94.104038). These works establish related tensor gauge and dressing mechanisms; no general priority claim is made. This application tests exact local Weyl matter dressing and reciprocal motion rather than only the vacuum helicity spectrum.

## 7. Static-source limitation, and an exact local word-relation repair

The preceding dynamical model has a further exact limitation: if a source is pinned, the two bare neutral Weyl pulse terms see phases q_s,p_s that can both be removed by one inner qutrit displacement. Indeed if D=X^{q_s}Z^{p_s}, then D† Z D=ω^{q_s} Z and D† X D=ω^{−p_s} X. Thus every pinned-source Hamiltonian or Floquet spectrum formed from just those two pulses is identical, even at large source phases and strengths. The reciprocal moving-packet statistics above arise due to changes of dressing during motion, not static energy binding. This is a useful negative control.

More generally let S be the isotropic space of finite Pauli stabilizer exponents, and W the linear span of the exponents of a selected family of bare gauge-compatible Weyl terms, W⊂S^⊥. A source dressing induces a linear phase character χ_s(w) from the Weyl commutator. It can be removed on **all selected terms at once** by an inner displacement in the neutral physical sector iff χ_s vanishes on W∩S. Necessity: any w in that intersection acts as a fixed scalar in the neutral sector, hence cannot have its phase changed by conjugation. Sufficiency: χ_s descends to the image of W in the logical symplectic space S^⊥/S. Extend this linear functional to the entire quotient, then use its nondegenerate symplectic form to represent the functional by a logical displacement. Choose a lift back to S^⊥. The conjugation reproduces all phases. This result assumes ordinary finite prime-dimensional stabilizer algebra and a fixed neutral sector; it is not a claim about arbitrary non-Pauli Hamiltonians.

Therefore for a static source to change the spectrum through a selected family of bare Weyl terms, at least one product relation among those terms must be a charged scalar or vector Gauss stabilizer. This condition is necessary, not sufficient: spectral coincidences can still occur. This clarifies why a lone unconstrained logical Weyl pair cannot produce static force using this mechanism. It calls for a native closed interaction word rather than independently choosing arbitrary signed source couplings.

A minimal explicit local comparator: take W1=X^V, W2=Z^Q and add W3=S_local ω² W1 W2, where S_local is the scalar Gauss check at the origin. The third product is a bare field operator commuting with all constraints; its support lies in the same finite neighborhood. The factor ω² is the symmetric qutrit Weyl convention. Supply equal coefficient and consider H=−Σ_{i=1}^3(W_i+W_i†). No separate direct matter-pair term is inserted. In a source sector the first two phases can still be removed, but W3 retains the source stabilizer phase ω^σ. For a local scalar charge σ=R(h_s)(origin) modulo three, the residual matrix is the three-term Weyl Hamiltonian with generators X,Z,ω^{σ+2}XZ. The replay enumerates every ordered word through length four (6^4=1296 before filtering), taking exact mod-three phases:

| Gauss phase label σ | tr H² | tr H³ | tr H⁴ | characteristic polynomial |
|---|---:|---:|---:|---|
| 0 | 18 | 0 | 162 | x³−9x |
| 1 or 2 | 18 | −27 | 162 | x³−9x+9 |

Both are traceless 3×3 Hermitian matrices. The neutral ground energy is −3; the two nonzero-charge ground energies coincide at approximately −3.41147412781. The source dependence is a genuine spectral effect of a local interaction-word relation ending in the Gauss check (already visible at cubic trace order), in contrast to the phase-removable pair. The loop coefficient is not derived from matter exchange: the third local bare term was deliberately supplied, and because it contains the charged check it does not by itself prove that matter dynamics creates such a term. It is a candidate target for a perturbative exchange construction and an exact diagnostic of which form of interaction is missing. Its numerical energy shift is not Newton's coupling or a sign-correct gravitational force.

