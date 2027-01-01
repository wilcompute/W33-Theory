# Three symmetric spin records generate the exact ADM supermetric null cones

The preceding reciprocal-capacity quantum exchange packet derived a static Mahler equilibrium preference for regular geometry, but proved that the passive adiabatic inertia tensor is positive semidefinite and has zero radial direction within a fixed band chamber. This is incompatible with the indefinite ADM supermetric. The present route does not try to extract a negative inertia from a passive ground state. Instead, a local *pair-disagreement constraint* has exactly the correct first-degree superspace symbol, with the trace/shear relative normalization fixed by the spin representation.

## 1. Saturated exchange error cost, no fitted shift

Take k spin-1/2 records, collective J_i=(1/2)Σ_a σ_{a,i}, and restrict to the completely symmetric memory sector j=k/2. For a unit direction n let

    D_j(nnᵀ)=Σ_(a<b) (I−σ_a(n)σ_b(n))/2.

Each summand is precisely the projector onto unequal binary outcomes along the direction n. The sum is the total expected disagreement/error-detection cost. Using J_n²=kI/4+(1/2)Σ_(a<b)σ_a(n)σ_b(n),

    D_j(nnᵀ)= j² I−J_n².

Thus the subtraction is not fitted: j² is the saturated maximum of J_n² and the cost is zero precisely on aligned extreme magnetic states. For a real symmetric 3×3 tensor X extend linearly:

    D_j(X)= j² tr(X)I−Σ_(ij) X_ij {J_i,J_j}/2.

For X positive, this is a positive weighted sum of elementary pair-disagreement projectors in its spectral directions. For signed X it is the algebraic signed-exchange continuation, not a positive probability cost.

At k=3 the full three-spin Hilbert space splits into one spin-3/2 sector (dimension4) and two spin-1/2 sectors (total dimension4). The natural exchange-alignment parent

    H_align=Σ_(a<b) P_singlet(ab) = (15/4−J²)/2

has exact spectrum 0^4,(3/2)^4 and commutes with every D(X). Selecting its lowest sector is one supplied way to isolate the desired memory. This code is not asserted to correct general single-qubit errors: symmetry selection and physical error correction are separate notions. On the other sector D(X)=2 tr(X) I, so failing to select the symmetric sector creates an extra, nonphysical trace-zero null hyperplane. The full three-spin and Dicke-basis compression identities are checked exactly.

## 2. Exact ADM velocity-null cone from the three-record error penalty

For j=3/2, J²=15/4. Split X=(tr X)I/3+X0. The uncentered scalar contraction is (5/4)tr(X)I, so the saturated deficit subtracts precisely 9/4−5/4=1:

    D(X)=tr(X)I−Q(X0),  Q(X0)=Σ X0_ij {J_i,J_j}/2.

Choose any Frobenius-orthonormal basis E_A, A=1,...,5, of real traceless symmetric matrices. Define

    Γ_A=√(2/3) Q(E_A).

The spin-3/2 matrices give exactly {Γ_A,Γ_B}=2δ_AB I4, with all Γ Hermitian traceless, and therefore

    Q(X0)^2=(3/2) tr(X0²) I4.

