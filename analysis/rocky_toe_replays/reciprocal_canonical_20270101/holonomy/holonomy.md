# Tetrahedral shear records: dense SU(2) holonomy, deterministic correction and an intrinsic orientation signal

## Context and scope

The previous spin-3/2 pair-disagreement packet `genus_six_constraint_20270101/gravity` and `klein` gives five Clifford quadrupoles and a real form of the Klein quadric. Prior repository BT4153, `research/coherent_pencil_20261218/HOPF_AND_WALL.md`, `protected_exchange_forces_20261231/shear.md`, `dual_dynamics_20261230/geometry.md` and `chord_information_20261230/extra.md` already establish Yang monopole/projector transport and related S3 chord instrument results. The new calculation uses only the **six actual tetrahedral edge axes** with the irreducible spin-3/2 physical quadrupole representation, exact same-branch correction on S4 without a sixth Clifford generator, an infinite-order finite alphabet, and intrinsic five-record orientation contrast. It does not claim physical gravity or autonomous quantum control.

Primary sources: [Avron et al., 1988](https://authors.library.caltech.edu/records/4r7sk-33e81), [Avron et al., 1989](https://authors.library.caltech.edu/records/mx6xv-m7h37), [Oi, direct degenerate projections](https://arxiv.org/abs/1402.1104), [Sugawa et al., Yang monopole measurement](https://pmc.ncbi.nlm.nih.gov/articles/PMC6561486/). General non-Abelian Berry connection and Chern topology are established, not original claims.

## 1. Native six axes span the full five-shear space

The four tetrahedral vertices are (1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1). An unoriented unit edge direction u gives the normalized real symmetric traceless tensor n(u)=sqrt(3/2)(uu^T-I/3). Their scalar products are (3(u.v)^2-1)/2, hence 1 on the diagonal, -1/2 for opposite edges, -1/8 otherwise. The six-by-six Gram spectrum is 0, (3/4)^2, (3/2)^3. Thus all five shear directions are present, without independent supplied directions on S4. Every five-element subset is a basis (unique scalar relation is the sum). Each of those five determinants has absolute value 9/16, with the actual sign in this record convention evaluated.

Let Q(n)=sum n_A Gamma_A, where Gamma_A are the normalized physical spin-3/2 quadrupole matrices from the previous paper. Q(n(u))=J_u^2-5I/4, exactly, so the positive rank-two projector is the |m_u|=3/2 doublet.

## 2. Deterministic correction from only the two endpoint tensors

P_n=(I+Q_n)/2. For c=n.m in (-1,1), p=(1+c)/2, `P_n P_m P_n=p P_n`. Standard successful transport is W=P_m P_n/sqrt(p). Define
T=(Q_n-c Q_m)/sqrt(1-c^2).
T is a Hermitian involution, anticommutes with Q_m, and maps the other measurement result into P_m. On the input support,
T (I-P_m) P_n = sqrt((1-p)/p) P_m P_n.
This follows by substituting Q_n=cQ_m+sqrt(1-c^2)T; the off-diagonal block of P_n in the Q_m decomposition is exactly sqrt(1-c^2)T/2. Consequently the **normalized successful and corrected-failure maps coincide**, rather than only preserving a payload modulo a nontrivial random Pauli. The correction is available in the same five-quadrupole linear span; the earlier S3 construction used an extra fixed chirality generator and logical byproduct.

No logical measurement result is leaked. For a coherent implementation, append an initialized flag, coherently measure P_m then apply T controlled on the minus flag. The output on any clean input, even reference-entangled, factorizes into W|psi> and sqrt(p)|0>+sqrt(1-p)|1>. Uncompute that known flag state to zero with a geometry-conditioned one-qubit rotation. Thus ideal comparison/recovery can be implemented reversibly without a discarded flag or postselection. This requires endpoint-dependent coherent controls, accurate encoding, and the initial support. It is not a bath-derived process or a new general error-correction theorem. The computation tests all 30 ordered nontrivial directions.

## 3. Finite tetrahedral alphabet yields dense SU(2)

Use indices 0=01,1=02,2=03,3=12,4=13,5=23. Triangles (0,1,2,0) and (0,1,3,0) contain only adjacent tetrahedral edges. The successful loop is a determinant-one quaternionic spinor map, with half trace
(1+a+b+c)/sqrt(2(1+a)(1+b)(1+c))=10 sqrt(7)/49,
where a=b=c=-1/8. Its uncorrected success is 343/4096. The angle is irrational in units of pi: if eigenvalues were roots of unity, 2 cos theta would be an algebraic integer, so its square 400/343, a rational noninteger, would be an integer. Both loops are infinite order. From the four-vector Gram shared-edge formula (within the four-dimensional Clifford subspace, as in prior geometry.md), their commutator half-trace is exactly 5143/16807. This follows by expanding the Pauli commutator or the prior Gram formula, with no fitted controls. Consequently the two rotation axes differ, and the closure of their subgroup contains the two distinct full one-parameter tori (each from the powers of its irrational rotation). Their Lie generators and bracket span su(2), so the closure is all SU(2). The inverse loops occur by reversing the sequence. Only fixed native edge comparisons and their above recovery controls are required; no arbitrary continuous shear angle is needed. It is a mathematical holonomic universal single-qubit gate set, not a scalable hardware threshold, protected entangling gate, or autonomous dynamical rule.

## 4. Five-record loops detect shear orientation without an inserted chirality tag

In Cl5, the volume product of this irreducible representation is scalar chir I, chir=-1. The half-trace on a normalized cyclic five-step holonomy (five distinct vectors, base repeated) can be expanded in Clifford words:
Tr(W)/2 = (E+chir det[n0,n1,n2,n3,n4])/(16 sqrt(p_loop)).
Here E is 1 plus all pair scalar products plus the sums of ordered four-factor contractions; scalar parts only involve Gram entries. The reversed order of the final four vectors has even permutation sign. Every 1/3-factor trace vanishes by anticommutation and the only orientation-sensitive term is the 5-factor determinant. Reflecting one coordinate of all n leaves the full Gram matrix and every record probability unchanged, yet flips the determinant. This is an intrinsic rank-two loop contrast, no additional chirality-tag operator, unlike the four-pointer S3 witness.

For the native cycle 0,1,2,3,4, the oriented determinant is +9/16, loop success 2401/262144, half-trace -40/49, reflected -4/49. The unnormalized controlled interference half-trace contrast is -9/128. With deterministic correction the conditional loops themselves have half-trace contrast -36/49. Other orders checked distinguish analogous signs. The controlled interference convention requires a shared phase reference and coherent route choice. These two families are contrasted in fixed Clifford representation; a physical frame change and the other Clifford irreducible orientation must not be conflated.

In particular, every physical O(3) rotation/reflection acts on symmetric traceless tensors by X->RXR^T, an orientation-preserving five-dimensional transformation: if R is improper then -R is proper and induces *the identical action*. Therefore **ordinary spatial parity does not flip this shear chirality**. This rules out an inference of physical matter asymmetry from the five-loop orientation signal alone.

## 5. Restricting the quadrupole bundle to actual spatial directors

For n(u) axial, parameter space is RP2 since u and -u give the same tensor. In the heavy |m|=3/2 doublet, projected J_x,J_y vanish and J_z=3 sigma_z/2. Smooth adiabatic frame transport on the oriented S2 cover is Abelian (opposite phases for +/-m), and the noncontractible RP2 director loop swaps those states (normalizer of U(1) in SU(2)); hence this sector on axial directions alone cannot implement arbitrary smooth adiabatic SU(2) holonomies. In the light |m|=1/2 doublet, the projected J_x,J_y,J_z are sigma_x,sigma_y,sigma_z/2; projected curvature at the pole has magnitude 3/2 with opposite sign and transport mixes its axes. The director half-turn is the same swap matrix up to the stated basis. Direct polar products as the half-turn is subdivided into 16,64,256 steps converge to this exact adiabatic loop; numerical errors 0.02162,0.001339,0.00008364. The finite tetrahedral straight-geodesic comparison protocol above is not confined to smooth axial S2 paths: chords on S4 exploit biaxial intermediate tensors. This is why its density theorem does not contradict the heavy smooth-rotation obstruction.

All matrix tests and exact Gram/Pfaffian-style scalar identities are in holonomy.py, output holonomy.json. NumPy, SciPy, SymPy needed. No full CI or hardware.

## 6. Exact first-moment scrambling of native loops

Uniformly choose an ordered triangle with fixed base edge 01 (20 loops including inverses), applying the deterministic corrections. Each unitary has conjugation action on the three traceless logical Pauli matrices. The averaged action has characteristic polynomial

    (343 z+8)(1715 z+256)(1715 z+283)/1008840175.

The eigenvalues are -8/343, -256/1715, -283/1715. Thus the norm contraction of this self-adjoint logical random-unitary channel on traceless matrices is 283/1715, and the absolute first-moment gap is 1432/1715 ≈ .834985. This is a genuinely quantum operator channel from the actual six shear axes, rather than a commutation graph mixing proxy. It does not certify higher design moments, a many-body scrambling time or fixed logical error rate.

Exact certificate: write each unnormalized quaternion loop as alpha_i I+B_i with imaginary quaternion vector b_i. The Gram entries of b_i equal alpha_i alpha_j−Tr(R_i R_j)/2, which are computed by exact Clifford trace expansion (even-word contractions, odd five-word determinant). If p_i is its success, the rank-three matrix M=(1/20)Σ b_i b_i^T / p_i has the nonzero spectrum of the 20×20 matrix of those Gram entries multiplied by diag(1/(20p_i)). The characteristic polynomial of M follows from its first three traces by Newton identities. Pairing each loop with its inverse removes the antisymmetric adjoint part and gives the averaged adjoint as 2M+(1/20)Σ(2alpha_i²/p_i−1)I. The displayed polynomial follows by substitution and was independently verified from the actual 4×4 spin operators.
