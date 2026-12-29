# Causal record holonomies and a finite quantum cotangent lift for spatial metrics

This advances the nonlinear curvature and chart-gluing fronts after 415247b2 and f0c22107, read alongside Life's existing sections on record clouds, Gaussian shape gravity, volume-pointer brackets and signed Pascal flag kinetics. The incoming 13130 work uses record counts and clock rulers; that does not by itself specify a spatial connection. Here local squared-overlap data produce an actual orientation-sensitive spatial tangent connection, a signed curvature action with a tested variation, and a finite-dimensional quantum cotangent lift of a global real record metric. These are constructive kinematics and discretization consistency, not a derivation of Einstein dynamics from an autonomous primitive.

## 1. Recover connection and signed curvature from record comparisons

Let a smooth immersion of a supplied 3D coordinate patch in normalized pure record rays have Y(x)=|psi(x)><psi(x)|/sqrt(2). Its real Hilbert-Schmidt Gram is F(x,y)/2 where F=|<psi(x)|psi(y)>|², hence every inner product below is obtainable from squared overlap data only. The metric is g_ij=<partial_i Y,partial_j Y>. This is the intrinsic record metric, which must still be identified/calibrated with physical geometry. Use centered differences D_i=(Y(x+delta e_i)-Y(x-delta e_i))/(2delta), delta=h/4. Set g_h=D^T D, R_h upper Cholesky such that g_h=R_h^T R_h, E_h=D R_h^-1 an orthonormal tangent frame. For an edge x→y the cross matrix is

C(y,x)=R_h(y)^-T D(y)^T D(x) R_h(x)^-1.

All entries D(y)^T D(x) are four-overlap differences. Its nearest orthogonal matrix U(y,x)=polar(C(y,x)) is the transport from x's frame to y's. For sufficiently fine h, C is close to the identity for smooth oriented frames and U lies in SO(3). Reversing the edge transposes U exactly. Under independent local frame rotations O_x, U changes into O_y^T U O_x: exact gauge covariance at all nonsingular spacings.

This is the orthogonal subspace alignment underlying Singer and Wu's vector diffusion maps (https://arxiv.org/abs/1102.0075); the present contribution is computing it directly from causal quantum record overlaps and using its signed curvature and cotangent metric in this project. For a smooth exact frame E, A_i=E^T partial_i E is the induced Levi-Civita connection. Expansion E(x+h)^T E(x)=I−h A_i−h²(∂_iA_i+∂_iE^T∂_iE)/2+O(h³). The positive polar correction removes the symmetric contraction, yielding U=I−h A_i+h²(A_i²−∂_iA_i)/2+O(h³): second-order agreement with parallel transport. The centered E_h differs by O(h²) smoothly, so the curvature of its induced connection tends to the correct curvature. Smoothness and uniformly nonsingular metrics/Gram factors on the test patch are assumed.

For the oriented rectangle x→x+s h e_i→x+s h e_i+t h e_j→x+t h e_j→x with s,t=±1, let H_ijst be its holonomy in the initial frame. Our curvature convention is R(X,Y)=[∇_X,∇_Y]-∇_[X,Y], so H=I−s t h² F_ij+O(h³). Use the centered clover

F^h_ij = − Σ_{s,t} s t (H_ijst−H_ijst^T)/(8 h²).

With dual coframe vectors q^i equal to columns of R_h^-T, the signed scalar is

R_scalar^h = 2 Σ_{i<j} (q^i)^T F^h_ij q^j.

This is a direct signed scalar built by contracting curvature with the measured directional coframe. Merely summing losses 3−Tr H would be insensitive to curvature sign and O(h⁴), not an Einstein-Hilbert scalar. For sufficiently smooth data the clover cancels odd powers in h, giving second-order convergence; the replay tests this in nonlinear anisotropic charts. The scalar is invariant under changes of local orthonormal frame because both F and q^i transform.

## 2. Exact Bianchi and torsion-free limit

