# Matrix geometry: exact product rule and exact gauge covariance do not ensure gravitational constraint closure

## Context and new route

The previous Life v0.127 and v0.128 nonlinear reciprocal metric/scalar tests show a fixed-grid normal-normal failure, then a tertiary failure even when all pairwise normal brackets are promoted to constraints. A basic obstacle is the absence of nonzero derivations of a finite pointwise function algebra. The earlier Life L538–L540 instead used a flat ordered-product clock connection, with a fixed-range transport obstruction; L1415–L1416 supplied continuum embedding constraints and a finite nonlocal polar pullback. Here we test a *different* escape: replace the field-value algebra itself by a full noncommutative matrix algebra, with an exact Leibniz derivative and a genuine nonlinear unitary conjugation gauge action. We distinguish three questions: exact product differentiation, arbitrary local tangential deformation, and normal constraint closure. The first is solved in the matrix representation; the second and third are not.

The use of matrix commutators to approximate area-preserving diffeomorphisms is established (for example [Matrix regularization for gauge theories, 2024](https://academic.oup.com/ptep/article/2024/4/043B01/7617704)). [Kato, Sakamoto and So](https://arxiv.org/abs/1212.1533) address lattice Leibniz/locality restrictions and matrix alternatives. [Bonzom and Dittrich](https://arxiv.org/abs/1304.5983) give exact discrete hypersurface-deformation structures in restricted gravity sectors. The following specific calculations are not claims of novel general matrix regularization or general gravity impossibility.

## 1. Exact on-shell normal-normal failure despite full matrix Gauss symmetry

Let Q_+,Q_-,P_+,P_-,D,P_D be independent canonically paired Hermitian n×n matrices, with the real trace pairing on Hermitian matrices. The normal constraint uses one positive and one negative kinetic/gradient field as an indefinite-sign comparator, not actual Einstein metric variables. Set δX=i[D,X], a real derivation on Hermitian matrices which is skew-adjoint in the trace pairing. Write F_±=δQ_± and J_A B=(AB+BA)/2.

Define matrix-valued constraints

    H = (P_+² + F_+² - P_-² - F_-²)/2
    M = J_{P_+}F_+ + J_{P_-}F_-
    G = i([Q_+,P_+] + [Q_-,P_-] + [D,P_D]).

Smeared H_N=tr(N H), M_V=tr(V M), G_A=tr(A G). Under simultaneous unitary conjugation of D, all fields and momenta, H and M transform by conjugation; G is the moment map for the ordinary cotangent conjugation action (overall generator sign convention does not affect its vanishing). Gauge algebra closes exactly and δ obeys the full matrix Leibniz identity. D is genuinely a canonical coordinate in the comparator, not merely an immutable external matrix, but the supplied H does not depend on P_D.

Use n=4, D=diag(a,b,c,d), distinct real diagonal entries. Set X=E01+E10+E23+E32, Y=E01+E10−E23−E32. Choose Q_+,Q_- with offdiagonal entries (Q_+)ij=−iXij/(D_i−D_j), (Q_-)ij=−iYij/(D_i−D_j), zero diagonal. Thus F_+=X,F_-=Y. Set P_+=X,P_-=−Y,P_D=0. Then X²=Y²=I, hence H=M=0 as whole matrices. The two contributions to G cancel since the paired blocks differ only by a common sign in Q and P. All these identities are symbolically certified.

Use positive-definite smearing matrices

    N=2I+E02+E20,   M_lapse=2I+i(E13−E31).

Both have spectrum 1,2,2,3. For sign η=±1 the derivatives of that field's H_N are ∇_Q H_N=−η δ(J_N F), ∇_P H_N=η J_N P. Therefore the canonical bracket is an explicit trace of these derivatives; the D,P_D contribution is zero since H_N is independent of P_D. Substitution gives exactly

    {H_N,H_M_lapse} = 2(c+d−a−b).

For D=diag(0,1,2,4), the value is 10 despite every H,M,G constraint vanishing. Across all 120 unordered Hermitian basis-lapse pairs at the same witness, four are nonzero and the antisymmetric bracket matrix has rank 8. Therefore no smooth/finite structure functions multiplying these very constraints can repair the normal-normal identity there. This is not the previous fixed-stencil or tertiary example: here *the derivative is exact*, and the full nonlinear compact matrix gauge symmetry is exact. Those properties do not establish the geometric hypersurface algebra.

This is a counterexample to the supplied matrix scalar/negative-source ansatz only. A different metric-dependent Hamiltonian, enlarged connection variables, other operator orderings, different constraints or noncommutative geometry may succeed. The negative sign is deliberately supplied as a simple model of indefinite kinetic constraints, not a physical ghost proposal or derivation of the DeWitt tensor. The result is not an impossibility theorem for Einstein gravity.

## 2. Complete classification of matrix-valued tangential shift lapses

In a commuting smooth scalar algebra, multiplication of a derivative by an arbitrary scalar V again yields a derivation. Here natural matrix tangent action is T_V X=J_V δX, supplied by the canonical momentum above. For D simple diagonal, we prove

    T_V is a derivation of M_n(C) if and only if V=αI+βD.

For Hermitian V, α,β are real. Proof: T_V Eii=0. Applying the product rule to Eii Eij Ejj forces T_V Eij to be proportional to Eij. As δ Eij=i(d_i−d_j)Eij is nonzero for i≠j, the explicit anticommutator forces every offdiagonal V entry zero. With V diagonal, the edge multipliers (d_i−d_j)(v_i+v_j)/2 must be additive on every triple of distinct indices, equivalent to collinearity of (d_i,v_i) in the plane. Thus all v_i lie on one affine function of d_i. Conversely, V=αI+βD gives the exact inner derivation i[αD+βD²/2,X]. This remains valid for n=2, since every diagonal 2×2 V is affine.

Only two independent commuting derivation generators survive, regardless of matrix size n≥2; arbitrary lapse functions cannot be represented in this supplied Jordan-multiplied derivative family. A half-density symmetrization (J_V δ+δ J_V)/2 is also not a derivation unless δV=0 since its value on I is δV/2; it reduces to the same classification. The general inner automorphism group is much larger, but its extra actions do not arise as these local scalar multipliers of one chosen derivative.

Exact linear systems n=2,3,4,5,6,7 yield ranks 2,7,14,23,34,47 respectively for the n² lapse coefficients, leaving dimension two each. The 9,350 explicit matrix-unit product checks for two independent affine lapses pass; a non-affine D² lapse gives nonzero product defects for every n≥3. The proof, not the finite rank census, establishes the general result.

## 3. A trace theorem excludes an exact periodic wave coordinate at every finite size

An exact periodic unitary coordinate U=e^{ix} should satisfy δU=ikU for nonzero k in a circle-like construction. But for arbitrary finite Hermitian D and unitary U,

    tr(U† δU) = i tr(U† D U − D) = 0.

Consequently the normalized Hilbert-Schmidt norm obeys

    ||δU−ikU||_{HS,n} ≥ |k|,

and the operator norm has the same lower bound. This rules out even convergence in normalized Hilbert-Schmidt norm for strictly unitary coordinates at fixed k. It is a trace argument, independent of locality and the choice of D.

There is a controlled *nonunitary-coordinate* escape. For D=diag(0,...,n−1), the upward open shift S has δS=iS exactly. Its product defect I−S†S is rank one, with normalized Hilbert-Schmidt norm 1/√n. Closing to a unitary cyclic shift U adds a wrap edge, whose derivative residual has operator norm n and normalized Hilbert-Schmidt norm √n. Verified exactly for n=3,4,8,16,32,64,128. A finite matrix geometry can keep exact derivatives or exact periodicity here, but not both. This is not a universal obstruction to approximate geometry; it specifically requires exact unitary phase coordinates and the finite inner derivation.

## 4. A constructive low-bandwidth continuum escape with quantified boundary anomaly

Map fixed-bandwidth Laurent polynomials on the circle to finite open Toeplitz matrices using positive powers of S and negative powers of S†. The derivative is exact on all symbols. Multiplication differs from Laurent multiplication only near the endpoints. If each input has Fourier bandwidth K, its matrix bandwidth is K. All products of at most four such factors (derivatives do not increase bandwidth) agree with infinite Laurent convolution on matrix rows at distance at least 4K from the boundaries. For H_N with one positive field, set

    F=δQ, V=J_N δM−J_M δN,
    R=J_N P δ(J_M F)−J_M P δ(J_N F)−V J_P F.

The desired normal-normal minus momentum bracket is tr(R). Infinite Laurent symbols commute, so the exact Leibniz identity makes R=0 there. The finite R therefore vanishes on every interior row outside the two strips of total width 8K. For bounded fixed input coefficients and K, tr(R) is O(1) and its volume-normalized contribution O(1/n). This shows an actual controlled weak continuum approximation despite failure of exact finite closure; it does not provide a finite first-class theory or dynamics for the geometry.

Twelve independent real Hermitian Laurent symbol sets at K=2 are tested for n=24,48,96, with exact interior-row zero checks and integer/quarter-integer arithmetic. In the first control the unnormalized residual is 204 at all three n and the normalized residual decreases 8.5, 4.25, 2.125. All unnormalized anomalies remain exactly unchanged once the two boundary strips are separated. This gives a concrete cutoff diagnostic: a low-band approximation can hide an invariant boundary defect, so convergence of spatially averaged responses is not finite local gauge invariance.

## 5. Constructive exact escape: retain the winding coordinate instead of replacing it by a finite matrix

The finite trace obstruction points to a genuine repair, with its resource cost visible. Let the field algebra be smooth matrix-valued functions of an additional periodic coordinate theta (equivalently Laurent polynomials for the present test), and let z=e^{i theta}. Define

    U(theta) = S + z E_{0,n−1},
    δ_total = i[D,·] + n ∂_theta,
    D=diag(0,...,n−1).

Then U is unitary for every theta, U^n=zI, and δ_total U=iU exactly. The extra derivative contributes in precisely the location of the closing-edge defect. The finite conjugation and translation combine into the exact one-parameter automorphism

    alpha_t(X)(theta) = exp(itD) X(theta+nt) exp(−itD),
    alpha_t(U)=exp(it) U.

It is periodic with period 2π. Thus the winding coordinate is not an irrelevant label: its derivative is what repairs the finite trace obstruction.

Moreover the Laurent subalgebra generated by U is commutative and isomorphic to the usual Laurent algebra in one unitary variable. Its normalized integrated trace extracts the zeroth Fourier coefficient, since tr(U^k) vanishes unless k is divisible by n, and for k=nℓ is n exp(iℓ theta). With this pairing and the canonical scalar field brackets, δ_total is exactly skew-adjoint and differentiates every monomial U^k by ik. Arbitrary V in this subalgebra now gives an exact tangent derivation V δ_total. The noncommutative normal-bracket defect R above vanishes identically on this subalgebra, before taking the trace. The ordinary continuum 1+1 scalar Hamiltonian/momentum bracket is recovered exactly through a cyclic matrix carrier plus a retained winding coordinate; it is not a physical gravity solution.

The certificate uses actual matrix-valued Laurent coefficients at n=3,7,12 and verifies U^n=zI, unitarity, monomial multiplication and differentiation, and 12 random real Laurent-symbol normal-bracket/tangent-product identities per n with no cutoff in the resulting finite Laurent polynomials. A fixed finite collection of winding values cannot achieve the same exact continuous derivation: the algebra is then a finite direct sum of matrix blocks; any derivation annihilates central idempotents, is inner on each block, and the unitary trace obstruction holds blockwise. The exact escape needs the continuous winding resource (or an appropriate limiting construction), supplied here rather than derived. This distinguishes finite geometry labels from a genuine dynamical winding coordinate, and connects the constraint problem to the project’s toroidal winding investigations without assuming a shared prime or common geometry establishes physical gravity.

## Replay

Run OPENBLAS_NUM_THREADS=1 python gravity.py to reproduce gravity.json; all calculations are exact symbolic or small-integer arithmetic (the banded Toeplitz calculations use exactly representable quarter-integer complex floating-point numbers and explicit zero/integrality tests). No physical graviton, universal stress-energy coupling, continuum nonlinear Einstein equation, or quantum anomaly cancellation is claimed.
