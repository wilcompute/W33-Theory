# Finite nonlinear matrix normal-deformation algebra, dynamical metric compensation, and the obstruction to propagating modes

Continuation of the full continuum canonical gravity/charged Hopf packet. The preceding actual finite derivative tests showed that a naive sampled commutative action violates the hypersurface algebra near the cutoff; the finite sitewise product algebra has no nonzero Leibniz derivations. We now use noncommuting matrix variables instead of importing continuum derivatives. An exact finite nonlinear constraint algebra is possible, but its naïve full lapse completion is overconstrained. The new results isolate precisely which pieces a viable finite gravitational update must change.

The incoming Pass13194 b716019 was reviewed. Its rank-four quintic/Z5 bundle, clock assignment and fat-point symmetry selection concern matter and Yukawa splitting; they do not supply a finite gravitational bracket. We preserve that independent programme rather than duplicate it.

## 1. Compensating a finite scalar normal bracket by a cubic dynamical spatial operator

Let q,p be real canonical site amplitudes and momenta, and let L be a symmetric graph Laplacian or positive spatial exchange operator. For a diagonal local lapse N take the finite quadratic scalar/neutral-shape normal generator

    H_m[N] = (1/2) pᵀ N p + (1/4) qᵀ {L,N} q.

Here braces in the matrix product mean anticommutator. The potential is symmetrized in lapse and L; this placement matters. For commuting diagonal N,M, the exact finite canonical Poisson bracket is

    {H_m[N],H_m[M]} = pᵀ A q,
    A=(M L N−N L M)/2,

with A real skew. In particular on a sparse graph its matrix entries are precisely L_ij(M_i N_j−N_i M_j)/2 on edges. This is a finite analogue of the normal-to-spatial deformation bracket, with no product-rule approximation.

But the tangential rotation D_m[A]=pᵀAq acts on q,p, not a frozen L. The intended covariance into new lapse [N,A] differs from the actual variation by

    missing L variation = (1/4) qᵀ { [A,L],N } q.

Unless A commutes with L the bracket fails. The correction is not an externally supplied force: one must allow L itself to move under the spatial action.

Promote L to a genuine symmetric matrix coordinate, with conjugate symmetric matrix Π, symplectic one-form TrΠ dL, and include the metric moment map

    D_L[A]=Tr Π[A,L].

A new **cubic** metric constraint repairs precisely the missing spatial generator:

    H[N]=H_m[N] + (a/2)Tr(NΠ²)+(b/3)Tr(N L³),    ab=3.

For arbitrary q,p,L,Π and commuting N,M the full nonlinear Poisson bracket is exactly D_total[A]=D_m[A]+D_L[A]. The key identity is

    U_N=L²N+L N L+N L²,
    {M,U_N}−{N,U_M}=[M L N−N L M,L].

The metric bracket therefore yields (ab/6)Tr Π[M L N−N L M,L], exactly D_L[A] at ab=3. The matter–metric cross contributions cancel: writing Q=qqᵀ their coefficient is proportional to

    {M,{N,Q}}−{N,{M,Q}}=[[M,N],Q]=0.

The full D_total action rotates q,p and L,Π simultaneously, restoring the desired rotation covariance of H. All identities are tested using actual finite rational matrices. The supplied cubic spatial potential and Π² kinetic are not identified with continuum Einstein curvature/DeWitt kinetic; the result is exact finite nonlinear normal-to-spatial closure for local commuting lapses.

However the diagonal lapse subspace is not stable under generic A: [A,N] is offdiagonal symmetric. When allowing noncommuting lapses the cross contribution above becomes nonzero (explicit verifier gives53), and the matter bracket has non-skew pieces. Hence this partial completion cannot be declared a closed gravity algebra with propagating scalar matter. Freezing L or ignoring offdiagonal lapse generation merely hides the problem.

## 2. Stronger exact full finite nonlinear constraint algebra for arbitrary spectral potentials

There is an exact *unrestricted matrix* solution. Let L,Π be Hermitian n×n canonical matrices; lapse N is an arbitrary Hermitian matrix, not merely diagonal. Define

    H[N]=Tr N (Π²/2+f(L)),    D[A]=Tr Π[A,L],

where f is a real twice continuously differentiable spectral function and A is anti-Hermitian. The finite trace pairing identifies the matrix gradient of H with the Fréchet derivative of f:

    δ_Π H[N]={N,Π}/2,
    δ_L H[N]=U_N=Df_L(N).

For a diagonalization L=diag(λ_i), the derivative has entries (U_N)_ij=f^[1](λ_i,λ_j) N_ij (divided difference, continuously extended on coincidences). The normal bracket is

    {H[N],H[M]}=(1/2)Tr Π({M,U_N}−{N,U_M}).

Its ij matrix coefficient is the sum over k of (M_ik N_kj−N_ik M_kj) times

    f^[1](λ_k,λ_j)−f^[1](λ_i,λ_k)
      = (λ_j−λ_i) f^[2](λ_i,λ_k,λ_j).

