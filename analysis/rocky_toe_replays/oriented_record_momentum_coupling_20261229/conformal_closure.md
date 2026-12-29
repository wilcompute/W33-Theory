# Constraint closure with nonminimal scalar coupling: an exact counterexample to unique selection

Pass13128 and Life v0.29 test the supplied all-traveller entanglement balance plus Wald contribution and obtain the conformal scalar coupling 1/6 in the specified massless/linear model. The newer three-dimensional signed-pointer calculation L284 reconstructs the minimally coupled Einstein kinetic form from a restricted ADM ansatz, and explicitly leaves nonminimal coupling open. This independent construction shows why the closure route by itself cannot select ξ=1/6: a whole nonminimal family has exactly the same hypersurface deformation algebra once the canonical momenta and the derivative term are retained. It does not dispute the separate entanglement-balance conditional result.

Take the standard Einstein-frame minimally coupled functional on a closed spatial slice, with lapse and shift as smearing multipliers, not canonical variables:
 H_E[N_E]=∫N_E{[Tr(P_E g_E P_E g_E)−τ_E²/2+pχ²/2]/v_E +v_E[−R_E+|∇χ|²/2+V_E(χ)]}.
Let F(φ)>0 and χ=h(φ), h'≠0, define g_E=F g and N_E=√F N. The canonical spatial+scalar transformation is obtained from the one-form:
 Tr(P_E dg_E)+pχ dχ = Tr(P dg)+p dφ,
 P=F P_E, τ=Tr(Pg)=τ_E, p=(F'/F)τ+h' pχ.
This shift also arises directly by applying the preceding Gaussian Berry metric momentum chart to g_E=F g and adding a scalar phase-space pointer. If v=√det g, f=F'/F,
 H_J[N]=∫N { [Tr(PgPg)−τ²/2+(p−fτ)²/(2 h'^2)]/(Fv)
 +v[−F R+2 Δ_gF + (F h'^2/2−3F f²/2)|∇φ|²+F² V_E(h(φ))]}.
The derivative term cannot be omitted at variable lapse. The three-dimensional conformal Ricci identity R_E=F^-1(R−2 Δ lnF−|∇lnF|²/2) proves the potential. Choosing h'^2=1/F+3f² gives the canonical Jordan scalar gradient coefficient 1/2 for every F>0; all scalar kinetic trace-mixing terms remain.

## Exact closure, including the field-dependent lapse

The map above preserves the symplectic form on spatial metric/scalar phase space. The momentum generator is invariant: Lie derivative of g_E has F L_W g+g W∂F, which gives exactly the extra fτ W∂φ in the transformed scalar momentum. For the Hamiltonian-Hamiltonian bracket, pull back the E-frame generators but use field-dependent N_E. The extra Poisson terms are
 N(x)M(y) times local {√F(x),H_E(y)} antisymmetrized. Since H_E is ultralocal in momenta, this is supported on x=y and the contribution cancels identically. In the remaining usual bracket the derivatives of √F also cancel:
 W_E^i = g_E^ij[(√F N) ∂j(√F M)−(√F M)∂j(√F N)] = g^ij(N ∂jM−M∂jN).
Therefore {H_J[N],H_J[M]}=D_J[W], with the usual spatial brackets since F is scalar. This is exact continuum off-shell closure in the specified spatial-metric+scalar canonical chart, for arbitrary positive F and monotonic h. It is not a finite lattice identity or equivalence of full extended phase spaces including lapse momentum; literature notes that the latter is subtle and need not be canonical without a gauge treatment. The formula supplies ordinary scalar-tensor GR through a known classical frame transformation, not a new microscopic gravitational law.

For F=1−ξ φ² with F>0 on the tested range, any ξ (including 0,1/6 and nonconformal values) obeys the algebra with the required momentum shift. Thus closure of the restricted minimally coupled model cannot independently force the conformal value. If the record entropy principle physically distinguishes a frame and fixes its Wald terms, that is additional information. One cannot get a physical prediction of the Higgs curvature coupling by treating a conformal change of variables as a constraint violation.

## Verification and literature
conformal_closure.py uses 48 exact symbolic canonical matrix brackets on diagonal spatial chart and scalar, verifies the rescaled-lapse shift symbol, and independently builds Christoffel/Ricci tensors by first and second derivative of general spatially varying diagonal metrics in 10 field configurations, including five distinct xi settings: conformal identity and canonical gradient coefficient agree. Full generality of the Poisson-bracket claim is analytic from the canonical one-form and local lapse cancellation, not asserted from diagonal numerics. Prior work: https://arxiv.org/abs/2003.04304 explicitly warns about full extended lapse/shift phase space; https://link.springer.com/article/10.1140/epjc/s10052-024-12586-z shows reduced-frame canonical equivalence. We keep smearing variables out of the canonical phase space. No claim of priority for scalar-tensor conformal formulas. The new connection is reconciling the repository's two gravity/record routes and specifying exactly what the closure condition cannot select.
