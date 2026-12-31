# Relativistic reciprocal material source: local canonical mesh, exact stress quadrature, and an interacting stability gate

The preceding source pass constructed a strictly local moving material mesh with an exact geometric reaction to the former frozen-lattice Umklapp obstruction. Its material mechanics were Newtonian and did not give a symmetric Lorentzian continuum stress. This pass upgrades that model to a covariant scalar/material action, provides an explicit **local nonlinear relativistic Legendre transform**, derives its continuum matter constraint identity, and tests exactly how the covariant material model emerges from its discrete moving mesh. In addition, the density interaction creates a new stability criterion, not merely a perturbative fitting parameter.

The continuum action uses established Lagrangian-coordinate fluid mathematics: [Ballesteros and Bellazzini, Effective perfect fluids in cosmology](https://arxiv.org/abs/1210.1561) and [adiabatic fluid action and variations](https://arxiv.org/abs/1307.0458). The spatially discrete mesh comparator builds on the immediate prior source packet and variational adaptivity [Tyranowski and Desbrun](https://arxiv.org/abs/1303.6796). Repo search for relativistic moving mesh material returned no results; other prior fluid, covariant matter and gravity constraints are not claimed to be novel here. The contributions are the explicit endpoint local relativistic mesh recoil and matching stress/flux identities, exact lattice stability condition and continuum consistency controls. This is not an emergent Einstein metric or a derivation of Newton's constant.

## 1. Covariant material field and a genuinely reciprocal density coupling

Use signature (−,+), relativistic units c=1. On a supplied metric g, let chi be a material label scalar with spacelike gradient; rest density n=sqrt(g^{mu,nu} ∂_mu chi ∂_nu chi)>0. In 1+1 dimensions J^mu=epsilon^{mu,nu}∂_nu chi is a conserved number current (tensor epsilon), and u^mu=J^mu/n is future-directed unit timelike on the chosen orientation. Let phi be an ordinary scalar and choose a positive material energy

    rho(n,phi) = (M0+lambda phi²/2)n + kappa n²/2,
    S = ∫ sqrt(-g) [−(∂phi)²/2−V(phi)−rho(n,phi)] d²x.

Here M0,kappa>0, lambda≥0, V≥0 are supplied. This extends the prior density coupling relativistically: the interaction proportional to n is a material rest-mass shift, and its pressure contribution cancels. The exact Hilbert stress is the symmetric tensor

    T_f^{mu,nu}=∂^mu phi ∂^nu phi−g^{mu,nu}[(∂phi)²/2+V],
    T_m^{mu,nu}= n rho_n u^mu u^nu +(n rho_n−rho) g^{mu,nu},
    p_m=n rho_n−rho=kappa n²/2.

The equations are

    □phi−V'−lambda n phi=0,
    ∇_mu[(rho_n/n) ∂^mu chi]=0.

The matter/field exchange is exact:

    ∇_mu T_f^{mu,nu}=lambda n phi ∂^nu phi,
    ∇_mu T_m^{mu,nu}=−lambda n phi ∂^nu phi.

The two signs follow by the scalar equation and total diffeomorphism invariance (or direct variation), so ∇T_total=0. This is manifestly Lorentz covariant, physically distinct from a mere scalar action pullback. The matter density and phi coupling change the material mass phase and produce the reciprocal force that persists in the continuum. The scalar and material stress also satisfy the null energy condition for these positive constitutive choices. The high-frequency material sound speed about a uniform rest background is

    c_m² = n rho_nn/rho_n = kappa n/(M0+lambda phi²/2+kappa n),

strictly between zero and one; the scalar principal cone is the supplied metric null cone. This by itself does not prove stability at all wavelengths or equality of physical wave speeds other than the characteristic light bound.

## 2. Exact canonical continuum normal-normal identity on arbitrary spatial metric

Use a supplied ADM spatial metric h=g_xx>0, √h=R, lapse N and shift xi. Normal velocities s_f,s_m, spatial derivatives phi_x,chi_x satisfy n²=chi_x²/h−s_m². The momenta are p_f=R s_f, p_m=R rho_n s_m/n. For fixed chi_x>0 and M0+lambda phi²/2>0, the material relation is strictly increasing from minus to plus infinity over the allowed normal velocity interval and can be uniquely inverted.

For the normal Hamiltonian density H (the local Legendre transform), at fixed canonical fields and spatial metric:

    H_(p_f)=s_f,     H_(phi_x)=phi_x/R,
    H_(p_m)=s_m,     H_(chi_x)=R rho_n chi_x/(h n).

Their product sum is exactly

    H_(p_f) H_(phi_x) + H_(p_m) H_(chi_x)
      = h^(-1)(p_f phi_x+p_m chi_x).

The cross density coupling depends on the fields but not momentum or derivative of phi, so its nondifferentiated contributions cancel in antisymmetrized lapse brackets. Integration by parts then gives the continuum canonical identity

    {H[N],H[M]} = D[h^(-1)(N M'−M N')],
    D[xi]=∫ xi(p_f phi_x+p_m chi_x).

The shift bracket and mixed bracket for the supplied spatial deformation follow by the usual cotangent generator with the spatial metric transformed as a tensor. For two matter Hamiltonians with fixed h the displayed bracket does not require varying h. This is a **matter** hypersurface-deformation identity for the relativistic mobilized material itself, not just its free scalar, and not a finite-spacing constraint closure. Gravity can be supplied by a compatible ADM action, but it is not derived by this identity. The verifier checks the pointwise product on 250 independent curved metric and normal-velocity configurations, residual at most 7.11e−15.

## 3. Actual finite-range relativistic moving mesh

Use the prior reference ring spacing a, X_j=ja+y_j, positive ell_j=a+y_(j+1)−y_j and material coordinates chi=s. Write u_j=(q_(j+1)−q_j)/ell_j, v_j=ydot_j, w_j=qdot_j, b_j=w_j−v_j u_j, c_j=w_(j+1)−v_(j+1)u_j. The scalar interpolant is piecewise linear in each moving spatial cell; its Eulerian phi_t is the linear interpolation of b_j,c_j.

In this material gauge, n=(a/ell_j) sqrt(1−v(s)²) in cell j. Evaluating both scalar and material terms by endpoint quadrature yields the strictly local Lagrangian

    L = Σ_j [ell_j(b_j²+c_j²)/4−ell_j u_j²/2−ell_j(V_j+V_(j+1))/2]
        −Σ_j a (M0+lambda q_j²/2) sqrt(1−v_j²)
        −Σ_j kappa a²(2−v_j²−v_(j+1)²)/(4ell_j).

The physical material compression is a true invariant density, not an externally supplied λ elasticity independently of the moving coordinate. The exact finite spatial discretization does select equal-time slicing and is not itself Lorentz invariant. Its continuum action is.

As before A_j=(ell_left+ell_right)/2, B_j=−(q_(j+1)−q_(j−1))/2. Expand all quadratic velocity terms and define the positive local inertia after completing the square:

    I_j= kappa a²(1/ell_left+1/ell_right)/2
         +ell_left ell_right(u_left−u_right)²/[2(ell_left+ell_right)],
    M_j=a(M0+lambda q_j²/2)>0.

Then p_j=A_j w_j+B_j v_j and

    Pi_j−B_j p_j/A_j = I_j v_j + M_j v_j/sqrt(1−v_j²).

The right side is monotone with derivative I_j+M_j/(1−v²)^(3/2)>0 and maps (−1,1) onto R. Thus exact local velocity inversion exists and enforces subluminal material speed for every finite canonical configuration. A convenient numerical implementation solves in rapidity v=tanh r, Q=I tanh r+M sinh r.

The Hamiltonian is

    H=Σ_j [p_j²/(2A_j)+I_j v_j²/2+M_j/sqrt(1−v_j²)]
      +Σ_j Z_j,
    Z_j = ell_j u_j²/2+ell_j(V_j+V_(j+1))/2+kappa a²/(2ell_j).

This is manifestly positive and nearest-neighbor finite-range in canonical coordinates; the velocity v_j is a local function, not a coupled spatial inversion. Compression pressure yields a positive barrier at ell→0 for every v, so a fixed finite energy forbids crossing of finite-volume material cells. The geometric momentum P_total=Σ Pi_j remains generated by rigid translations. Its field component is exactly −Σ ell_j u_j(b_j+c_j)/2, the Eulerian integral of the interpolated scalar momentum; its material component is Σ [M_j gamma_j v_j+C^pressure_j v_j], with C^pressure_j=kappa a²(1/ell_left+1/ell_right)/2. For resting flat geometry the field component reduces to the earlier central-difference momentum, while the material field now has genuine relativistic momentum/energy.

## 4. Local momentum flux equals the moving-control-volume projection of the symmetric stress

Differentiate L_j with respect to ell_j at fixed q,w,v. Define

    tau_j=(b_j²+c_j²)/4+u_j(v_j b_j+v_(j+1)c_j)/2
           +u_j²/2−(V_j+V_(j+1))/2
           +kappa a²(2−v_j²−v_(j+1)²)/(4ell_j),
    r_j=−u_j−(v_j b_j+v_(j+1)c_j)/2.

Euler–Lagrange equations are Pidot_j=tau_(j−1)−tau_j and pdot_j=r_(j−1)−r_j−A_j V'(q_j)−lambda a q_j sqrt(1−v_j²). Thus exact local momentum conservation is again a genuine nearest-neighbor stress continuity equation.

Evaluate the continuum Hilbert stress of section 1 at both endpoints of each cell, using their actual velocity v_j, field derivative b_j, density n_j=(a/ell_j)sqrt(1−v_j²), and u_j. Because T_f^{01}=−phi_t phi_x and T_m^{01}=(rho+p_m)gamma²v,

    sum endpoint quadrature of T^{00} = H,
    sum endpoint quadrature of T^{01} = Σ Pi_j,
    tau_j = endpoint average of [T^{11}−v T^{01}] on cell j.

These are exact finite-spacing identities for this discrete model! The material moving-cell momentum flux is simply its pressure, whereas the field contribution contains the convective subtraction v T^{01}. The energy/momentum charges are not arbitrarily assigned microscopic quantities; they are the endpoint discrete evaluation of one symmetric stress from the same covariant material action. This is a stronger stress bridge than the prior Newtonian material model.

For exact canonical energy continuity, again split h_j=p_j²/(2A_j)+I_j v_j²/2+M_j gamma_j+(Z_(j−1)+Z_j)/2. The canonical brackets {h_i,h_j} have separation at most two. The current across cell boundary j is

    J_j=−{h_j,h_(j+1)}−{h_(j−1),h_(j+1)}−{h_j,h_(j+2)},

and hdot_j=J_(j−1)−J_j exactly.

Caveat: even though H,Pi,tau match endpoint quadrature of the same covariant stress, **the actual local canonical energy current is not identified with that endpoint stress at finite spacing**. For the nodal energy density in physical x, its integrated current is Σ v_j h_j+Σ ell_j J_j. Symmetry of that particular physical finite-spacing tensor would require equality with ΣPi_j, and the numerical smooth samples show a nonzero mismatch (.0298806 at L16, .00012605 at L256), tending toward zero at second-order rate in this test. This excludes claiming exact finite-spacing Lorentz symmetry for this stress definition; other energy-density improvements or covariant spacetime discretizations remain open. It is consistent with the exact local Ward and the Lorentz continuum. Smooth continuum quadrature of energy and momentum likewise converges at approximately second order. There is no uniform PDE convergence or fully discrete time gauge closure claim.

## 5. Physical coupling induces a sharp stability threshold even when both principal cones are causal

Take a constant phi0≠0 and chi=n0 x rest background, satisfying V'(phi0)+lambda n0 phi0=0. Write m_eff²=V''(phi0)+lambda n0, mu=M0+lambda phi0²/2+kappa n0. Expanding material density n=n0+δchi_x−δchi_t²/(2n0)+... gives canonical quadratic mode kinetic coefficients 1 and mu/n0. After the latter is normalized, the squared-frequency matrix is Hermitian with diagonal entries k²+m_eff², c_m² k² and opposite imaginary off-diagonal entries ±i k g_mix, where

    g_mix=lambda phi0 sqrt(n0/mu),
    c_m²=kappa n0/mu.

Therefore

    det(omega² matrix)=k²[c_m²(k²+m_eff²)−g_mix²].

With m_eff²>0, absence of negative omega² for every k requires and suffices that

    kappa m_eff² >= lambda² phi0².

At small k the acoustic branch speed squared is c_m²−g_mix²/m_eff², which can become negative though the two principal characteristic speeds 1,c_m stay causal and positive. Equality yields a softer stable quartic-in-k dispersion. For a positive supplied double well V=beta(phi²−v0²)²/4, the nonzero equilibrium has v0²=phi0²+lambda n0/beta, and m_eff²=2 beta phi0². Thus the exact stability threshold is simply

    lambda² <= 2 kappa beta.

At flat material rest with n0=1 the actual moving mesh quadratic kinetic matrix is diagonal with weights a and a mu. The scalar spring symbol is Q=2 sin(ka/2)/a, and the scalar/material off-diagonal central mixed derivative is K=sin(ka)/a, arising from (ell_j−a) [δq_j+δq_(j+1)]/2 V'(phi0). After canonical kinetic normalization the lattice normal frequencies are the eigenvalues of

    [[Q²+m_eff², i g_mix K],
     [−i g_mix K, c_m² Q²]].

This is the exact quadratic Hessian of the supplied discrete local model, not a continuum-only insertion. Since K²/Q²=cos²(ka/2), the smallest nonzero wavevector provides the most restrictive determinant condition:
 
    kappa (Q_min²+m_eff²) >= lambda² phi0² cos²(k_min a/2).

The continuum threshold suffices at all lattice momenta; violating it may still appear stable in a small volume lacking the unstable wavelengths. The verifier independently constructs the normalized real-space Hessian and checks its complete spectrum against these two branches. At a=.3,kappa=.8,beta=1,phi0=.75:

* lambda=.4: stable both continuum and all tested lattice sizes;
* lambda=1.3: above the continuum threshold sqrt(1.6), apparently stable through L64, negative omega² about −.000279 at L128;
* lambda=1.8: apparently stable at L8 and L12, negative omega² −.014871 at L21 and −.055059 at L64.

The material principal speeds are still positive and subluminal in all cases. This is a genuine constitutive criterion on the proposed physical coupling. It is not a derivation of the observed fluid or gravity parameters.

## 6. Verification and limitations

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python source.py. Results include 12 full coupled scalar/relativistic mesh trajectories (maximum total momentum error 2.34e−15, energy error 6.16e−10, field↔material momentum excursion .645479, maximum speed .680483); 60 exact-form Hamiltonian derivative and local Ward controls (energy continuity ≤3.34e−16, momentum stress flux identity ≤4.45e−16, stress energy/momentum quadrature discrepancies ≤7.11e−15); 250 curved-metric normal-bracket controls; 15 exact-form mode-spectrum checks (real-space versus Fourier residual ≤1.36e−13); 5 smooth Lorentz stress comparisons to size L256 (physical energy error .012055→.000047749, momentum .045358→.00018254). Exact identities are analytic and tested numerically; no all-order quantum, full CI or experimental result is claimed.

The result constructs a local reciprocal density/momentum system with a Lorentz-covariant continuum action and compatible material stress. It does not dynamically select spacetime metric, gravity kinetic/constraint terms, the supplied positive parameters, or a 3+1 interacting gauge theory. The exact finite-spacing momentum quadrature is not the exact time-like energy-flux tensor identity. Full nonlinear gravitational closure and physical equivalence principle remain separate targets. A native solution would need to derive the matter constitutive law and metric together, and exploit or overcome the stability and finite-spacing stress gates identified here.