On a coordinate cube, take all 6 minimal paths from the origin to the opposite corner, ordered xyz,yxz,yzx,zyx,zxy,xzy. Write P_sigma for ordered transport along each. Adjacent permutations differ by one swap. Relative holonomy P_sigma^T P_next goes around one cube face with the shared path as connector; shared tails cancel. Their ordered product is exactly I by telescoping. Each of the six faces appears once. This is a non-Abelian group-valued lattice Bianchi identity at arbitrary curvature and spacing, not a naive sum of curvature matrices; see the established discrete construction in Hamber and Kagel, https://arxiv.org/abs/gr-qc/0107031. It follows for arbitrary reciprocal links, so alone is weaker than proving metric compatibility, torsionlessness, or the contracted Bianchi identity.

A separate torsion test is the transported tangent closure of projected record chords c(x,y)=E_h(x)^T(Y(y)-Y(x)), each available from four overlap terms. For an exact frame with q_i=E^T∂_iY, c(x,x+h e_i)=h q_i+h²(∂_i q_i+A_i q_i)/2+O(h³). Transport all four chords back to the base along the traversed path and add. Its leading area term is the covariant exterior derivative ∂_i q_j−∂_j q_i+A_i q_j−A_j q_i=E^T(∂_ijY−∂_jiY)=0. The closure defect is O(h³), not exactly zero at finite spacing. This is a torsion-free continuum diagnostic independent of cube telescoping.

## 3. Actual nonlinear causal qutrit example and action variation

Use the Choi record of U(x)=diag(exp(i f(x)/sqrt(2)) Q(x),exp(−i sqrt(2) f(x))) where Q=exp(i sqrt(3/2) x·sigma) in the upper 2×2 block, f=a(x_1²−x_2²)/2. The normalized squared overlap is F=(4 q(x)·q(y)²+1+4 q(x)·q(y) cos[3(f(y)-f(x))/sqrt(2)])/9, interpreting the square as (q(x)·q(y))², with q the unit quaternion (cos(c r),sin(c r)x/r), c=sqrt(3/2). The input marginal remains I/3 and the complex Choi Berry curvature is zero. The metric is the graph in the product round SU(2)×R, base metric dr²+[sin(c r)/c]²dOmega² and extra df². Exact origin scalar 9−2a² (Gauss equation). Thus identical local metric can give positive or negative intrinsic curvature, but oriented tangent holonomy detects the sign.

Pure-overlap computation at six spacings h=.2 through .00625, a=0,1,3 in Cartesian and nonorthogonal linearly transformed charts. At origin in Cartesian record reconstruction R=9.000019,6.999953,−8.994931; exact 9,7,−9. Worst error across both charts .005079 at finest size, consistent with h². Transported chord closure decreases roughly eightfold on each halving at small h; the maximum finest-spacing closure is 1.32e−6. Cube Bianchi residual ≤2e−15, including genuinely noncommuting finite loops at off-origin points (naive sum residual .0207 at h=.2). Independent local frame rotations give covariance error <6e−16. Choi Berry zero does not imply tangent SO(3) holonomy zero.

Construct spatial potential solely from measured overlaps plus supplied coordinates and lapse:
S_h[N] = Σ_x h³ N(x) sqrt(det g_h(x)) R_scalar^h(x).
No connection coefficients, metric Christoffels or continuum curvature are input to this evaluation. Its independent reference uses graph Gauss formula in SU(2)×R: b is round base, g=b+df⊗df, s=|df|²_b, H=Hess_b f, κ=3/2:
R=κ[(tr(g^-1 b))²−tr((g^-1 b)²)]+[(tr g^-1 H)²−tr((g^-1 H)²)]/(1+s).
The reference computes b from the analytic radial formula and differentiates b independently.

On the box [-.2,.2]^3 with nonconstant lapse N(x)=1+.3x-.2y, compare midpoint sums for 4,8,12 sites per axis. For a=2.999, signed record-action errors .03423,.008566,.003807. The directional variation centered on a=3 (da=.001) has error .033826,.008396,.003725 relative to independent graph reference at corresponding samples; this is second-order convergence of a nontrivial nonlinear action derivative, not just point curvature. No full spatial equations of motion or finite lattice Hamiltonian constraint commutator is claimed. The choice of linear signed contraction plus volume and lapse is motivated by scalar curvature; it remains supplied rather than microscopically selected. Under smoothness/regularity, Taylor expansions including smooth family parameters imply C¹ convergence of this quadrature for interior compactly supported variations. This allows the continuum ADM bracket already proved in Life conditional upon the canonical metric variables and choice of kinetic term, but is NOT an exactly closing finite lattice HDA; an exact lattice Bianchi identity is insufficient for that.

