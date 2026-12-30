# Autonomous reciprocal determinant–spin-one selection, exact quadratic mode and conjugate-pair escape test

Intake: master cf6ca0e5772b5c79c5481ac652d53df1fce1c2ce reserves Pass 13140 without tree changes after be243d6480803b4b8caf553b1c1947736b364f62. I read the prior `frame_selection_20261229/novel.md` construction in full: W:C^2→C^5, V=Sym²W:C³→C¹⁵, exact projective SO3 connection, six canonical chart pairs, one-body selector with an externally supplied plane. This packet replaces that prescribed plane by a reciprocal quantum determinant field. It does not identify the auxiliary spin group with physical rotations. Relevant literature: Chojnacki et al., [Gravitational wave analogues in spin nematics and cold atoms](https://arxiv.org/abs/2310.10078), an explicit spin-one-magnet route to relativistically dispersing spin-two analog excitations. Our mode count and scaling obstruction are distinct; an analog spin-two excitation is not in itself an Einstein graviton. Jenkins, [Constraints on emergent gravity](https://arxiv.org/abs/0904.0453), explains why emergent stress-energy and spin-two gauge invariance require separate checks.

## 1. Microscopic selected plane without a supplied W

Let F=Λ² C⁵ (dimension 10, a two-fermion record) and B=Sym² C⁵ (dimension 15, the available spin-one carrier plus retained port). Their generators are E^{ab}=c_a†c_b in the two-particle (anti)symmetric sector. These obey the exact U(5) Lie algebra. For two representations R,S write Q_RS=Σ_ab E_R^{ab}⊗E_S^{ba}.

On an arbitrary connected neighbor graph use the positive Hamiltonian

    H=J Σ_<ij> (2I−Q_FF(ij)) + κ Σ_i (2I−Q_FB(i)), J,κ>0.

These are pairwise, reciprocal exchanges; neither contains a predetermined W or a metric. The U(5) symmetry preserves total generator charges. Their complete pair spectra (energy, multiplicity):

* record-record: (0,50),(2,45),(6,5);
* record-carrier: (0,105),(4,45);
* optional carrier-carrier 4I−Q_BB: (0,70),(4,105),(6,50).

The exact spectra follow from the U(5) quadratic Casimir C(λ)=Σ_i λ_i(λ_i+6−2i) and 2Q=C_total−C_R−C_S. F⊗F Young diagrams [2,2], [2,1,1], [1,1,1,1]; F⊗B [3,1], [2,1,1]; B⊗B [4], [3,1], [2,2]. The verifier independently constructs and diagonalizes the entire finite matrices.

For an arbitrary two-plane W and normalized f=w₁∧w₂, the one-particle density of f is P=WW†. The Plücker vector determines P. For product records f_i,f_j the bond expectation is

    2−Tr(P_i P_j) = sin² θ₁ + sin² θ₂,

where θ₁,θ₂ are the two principal angles. It vanishes exactly when the two planes coincide. For a carrier b with one-particle density ρ_b of trace two,

    <f,b|2I−Q_FB|f,b>=2−Tr(P ρ_b)=<b|N_outside_plane|b>.

Zero occurs precisely if b∈Sym²W. Positivity implies every common-plane product record and arbitrary carrier vector in its local three-dimensional lifted band is an actual zero-energy ground vector, not merely a variational stationary point. The previous externally prescribed one-body selector is now exactly the partial expectation of the reciprocal operator in the record state. In other words, a *shared relative plane* is selected among coherent product configurations while its absolute orientation remains unselected. At finite volume the symmetry and extensive encoded degeneracy persist; no unique W or proof that every entangled ground is such a product is claimed.

50 random complex two-plane controls independently verify both actual kernel identities (maximum residual 2.63e−16). Generator commutators pass at 4.44e−16. Ground-space projection of the reciprocal coupling supplies no signed DeWitt trace coefficient.

## 2. Actual reciprocal transfer and the exact quadratic mode

Polarize all records in |0∧1>, with carriers in |00>. A record-only defect replacing label 1 by an unused μ∈{2,3,4} stays in this one-defect sector. The carrier remains in |00>, so locking energy vanishes. The exact record bond matrix on an excitation on either end is [[1,−1],[−1,1]], giving H=J L_graph. On a ring

    E(k)=2J(1−cos k) = J k²+O(k⁴).

The branch is quadratic (z=2), not a massless relativistic wave. This is an exact finite quantum invariant subspace, not spin-wave approximation. It survives the optional positive carrier-carrier exchange, which is a separate supplied interaction and restricts the arbitrary carrier manifold.

Replacing label 0 instead has additional genuine backreaction, and cannot be reduced to a two-level hop. Total U(5) diagonal charges identify a 2N+N² dimension sector on an N-site graph: x_i is record hole 0 with μ at site i; y_i is the carrier |0μ> at i; z_ij is record hole 1 with μ at i plus carrier spin flip |01> at j. Choose signs from E^{μa} on the determinant. The exact onsite block in (x_i,y_i,z_ii) is κ times

    [[ 2, −√2, +√2],
     [−√2, 1, −1],
     [+√2,−1,  1]],

with spectrum 0,0,4. Locking is zero on separated z_ij. Record hopping contributes J L on x and the first coordinate of z; optional carrier-carrier coupling contributes 2J_B L on y and the second coordinate of z. Thus the full reciprocal many-body sector is constructible without truncating the moving spectator. With optional carrier-carrier coupling, global lowering by Σ E^{10} commutes with H and sends each exact hole-1 eigenvector u into the vector (−u,0,√2 u⊗1), with unchanged graph-Laplacian energy. Consequently locking and reciprocal backreaction alone cannot turn all native modes into relativistic waves.

The verifier implements exact local F/F and F/B matrices and both single-excitation graph sectors. 36 complete graph-matrix tests (four ring sizes, three locks, three optional carrier exchange strengths) preserve the quadratic branch to 3.22e−15, and verify positivity. For N=7, J=1, κ=.7, J_B=0, a record-only localized x excitation evolves reciprocally. At t=1 probability in a carrier high mode is .18337610 and correlated record/low carrier flip probability .57387075, leaving .24275315 in bare x. At t=2 these values are .16024270, .66707456, .17268274. This is a coherent quantum transfer with exact norm, not an external link. It is a chosen exchange model without a spatial metric dynamics or physical mass measurement.

## 3. A representation-theoretic spin-two obstruction for the current five-port real-frame chart

Suppose physical rotations were required to act through an SU2 representation on C⁵, preserving the selected two-plane which transforms as spin 1/2; this is an additional hypothesis, needed to identify the previous spin-one fiber action with a spatial rotation. Then the linear Grassmann tangent is Hom(C²,C³). Every possible SU2 representation on a three-dimensional complement is spin 1, spin 1/2⊕0, or three spin 0's. Tensoring the complement with the dual spin-1/2 gives respectively

    3/2⊕1/2,
    1⊕0⊕1/2,
    1/2⊕1/2⊕1/2.

None contains spin two. Although the earlier spin-one fiber carries a spin-two action on quadratic metric tensors, no equivariant *linear* spin-two order-parameter excitation follows from this Grassmann chart at such a symmetric reference. A minimum spin-3/2 complement (four dimensions) is required for a spin-two tangent: 3/2⊗1/2=2⊕1. The minimal base dimension within the symmetric-square recipe is then six, yielding Sym²C⁶ dimension 21, qutrit×seven-state port. This is an exact representation-size obstruction only for the specified equivariant embedding. It does not rule out nonlinear composite spin-two fields, other charts or spatial rotation actions mixing sites. Nor does seven-state port guarantee helicity-two gravity.

## 4. A route out of the quadratic mode using a conjugate record, with a strict caveat

Use two Grassmann determinants, one record in F and one conjugate record in F*. Their normalized Berry forms have opposite signs. The following actual on-site Hermitian coupling is SU5 invariant:

    H_c = g (8I − Σ_ab E_F^{ab}⊗ conjugate(E_F^{ab})).

Its exact spectrum is 0^1, 5g^24, 8g^75, verified by constructing the full 100×100 matrix. The zero vector is the maximally entangled invariant singlet. In a product f(W)⊗conjugate(f(V)) the coherent-state energy is g(8−Tr(P_W P_V)), with minimum 6g over those products at W=V. Thus unlike the first reciprocal selector, the aligned product is not the finite quantum ground. This matters: the following continuum is a coherent-state/ordered-phase harmonic calculation, and may fail when quantum fluctuations favor the rung singlet.

With intralayer J(2I−Q_FF) on each layer, expand around aligned reference W=V. Near the common origin, Grassmann coordinates z,y∈C^{3×2} have Berry terms of opposite sign and exact second-order energy

    ε(k)(||z||²+||y||²)+g||z−y||²,   ε=J λ_graph(k).

For each complex coordinate the linear equations are

    i dot z=(ε+g)z−g y,
    −i dot y=(ε+g)y−g z.

Equivalently q=(z+y)/sqrt2, r=(z−y)/sqrt2 give i dot q=(ε+2g)r, i dot r=ε q. This yields the exact harmonic relation

    ω²=ε(ε+2g),   ω~√(2Jg)|k|.

The signed Berry difference genuinely supplies a second-order-in-time wave at the coherent level instead of an isolated quadratic branch. The Hessian is nevertheless nonnegative: eliminating r gives positive kinetic coefficient 1/(ε+2g) for q, not a signed conformal tensor term. Nor are there two transverse polarizations: six complex q components give twelve real harmonic configuration directions before additional constraints. The physical rotation obstruction above also still applies. A genuine constrained spin-two theory must derive local gauge constraints and the signed off-shell structure rather than identifying this linear spectrum with gravity.

24 random plane pairs verify the entire quantum product symbol (residual 2.58e−14), finite-difference checks verify its quadratic term, and 18 independent mode-frequency cases verify harmonic dispersion. At N=1024 and g=1, J=1, ω/k=1.41422465, within 8e−6 relative of sqrt2. No ordered phase, quantum spin-wave pole, Lorentz symmetry or GR has been certified. The singlet competitor is an explicit warning, not ignored.

## Replay

OPENBLAS_NUM_THREADS=1 python frame.py (NumPy). Exact analytic claims supported by full small matrices and representation identities; dynamics tested in the complete conserved-charge sector built from local generator actions. The output includes frozen spectra, all sampled dispersions and time-series probabilities. The code is self-contained and performs no downloads. No hardware or full repo CI executed.

The most useful next step is to examine a large-representation, staggered conjugate lattice where a duplex ordered phase is demonstrable, and build the six-dimensional-base spin-two tangent with microscopic first-class constraints. One cannot get the signed Einstein kinetic form by eliminating stable positive harmonic coordinates in this model alone.