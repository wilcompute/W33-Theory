# Finite-spacing Lorentz stress: a density-improvement no-go and a genuine spacetime-simplex escape

The preceding relativistic moving mesh had exact local energy and momentum balances and a covariant continuum stress, but its integrated finite-spacing canonical energy current did not equal total momentum. This pass answers whether the discrepancy can be removed by a conventional local density improvement. For a pure-pressure invariant sector of that model, the answer is **no**, even allowing arbitrary smooth bounded autonomous energy-density improvements over that sector. The result extends to a full class of endpoint-separable pressure quadratures. We also construct a contrasting spacetime-triangle action with exact Lorentz and translation variational identities, thereby locating a mathematical route around the endpoint obstruction rather than declaring Lorentz-covariant discrete matter impossible.

Background: [Ercole, Marcolongo, Umari, Baroni, Gauge invariance of thermal transport coefficients](https://arxiv.org/abs/1601.00158) gives the established principle that changing a density by a divergence changes the transport current by a total time derivative, in the distinct thermal-transport context. [ArXiv:1106.0031, Appendix A](https://arxiv.org/abs/1106.0031) reviews continuum stress improvements and Lorentz symmetry. [Marsden, Patrick and Shkoller, multisymplectic variational integrators](https://arxiv.org/abs/math/9807080) gives the established discrete variational Noether framework. Neither the generic improvement principle nor the general simplicial variational idea is claimed new. The project-specific contributions are the exact sign-definite pressure current defect, the positive invariant-measure obstruction to repairing it, the all-power endpoint-velocity restriction and the explicit simplicial reciprocal material force certificate.

## 1. Pure relativistic material chain: exact current defect

In the preceding local relativistic scalar/material mesh, the state q=p_phi=0 remains invariant for the even scalar potential and density coupling. Restrict to that sector. Material coordinate positions are X_j=ja+y_j, ell_j=a+y_(j+1)−y_j>0, v_j=ydot_j, with fixed total length La around a periodic ring. Here M=aM0>0 is the mass of one material site. The previous kappa-density-squared pressure model corresponds to

    L=−Σ_j M sqrt(1−v_j²)
       −Σ_j U(ell_j)[f(v_j)+f(v_(j+1))]/2,
    U(ell)=kappa a²/(2ell),  f(v)=1−v².

Generalize to positive pressure powers

    U(ell)=kappa a (a/ell)^r/(r+1),
    f(v)=(1−v²)^((r+1)/2),        0<r≤1.

This is the endpoint quadrature of a covariant continuum material energy proportional to n^(r+1) with n=(a/ell)sqrt(1−v²). The bound r≤1 gives a globally strictly monotone velocity Legendre map for the supplied positive rest mass (the algebraic defect formula itself holds on any invertible branch at other r).

Define W_j=[U(ell_(j−1))+U(ell_j)]/2. The momentum and density are

    Pi_j=M v_j/sqrt(1−v_j²)−W_j f'(v_j),
    h_j=M/sqrt(1−v_j²)+W_j[f(v_j)−v_j f'(v_j)].

H=Σh_j, P=ΣPi_j are exactly conserved. The velocity inversion is pointwise and H is positive, as in the prior comparator. The local derivative of h_j at fixed Pi_j with respect to either incident ell is U'(ell) f(v_j)/2 by the envelope identity. Since h_j only depends on its own momentum, even the second-neighbor Poisson brackets now vanish exactly. Consequently the canonical energy flux and momentum stress on bond j are

    J_j=−{h_j,h_(j+1)}
       =r U_j/(2ell_j) [v_(j+1)f(v_j)+v_j f(v_(j+1))],
    tau_j=−U'_j [f(v_j)+f(v_(j+1))]/2.

The local laws are hdot_j=J_(j−1)−J_j and Pidot_j=tau_(j−1)−tau_j. In Eulerian physical x the nodal-energy density is Σh_j delta(x−X_j). Its current includes both advection Σv_j h_j delta(x−X_j) and the material-cell transport ΣJ_j 1_[X_j,X_(j+1)); this follows directly from moving-node continuity. Hence the integrated total energy current is

    F_E = Σ_j (v_j h_j+ell_j J_j).

For a symmetric conserved physical stress one necessarily requires F_E=P. Direct subtraction gives the key exact identity:

    Δ := F_E−P
       = Σ_j r U_j/2 [v_(j+1)−v_j] [f(v_j)−f(v_(j+1))].

To derive it, the rest terms cancel identically, and the contribution of one bond before specializing f is

    Δ_b= U/2 [
       v f(v)+w f(w)+r(w f(v)+v f(w))
       +(1−v²) f'(v)+(1−w²) f'(w)].

Insert (1−v²)f'=−(r+1)v f, and simplify. For the kappa n² continuum material (r=1),

    Δ = Σ_j kappa a²/(4ell_j)
                 (v_j+v_(j+1))(v_j−v_(j+1))².

When all v_j>0, f is strictly decreasing and every bond term is nonnegative; at least one is positive unless every velocity coincides. For an arbitrary mixture of positive and negative velocities the sign need not be fixed; the no-go below uses the positive-boost region, which is enough to exclude an improvement working on all states.

## 2. A bounded density improvement cannot repair this defect

Improve the density at fixed total H by a local discrete divergence, h'_j=h_j+G_j−G_(j−1), where G is an autonomous smooth finite-range rigid-translation-invariant function of the state, and choose the corresponding current J'_j=J_j−dot G_j. Exact local energy continuity is unchanged. In the Eulerian current the change is

    F'_E−F_E
      =Σ_j [v_j(G_j−G_(j−1))−ell_j dot G_j]
      =−d/dt Σ_j ell_j G_j.

This is the standard improvement derivative principle, but the ell weight accounts for moving geometry. In particular a bounded polarization improvement cannot change a sustained time/ensemble average of Δ.

We now prove the existence of an invariant set with strictly positive average Δ rather than extrapolating numerical trajectories. Fix an arbitrary v0 in (0,1) and use the conserved Lyapunov-like function K=H−v0 P. At fixed ell, H is the Legendre transform of the convex velocity Lagrangian; minimizing H−v0P over Pi sets every velocity to v0. The minimized expression is

    K_min(ell)=L M sqrt(1−v0²)+ f(v0) Σ_j U(ell_j).

By strict convexity of ell^(-r) and Σell=La, this is uniquely minimized at ell_j=a and uniform velocity v0, modulo overall position. Both the rest kinetic term and the endpoint pressure terms are convex in v for 0<r≤1. Therefore the excess K−K_min is a sum of nonnegative Legendre/Bregman excesses plus the nonnegative lengths excess. A site with v≤0 contributes at least M[1−sqrt(1−v0²)] from its rest term alone, since

    M gamma(v)(1−v0 v)−M sqrt(1−v0²) >= M[1−sqrt(1−v0²)].

Therefore the invariant sublevel

    K−K_min < delta < M[1−sqrt(1−v0²)]

forces all velocities strictly positive. It has nonempty interior around uniform ell,v0. It is compact after closure and quotient by global rigid translation (or periodic center coordinate): the pressure divergence bounds gaps away from zero, fixed total length bounds them above, rest kinetic divergence bounds all velocities away from unity, and the Legendre map bounds momenta. For finite ring, standard smooth canonical Hamiltonian evolution is complete on this sublevel. The normalized Liouville measure of the sublevel (taking the overall center modulo the ring circumference) is invariant. The set of all spatially uniform velocities has measure zero. Consequently

    ∫ Δ dμ > 0.

If a bounded smooth autonomous improvement made F'_E=P throughout the set, it would require the invariant expectation of a total time derivative to equal that strictly positive number. But for any bounded smooth G on this compact set, ∫ d/dt Σell_j G_j dμ=0, by invariance. Contradiction.

This proves a **finite-spacing obstruction to stress symmetrization within the local energy-density improvement class** of the specific moving material model. It is stronger than the earlier instantaneous numerical discrepancy because a time derivative could have canceled that discrepancy at one instant. The proof actually excludes any smooth bounded improvement polarization, local or nonlocal, provided it respects the periodic/translation reduction and has the stated divergence/current form. The same conclusion applies to a putative improvement valid for the coupled scalar/material model, because restricting it to the invariant scalar-zero sector yields a prohibited pure-material improvement.

There are two scope qualifications:

* A circulating harmonic current can be added equally to every ring bond without changing local continuity. A constant harmonic current is already fixed to zero by symmetry on the uniform state. A state-dependent subtraction Δ/(La) is a nonlocal global adjustment, not a genuine local density improvement. A finite-range translation-covariant harmonic current that is identically equal at every bond for all configurations is state-independent on the connected configuration domain for sufficiently large rings (compare two disjoint support neighborhoods and vary one).
* The theorem explicitly concerns bounded autonomous divergence improvements at fixed H,P. An unbounded position-dependent polarization, explicit time dependence, changing the total momentum, changing the underlying action/discretization, or imposing a nonlocal global current is outside this scope. For a universal finite-range rule across all sufficiently large periodic lattices, any translation-covariant local density redistributing the same total H has divergence form on a small product neighborhood: interpret its local difference as an edge weight on the graph of overlapping windows of local site variables. Every directed cycle is a periodic configuration, hence zero sum; shorter cycles can be repeated. A potential on each window is obtained by appending its letters to a fixed reference window; path independence gives the edge difference. This supplies a local smooth polarization where the site values lie in that neighborhood. It is not a classification of all size-dependent/nonlocal or nonsmooth redefinitions.

No actual long-time recurrence assertion is needed: invariant Liouville measure proves the obstruction. For numerical illustration, 18 unforced trajectories in the positive-velocity invariant sublevels (r=.25,.5,1; L=7,12,19; v0=.3,.6) have positive sampled average deficits in the range .00031349 to .02597557. Smallest observed speed was .173248. Total energy drift ≤7.96e−11, momentum drift ≤1.07e−14. An explicit local G_j=.1ell_j²+.2 sin(Pi_j) Pi_(j+1) obeys the exact derivative change, with 1,818 per-time controls residual ≤1.16e−14. Time averages across the finite interval differ by the polarization boundary, with the small residual due to fixed sampled numerical integration, not a claim of equality of finite-time means.

## 3. Entire endpoint pressure quadrature class has the same problem

Could one instead choose a different separable endpoint velocity weight f while remaining in this strictly local action architecture? For arbitrary f in L_b=−U(ell)[f(v)+f(w)]/2 and power U∝ell^(−r), the raw bond defect formula in section 1 applies before specializing f.

Demand exact zero on all uniformly translating states (v=w) at flat ell. Then the single bond formula requires

    (1−v²) f'(v)=−(r+1)v f(v).

Its unique positive normalized solution f(0)=1 is precisely f(v)=(1−v²)^((r+1)/2). Substituting gives the sign-definite nonuniform defect already proved impossible to remove by bounded density improvement. Hence one cannot repair the finite-spacing Lorentz stress by tweaking the endpoint-separable velocity weights; the uniform boost condition has already fixed them. For r=0 the pressure vanishes (dust) and this obstruction is absent. A pressure term with nonseparable endpoint velocities, a fundamentally different kinetic/current coupling, time-dependent spacetime cells or an extended gauge structure remain different possibilities.

Smooth consistency still works. For r=1 at flat ell=a, v_j=v0+epsilon sin(2pi j/L), L>3, exact Fourier summation gives

    Δ = kappa a L v0 epsilon² sin²(pi/L).

At fixed physical ring length this is O(a²), not volume-uniform zero. Controls through L512 check the formula; for a=2pi/L,v0=.4,epsilon=.3,kappa=.8, Δ falls from .00688722 at L16 to .00000681282 at L512. The scaled Δ/a² tends to kappa v0 epsilon² pi/2=.0452389. This explains why the earlier smooth refinement test could converge to Lorentz stress while an exact finite-spacing improvement remained impossible.

## 4. A genuinely covariant finite-simplex action offers a different route

The preceding obstruction assumes an equal-time ring material Hamiltonian with endpoint-separable pressure weights. Instead vary spacetime vertex coordinates together, using a triangulated Lorentzian 1+1 domain. In each nondegenerate triangle let x_a^mu be its three vertex coordinates, and take affine scalar and material interpolation phi(x)=Σ N_a(x)q_a, chi(x)=Σ N_a(x)c_a where N_a are barycentric functions. The gradients are constant per triangle. Require n²=eta^{mu,nu} chi_mu chi_nu>0. Let A be absolute triangle coordinate area. Use the symmetric nodal average for potentials and material mass,

    Vbar=(Σ_a V(q_a))/3,
    Mbar=M0+lambda(Σ_a q_a²)/6.

The cell action is

    S_t=A L_t,
    L_t=−(∂phi)²/2−Vbar−Mbar n−kappa n²/2.

This is a genuine spacetime-local construction; no preferred equal-time interpolation is imposed on the triangle itself. Under any exact global proper Lorentz transformation and translation of every vertex, the area, gradient contractions, density and barycentric values are unchanged. Thus S_t is exactly invariant for every nondegenerate cell with spacelike material gradient, not just after refinement.

Under any infinitesimal affine vertex motion δx^nu=K^nu_mu x^mu+c^nu, A changes by trace K while each gradient covector obeys δphi_mu=−K^nu_mu phi_nu, similarly chi. Direct differentiation yields

    δS_t = A T^mu_nu K^nu_mu,
    T^mu_nu = phi^mu phi_nu+(Mbar+kappa n)/n chi^mu chi_nu+delta^mu_nu L_t.

Raising the second index gives exactly symmetric T^{mu,nu}; this is the cell stress of the same reciprocal continuum energy. Because arbitrary three vertex displacements on a nondegenerate triangle have a unique affine representation, the exact vertex-coordinate derivative follows

    F_(a,nu)=∂S_t/∂x_a^nu=A T^mu_nu ∂_mu N_a.

The translation and boost force identities are now local and exact on each cell:

    Σ_a F_(a,nu)=0,
    Σ_a [x_a^1 F_(a,0)+x_a^0 F_(a,1)]=0.

In any glued triangulation preserving the scalar/material nodal data on shared vertices, the sum action inherits global invariance, and summing these identities with interior coordinate stationarity leaves the corresponding boundary variational Ward identities. That is a mathematical symmetry mechanism distinct from an equal-time endpoint pressure current improvement; the latter cannot acquire these properties merely by redistributing discrete energy.

This is only a **spacetime variational action certificate**. The code does not construct a globally stationary triangulated interacting material solution, a positive canonical one-step Hamiltonian on arbitrary time slices, a causal transfer matrix, local gravitational refoliation constraints, a dynamical spacetime metric, or an Einstein continuum. Global Lorentz invariance of the cell action is not full diffeomorphism invariance or arbitrary retiming at fixed discrete boundary data. Establishing those properties and handling null/degenerate cells is the next task for this route. But exact cellwise covariant variation shows the pressure no-go is not a universal prohibition on Lorentz-symmetric local discrete action principles.

The verifier tests 180 random nondegenerate spacetime triangles with spacelike material gradient, finite rapidities and translations. Maximum finite Lorentz action residual 1.89e−15, exact stress symmetry, contravariant stress transformation residual 4.80e−14, local translation-force residual 8.89e−16, local boost-force residual 2.67e−15, independent finite-difference force residual 1.27e−9. These are numerical controls of the analytic affine/Lorentz identities.

## 5. Replay

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python source.py. The JSON contains 18 dynamics runs, 1,818 time-sampled defect/improvement controls, 6 smooth profile scaling checks, and 180 spacetime-cell controls. Exact claims derive from the displayed algebra, Legendre convexity, compact invariant-measure and affine transformation arguments, not numerical rank guesses. These results identify a genuine obstruction in an existing local canonical reciprocity architecture and a concrete alternative action with exact local covariant stress variation. They do not derive gravitational degrees of freedom or select the material equation of state.