## 4. Finite record quantum cotangent lift: nonlinear momentum constraint

Here use a separate real-amplitude record frame, generalizing a full immersion rather than merely a local flag probe. For a real q∈S^(D−1), tangent real b⊥q and c=sqrt(1−||b||²), let complex record ψ=cq+i b. Then normalized Berry one-form is exactly

i<ψ|δψ> = 2c b·δq = p·δq.

Given tangent p with ||p||<1, invert via c²=(1+sqrt(1−||p||²))/2, b=p/(2c). The phase convention ψ^Tψ positive fixes the real/imaginary decomposition locally up to sign. The real structure (conjugation in the record basis) must be calibrated; q's probe metric is not automatically the full chirped ψ's Fubini–Study metric. This supplies a finite-dimensional local cotangent chart on the real record rays. It is not a global unbounded momentum realization.

For a smooth real-amplitude record immersion q(x), g_ij=∂_i q·∂_j q. Given a symmetric tensor momentum density P^{ij}, on periodic or compactly supported variation domains, integrate by parts exactly:

∫P^{ij} δg_ij = ∫p·δq,    p=−2(I−q q^T)∂_i(P^{ij}∂_j q).

Thus pulling the Berry cotangent form to the induced metric gives the actual canonical metric one-form, including spatial derivatives of P and geometry. The spatial relabelling generator ∫p·(ξ^i ∂_i q)=∫P^{ij} L_ξ g_ij follows immediately. Decompose sphere covariant second fundamental form B_ij=∂_ij q+g_ij q−Γ^k_ij ∂_kq. Then tangential projection is

p·∂_j q = −2 g_jk ∇_iP^{ik},

where ∇_iP^{ik}=∂_iP^{ik}+Γ^k_ij P^{ij} (P is weight-one density); normal component within the sphere is −2P^{ij}B_ij. On a free immersion, B_ij are independent, so P is reconstructed pointwise from normal components and the stated tangential identity supplies the differential compatibility. In this embedding pullback the momentum constraint is zero tangential record momentum. The normal fields determine all six metric variations; extra embedding directions and redundancy are not independent gravitational DOF. This kinematic equality does not select the constraint or a lapse Hamiltonian; it gives an operational relation if the canonical metric description and coordinate relabelling equivalence are adopted.

An exact globally periodic free immersion uses 7 direction pairs in a real 14-level record: k=0,e1,e2,e3,e1+e2,e1+e3,e2+e3, q=(cos(k·x),sin(k·x)) for all k divided by sqrt(7). g0=(1/7)Σ k k^T, diagonal 3/7 and off-diagonal 1/7. All 6 B_ij are independent at every x because the 7 rank-one matrices k k^T affinely span Sym(3); the normal components are direct radial combinations of the 7 pairs summing to zero. This is a concrete homogeneous background with a free metric variation, not a derivation of the lattice or Hilbert dimension. For arbitrary weak smooth P(x) supplied in replay, 1728 periodic sites test rank6, p tangency and normal decomposition to 7.38e−18, max p norm .0381; integrated one-form residual 1.74e−17 for a varying normal perturbation. Actual complex state overlap Berry phase derivatives agree with p·δq to 8.02e−13. All assertions executed for the transport, action, and embedding checks.

## 5. How far toward dynamics

A finite quantum real-structure calibration now gives the canonical embedding momentum and its relation to spatial diffeomorphisms; directed record holonomies give a measured curvature potential with the correct nonlinear variation on the supplied graph examples. In an enlarged free immersion chart one can combine the signed kinetic form, local volume, lapse, and this signed R_h to define a conditional record ADM comparator; in the smooth limit one recovers the standard continuum action if the same metric identifies rulers and if constraints/lapse/shift and signed variation are chosen. An exact closed quantum Hamiltonian acting autonomously on record states, exact lattice HDA/contracted Bianchi, independent physical free-fall calibration and dynamic sign selection all remain open. These results do not derive physical Newton normalization. The real-amplitude cotangent construction is distinct from the protected seven-flag causal process; no two simultaneous physical carriers are assumed for the Choi calculations.

Replay: node gravity.mjs. The action sums are the slowest part (tens of seconds). Frozen JSON is the actual V8 output with transport/action and cotangent portions checked. No hardware test.

