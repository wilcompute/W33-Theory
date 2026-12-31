# A strictly local moving-geometry completion of the scalar recoil Ward law

The last two passes found a calibrated scalar sine-momentum whose perturbative conservation fails for onsite quartic Umklapp, and restored it by a noncompact quasi-local Bessel recoil dressing. That dressing was not finite-range, and ordinary independent additive periodic charge fields could not repair the obstruction. This pass gives a different, **strictly local** positive Hamiltonian comparator by abandoning the assumption that geometry carries an independent additive momentum of the old field variables. A moving material mesh gives the scalar's Eulerian momentum as a component of the actual canonical momentum of the geometry. It has exact local energy and momentum balances, and a calculable heavy-mesh recoil equal to the preceding frozen quartic obstruction. This is not a derivation of relativistic gravity: the geometry has supplied material inertia, elasticity, and an optional density coupling, not an Einstein action.

Related established mathematics: [Tyranowski and Desbrun, R-adaptive multisymplectic and variational integrators](https://arxiv.org/abs/1303.6796) considers variational physical-field and mesh dynamics together; [Marsden, Patrick, Shkoller, Multisymplectic Geometry, Variational Integrators, and Nonlinear PDEs](https://arxiv.org/abs/math/9807080) derives discrete Noether conservation from variational principles. We are not claiming priority for moving mesh or variational Noether methodology. The present particular result is its endpoint-mass-lumped local canonical recoil, exact identification with the previously calibrated central charge, and specific density/continuum obstruction tests. Repo search for moving mesh + scalar momentum only recovered the previous staggered source mismatch; earlier native metric, embedding and pure continuum constraints are distinct. 

## 1. Exact finite-range dynamical material geometry

On a ring of reference spacing a and L vertices, set actual coordinates X_j=ja+y_j with periodic displacements y_j. Let ell_j=X_(j+1)−X_j=a+y_(j+1)−y_j>0, wrapping the final link around the circumference. Define scalar samples q_j, w_j=qdot_j, v_j=ydot_j, and u_j=(q_(j+1)−q_j)/ell_j.

The piecewise-linear physical field phi(x,t) between moving vertices satisfies, with t_cell=(x−X_j)/ell_j,

    phi_x=u_j,
    phi_t=(1−t_cell)(w_j−v_j u_j)+t_cell(w_(j+1)−v_(j+1)u_j).

Thus its Eulerian time derivative is *not* w_j when the geometry moves. This missing cross term is precisely what supplies a geometric momentum reaction. Adopt the following **endpoint quadrature** for the scalar Lagrangian and genuine material kinetic energy:

    L = Σ_j M v_j²/2 + Σ_j L_j,
    L_j = ell_j/4 [(w_j−v_j u_j)²+(w_(j+1)−v_(j+1)u_j)²]
          −ell_j u_j²/2−ell_j[V(q_j)+V(q_(j+1))]/2−U(ell_j).

V is any smooth nonnegative onsite potential; the controls use m²q²/2+g q⁴/4. U is a supplied material bond energy: K(ell−a)²/(2a)+eta a(a/ell+ell/a−2) with positive K,eta. It diverges at vanishing ell, so fixed finite positive energy forbids collision for any finite lattice, and bounds ell above. This is a physically interpretable model class, not a supplied global nonlocal recoil correction or a gauge trick. The stable ruler spacing a, material mass M and U are supplied.

The endpoint choice yields a block-diagonal velocity Hessian, despite spatially varying fields:

    A_j=(ell_(j−1)+ell_j)/2,
    B_j=−[ell_(j−1)u_(j−1)+ell_j u_j]/2=−(q_(j+1)−q_(j−1))/2,
    C_j=M+[ell_(j−1)u_(j−1)²+ell_j u_j²]/2,
    [p_j,Pi_j]^T = [[A_j,B_j],[B_j,C_j]] [w_j,v_j]^T.

A_j>0 and, by the weighted variance identity,

    I_j=C_j−B_j²/A_j
       =M+ell_(j−1)ell_j (u_(j−1)−u_j)²/[2(ell_(j−1)+ell_j)] >0.

Thus det G_j=A_j I_j>0. Inverting each 2×2 block is **pointwise**, and the positive Hamiltonian is exactly

    H = Σ_j [p_j²/(2A_j)+(Pi_j−B_j p_j/A_j)²/(2I_j)]
        +Σ_j [ell_j u_j²/2+ell_j(V_j+V_(j+1))/2+U(ell_j)].

No Bessel smearing, global Fourier division, or increasing stencil range occurs. Each summand uses only nearest neighbor coordinates and local canonical momenta, for arbitrary nonlinear V and nonuniform geometry.

The total generator of simultaneous rigid translation y_j→y_j+c is P_total=Σ Pi_j, conserved because H depends on y only through ell. Importantly in physical velocity variables

    P_total= P_mesh + P_field,
    P_mesh=M Σ v_j,
    P_field = −Σ_j ell_j u_j[(w_j−v_j u_j)+(w_(j+1)−v_(j+1)u_j)]/2.

The second term is *exactly* the Eulerian integral of −phi_t phi_x for the piecewise-linear field (not a quadrature approximation to that integral). This expression is the integrated physical scalar flux of the moving interpolant. For flat resting geometry ell=a,v=0, p_j=a w_j, and

    P_field = −Σ_j p_j(q_(j+1)−q_(j−1))/(2a) = P0

is precisely the previously calibrated central-difference sine momentum. In the full canonical coordinates, P_total acts on y_j, not as the central difference on the independent material q_j. Physical translation of phi derives from moving X_j at fixed q_j. This is why the fixed additive-Fourier charge no-go theorem does not apply. The compact sine-charge rank obstruction is likewise bypassed: the embedding momentum is the ordinary mechanical translation charge, with the sine expression appearing only in its material/field decomposition at fixed flat sampling. A ring center coordinate may have periodic position, but the canonical scalar field momentum component is not independently quantized as that rotor's spectrum. No claim of exact quantization of the full nonlinear mesh Hamiltonian is made.

## 2. Exact local stress and energy continuity

Let b_j=w_j−v_j u_j, c_j=w_(j+1)−v_(j+1)u_j. Define the bond material stress and scalar transport:

    tau_j = (b_j²+c_j²)/4 + u_j(v_j b_j+v_(j+1)c_j)/2
            +u_j²/2 −(V_j+V_(j+1))/2−U'(ell_j),
    r_j = −u_j−(v_j b_j+v_(j+1)c_j)/2.

The canonical Euler–Lagrange equations are

    qdot_j=w_j, ydot_j=v_j,
    pdot_j=r_(j−1)−r_j−A_j V'(q_j),
    Pidot_j=tau_(j−1)−tau_j.

The last is exact local momentum continuity with nearest-neighbor bond stress tau; it follows from tau_j=∂L_j/∂ell_j at fixed q,w,v. This is a stronger constructive answer than the previous global recoil conservation.

For energy, define Z_j=ell_j u_j²/2+ell_j(V_j+V_(j+1))/2+U(ell_j) and h_j=(p_j w_j+Pi_j v_j)/2+(Z_(j−1)+Z_j)/2. The sum h_j=H. Since the local H densities depend on at most nearest neighbors, the canonical Poisson bracket {h_j,h_k} vanishes beyond separation two. On L≥5, energy current across bond j is the finite-width cut sum

    J_j = −{h_j,h_(j+1)}−{h_(j−1),h_(j+1)}−{h_j,h_(j+2)}.

Then hdot_j=Σ_k{h_j,h_k}=J_(j−1)−J_j exactly, including the nonlinear scalar and mesh couplings. This is a local constructive identity; its bracket uses only finite support, and the verifier computes Hamiltonian derivatives analytically. The resulting spatial local continuity equations are in material cells but can also be written in physical x as distributions: rho_P=Σ Pi_j δ(x−X_j), F_P=Σ Pi_j v_j δ(x−X_j)+Σ tau_j 1_[X_j,X_(j+1)); then ∂t rho_P+∂x F_P=0. In the same way use h_j,J_j for physical energy balance. These nodal distributions integrate to the genuine field+mesh charges. They are not automatically a symmetric relativistic T^mu,nu: material energy and mechanical momentum need not have the same local currents, and our supplied Newtonian geometry material is not Lorentz invariant. Coupling both conserved charges to a dynamical metric would require further constraints and a relativistic completion.

## 3. Local recoil inertia and the quartic reaction

At fixed q,p,y, finish the square in Pi:
 
    P_sample = Σ B_j p_j/A_j,
    E_recoil = Σ (Pi_j−B_j p_j/A_j)²/(2I_j).

Given total conserved P_total=C, exact minimization over Pi_j produces

    min E_recoil = (C−P_sample)²/(2Σ I_j),
    Pi_j−B_j p_j/A_j = I_j(C−P_sample)/(Σ I_i).

The minimizer makes all geometry velocities equal. At flat resting sampling P_sample=P0; this recovers the previous rotor recoil energy with *derived* total inertia Σ I_j of the given mesh and scalar gradients. For example a nominal transfer 4/a at fixed matter configurations and inertia costs 8/(a² Σ I_j) from rest. In the full interacting system I_j changes with q and ell, so that expression is conditional, not a computation of the actual quantum Umklapp splitting. Smooth field gradients give I_j−M=O(a³) for ell∼a and smooth u, hence Σ(I_j−M)=O(a²) at fixed physical length. Rough cutoff modes can carry significant geometric inertia.

Test the exact previous quartic counterexample: on a ring L≥4, q=(0,1,2,2,...), p=Pi=0, flat ell=a=1, V=m²q²/2+q⁴/4. For geometry initially at rest the frozen-field central momentum rate tends to −3 as M→infinity. In the reciprocal model
 
    vdot_j=[Pidot_j−B_j pdot_j/A_j]/I_j,
    M Σ vdot_j = −Pdot_field.

Because ΣPidot=0 and I_j=M+O(1), this reaction tends to +3 while every actual mesh acceleration tends to zero as M^{-1}. For M=10^7, geometry reaction 2.99999988175, maximum individual acceleration 6.09e−7. Thus the old apparent momentum loss is exactly exchanged into a positive physical sector, not removed by conservation of Fourier phase or by postulating a nonlocal compensating charge. All 15 heavy-mesh controls, 24 fixed-total-recoil checks, and 12 full classical nonlinear trajectories pass. Their field momentum excursions reach about .33 in supplied dimensionless simulations. This is not an interacting quantum scattering calculation; the result concerns the actual canonical classical local model and its heavy-mesh limit.

## 4. Controlled continuum consistency and an additional physical obstruction

For smooth Eulerian phi, positive smooth coordinate map X(s,t), ell≤h, mass-lumped kinetic energy differs from the exact kinetic energy of the piecewise-linear moving interpolant by exactly Σ ell_j(b_j−c_j)²/12, and is O(h²) under bounded spatial derivatives of the relevant velocity field. The central integrated momentum equals the exact interpolant momentum; approximate smooth field momentum converges with O(h²) for smooth periodic fields on smoothly sampled meshes (the leading cellwise midpoint error cancels). The potential quadrature and spatial derivative approximation likewise have O(h²) integrated errors under smooth sampling. These are instantaneous consistency statements, not a uniform long-time PDE convergence theorem. The verifier evaluates actual analytic smooth samples through L=256; charge integration agrees to roundoff with independent Gauss-Legendre cell quadrature.

There is an important limit to the new model. In the **continuum**, the pure scalar pullback action in material coordinates,

    S_field=∫dt ds X_s [ (q_t−X_t q_s/X_s)²/2 − (q_s/X_s)²/2−V(q) ],

is exactly the usual Eulerian scalar action after changing variables x=X(s,t), phi(x,t)=q(s,t). Holding the Eulerian field fixed makes it independent of the mesh. Varying X at fixed q changes phi by −phi_x δX, so the scalar contribution to the X equation is proportional to the scalar Euler–Lagrange residual, and vanishes on shell. In the smooth continuum with supplied material U,M, the pure field and material equations decouple. This is not new gravitational force: the finite lattice recoil is a reciprocal material/regulator effect when the discrete sampling creates real interpolation dependence. The genuinely local mechanism is valuable, but a physical geometric response must survive refinement.

### Explicit genuine reciprocal continuum coupling, still strictly local

Add the positive supplied material density potential
 
    H_density=(lambda a/2) Σ_j q_j²,

equally apportioned to its neighboring bonds. It is translation-invariant, does not alter the velocity Hessian or the geometric bond stress tau at fixed material q, and subtracts lambda a q_j in pdot_j. All exact local energy/momentum identities continue to hold; the verifier includes the density term in its analytic Hamiltonian derivatives and full nonlinear runs.

In continuum x variables this coupling is ∫ dx lambda n(x) phi(x)²/2, n=1/X_s in reference material-length normalization. Therefore it is **not** just a coordinate pullback of a scalar independent of material. It supplies the reciprocal terms

    phi_tt−phi_xx+V'(phi)+lambda n phi=0,
    material force per unit reference length = −lambda phi phi_x.

For material initially at rest the exact finite-mesh difference in mechanical acceleration due to lambda is M Δvdot_j = M B_j lambda a q_j/(A_j I_j). Under smooth refinement M=ρ a, B_j/A_j→−phi_x and I_j/M→1. This tends to the stated nonzero force density. The verifier compares it against analytic smooth data in a nonuniform moving-sampling map at rest. Unlike the pullback alone, its smooth continuum force survives. It gives a concrete local nonlinear reciprocal medium; lambda, material density and kinetic energy are supplied, and the interaction is neither a universal gravity law nor a derived coupling constant. A physical TOE requires the corresponding density/metric dependence to be derived from its primitive exchange geometry, including relativistic stress symmetry and constraint dynamics.

## 5. Replay boundaries

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python source.py. The verifier contains 12 full nonlinear local Hamiltonian trajectories (including the supplied density interaction), 84 exact-form analytical gradient/local energy and momentum Ward checks, 15 heavy-mesh quartic-reaction controls, 24 recoil minimum tests, 5 smooth interpolation/quadrature tests, and 5 density-force refinement tests. Numeric residuals verify the analytic identities, not a new continuum gravity or quantum hardware experiment. No full repository CI or empirical gravitational result is claimed. This is a concrete route out of a strict additive charge/locality obstruction, with an equally precise reason why the resulting local regulator alone cannot count as emergent general relativity.
