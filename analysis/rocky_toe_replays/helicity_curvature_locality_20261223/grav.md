# Matched-metric linear spin two, reciprocal radiation tensor obstruction and matter-constraint gate

Continuation of the repository's free FCC gravity normalization and earlier geometric Maxwell–Wilson common dispersion, plus the preceding native rational angular spherical designs and causal dissipative moment hierarchy. Relevant existing controls: analysis/2026-12-06_fcc_gravity_probe_normalization.md (five linear sourced responses), analysis/rocky_toe_replays/interacting_clock_and_causal_tides/README.md (full tidal rather than TT-only causality), analysis/rocky_toe_replays/microscopic_polar_exchange_20261222/gravity.md (homogeneous collisionless stress memory). Primary context: [Weinberg, damping tensor modes in cosmology](https://doi.org/10.1103/PhysRevD.69.023503), [ADM particle matter and constraints review](https://doi.org/10.1007/s41114-018-0016-5), [Weinberg's soft spin-two source consistency](https://doi.org/10.1103/PhysRev.138.B988). The finite homogeneous comparator below is not a full cosmological background, and its infrared obstruction is not a general failure of GR.

## 1. Constructive exact metric-matched free linear spin-two system

Take the compatible staggered lattice derivative p_i=2 sin(k_i/2) in real symbol after rephasing the cell positions, with the previously supplied positive diagonal metric

 G_i=1−p_i²/4+Σp_j²/12,   1/3<=G_i<=5/3.

Then q=S p with S=G^(1/2), λ=q·q=p^T G p exactly equals the earlier four-component projected Wilson and two-polarization Maxwell squared dispersion. Supply canonical symmetric spatial field variables h,π (offdiagonal bracket has conventional factor 1/2) and perform canonical transformation h'=S h S, π'=S^-1 π S^-1, which preserves tr(π dh). Use the ordinary free linearized ADM comparator in the primed basis:

 H0 = (||π'||²−(trπ')²/2)/2 + V(h',q),
 V=(λ||h'||²−2|h'q|²+2(q^T h' q)trh'−λ(trh')²)/2.

Primary linearized constraints are M'_i=q_jπ'_{ij}, C'=(qq^T−λI):h'. The scalar-momentum bracket vanishes exactly since (qq^T−λI)q=0; same-type brackets vanish. Hamiltonian preservation: dot C'=q·M' because dot h'=π'−(trπ')I/2. The potential gradient is

 λh'−q(h'q)^T−(h'q)q^T+(trh')qq^T+(q^T h'q−λtrh')I,

whose contraction with q is identically zero, so dot M'=0. Sign/phase conventions here use real Fourier symbols; restore factors of i for spatial differentiation. For q≠0 there are four independent first-class constraints on twelve phase-space dimensions. Choose q along z: M' fixes π'_{iz}=0, C' fixes h'xx+h'yy=0, vector and scalar gauge freedom remove h'_{iz} and π'xx+π'yy. The reduced Hamiltonian is exactly two canonical oscillator pairs with frequency sqrt(λ). No claim on special global k=0 gauge zero modes.

In original coordinates constraints can be written entirely polynomial, M=p_jπ_ij after nonsingular S multiplier and

 C=[(Gp)(Gp)^T−λG]:h.

Their brackets still vanish and dot C=p·M, dot M=0. The local potential is

 V=[λtr(G h G h)−2(Gp)^T h G h(Gp)+2((Gp)^T h(Gp))tr(Gh)−λ(tr(Gh))²]/2.

Kinetic Hamiltonian is rational in G^-1 hence exponentially local (from the earlier uniform positive metric inverse polynomial approximation). More importantly, eliminating π gives a finite-range Lagrangian DeWitt kinetic form for covariant shift-adjusted deformation v_h,

 L_kin=[tr(G v_h G v_h)−(tr(G v_h))²]/2.

The negative unconstrained trace coefficient is the familiar gauge/constraint sector; physical TT energy is positive. Stagger scalar fields at lattice vertices, vector ξ_i at x+e_i/2, offdiagonal h_ij at x+(e_i+e_j)/2 and diagonal h_ii at integer positions; centered differences between complementary staggered locations give the commuting i p_i symbols. Products in the polynomial constraints and potential are finite stencils after the corresponding staggered translations. In this local action p has a unique zero modulo Brillouin identifications. The same momentum-dependent G is already a supplied design, not selected here by matter.

A linear external-source continuity test follows: if dot M=p_j T_ij and constraints C=ρ, M=j, then source consistency requires dotρ=p·j and dotj=p·T in the corresponding Fourier phase and coupling conventions. Conserved angular kinetic stress provides the structure but its streaming metric must match the derivative and physical source normalization. This is exact free linear constraint closure, not nonlinear ADM H-H closure, full metric stress from a microscopic exchange Hamiltonian or a derivation of Newton's constant.

500 random momentum/matrix numerical checks: potential/constraint bracket maximum residual 3.53e-14, all-zone shared dispersion residual3.55e-15.

## 2. Independent kinematic necessity of a gauge quotient

At each direction n the two transverse traceless polarizations form a 2-space in the real five-dimensional spatial symmetric tracefree representation. For the three coordinate axes, the sum of TT orthogonal projectors has exact eigenvalues (1,1,1,3/2,3/2): offdiagonal xy,xz,yz appear once and the diagonal traceless plane receives the three equally spaced one-dimensional projectors. Thus their span is all STF5.

Suppose a continuous positive fixed-register stiffness K(k) has gapless TT polarizations at k→0 in these directions, with regular finite invertible kinetic metric. Then K(0) annihilates all five, not just two: positivity and zero energy imply K(0)h=0 individually. Even if TT is an output projection from a larger register, with nonzero limits spanning TT, the zero eigenspace projects onto all five and has dimension >=5. By continuity at least five bands approach zero. With a Lipschitz modulus L, TT energy <=ε at |k| along the three axes, the restriction to STF5 at origin has trace <=6(ε+L|k|), since sum P_TT>=I. Positivity and minmax give at least five low bands at any direction bounded by 6ε+7L|k| in the supplied stiffness normalization. This is a scoped kinematic obstruction to ungauged fixed positive tensor coordinates, not a theorem forbidding all emergent spin two. Gauge/constraint quotient or singular kinetic metric can evade it. It also makes an exact local continuous TT-only projector at origin impossible. The free ADM construction above supplies exactly such a quotient.

## 3. Positive-energy reciprocal radiation response: genuine infrared pole obstruction

Take one supplied coherent TT coordinate h with momentum π and wave speed c_g, and actual unit-sphere cross stress vector u_i=sqrt(15 w_i) v_ix v_iy (unit norm by the native angular 4-design). For axial k along z, it lies in the odd-x odd-y character sector, preserved exactly by streaming, orthogonal to the four conserved kinetic modes. The direct BGK acts there as γI. Introduce a reciprocal strain-to-stress and stress-to-force coupling:

 dot h=π,
 dotπ=−c_g² k²h−g u†r,
 dot r=g uπ−(γ+i k μ)r, μ=v_z.

With q=c_g k h for k≠0, energy (|q|²+|π|²+||r||²)/2 is positive, derivative −γ||r||². For γ=0 the generator is skew Hermitian, so this is a coherent linear one-particle comparator, not a supplied stochastic instantaneous bath. Coupling is prescribed; the tensor coordinate itself is supplied, not dynamically generated by radiation. In the actual GR problem analogous velocity-induced stress terms arise, but background expansion and constraint/contact responses cannot be neglected.

Eliminate r. Characteristic equation for coupled tensor is

 F(z,k)=z²+c_g²k²+g² z χ(z,k), χ=Σ u_i²/(z+γ+i k μ_i).

This is exact for the native sector. For γ>0, fixed g≠0, χ analytic near (0,0), F_z(0,0)=g²/γ>0. Implicit function and reflection symmetry yield unique near-origin field pole

 z=−γ c_g² k²/g²+O(k⁴).

It is diffusive, not a massless propagating tensor. At k=0 the other bright roots solve z²+γz+g²=0 and the dark bath relaxes. More healthy positive-energy bath species add g_a²/γ_a to F_z: nonderivative friction cannot be canceled by signs of real couplings. Taking density/coupling→0 before k→0, nonstationary backgrounds, or changing coupling law can evade; no general no-graviton theorem is claimed.

Collisionless γ=0: at k=0 Hamiltonian iA has bright eigenvalues ±g, π in their span, and a degenerate dark zero space including q. Let low acoustic band b|k|<=|ω|<=a|k| for fixed a>b>0. Perturbation norm δ<=max(c_g,1)|k|. For low-band projector P and either normalized bright eigenvector v±, spectral equation gives ||P v±||<=δ/(g−a|k|) when a|k|<g. Thus ||Pπ||²<=2δ²/(g−a|k|)². The field equation gives q amplitude c_g k/ω times π, so total canonical q residue on this acoustic band is bounded by

 2 c_g² δ²/[b²(g−a|k|)²] = O(k²).

Although soft bath modes exist, none carries finite canonical tensor residue on a nonzero-speed acoustic band in this limit. A static/dark q component is not the propagating pole sought.

## 4. Derivative-coupling escape trades infrared matching against the causal cone

Local derivative coupling gk (implement vector-index bath r_l via ∂_l π and reciprocal divergence force) yields F=z²+c_g²k²+g² k² z χ. For γ>0 its tensor roots are

 z±=±i c_g k−g²k²/(2γ)+O(k³),

restoring a massless propagating damped wave in the supplied model. But the principal characteristic matrix of the local first-order system, after phases, is real symmetric

 [[0,c_g,0],[c_g,0,g u^T],[0,g u,diag μ]].

Its eigenvalues are front velocities. On the active tensor stress support |μ|<1, Schur complement of I−matrix and reflection μ→−μ show both signs lie within unit matter cone iff

 c_g² + g² Σ u_i²/(1−μ_i) <= 1.

The continuum tensor measure is (15/16)(1−μ²)^2 dμ, giving susceptibility χ_front=5/4. Hence exact matched infrared velocity c_g=1 and common causal front1 are incompatible at any finite derivative coupling in this positive reciprocal model. Can choose smaller c_g to maintain front, but IR velocities differ; a derivative-only source also does not reproduce direct universal stress coupling to homogeneous metric strain.

Numerical at γ=.8, g=.5, c_g=1: all four shells reproduce nonderivative diffusive coefficient3.2 and derivative damping.15625. Radius63 at k=.001 acoustic q residue9.85e-6 collisionless, high frequency approaches .5. Front susceptibility on radius9/27/45/63 is 1.23916168,1.24344743,1.25025763,1.25000506. Radius63 front at c_g=1 is1.13555261; reducing c_g=.82915543 gives exact front1. This is a separate interacting propagation requirement beyond exact free Maxwell–Wilson–spin2 dispersion matching.

## 5. Conditional universal source consistency and full matter constraint gate

Energy conservation of the reciprocal model alone allows every species to have different real g_a: each reciprocal force cancels its own strain energy. Requiring one spin-two gauge source conserved through inter-species energy/momentum exchange is stronger. For a cross-label momentum exchange (a,p)+(b,q)↔(a,q)+(b,p), weighted source momentum changes by (g_a−g_b)(q−p). For native isotropic normalized shell and flux weight w_p w_q per unordered pair, the exact quadratic Ward defect per species edge is

 Σ_{p<q} w_p w_q |p−q|²/R² (g_a−g_b)²=(g_a−g_b)².

The equality follows from unit normalized speed and zero mean momentum. Explicit rational unordered-pair sums on radius9 and27, moment checks also radius45/63 give exactly1. With nonnegative activity edge strengths, total Ward defect is a graph Laplacian quadratic form. A single gauge-consistent source on a connected exchange graph forces equal g, and a small allowed defect bounds coupling variance by defect over graph spectral gap. Disconnected sectors or only energy reciprocity do not enforce universality. This is Ward consistency of a supplied source, not selection of the coupling value or full gravitational dynamics.

For continuum canonical massless phase space, let E(x,p)=sqrt(g^{ij}(x)p_i p_j), matter lapse generator H_m[N]=∫ f N E and shift generator D_m[ξ]=∫ f ξ·p. Vlasov Poisson bracket on linear functionals reduces to single-particle canonical bracket. Since terms with ∇E cancel exactly,

 {NE,ME}=E ∂_pE·(M∇N−N∇M)
          =p_j g^{ij}(M∂_iN−N∂_iM).

So matter H-H closes with the correct metric structure function, provided the canonical p-force exists. This includes spatially variable g; 1000 random curved-metric derivative checks residual2.13e-14. With dynamical metric, mixed brackets and metric shift generator must be supplied; this is a necessary exact matter-sector control, not a derivation of gravity Hamiltonian.

The fixed finite radiation sphere cannot realize that canonical force exactly. For flat g and arbitrary local lapse, canonical dot p=−E∇N generally changes p², so even continuous fixed radius is not invariant. More fundamentally a derivation D on the finite commutative velocity-function algebra vanishes: for each idempotent e_i, D(e_i)=D(e_i²)=2e_iD(e_i) implies D(e_i)=0. Thus there is no exact nontrivial infinitesimal momentum-direction/radial derivative obeying the Leibniz rule on a finite diagonal shell. A finite matrix canonical pair cannot bypass this uniformly because tr[X,P]=0 and ||[X,P]−iI||>=1 via trace. A continuum limit, enlarged noncommutative carrier or approximate low-energy bracket is necessary. This isolates why exact kinetic number/momentum conservation and even the causal tensor moment closure do not imply the nonlinear hypersurface deformation algebra.

## Replay

Standalone Python reconstructs native rational angular weights, four axial cross-stress self-consistent spectra, causal characteristic eigenvalues, 500 metric-matched ADM identities, exact Ward pair identity, 1000 Vlasov brackets and finite matrix trace controls. Executed successfully. The supplied free field, prescribed G, reciprocal stress coupling and flat static medium are model inputs. No full coupled Einstein dynamics, fundamental Newton constant, observed graviton or experimental TOE is claimed.
