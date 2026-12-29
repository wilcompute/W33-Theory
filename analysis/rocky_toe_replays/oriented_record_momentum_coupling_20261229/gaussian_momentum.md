# Oriented Gaussian records supply a canonical phase space, while paired dilation currents supply a signed kinetic form

Parallel reports 88c1375f, 12955c4e, 81840fa4, 1bc7e9d1 used real precision overlap, the determinant-volume pointer and supplied signed action/closure. They explicitly did not derive a quantum symplectic phase space or autonomous Hamiltonian. This pass adds such a kinematical construction and a precise single-pointer obstruction within the natural affine dilation algebra. This is not physical nonlinear gravity. See adjacent gravity.md for independent inversion and curvature obstructions.

## Berry phase gives the canonical metric momentum exactly

Use normalized centered complex Gaussian pointer
 ψ_(A,B)(x)=(det A/π^d)^(1/4) exp[−(xᵀ A x+i xᵀ B x)/2], A positive real symmetric and B real symmetric.
Its complex overlap with ψ_(C,D) is
 det(A)^(1/4) det(C)^(1/4) / sqrt(det[(A+C+i(D−B))/2]),
with continuous square-root branch from the normalized diagonal. Since <xxᵀ>=A^-1/2, the Berry one-form is
 θ=i<ψ|dψ>=Tr(A^-1 dB)/4.
Set P=A^-1 B A^-1/4, so B=4 A P A. Then
 θ=Tr(P dA)+ d[Tr(A^-1 B)/4].
Thus *exactly*, not just infinitesimally near a flat pointer, the pullback of projective Hilbert-space symplectic curvature equals the cotangent symplectic form on SPD precision matrices. The symmetric offdiagonal pairs use the usual trace pairing, with canonical offdiagonal momentum 2P_ij when A_ij (i<j) is counted once. A closed tiny loop in A and P has oriented Bargmann product phase arg ∏<ψ_i|ψ_(i+1)> = δ² Tr(δA δP)+O(δ³), for the loop ordered A then P. A single real pointer family B=0 has identically zero Berry term. This fills a precise kinematic gap in a record-based action: the symplectic term can be read from quantum phases, rather than supplied as an abstract canonical bracket.

If A is identified with the metric in a common transported frame, P transforms contravariantly under changes of the coordinate labels (cell-volume density normalization would need to be supplied for a continuum field). The usual Gaussian symplectic geometry is established: Ohsawa and Leok, https://personal.utdallas.edu/~tomoki/papers/SympSemiCl.pdf; Ohsawa, https://arxiv.org/abs/1504.03963. The project-specific connection is the direct identification of the phase variable with the candidate metric momentum used in the parallel record comparison. The map from physical coordinates to metric is supplied, and a common unitary Fourier inversion of all pointer states preserves their complex overlap invariants as well. Hence Berry data alone do not fix the spatial metric orientation or spatial scalar curvature without a chart/oriented position observable. The adjacent gravity report proves a concrete curvature inversion obstruction.

## Why one real-space affine pointer cannot supply a signed DeWitt kinetic form through its quadratic invariant alone

For the centered pointer in L²(R^d) put D_ij=(x_i p_j+p_j x_i)/2 =−i(x_i∂_j+δ_ij/2). These are the usual Hermitian affine dilation generators on a common Schwartz domain. Their expectations are −(A^-1 B)_ij/2=−2(PA)_ij. The two degree-two invariant contractions of a matrix under GL conjugation are Tr D² and (Tr D)²; the possible ordering difference in the trace contraction vanishes. On a *single coordinate-vector representation* they obey the operator identity
 Σ_(ij) D_ij D_ji = (Σ_i D_ii)²+d(d−1)I/4.
Proof: write L=x·∂; Σ (x_i∂_j)(x_j∂_i)=L²+(d−1)L and expand the Weyl ordering. Therefore any invariant quadratic operator in these D generators is a multiple of the square of total dilation plus a constant. On the Gaussian its expectation of (Tr D)² is
 d/2+Tr[(A^-1 B)²]/2+[Tr(A^-1 B)]²/4.