Hence define anti-Hermitian structure matrix

    A_NM,ij=(1/2) Σ_k (M_ik N_kj−N_ik M_kj) f^[2](λ_i,λ_k,λ_j).

Then

    {H[N],H[M]} = D[A_NM],
    {D[A],H[N]} = H[[A,N]],
    {D[A],D[B]} = D[[A,B]].

The last identities follow from canonical cotangent conjugation. A_NM depends on L, giving genuinely nonlinear, exact finite first-class normal/spatial-like closure. For polynomial f(x)=x³, the structure is particularly simple:

    B=M L N−N L M,   C=[M,N],
    A_NM=(B+C L+L C)/2.

For f=x² the structure is constant [M,N]/2; f linear yields commuting normal generators. Cubic is the simplest spectral potential producing structure linear in the metric-like variable. The verifier uses exact Gaussian-integer Hermitian matrices of dimensions2,3,4 and checks HH/DH/DD for all polynomial degrees0,...,6, including explicit cubic formula. Divided differences give the all-spectral-function theorem analytically (distinct L eigenvalues, continuously extended when repeated).

This is not just a numerical discretization of continuum derivatives: no spatial derivatives or pointwise Leibniz law are used at all. It is an exact finite algebraic model. But an equally important consequence is that it is not automatically gravity.

## 3. Rigorous degree-of-freedom failure of the naive full matrix completion

For positive L and f=L³, the all-Hermitian-lapse constraint is the entire matrix equation Π²/2+L³=0, impossible for L>0 and Hermitian Π. Taking f=−L³ gives a nontrivial positive-L constraint surface

    Π²=2 L³.

Since Π commutes with Π² and L is the unique positive cube root of L³, this also implies [Π,L]=0 (the D constraints are redundant on this surface). On the regular distinct-eigenvalue stratum choose spectral signs s_i=±1,

    Π=U diag(s_i√2 λ_i^(3/2)) U†,
    S_±(L)=(2√2/5) Σ_i s_i λ_i^(5/2).

The constraint branch is exactly Π=∇_L S_±(L), a Lagrangian submanifold of T*Herm(n), dimension n² rather than2n². Moreover the normal vector fields move L by δL={N,Π}/2. For simple positive λ_i their Hermitian-coordinate eigenvalues are (Π_i+Π_j)/2 and all are nonzero, even for opposite signs because distinct λ_i have distinct magnitudes. Thus the n² independent lapse directions span the entire regular constraint surface. Quotienting them leaves **zero local physical phase-space dimension**.

All 60 sign assignments at n=2,3,4,5 are checked for full normal gauge rank. An explicitly nontrivial path L(t)=2/t²,Π(t)=−4/t³ obeys the identity-lapse Hamilton equations on each scalar eigenline, but is pure gauge in the reduced theory. Singular strata at coincident eigenvalues/zero eigenvalues require additional analysis; they do not provide a demonstrated stable continuum with two propagating gravitational modes.

This exact result is a useful falsifier: closing the full matrix lapse algebra can trivially remove the degrees of freedom one hoped to derive. In contrast, GR has only one local normal and three spatial constraints per spatial point, not n² independent matrix normals. A successful finite construction must restrict/compress the normal algebra in a way compatible with closure and retaining physical modes (or introduce genuine relational matter/edge variables with independent physical sectors). The constraints above are not claimed to yield the ADM field in the continuum.

## 4. Dynamic volume half-density module: a constructive escape from fixed-trace scalar no-go with an enlargement cost

The previous packet showed that finite commutative pointwise algebras admit no nonzero derivation. Finite inner derivations on matrices obey Leibniz but preserve a fixed trace, unsuitable for approximating compressible coordinate-volume motion if that trace is interpreted as scalar volume integration.

Introduce a real volume half-density amplitude ψ_i, with physical density ρ_i=ψ_i², on a finite periodic lattice. For a skew finite derivative D and sitewise velocity v define

    A_v = (diag(v) D + D diag(v))/2.

This is skew; sum over directions in higher dimension. Finite evolution ψdot=A_v ψ gives exact conserved total volume norm and antisymmetric pair current

    ρdot_i=Σ_j J_ij,   J_ij=2 ψ_i (A_v)_ij ψ_j=−J_ji.

