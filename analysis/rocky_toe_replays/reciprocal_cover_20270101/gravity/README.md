# Dynamical embeddings, exact canonical transport and nonlinear gravity action closure

Three independent replay modules extend the prior `vacuum_selection_20270101/gravity` Gowdy calculations. This is a **finite number of continuous canonical records**, not a finite-dimensional qudit Hilbert space, and a supplied symmetry-reduced continuum Einstein solution family, not arbitrary microscopic four-dimensional gravity. The central constructive result is a first-class finite embedding connection derived from actual slice readout, and its nonlinear unpolarized Einstein endpoint-action extension.

Replay with NumPy and SciPy:

```
OPENBLAS_NUM_THREADS=1 python moving.py
OPENBLAS_NUM_THREADS=1 python endpoint.py
OPENBLAS_NUM_THREADS=1 python normal.py
```

Each writes its correspondingly named JSON. The latter two import field evaluation from moving.py. All three passed.

## 1. Distinguish genuine advance from our earlier moving-flat-slice comparators

Repository searches on refoliation, Gowdy, moving canonical and hypersurface deformation locate the prior native metric controls Pass11995 (positive weighted metric chart), Pass11992 (genuine Gowdy benchmark), `analysis/2026-12-06_fcc_mixed_bracket_moving_scalar.md` (flat-cylinder finite scalar physical modes plus unconstrained smooth gauge embeddings), `analysis/2026-12-02h_gravity_clock_source_modules_matter_deformation.md` (finite embedding-only deformed structure functions), and the immediately preceding Life 0.202 Gowdy packet (exact finite-mode solution covariance plus fixed-band bracket failures). The moving-flat-slice comparator already shows that canonical closure and microcausality are different; we extend it to actual finite Fourier–Bessel Einstein seeds, derive a nontrivial finite-dimensional *moving projected canonical frame and correction to stress-only brackets*, verify its complete endpoint action on nonlinear unpolarized metrics, and separate weak physical-metric HDA from unrestricted finite gauge algebra. The latest parallel Pass13201 (e5ecb0b) concerns flavor, charm-neutrino correlation, excluded V_tb branch, and blank-ring recurrence; it is complementary rather than evidence of finite gravity. We read its report but did not rerun its matter simulations.

