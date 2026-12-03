# Can a second physical species compensate recoil?

Consider two healthy positive-mass displacements u_a, mass normalized by x_a=√rho_a u_a. The common-translation unit direction is e_a=√rho_a/√rho_tot, and physical mass density at linear order is δrho=−ik√rho_tot e·x. A translation-invariant local restoring operator has K_loc(0)e=0. Mean-subtracted Newtonian feedback subtracts J ee^T, J=4πG rho_tot; the Rayleigh quotient along e tends to −J. Relative binding and positive compressibility do not remove it.

A massless repulsive Maxwell mediator coupled to charges σ_a gives a positive static rank-one term proportional to qq^T with q_a=σ_a/√rho_a. For a neutral mixture, q·e=0, so this term is invisible to the unstable common direction. Massive exchange contributes vanishing static stiffness along e as k→0. Removing the common density overlap by definition also removes its leading longitudinal momentum-density response, by linear continuity. In particular a cancellation in an auxiliary observable is not a repair of the driven physical Ward identity.

## Nonneutral positive control and extra poles

For equal charge-to-mass ratios q∥e, unscreened repulsion can tune away Newton feedback in the longitudinal static Hessian of a *mean-subtracted* control. The collective quartic pole remains in the dynamical density susceptibility rho_tot k²/[κ k⁴−(ω+i0)²]. Same-sign charges do not themselves make a neutral stationary background. The balance is inspired by exact charged-dust equilibria, not a homogeneous covariant solution or a derived equivalence principle. See [Majumdar 1947](https://doi.org/10.1103/PhysRev.72.390) and [Bonnor 1998](https://doi.org/10.1103/PhysRevD.58.044001).

Retaining a dynamical transverse photon with speed c_A adds derivative mixing √P A X_dot. Per transverse block write w=ω², s∼κ_T k⁴ for the material branch and t=c_A²k² for the bare Maxwell branch. The determinant (w−s)(w−t)−Pw has two positive roots w_-<min(s,t)≤max(s,t)<w_+ for k>0. At low k the upper tends to P>0 and the lower behaves as st/P∝k⁶. The lower pole has **nonzero** photon overlap at every nonzero k, Z_-=(s−w_-)/(w_+−w_-), even though Z_-∼κ_T k⁴/P vanishes toward zero momentum. The active electromagnetic force must be included in any full material+field Ward calculation. Static longitudinal balance is not a claim about that full Ward identity.

If the aligned repulsion is Yukawa screened by a mediator of mass μ and tuned to match bare gravity, static longitudinal stiffness is κk⁴−J μ²/(k²+μ²). The unstable region is nonempty for every μ>0; k_J obeys k_J⁴(k_J²+μ²)=J μ²/κ and scales as (J/κ)^(1/6) μ^(1/3) for μ→0. This only uses the static Hessian, not a dynamical Proca spectrum.

Replay: `python compensating_recoil.py` verifies 324 integer neutral projections and 405 signed determinant brackets. Its rational witness gives ω²=1/16 and 4, with photon weights 1/21 and 20/21.
