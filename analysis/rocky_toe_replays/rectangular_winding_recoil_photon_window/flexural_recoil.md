# Conservation repair with quadratic gapless recoil, not sound

Consider the local quadratic displacement u and symmetric tensor V with kinetic term rho(|u_dot|²+|V_dot|²)/2 and energy density

    rho (|c e(u)−M V|²+b² |grad V|²)/2 + u·W,
    e_ij(u)=(∂_i u_j+∂_j u_i)/2.

Here rho,c,b,M are positive. Given a symmetric matter stress A with ∂_μ A^(μν)=W^ν and W^0=0, take the driven linear recoil stress

    δT^00=−rho div u,
    δT^0i = δT^i0 = rho u_dot_i,
    δT^ij=−rho c [c e(u)−M V]_ij.

Its energy divergence cancels identically. The spatial divergence equals −W_i by the u equations. This identifies the longitudinal conservation and uses a physical local field rather than a retarded source prescription with no dynamics. It is a driven linear model, not a nonlinear Noether completion of the matter Hamiltonian.

For longitudinal γ=1 and transverse γ=1/sqrt(2), the u,V pair has stiffness

    [[c²γ²k², −Mcγ k], [−Mcγ k, M²+b²k²]].

There are also uncoupled V components. The pair determinant is c²γ²b²k⁴; hence the lower eigenvalue is c²γ²b²k⁴/M²+O(k⁶). The continuum principal speeds are c,c/sqrt(2),b, so the quadratic branch need not come from a PDE with infinite propagation speed. On the linear graviton cone the light mode provides u~W/ω² and mixed stress ~W/ω; it is not an analytic gapped response. For retarded W driving the tensor V in the coupled channel is proportional to e(u), so the recoil stress has zero spatial TT projection, but the gapless branch has a nonzero longitudinal density or transverse momentum residue at k≠0. Thus it is not gauge redundancy.

If this displacement truly carries a mass density and gravitates by minimal Newtonian coupling around a homogeneous background with the mean subtracted, the longitudinal u stiffness is shifted by −J, J=4πG rho. The determinant becomes c² b²k⁴−J(M²+b²k²), strictly negative at sufficiently small k for any J>0. At c=.5,b=.75,M=1,J=.01 the computed threshold is .53611157. This falsifies that particular self-gravitating repair, not all models with nonacoustic modes. Compare the original [ghost condensation paper](https://arxiv.org/abs/hep-th/0312099) for a different quartic-dispersion model with gravitational instability.

Replay: `python flexural_recoil.py` checks all 620 exact rational cases (124 wavevectors and five squared frequencies per vector), including on-cone choices.
