# Six canonical causal qutrit metric pairs with real SO(3) orientation: sharp binary-port obstruction and spin-one lift

Intake master 330ad929 (Life 0.52). This continues the inverse-spectral branch/rod chart in the preceding reciprocal-constraints research and the new [optimal determinant record](https://github.com/wilcompute/W33-Theory/blob/330ad929/analysis/rocky_toe_replays/record_field_dynamics_20261229/determinant_records.md) calculation, which concerns fixed-copy heralding on arbitrary unknown projector or Choi inputs. Parallel ffb21f329a arrived during the pass: Pass 13139's round A15 long waves, static atom, paired absorber comparator and three-letter crystal search were read in the round report. These are distinct from the real-frame constraint targeted here. No parallel experiment was rerun.

Established mathematics: the Wilczek–Zee geometric connection [original paper](https://doi.org/10.1103/PhysRevLett.52.2111), [Fujii on Grassmann connections](https://arxiv.org/abs/quant-ph/0103011), [Schwinger, On Angular Momentum](https://digital.library.unt.edu/ark:/67531/metadc1019338/) on the symmetric spin representation. Symmetric squares and SO(3) spin-one transport are standard. The project contributions are a new general canonical-resource obstruction, an explicit integrated causal chart bypassing it with a larger port, a selected one-body parent, local metric-reference extraction, and reproducible operator transport checks. No physical spacetime dynamics claimed.

## 1. General binary-port no-go: the natural connection cannot be both real-frame-compatible and have six canonical pairs

A causal isometry V:C^d→C^(dr) determines rank-d output/environment projector P=VV†. Horizontal tangent directions are represented by X=V_perp† dV, an m×d matrix, with m=d(r−1). The natural frame connection V†dV has curvature

    C(X,Y)=X†Y−Y†X.

The normalized Choi Berry two-form is i Tr(C)/d. Vertical input-frame tangents are null for this two-form. This is a local statement, independent of how the actual record is parametrized.

Require the natural *projective* frame connection to reduce to real rotations: in a suitable frame its curvature lies in iR I_d + so(d) (we allow an arbitrary central U(1) phase). In such a frame all d imaginary diagonal entries of C agree. Let x_i∈C^m be the i-th column of X. The Berry form on the submanifold equals, up to a common sign/constant, every individual column form:

    ω(X,Y)=Im(x_i† y_i), for every i.

Restrict to any nondegenerate tangent subspace of real dimension 2s representing s canonical pairs. Each projection X→x_i is injective: if x_i=0, then ω(X,Y)=0 for every tangent Y, implying X=0. Thus 2s≤2m:

    s ≤ d(r−1).

This is stronger than the earlier unrestricted s≤d²(r−1). It applies generally even if the whole submanifold has additional null directions, because we can restrict to its symplectic complement of the kernel. For a single qutrit d=3 and binary port r=2, a real-frame-compatible chart has **at most three canonical pairs**. The previous six-pair binary-port GT metric chart cannot be repaired by changing its orientation frame or choosing another metric within that same natural Stinespring geometry. Any six-pair compatible chart requires r≥3. This no-go is specific to curvature reduction of the natural connection; choosing an independent connection is an escape, as is replacing the symplectic structure by a different gauge-reduced bracket.

For comparison, at r=3 the bound would be saturated by six pairs. The column maps are then symplectic isomorphisms to C^6. Compare the second and third with the first; call relative maps J,K. Off-diagonal imaginary symmetric curvature vanishes iff each relative map is skew-adjoint for the symplectic form. Combined with symplecticity this implies J²=K²=−I and JK=−KJ. Indeed J^*=J^−1=−J, etc., and applying to J^−1K gives anticommutation. Thus a saturated local tangent requires a quaternion algebra. One explicit tangent satisfies it: X(u)=[u,Ju,Ku] for complex u∈C^6, J=iσ_x⊗I3 and K=iσ_z⊗I3. Its curvature at the origin lies in central + real skew matrices and its trace is nondegenerate on 12 real dimensions. The exact pointwise identities are checked. However simply integrating that linear formula as Z=X(u) with S=sqrt(I−Z†Z) is NOT compatible in general away from the origin: 24 random controls give nonzero determinant of some trace-free curvature, from .568 to 15.37 with the supplied arbitrary tangent normalization. These numerical controls refute the naive integration, not every r=3 or r=4 submanifold.

## 2. An actual integrated bypass: qutrit with a five-state coherent port

Use a different smaller underlying Grassmannian, a two-column isometry W:C²→C⁵,

    W=[sqrt(I₂−Z†Z); Z], Z complex 3×2, Z†Z<I₂.

Lift it into the irreducible symmetric-square spin-one representation,

    V=Sym² W : Sym² C² → Sym² C⁵.

The domain is one three-dimensional carrier (qutrit), not two unrestricted simultaneous particles, and the output dimension is binomial(6,2)=15, which can be encoded as qutrit × five-state retained port. The bosonic/symmetric-space representation and output identification are supplied. This is an actual causal isometry V†V=I₃, so input marginal is exactly I₃/3.

Connection identity: on the symmetric subspace,

    V†dV = ρ₂(W†dW),
    ρ₂(A)=(A⊗I+I⊗A)|Sym² C².

For base u(2) matrix A, write A=(Tr A/2)I₂ + A0, A0∈su(2). Then ρ₂(A)=(Tr A)I₃+ρ₂(A0). The spin-one representation of su(2) in a fixed Cartesian basis gives ordinary real skew-symmetric 3×3 matrices. Thus the entire natural connection reduces to U(1)×SO(3), including nontrivial orientation curvature. The global subgroup representation maps U(2) to scalar times real rotation: U→det(U)·R(U/sqrt(det U)), where choice of square root changes the SU2 factor by its invisible center. This reduction does not require the hidden input frame to be independently measurable at all points; it specifies a subbundle of material frames.

Trace identity Tr ρ₂(A)=3Tr A gives normalized qutrit Berry connection

    A_qutrit = (i/3)Tr V†dV = i Tr W†dW
             = −Im Tr Z†dZ,
    F_qutrit = −2Σ_ij d Re Z_ij ∧ d Im Z_ij.

All twelve real chart directions are nondegenerate, hence exactly six independent canonical pairs. This is a genuine integrated chart, not only a tangent-space example. Combined with the no-go we have rigorous bounds 3≤r_min≤5; whether r=3 or 4 integrate some other compatible six-pair chart remains open. Within this particular symmetric-square construction n=5 is the minimal base dimension, because rank-two W in C^n has 2(n−2) canonical pairs.

40 random actual 15×3 isometry charts were tested. Exact curvature rank 12, Berry/connection/curvature residuals ≤5.56e−15; trace-free connection and curvature real part conditions ≤3.34e−15. Non-Abelian curvature is nonzero in every tested chart.

### A microscopic one-body selector for the real-compatible subspace

This spin-one lift is also a ground subspace of a simple supplied one-body number penalty on the fixed two-boson symmetric sector, not an arbitrary rank-three projector. Let h=Δ(I₅−WW†), a rank-two zero band. The two-boson Hamiltonian is (h⊗I+I⊗h) restricted to Sym² C⁵. With one-particle decomposition C⁵=C²_low⊕C³_high, the exact spectrum is

    E=0: Sym² C²_low, dimension 3;
    E=Δ: C²_low⊗C³_high, dimension 6;
    E=2Δ: Sym² C³_high, dimension 6.

The ground is exactly Sym² W, gap Δ for every W. A supplied one-particle unitary U_5 generated by a Hermitian a acts through the induced two-particle Hamiltonian (a⊗I+I⊗a), so it transports Sym² W exactly into Sym²(U_5 W), with synchronized motion and no extra arbitrary qutrit rotation. Twelve actual spectra/evolution tests confirm this. What is not supplied by the theorem is a fundamental dynamics choosing the moving W, matter-to-rod backreaction, or an autonomous physical adiabatic regime. This is a clean finite energetic selection mechanism given a two-level band.

## 3. Exact finite reciprocal transport, spin-two action, and the trace kinetic limit

For actual base isometries W_i,W_j, overlap of lifted frames is Sym²(W_i†W_j). If base overlap O is nonsingular, factor O=u h with u unitary and h positive. Sym² O=Sym² u Sym² h; Sym² h is positive (eigenvalues are products of positive eigenvalues). Hence polar(Sym² O)=Sym²(polar O). The projected SO3 connection therefore holds exactly for finite links, not just small curvature. A centered oriented link is det(u)^−1 Sym² u in Cartesian basis. A sequence of actual polar links has a lifted Wilson loop equal to the spin-one representation of the base unitary Wilson loop; central phase separates multiplicatively. As in the previous packet, this is comparison transport, not the raw overlap contraction itself.

72 tested finite rectangular loops from actual four base charts at each of three sizes gave positive real rotation angles ranging approximately 6e−5 to .017 radians (frozen exact values), polar comparison residual ≤3.7e−15. The real rotation acts on the symmetric metric tensor by g→R g Rᵀ; on the five traceless components it is exactly the spin-two representation. For a finite rotation angle φ its five-dimensional trace is 1+2cosφ+2cos(2φ), verified for all 72 loops to ≤1.2e−14. The sixth trace component is invariant. Given two supplied material metrics G_i,G_j in common calibrated Cartesian axes, the real link G_i^(1/2) R_ij G_j^(−1/2) exactly intertwines their positive Gram tensors; 72 Hermitian-free real metric compatibility tests residual ≤6e−14. Thus the earlier complex-curvature obstruction is genuinely bypassed on this restricted submanifold. No compatibility identifies this link with actual Levi-Civita transport or forces a spatial HDA.

Spin-two rotation covariance alone cannot derive the gravitational kinetic law. A rotation-invariant quadratic form on symmetric momenta decomposes as independent coefficients on the spin-two and trace representations:
a Tr(p_tf²)+b(tr p)².
A positive distinguishability tensor requires nonnegative coefficients, whereas the 3D DeWitt kinetic form Tr(p²)−(tr p)²/2 has b=−a/6. The real-frame spin representation constrains tensor organization, but not the signed conformal coefficient, constraint closure, or graviton dynamics. We do not claim the observed spin-two transport produces a spin-two physical particle. This is an exact kinematic constraint with a concrete remaining dynamical gap.

## 4. Six canonical rod coordinates from an actual selected branch Gram

The compatible chart also allows six commuting configuration coordinates to be associated with an operational Gram on its real reference section. Write Z=X+iY (three rows x_i in real X, each dimension two). For Y=0, take three fixed normalized symmetric-pair output modes among the lower rows of W: (0,1), (1,1), (2,2), counted within the lower 3. In the ordinary normalized symmetric basis, the three corresponding rows K of Sym² W are actual pair amplitudes. For distinct i,j the row is

    (sqrt(2) X_i1 X_j1, X_i1 X_j2+X_i2 X_j1, sqrt(2) X_i2 X_j2),

and repeated i=j yields (X_i1², sqrt(2) X_i1 X_i2, X_i2²). Set G=KᵀK, a genuine real Gram of the projected branch rods. At the exact rational X=[[1,2],[2,1],[1,3]]/20, the symbolic determinant of K is −3/2560000 and the Jacobian determinant of the six independent unscaled Gram entries with respect to the six X coordinates is 27/655360000000000000. Hence on an open chart G is positive, full rank and independently adjustable (three rods and origin again make a tetrahedron). This is not an arbitrary affine metric assignment.

Configuration G depends only on the commuting X coordinates; Y contains conjugate momenta. With g the trace-orthonormal vectorization of G and J=∂g/∂X, define p=2 J^{-T}Y. Then p·dg=2Y·dX, which differs from the actual Berry one-form by exact differential: A_qutrit=Y·dX−X·dY=2Y·dX−d(X·Y). Thus ∑ dp∧dg equals the actual symplectic form. 24 actual charts around the scaled rational witness use exact polynomial Jacobians and Hessians, checking Gram projection and canonical pullback, max residual <4e−12.

Important distinction: the projected-branch Gram is taken on the real reference section X, not the fluctuating complex record's raw Gram at nonzero Y. The actual record coordinates can be reconstructed from the supplied W chart (the lift identifies its subspace), then its reference Gram read out; input spin-one standard symmetric coordinates used for K and Cartesian spin-one coordinates used for real rotations are distinct bases. Their identification as three material axes is supplied, as in the preceding rod construction. This is a constructive local canonical Gram calibration; no claim that fixed Cartesian probes on arbitrary complex records yield G, or that material axes and space directions are selected autonomously.

## 5. Global normalization repaired on this restricted projector family

For arbitrary qutrit projectors the earlier normalized Choi Berry curvature had fractional periods −2π/3 on a single-column sphere, necessitating retention of input frame or determinant multiplier. The symmetric-square lift changes this topology. For a base frame change W→WU (U∈U2),

    det(Sym² U) = det(U)^3.

The qutrit normalized Berry one-form is exactly the rank-two base determinant line connection, so it is globally integral on the lifted projector family. Its underlying rank-two subspace can be recovered uniquely from Sym² W's range: the span of one-particle factors of symmetric tensors in that range is W's range, e.g. by contraction against arbitrary one-particle vectors. Therefore the base determinant line defines the integer-root bundle on that family. On the embedded base sphere rotating one column into an unused mode, Berry flux is −2π, not −2π/3. This does not refute the earlier arbitrary-projector optimal herald result: here a restricted base spinor structure is assumed and the identification is different. Twelve actual discretized latitude loops of the lifted 15×3 Choi frames verify the integer phase (finite overlaps converge; the base determinant is measured separately). No integer-root line exists on the full arbitrary-projector space, as previously proved.

## Replay

OPENBLAS_NUM_THREADS=1 python novel.py (NumPy, SciPy, SymPy). All assertions executed. Code and JSON retain failed naive r3 curvature controls, exact rational Jacobians, full complex matrices/curvature comparisons, real SO3 and spin2 finite transport, and parent spectra. The main result is therefore a **rigorous obstruction at binary-port dimension, together with a larger coherent-port solution**, including six canonical metric-reference coordinates and real rotation transport. The physically hard questions remain: select the base Grassmann band and material reference dynamically, couple actual matter/geometry reciprocally and derive spacetime constraint closure and signed kinetic energy. No hardware, full CI, GR, or TOE claim.