Its two momentum coefficients have the same sign, whatever the common multiplier. This cannot reproduce a kinetic polynomial with positive tracefree directions and negative volume direction. This is a scoped single-representation no-go, not a theorem against arbitrary one-pointer POVMs, nonlinear estimators, more modes or other Lie realizations.

A pair of independent, identically prepared Gaussian records removes this algebraic collapse. Define the signed Hermitian polynomial (on product Schwartz domain)
 K12=1/4 [Σ D_ij^(1)D_ji^(2) −(Tr D^(1))(Tr D^(2))/(d−1)].
By factorization,
 <K12>=Tr(P A P A)−[Tr(P A)]²/(d−1).
In d=3 the tracefree part has five positive dimensions and the volume direction is negative, exactly the ADM kinetic quadratic density before its supplied inverse volume prefactor. Examples A=I: P=diag(1,−1,0) gives +2, P=I gives −3/2. The ordinary single-copy Casimir combination with the same trace coefficient is positive in both examples. Unlike the parallel shape/volume *fidelity* ratio, this is a two-copy **momentum observable** on chirped states; no negative probabilities. The contraction coefficient is supplied by the continuum constraint target, not derived from the kinematics alone. The observable is unbounded below on trial states, so it is not a stable unconstrained matter Hamiltonian. Nothing here solves the gravitational Hamiltonian constraint or dynamics by itself. Affine momentric ideas are established, see Klauder https://arxiv.org/abs/gr-qc/0110098. The representation-specific Casimir collapse and explicit replica witness are our scoped construction.

## A simpler two-copy observable acts in copy space

On pointer coordinates x,y let Q=−i x·∂_y and R=−i y·∂_x. They are Hermitian shear generators. Direct differentiation gives
 Σ D_ij^(1)D_ji^(2)=(QR+RQ)/2−d/4 I
 = [(Q+R)^2−(Q−R)^2]/4−d/4 I.
The generator Q−R is the orthogonal copy rotation and annihilates two identical Gaussian pointers. Q+R is the opposite (noncompact) shear. On ψ⊗ψ its squared norm is exactly d+Tr[(A^-1 B)^2] by ordinary Gaussian covariance contraction. Thus the squared copy-index shear fluctuation and cross-product of dilation means realize the desired signed trace combination, without needing every spatial generator pair separately. This is a useful way to connect two-mode operations with the candidate kinetic operator, not a unique primitive Hamiltonian for real gravity.

For reading a near-zero quadratic signal, naive independent pairs have nonzero vacuum variance. At A=I,B=0 choose an orthonormal basis of symmetric matrices E_α, including normalized trace; D(E_α) has covariance δ_αβ/2. In d=3 the exact raw paired observable variance is (5+1/4)/64=21/256. But independent measurement pools for each generator permit unbiased U-statistics: for M iid outcomes X_i with mean μ and variance σ², U=Σ_(i≠j)X_iX_j/[M(M−1)] has mean μ² and variance 4 μ² σ²/M+2σ⁴/[M(M−1)]. At vacuum the signed reconstruction variance scales M^-2, not M^-1, using all distinct classical outcome pairs. Near zero momentum μ=O(ε), fixed relative precision of a nonzero O(ε²) signal is then attainable with O(ε^-2) independent prepared copies, not O(ε^-4) naive independent-pair measurements. This is a variance upper scaling for the given estimator, not an optimal query lower bound or a physical graviton detector. The surrogate iid normal diagnostic in copy_shear.py only checks the universal estimator combinatorics, not the physical dilation spectral distribution. No copying unknown states: preparation of the identical pointer labels is assumed.

Replay python gaussian_momentum.py and python copy_shear.py. Direct Gauss-Hermite integrals in d=2,3,4 test the mean dilation, Casimir, two-copy shear and complex overlap. Complex analytic loops test Berry curvature in d=2,3,4,7; all approach the cotangent symplectic prediction. No quantum hardware or full nonlinear GR claim.
