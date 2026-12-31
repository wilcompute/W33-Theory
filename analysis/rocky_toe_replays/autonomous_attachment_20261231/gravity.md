# Mixed radiation and TT gravitational momentum: a scalar clock ambiguity repaired by oriented shear

The previous vacuum maximal constraint pass recovered the conformal factor and the squared TT source from the lapse alone, but could not distinguish A from −A. Add physically independent positive radiation density and its known stress equation of state. A stronger ambiguity appears: *different metric, energy and tensor source can have exactly the same lapse*. However recording the oriented normal shear as well as the lapse gives a nonlinear injectivity theorem for the complete mixed initial data under the stated ansatz.

Use conformally flat maximal initial data γ=ψ⁴δ, tr K=0, K^ij=ψ^-10 A^ij, A spatial transverse-tracefree. Choose radiation at rest relative to the unit normal, j_i=0 and spatial stress trace S_m=ρ (pressure ρ/3). This is legitimate perfect-fluid initial data (no hydrostatic equilibrium or evolution is claimed). TT solves the momentum constraint. Let w=αψ and T=A:A/8, R=2πρψ⁸. With G=c=1, the coupled constraints and supplied maximal slicing read

 −Δψ = T ψ^-7 + R ψ^-3 = u_T+u_R,
 Δw = w (7T ψ^-8 +3R ψ^-4).

Those follow from the vacuum TT terms and the matter trace in the conformal lapse equation [Pfeiffer–York / conformal thin sandwich](https://arxiv.org/abs/gr-qc/9810051), [explicit radiation-independent matter trace formula](https://arxiv.org/abs/gr-qc/0210052). Here R is conformally scaled radiation data; in inverse formulas physical ρ is recovered, not prescribed. Boundary ψ=w=1 on the finite domain (or asymptotic flat limit under decay). No fluid evolution is used.

## If both metric and clock known, exact separation of sources
Define u=−Δψ, v=Δw/α. Then u=u_T+u_R, v=7u_T+3u_R, so u_T=(v−3u)/4 and u_R=(7u−v)/4. Positive sources require 3u≤v≤7u pointwise. The two different conformal response weights give a genuine consistency condition, not a scalar weighted-sum fit.

But α alone cannot distinguish matter and TT strengths. Let L denote positive Dirichlet Laplacian interior stencil, b=L1; use pointwise multiplication for diagonal operations. With fixed observed α, eliminate radiation to obtain
 (L diag α+3diag α L)ψ +4α T ψ^-7=(1+3α)b.
 For a given TT field A (hence T), solve this nonlinear equation, then recover radiation from u_R=Lψ−b−Tψ^-7. Near weak-source data the derivative of this inverse is invertible by continuity from α=1,T=0, where it is 4L. On a finite domain a strictly positive radiation floor survives sufficiently small smooth TT amplitude variation. Thus the inverse function theorem yields families of physically positive mixed sources with fixed lapse, rather than merely the sign ambiguity of vacuum. For stronger data our numerical controls solve this equation and independently re-solve the lapse; no global existence/uniqueness for prescribed TT is claimed.

## Oriented shear restores injectivity without independently measuring metric scale

Define physical mixed-index normal shear
 B^i_j = −K^i_j = (1/(2α)) γ^ik (∂_t−L_β) γ_kj = −ψ^-6 A^i_j .
 It is a signed tensor, as opposed to an unsigned stress norm or clock count. In the numerical convention code uses Q=−B=ψ^-6 A; the sign is immaterial for recovering ψ but essential for recovering A. Such a record requires a time-oriented metric velocity with known shift and calibrated local reading; it is not extracted from a single static scalar image. Full normal coordinate field is supplied; this formula connects to earlier oriented canonical momentum/record discussions without asserting that quantum memory naturally provides it.

Then T ψ^-7=(B:B) ψ^5/8; the lapse inverse becomes
 M ψ + d ψ^5 = r,
 M=L diag α+3diag α L, d=α(B:B)/2≥0, r=(1+3α)b.

This equation has **at most one positive solution for any realized pair (α,B)**. If p,q both solve, subtract: [M+diag(d c)](p−q)=0, c=(p^5−q^5)/(p−q)=Σ_{j=0}^4 p^(4−j) q^j ≥p⁴. This matrix has nonpositive off-diagonals and maps the strictly positive vector p to r+d p(c−p⁴)≥r ≥0, with strict positivity on boundary-adjacent nodes. It is irreducible, so positive column scaling by p produces weak diagonal dominance with a strict row. It is nonsingular; hence p=q. This is an exact **nonlinear discrete uniqueness theorem**, not a linearized phase fit. The continuum version uses the same positive-solution quotient maximum principle with Dirichlet data in the corresponding drift elliptic operator. Recover A=−ψ⁶B, recover ρ from the scalar constraint, and verify TT and nonnegative radiation as consistency conditions. Both scalar and directional initial-data parts are determined without a separate metric-scale input. This only applies within the chosen conformal/maximal/rest-frame ansatz and prescribed boundary conditions; no pure lapse suffices without the oriented record.

## Actual three-dimensional mixed-data numerical test

Same two anisotropic displaced TT packets as earlier, exact Fourier projector gives relative spectral momentum divergence <1.65e−16. On the finite Dirichlet box [-5,5]³ with a positive radiation floor, solve the genuinely nonlinear mixed Hamiltonian and lapse equations. The periodic TT seed is restricted to this box, so it is a mixed spectral/FD initial constraint comparator, not a complete discrete Einstein evolution. At n31, minimum lapse .73417534; from α and metric, scalar two-source separation residual 1.35e−11. Starting ψ=1, solve the **lapse and oriented shear inverse only**: reconstructed ψ error 1.095e−12, signed TT relative error 2.29e−12, radiation relative error 1.044e−10. A→−A leaves all clocks and metric exactly invariant and reverses B; its tensor observability is not just scalar stress discrimination.

Then vary the TT amplitude by factors .99,1,1.01 while holding target lapse fixed. All reconstructed radiation densities stay strictly positive (> .0004416); actual re-solved lapse differences <3.3e−12. Yet max metric changes .00058675/.00059632 and outward mass fluxes .607306424,.605402916,.603471735 respectively differ. Thus lapse alone fails to recover even the mass flux when positive mixed matter is allowed. The n21 test corroborates. Mass flux is the finite-domain conformal flux, not asymptotic ADM. The inversion does not infer microscopic fractional sources or quantum emission effects; it shows which additional signed tensor channel a gravity reconstruction would have to provide.

Replay OPENBLAS_NUM_THREADS=1 python gravity.py. Previous vacuum TT inverse read and extended. No derived W33 interaction, Lorentzian matter evolution, independent ADM closure, or quantum measurement protocol has been claimed.