Established parametrized-field background: [Torre, covariant phase space](https://arxiv.org/abs/hep-th/9204055), [Torre, observables for polarized Gowdy](https://arxiv.org/abs/gr-qc/0508008), [Laddha and Varadarajan, Dirac quantization of parametrized field theory](https://arxiv.org/abs/gr-qc/0607068). The continuum construction is known; the new work is the projection repair, explicit finite embedding compensation, nonlinear endpoint certificates and sharper locality boundary.

## 2. An exact moving canonical frame of fixed physical dimension

Use the actual polarized Gowdy wave equation from the previous packet,

    P_tt + P_t/t - P_xx = 0,

with M Fourier–Bessel modes on either side of zero, canonical q,p at t=1, and d=2M+1 real canonical pairs. Put z=(q,p), J=[[0,I],[-I,0]], {z,z^T}=J. Allow a spacelike periodic curve X(s),T(s), T>0 and X'>|T'|. Its canonical data are

    phi=P(T,X), pi=T[X' P_t + T' P_x].

The evaluated fields define matrices Q_e and Pi_e such that phi=Q_e z, pi=Pi_e z for embedding e. Keep four independent Fourier shape amplitudes (two for T, two for X); more any finite shapes are allowed locally. On every curve the full continuum symplectic flux is J:

    integral(Q_e^T Pi_e - Pi_e^T Q_e)=J.

The naive d-mode projection of both readouts onto reference Fourier labels is a square matrix B_e. It is generally *not* symplectic, because the projected and discarded parts share flux. The fix is not to pretend those projected local fields are independent canonical observables. Instead construct

    K=J^{-1} B_e^T J B_e,
    R=principal_sqrt(K),
    S=B_e R^{-1}.

Near the reference slice B=I, the real principal square root is analytic and invertible. K is J-self-adjoint, K^T J=J K. Since R is an analytic function of K, R^T J=J R, and

    S^T J S=R^{-T} J K R^{-1}=J.

So w=S(e)z are exact canonical moving record coordinates. This is a constructive local chart: the root need not extend over arbitrary embeddings with singular projected B. The exact physical readout is Q_e S^{-1}w, Pi_e S^{-1}w, not w alone. No physical canonical pairs are added or discarded.

The connection A_a=(partial_a S)S^{-1} is in the symplectic Lie algebra. Its Hamiltonian h_a=-(1/2) w^T J A_a w is real quadratic, with {w,h_a}=A_a w. Add embedding pairs e_a,eta_a and constraints

    C_a=eta_a+h_a.

Then {e_b,C_a}=delta_ab and {w,C_a}=A_a w, hence {z=S^{-1}w,C_a}=0. The Maurer–Cartan identity in the right logarithmic frame is

    partial_a A_b-partial_b A_a=[A_a,A_b].

The Hessian of each constraint bracket is

    -partial_a H_b+partial_b H_a+H_a J H_b-H_b J H_a = 0,
    H_a=-J A_a.

Consequently {C_a,C_b}=0 **strongly**, including off the constraint surface. There are 2d+8 real phase dimensions with four independent first-class constraints and four gauge directions, leaving 2d physical dimensions before the global Gowdy momentum quotient and separate scale zero modes. In particular this is not the matrix-local overgauge that removes all matter. The global periodic metric constraint G=integral p P_x is quadratic in z, remains unchanged by every embedding flow and commutes strongly with C_a. A generic nonzero-mode global momentum quotient removes one further pair.

At the reference slice, for variation T->1+epsilon N,

    delta(phi)=N pi, delta(pi)=partial_x(N P_x).

For variation X->x+epsilon V,

    delta(phi)=V P_x, delta(pi)=partial_x(V pi).

These projected derivatives preserve J at first order, so partial S=partial B at the reference slice. The actual connection there reproduces the previous physical projected lapse and shift Hamiltonians H[N]=1/2 integral N(pi^2+P_x^2), D[V]=integral V pi P_x. Their **stress-only** finite brackets fail, but the embedding derivatives of the same Hamiltonians cancel the failure exactly. In this chart the mechanism is a connection rather than an extra guessed potential.

Analytic first and second derivatives in moving.py use the Gowdy equation and actual Bessel modes. For example R_i and R_ij are determined by Sylvester equations

    R R_i + R_i R = K_i,
    R R_ij + R_ij R = K_ij-R_i R_j-R_j R_i.

This independently evaluates the first-class matrices; direct finite-difference checks of the connection derivatives do not use those second jets. Across 12 charts (M=1,2,4,7), 72 pair brackets:

| diagnostic | maximum |
|---|---:|
| complete integrated flux defect | 2.66e-15 |
| raw projected symplectic defect | 0.0296869 |
| corrected symplectic defect | 3.77e-15 |
| reference stress-generator matrix error | 3.02e-14 |
| stress-only bracket matrix | 144.4155 |
| embedding-corrected first-class matrix defect | 2.84e-14 |
| global momentum constraint bracket | 1.85e-13 |
| independent finite-difference jet comparator | 1.46e-10 |
| closed embedding rectangle residual | 1.11e-15 |
| frozen-generator rectangle defect | 2.68618e-4 |
| actual readout reconstruction residual | 5.55e-17 |

Exact finite transport from a to b is S(b)S(a)^-1, so every closed rectangle in the chart has identity holonomy. Freezing the generator at the first embedding generally produces false holonomy; the finite bracket therefore cannot be read off from the fixed-frame operators alone.

The quadratic constraints also have an exact Weyl-ordered differential-operator representation on continuous oscillator modes with embedding variables eta_a=-i d/de_a. For ordinary CCR, the commutator of Weyl-ordered quadratic polynomials equals i times their Poisson bracket exactly (all higher Moyal derivatives vanish), and the embedding derivative cancels it. Locally the metaplectic lift of S defines path-independent quantum transport on a simply connected branch. This statement is algebraic, not a physical gate compilation, global quantum measure, or finite-dimensional Hilbert truncation; exact canonical CCR do not exist in finite-dimensional matrices.

## 3. Exact endpoint action including moving lapse and shift

The preceding construction can be tied directly to the Gowdy wave action rather than treated only as a change of canonical coordinates. Use L=t(P_t^2-P_x^2)/2 and integrate between the reference circle and the actual spacelike embedding. The on-shell action is an endpoint functional because

    2L=partial_t(t P P_t)-partial_x(t P P_x).

Thus

    S_Sigma=(1/2) integral [phi pi - q p]_Sigma/reference.

For boundary displacement deltaT,deltaX, the on-shell one-form is

    Theta_Sigma = integral [pi delta phi + Pi_T delta T + Pi_X delta X],
    Pi_T=X' L-pi P_t,
    Pi_X=-T' L-pi P_x.

The two last terms are the correct embedding energy-momenta from variation of the spacetime area. At fixed physical seed their contribution combines with delta phi=P_t delta T+P_x delta X to give L(X' deltaT-T' deltaX). On actual solution-space data,

    Theta_Sigma-Theta_ref=d S_Sigma.

Hence the full pulled-back presymplectic form has null gauge directions along embeddings, with physical symplectic data intact. This identity does not require a finite projection on the tilted physical readouts. The endpoint.py replay integrates the actual pulled-back Lagrangian along a continuous path of embeddings and checks the seed and embedding derivatives independently.

## 4. Nonlinear Ernst map preserves arbitrary-slice symplectic flux and changes action only by an exact endpoint term

Take the previous polarized finite seed p, with vanishing homogeneous momentum and global spatial momentum for periodic metrics. A hyperbolic-target isometry gives

    P'=p+log(c^2+exp(-2p)), Q'=c/(c^2+exp(-2p)), c!=0.

It preserves dP^2+e^(2P)dQ^2 and the action. The previous exact Gowdy-to-Ernst transformation [Rendall and Weaver](https://arxiv.org/abs/gr-qc/0305029) is then

    Ptilde=-P'-log t,
    Qtilde_t=-t e^(2P') Q'_x,
    Qtilde_x=-t e^(2P') Q'_t.

Because e^(2P') dQ'=2c dp, the second field is reconstructed from the same finite seed as before. Periodicity requires zero integrated Q' momentum, here equivalent to the homogeneous seed momentum being zero. Fix the zero integration constant as a supplied datum. On *any* spacelike curve the momenta for the two-field Gowdy action are

    Pi_P=T(X'P'_t+T'P'_x),
    Pi_Q=T e^(2P')(X'Q'_t+T'Q'_x),

and the transformed identities are

    Ptilde=-P'-log T, Pi_Ptilde=-Pi_P-X',
    Qtilde_s=-Pi_Q, Pi_Qtilde=-Q'_s.

Their fixed-embedding canonical one-forms differ by

    Theta_tilde - Theta' = delta integral(X'P'-Q'Pi_Q).

The Q part follows by periodic integration by parts, since integral(-Q'_s delta Qtilde)=integral(Q' delta Qtilde_s)=-integral(Q' delta Pi_Q). In particular the full nonlinearly reconstructed two-field kinetic symplectic flux equals the original seed flux, even on tilted curves. This is not a numerical claim that both nonlinear polarizations are arbitrary independent initial data: the second polarization is a constrained dual readout of the finite seed.

The action result is stronger. For the two-field density L'=(t/2)[P'_t^2-P'_x^2+e^(2P')(Q'_t^2-Q'_x^2)], the dual Q contribution reverses sign, and

    Ltilde-L' = P'_t + 1/(2t) - t e^(2P')(Q'_t^2-Q'_x^2)
               = partial_t[P'+(1/2)log t-Q' pi_Q]
                 + partial_x[Q' t e^(2P') Q'_x].

The last equality uses the actual Q' Euler equation. Therefore the full moving-boundary action difference is

    Stilde-S' = F_Sigma-F_ref,
    F_Sigma=integral[X'(P'+(1/2)log T)-Q'Pi_Q].

Since this holds for all seed variations and embeddings, it supplies the corresponding moving endpoint canonical transformation, not only an equal-areal-time check. endpoint.py integrates the actual nonlinear transformed density over a moving-domain homotopy, compares this endpoint expression, and verifies the nonlinear momenta independently using field derivatives. In 16 configurations (four Fourier cutoffs, two isometry parameters, two nontrivial embeddings):

| diagnostic | maximum |
|---|---:|
| nonlinear target-rank witness abs(Ptilde_t Qtilde_x-Ptilde_x Qtilde_t) | 1.22745 |
| polarized actual action versus endpoint | 6.29e-18 |
| nonlinear actual action versus endpoint shift | 1.02e-16 |
| nonlinear active seed symplectic-flux defect | 1.78e-15 |
| nonlinear fixed-embedding one-form defect | 1.14e-15 |
| nonlinear moving-embedding variation defect (FD) | 9.07e-13 |
| dual momentum and spatial-gradient identities | 6.67e-16 |

We preserve the full nonlinear metric reconstruction from the preceding verified Ricci-flat solution family. The active seed flux checks drop the fixed zero-mode pair and require vanishing global momentum for an actual periodic metric. No arbitrary two-polarization initial data, gravitational matter source law, or microscopic action selection is assumed established.

## 5. Full smooth gauge embedding algebra with the actual dynamical metric as structure function

Independently of finite embedding charts, permit unrestricted smooth gauge functions E=(T(s),X(s)). The nonlinear two-Killing base metric gamma=e^(2sigma) diag(-1,1) comes from the prior exact Ernst metric, so on the curve define

    ell^2=e^(2sigma)(X'^2-T'^2),
    n=e^(-sigma)(X',T')/sqrt(X'^2-T'^2).

In canonical solution coordinates, the embedding momentum densities C_A=eta_A vanish and the physical seed z is invariant. Define H[N]=integral N n^A C_A and D[V]=integral V E'^A C_A. For fixed z the normal variation, including the metric variation along the embedded curve, is

    delta_N n^A + Gamma^A_BC (N n^B)n^C = N' E'^A/ell^2.

The connection terms cancel in the antisymmetrized variation. Under tangential variation delta_V E=V E' one has delta_V n=V n'. Consequently their momentum-map Poisson brackets (in the embedding sector) give the standard deformation functions

    {H[N],H[M]}_emb = D[(N M'-M N')/ell^2],
    {D[V],H[N]}_emb = H[V N'],
    {D[V],D[W]}_emb = D[V W'-W V'].

These identities hold on any smooth spacelike embedding for each fixed metric in the solution family, including inhomogeneous nonlinear metrics. When the actual metric depends on physical canonical seed coordinates, the full H-H bracket has one additional term, quadratic in the embedding constraints: it is {H[N],H[M]}_seed at fixed E,C. Thus closure is first class, with the standard HDA **up to quadratic constraints**, not a strong equality to the ADM expression off-shell. This is a genuine distinction from replacing dynamical gravity with a fixed background normal. The extra term does not remove physical modes or alter the constraint-surface gauge flow, but the native canonical off-shell Einstein constraint algebra has not thereby been reproduced.

normal.py uses an actual normalized standing Bessel mode, its nonlinear quadratic gravitational lambda reconstructed by Gaussian integration, and the same unpolarized Ernst map, with sigma=(lambda+2P')/4. It independently differentiates n as the embedding varies, includes the physical-metric response, and evaluates the normal-normal, tangent-tangent and mixed brackets for twelve metric/embedding controls. Maximum residuals: 1.04e-13,1.50e-13,4.50e-13, respectively; the metric structure function differs from one by up to .750297. Off the constraint surface, the seed bracket term reaches 2.41288e-4 for supplied momenta; reducing them by 1/2 and 1/4 reduces this discrepancy by exactly 1/4 and 1/16, respectively, as the quadratic formula requires.

Importantly, the normal vector field for Fourier-polynomial embedding/lapse records need not belong to those same records. With shapes of degree at most 2 and lapse degree at most 3, the proposed normal flow has rms Fourier amplitude above degree 3 as high as .0077816. The unrestricted smooth embedding proof therefore cannot be silently reclassified as an exact *fixed finite Fourier embedding* HDA. The four-coordinate chart in section 2 closes its four supplied embedding-coordinate deformations, not arbitrary normal fields. This is precisely where extra gauge detail is needed, even while the physical seed remains finite.

## 6. General smooth finite-readout locality obstruction independent of Fourier and gravity gauge

A moving canonical frame preserves the exact original symplectic readout, so cannot improve its intrinsic spacelike commutator. In moving.py the corrected coordinates still produce same-slice spacelike field brackets up to .267948, invariant under the chart change to numerical precision.

More generally, let any finite-dimensional smooth symplectic phase space give a field observable Phi(t,x;z) which is sufficiently smooth in spacetime and z. Its Poisson kernel at a fixed z is smooth as a function of spacetime arguments. Suppose exact microcausality holds for all spacelike pairs. For distinct spatial positions x!=y at equal time, varying the second time s in a small open neighborhood still gives a spacelike pair. Thus differentiating {Phi(t,x),Phi(s,y)}=0 at s=t gives

    {Phi(t,x), partial_t Phi(t,y)}=0        for x != y.

Continuity extends this to x=y. Therefore **the entire equal-time field-velocity bracket is zero**. In particular it cannot equal the nonzero canonical Gowdy kernel (Pi=t partial_t Phi on a reference slice), and no finite *smooth* local classical canonical field readout of this type can be exactly microcausal. The proof does not require Fourier analyticity, linearity or a specific regulator. If the kernel is jointly real analytic on a connected two-point spacetime domain, its vanishing on a nonempty open spacelike region in fact forces vanishing at timelike separations too. Also, a finite-dimensional kernel has finite rank at a fixed state, so cannot implement the continuum delta-function canonical bracket between all test functions.

This is not a general no-go for finite discrete lattice events, coarse-grained observables, gravitationally dressed nonlocal physical observables, or non-smooth readouts. In particular the known nonlocality of gravitationally dressed operators motivates relaxing exact pointwise local commutation in a relational model; see [Donnelly and Giddings](https://arxiv.org/abs/1607.01025), [diffeomorphism-invariant nonlocal algebra](https://arxiv.org/abs/1507.07921). Our theorem is about smooth finite-dimensional readouts with nonzero continuous local field-velocity symplectic response. It neither establishes an operational violation of relativistic signalling by the real physical vacuum nor licenses one. A realistic theory must derive coarse-grained causal observables and a controlled continuum limit.

## 7. Concrete next targets and boundaries

* The finite moving frame shows how a geometric record change can generate a compensating energy/momentum term from a genuine physical solution, rather than adding a correction to a frozen bracket. Derive this transport from microscopic exchange history directly, ideally by identifying an exact discrete endpoint action.
* The nonlinear target transformation is a symplectic and action-boundary equivalence on arbitrary embeddings, not merely a solution identity. Test whether the native topological duality can act as a comparable canonical information duality on physical spacetime records.
* The exact normal algebra with a dynamical metric is weakly first class but contains explicit off-shell quadratic seed contributions. A successful intrinsic gravity model must obtain the appropriate strong constraint representation and physical matter coupling, not merely reparametrize an already-solved family.
* Finite smooth physical data and arbitrary smooth gauge clocks are logically distinct. Exact finite gauge-coordinate closure does not establish arbitrary local refoliation. Find coarse causal record operations with locally measurable, gauge-dressed output and controlled physical locality without claiming a false smooth finite rank delta kernel.

No arbitrary 3D nonlinear finite gravitational constraint closure, derived Newton constant, microscopic graviton interaction, finite qudit quantum gravity, or complete TOE is claimed.