For smooth fields the continuum half-density generator is v·∂+div(v)/2, so ρdot→div(vρ). This reproduces changing local volume under general coordinate motion rather than claiming an inner derivation of scalar pointwise multiplication does. Half-density Lie derivatives have established geometric precedent (e.g. Guillemin–Sternberg, semiclassical analysis); finite matrix approximations to volume-preserving fluid diffeomorphisms have established structure-preserving constructions (Pavlov et al., 2011, https://doi.org/10.1016/j.physd.2010.10.012). The present application tests the additional compressible volume module.

Centered periodic differences on n=17,33,65,129 have density errors .08925,.02729,.007115,.001812. An ordinary scalar amplitude under v∂ misses the density divergence term with O(1) errors .883–.899, not cured by refinement. Current sum and evolved norm conserve to roundoff.

But exact closure of the permitted local half-density generators has a dramatic cost. On an odd cycle, edge amplitudes are proportional to v_i+v_{i+1}; the integer map I+shift is invertible, determinant2. Hence arbitrary site velocities generate every individual nearest-neighbor skew edge rotation. On a connected graph, commutators of rotations on edges i–j and j–k generate i–k; therefore exact Lie closure is the entire so(n). On a cubic odd torus every axial line likewise isolates its edge generators. The actual q=3,27-site cubic lattice expands 81 nearest-neighbor generators →243 two-step generators →351=dim so(27). This is an exact combinatorial Lie closure, not a sparse local vector field algebra. As a gauge group, all SO(n) rotations act transitively on a fixed-norm volume amplitude sphere, so that module alone would have no independent volume shape observable; joint relational metric/matter information is necessary.

Finite sign-changing amplitudes can also cross zero. Although ψ² always remains a nonnegative density, finite orthogonal dynamics need not preserve a strictly positive-amplitude chart. A real orthogonal matrix preserving the entire positive orthant must be a permutation (its nonnegative orthogonal columns have disjoint supports), so a nontrivial continuous finite unitary group cannot be an exact pointwise-positive diffeomorphism for every initial field. The smooth half-density approximation and exact total-volume conservation are meaningful, but do not solve finite local HDA alone.

## 5. Exact finite multi-clock history connection from noncommuting native disagreement penalties

An independent route to exact finite constraints is a compensated multi-clock connection. Let actual primitive finite Hermitian operations h_i be positive pair-disagreement penalties. Define an ordered history

    U(T)=exp(−iT_1 h_1) ... exp(−iT_n h_n),
    H_i(T)=i (∂_i U) U† = U_<i h_i U_<i†.

For ψ(T)=U(T)ψ0 the clock constraints C_i=−i∂_i+H_i(T) annihilate ψ. For i<j, ∂_i H_j=−i[H_i,H_j] while ∂_j H_i=0, so [C_i,C_j]=0 exactly. In discrete clock-address increments δ_i, define link transport W_i(T)=U(T+δ_i e_i)U(T)†. Every plaquette satisfies the exact consistency relation

    W_j(T+δ_i e_i) W_i(T)=W_i(T+δ_j e_j) W_j(T).

This is an exact finite history transport/compensated multi-clock constraint even though primitive h_i do not commute. It is related to the established consistency problem for multi-time quantum equations (Tomonaga–Schwinger) and perfect reparametrization-invariant actions (Bahr, Dittrich, Steinhaus, https://doi.org/10.1103/PhysRevD.83.105026). It is a concrete Abelianized clock construction from a supplied ordering, NOT yet the full non-Abelian hypersurface algebra or an autonomous clock schedule.

The verifier uses five qubits on a chain with four adjacent disagreement penalties (I−σ_i^nσ_{i+1}^n)/2 alternating n=X,Z. Neighboring bare commutator norms .5; naive finite clock exchanges differ with maximum mismatch .0354292. Dressed clock derivative curvature residual1.72e−10 from independent numerical differentiation, exact link plaquette residual6.06e−16. Thus flatness is not obtained by assuming the primitive exchanges commute.

There is an equally exact locality cost for this ordered compensation: consecutive alternating Pauli generators anticommute on their shared site, and nested conjugations of the final penalty create a longest Pauli string extending through the whole chain. At clock times .4,.7,.5,.6 its magnitude is (1/2)∏_(i<4)sin(T_i)=.0601367865060, exactly verified in the full matrix trace. Its dressed final generator has commutator norm .120273573012 with an endpoint Pauli probe four edges away. Increasing the chain gives generic nonzero all-chain support. Thus a perfect flat multi-clock correction can trade noncommuting local primitive operations for intrinsically longer-range dressed generators. This is one useful finite perfect history architecture, but it does not prove that a different more local compensation is impossible, or that its Abelian constraints reproduce full gravity.

## Replay and scope

OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python gravity.py

Standalone SymPy/NumPy/SciPy. All polynomial bracket tests, coupled metric compensation and regular gauge-rank tests are exact. Half-density and multi-clock derivatives are numerical controls with independent exact identities. The exact finite matrix nonlinear bracket is a new constructive model; its full lapse family is generically devoid of local physical degrees, so not a successful propagating gravity solution. The partial matter-metric repair and dynamic volume module expose concrete next conditions: retain only the correct number of local gauge directions, control nonlocal generator growth, and derive the physical metric and local excitation sector from primitive exchange. Newton/cosmological constants, full native finite HDA and propagating matter/graviton dynamics remain unresolved.