The known SO(5)/Clifford structure of spin-3/2 quadrupoles has primary precedent (Wu, Hu, Zhang 2003, https://doi.org/10.1103/PhysRevLett.91.186402). The new application is the unshifted microscopic sum of pair-disagreement projectors and its exact gravitational normalization.

Writing t=tr X, x_A=tr(E_A X),

    D(X)=t I−√(3/2) Σ_A x_A Γ_A,
    spec D=(t+√(3/2)||X0||)^2,(t−√(3/2)||X0||)^2
    det D=[t²−(3/2)||X0||²]².

Here exponents on spectrum entries denote multiplicities. A nonzero X admits a nontrivial kernel iff

    ||X0||²−(2/3)(tr X)² = tr(X²)−(tr X)²=0.

This is exactly the dimensionless ADM DeWitt *extrinsic curvature/velocity* null form on 3D symmetric tensors, without choosing the scalar-to-shear ratio by hand. The full symbol acts on a four-component auxiliary memory, with kernel dimension2 for every nonzero null X. It is not a finite-lattice Einstein equation.

For X≥0 the eigenvalue gap is nonnegative, and the null condition is Σ_(i<j) λ_iλ_j=0 for the eigenvalues λ_i≥0: rank X≤1. Any positive rank≥2 cost is strictly frustrated in the symmetric sector. Examples:

| X | deficit spectrum | DeWitt form |
|---|---|---:|
| diag(1,0,0) | 0,0,2,2 | 0 |
| diag(1,1,0) | 1,1,3,3 | −2 |
| I3 | 3,3,3,3 | −6 |
| diag(1,1,−1/2) | 0,0,3,3 | 0 |
| diag(1,−1,0) | −√3,−√3,√3,√3 | 2 |

The signed example is part of the full algebraic cone; it does not mean a negative classical disagreement probability.

### Uniqueness within the symmetric-spin saturated-cost family

This result singles out j=3/2 if the full null locus is required to be the ADM quadratic cone under the defined directional cost. For arbitrary j and the axial test X=diag(1,1,b), in magnetic sector m the deficit eigenvalue is

    j²−j+m² + b(j²−m²).

For |m|<j there is a null at b=−(j²−j+m²)/(j²−m²). The ADM axial null is b=−1/2; matching requires

    j²−2j+3m²=0.

For j=1/2 the entire symbol is zero (not a nontrivial cone). For j=1 the m=0 root is b=0, an extra non-ADM null. For j=2 the m=1 root differs; for every j>2 the left-hand expression is strictly positive for all m. Only j=3/2 has all the |m|<j branches at b=−1/2, and the Clifford derivation proves that arbitrary symmetric X then yields precisely the quadratic locus. All spins k=1,...,16 are tested by exact rational axial arithmetic. This uniqueness is conditional on the irreducible symmetric spin family and the saturated pair-mismatch definition; it does not exclude other microscopic exchange rules or representations.

## 3. Dual canonical ADM momentum coefficient derived from cone polarity

One must distinguish velocity and canonical momentum coefficients in dimension3. The future positive operator cone of D is

    tr X ≥ √(3/2)||X0||.

Under the natural trace pairing of symmetric tensors

    ⟨Π,X⟩ = (tr Π)(tr X)/3 + tr(Π0 X0),

its dual cone is exactly

    tr Π ≥ √6 ||Π0||.

Indeed positivity on all X in the primal cone requires (tr Π)/3≥√(2/3)||Π0||. Hence the dual null form becomes

    ||Π0||² − (tr Π)²/6 = tr(Π²)−(tr Π)²/2=0,

which is precisely the canonical ADM inverse-supermetric combination in 3D. This is an exact statement about polar cones, not a postulated trace reversal. If one chooses the quadratic kinetic Lagrangian the corresponding Legendre map is Π∝X−(tr X)I; that extra choice of action is not derived by polarity alone. At a positive spatial metric g, the same calculation can be written in orthonormal-frame components X=g^(−1/2)δg g^(−1/2) and Π=g^(1/2)π g^(1/2), with frame-independent traces; lapse, volume density and gravitational constants remain unspecified.

## 4. Pure three-record spin states saturate the dual ADM cone: second Hopf map

For a normalized four-spinor ψ, introduce r_A=⟨ψ|Γ_A|ψ⟩. The remarkable exact identity is

    Σ_A r_A²=1 for every pure spinor.

This is the familiar second Hopf map S7→S4, with Γ the actual symmetric-three-spin quadrupoles rather than externally supplied Dirac matrices. The second Hopf construction has known precedent in four-dimensional quantum Hall geometry (Zhang & Hu 2001, https://doi.org/10.1126/science.294.5543.823). One direct proof uses a unitarily equivalent Clifford set σ_x⊗I,σ_y⊗I,σ_z⊗σ_i and ψ=(u,v) with two C² blocks. Then r1+ir2=2u†v and the other three r are u†σu−v†σv. The Pauli Fierz identity (u†σu)·(v†σv)=2|u†v|²−||u||²||v||² gives ||r||²=(||u||²+||v||²)². The verifier independently expands the polynomial identity in all eight real spinor coordinates for the actual quadrupole matrices, exactly.

Mixed states ρ yield r in the unit ball by convexity; conversely every |r|≤1 is realized by ρ=(I+r·Γ)/4. Every pure unit spinor is an eigenvector of r·Γ with eigenvalue+1 (its expectation saturates the operator norm). For a fixed r on S4 the solution space is a two-dimensional complex eigenspace; normalized solutions form S3, or CP1=S2 after quotienting global phase. This is precisely the Hopf fiber. A mixed state lies on the sphere iff its support is contained in the same +1 eigenspace for one direction r: entropy by itself is not equal to the cone deficit.

Now identify the reciprocal tensor via the trace pairing of the actual error cost,

    Tr ρ D(X)=tr(Π(ρ) X),
    Π(ρ)= I3−√(3/2) Σ_A r_A E_A,   tr Π=3.

Then

    tr(Π²)−(tr Π)²/2 = −(3/2)(1−|r|²).

Pure states exactly saturate the canonical momentum-null form. Mixed states give a nonpositive timelike deficit, with equality for mixtures within one Hopf fiber. Every normalized dual-cone direction is attainable from this state map, since r ranges over the whole closed unit ball. The map generates only a normalized slice (tr Π=3); overall radial scale still requires a physical clock or conjugate geometric momentum. Π is PSD for all such states: traceless symmetric Y satisfies λ_min(Y)≥−√(2/3)||Y||_F, so the maximal magnitude of the anisotropic part cannot exceed1.

A useful reciprocal fact: for a pure ψ, X=I/3+√(2/3)Σ r_A E_A satisfies D(X)ψ=0 exactly. Thus the spin record links matching velocity-null and dual momentum-null directions by its actual quadrupole expectations. Calling the deficit a gravitational energy density, curvature source or decoherence law would require a separate physical derivation.

## 5. Full spatial orthogonal covariance and superspace Spin(5,1)

The angular momentum rotation generators transform Q(X0) as a real symmetric traceless spatial tensor, and the trace direction as scalar. The verifier checks 18 exact spatial Lie covariance identities, proving arbitrary finite proper spatial rotations by exponentiation. An improper spatial O3 transformation acts on a rank2 symmetric tensor in exactly the same way as its negative proper rotation, so the tensor response is fully O3 invariant.

For shape-space Γ, the ten skew-Hermitian generators Γ_AΓ_B/2 obey [Γ_AΓ_B/2,Γ_C]=δ_BC Γ_A−δ_AC Γ_B. Their normalized trace Gram is the identity, so the ten independent operators implement the entire Spin5 shear-rotation algebra. There are also five noncompact congruence boosts: M=t I+p·Γ maps under M→e^(η Γ_A/2) M e^(η Γ_A/2) to

    t'=t cosh η+p_A sinh η,
    p_A'=p_A cosh η+t sinh η,
    p_B'=p_B for B≠A.

Thus the determinant and the future PSD cone are invariant under the 5+1 Lorentz action on the metric-configuration tensor components (with p proportional to x). The five boosts are not unitary evolution of the spin records; they are conjugate-frame transformations of the symbol. Spin5 rotations are unitary. The verifier checks 50 shear-generator commutators and 30 boost anticommutator identities exactly, plus 200 random finite transformations at roundoff.

If one supplies commuting flat local configuration coordinates and replaces X or its dual covector by first derivatives, the matrix symbol squares with its opposite orientation to the scalar 5+1 null operator (a Weyl-type first-degree factorization). The five directions are LOCAL METRIC SHAPES, not five ordinary spatial propagation directions. This neither derives a spatial graviton cone nor an emergent two-polarization field. It provides a configuration-space reciprocal constraint with exactly ADM normalization, a qualitatively different advance from fitting an indefinite Hessian.

## 6. Boundary of the result: dynamical closure remains necessary

These are exact local representation and cone-theoretic results. The model does **not** derive why the universe imposes D(X)ψ=0, how the state-derived Π becomes the dynamical metric momentum, how curvature is generated, Newton's constant or the hypersurface-deformation algebra. If we supply separate independent local null constraints on different cells, their cross-cell Poisson brackets vanish, not the full field-theoretic nontrivial ADM bracket. Simply adding a nearest-neighbor shape potential does not repair this: for two scalar shape cells H_i=−P_i²+p_i²+g(x1−x2)²/2, the bracket is −2g(x1−x2)(p1+p2). On both constraints zero at x1−x2=1,p1=p2=1,P1=P2=√(1+g/2), it equals −4g≠0. This explicit control shows why a genuine spatial momentum constraint and shared connection must be derived, rather than inferring full closure from the local kinetic cone.

Another possible approach to the previous passive inertia obstruction is to prepare a non-ground breathing state in a supplied positive affine-squeezed 3D reciprocal oscillator H0=J(N³+λ L²). The scalar two-quantum state has a downward radial squeeze to vacuum and an upward squeeze to N=4 scalar; all traceless squeezes couple only to higher N=4,l=2. Signed adiabatic energy denominators therefore give radial inertia per Frobenius norm −11/(168J) and positive shear inertia 7/[3J(56+6λ)]. The ratio equals ADM2 only at tuned λ=28/11. This is a useful conditional illustration that excited-state signed spectral response can evade the passive obstruction, but it is not the origin of the exact spin-3/2 constraint and is not selected by it.

## Replay and scope

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python gravity.py`

Standalone SymPy/NumPy/SciPy verifier: exact Cl5 relations (25), symbolic determinant, six full three-spin basis pair-disagreement/sector controls, 18 spatial Lie identities, 50 Spin5 adjoint identities, 30 boost identities, exact eight-real-variable Hopf polynomial, axial spin controls through k16, and 200 random pure/mixed/finite transformation tests. Maximum Hopf error8.88e−16, dual kinetic residual1.89e−15, pure kernel residual5.46e−16, finite boosts1.02e−14, determinant2.84e−13. Ground-state alignment penalty and all exact matrix statements are algebraic. The oscillator illustration is arithmetic from the explicitly stated assumptions. No physically tested Einstein dynamics or derived gravitational coupling is claimed.
