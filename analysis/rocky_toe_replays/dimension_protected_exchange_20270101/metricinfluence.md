# Real-time metric stress influence, exact energy Ward and the induced-inertia sign obstruction

Builds on previous `causalaction.py` (causal in-in phase for a *linear* field source), the earlier tree signed kinetic phase, and parallel heat-exchange induced action. Here we use actual metric-dependent quadratic stress and lapse generators in a positive oscillator field, including static contact terms, retarded response and a spatial deformation test. Established background: [Campos–Verdaguer real-time semiclassical response](https://arxiv.org/abs/gr-qc/9307027); [D'Alessio–Polkovnikov emergent adiabatic mass](https://arxiv.org/abs/1309.6354). The induced-inertia positivity result is the standard spectral mass formula applied to the precise ADM sign requirement. It is not a no-go theorem for conventional covariantly renormalized semiclassical gravity.

## 1. Physical metric-dependent field comparator

Use 27 sites on a periodic 3x3x3 lattice, canonical q_x,p_x, minimally coupled massive scalar with mass²=.7, positive nearest-neighbor gradient energy (unit spacing and coupling). Supply local diagonal metric g_ii=exp(2s_i(x)), lapse N_x=exp(nu_x), shift zero. The actual positive canonical Hamiltonian has on-site kinetic coefficient N exp(-tr s), mass coefficient m² N exp(tr s), and link gradient coefficient (N_x+N_y)/2 exp[(tr s_x+tr s_y)/2-s_i(x)-s_i(y)]. For homogeneous general symmetric strain S all six components are allowed with g=exp(2S); the gradient coefficient matrix is exp(tr S I-2S), inserted between the actual forward differences. These are independently specified metric variations, not yet native tree dynamics or a full spatially varying non-diagonal metric.

Write H=R^T G R/2, R=(q,p), with exact symplectic commutator matrix Omega. The positive vacuum is determined by the ordinary spatial spectrum. Metric stress probes O=partial H/partial s and lapse probes O=partial H/partial nu are quadratic operators, not scalar coordinate sources. Each couples the vacuum only to the 378 two-phonon states (27 modes). Their amplitudes follow directly from the normal-mode expansion of R; no Fock cutoff is needed for linear response.

## 2. Exact finite energy Ward identity and retarded contact

At the background, the site lapse derivative is

    h_x = p_x²/2 + m²q_x²/2 + sum_neighbor (q_x-q_y)²/4.

The oriented energy flux J_xy=(q_x-q_y)(p_x+p_y)/2 is Hermitian because the two factors commute. Direct canonical algebra gives

    i[H,h_x] = -sum_y J_xy.

In quadratic matrix terms this is (Omega G)^T G_h + G_h Omega G = -G_divJ, exact entry by entry on this lattice. Summing h_x yields H exactly. At each vacuum-to-two-phonon transition of energy Delta, (div J)_n0 = -i Delta (h_x)_n0. All 27 x 378 identities pass to 2.7e-15.

Use the retarded response convention chi_AB(t)=-i theta(t)<[A(t),B(0)]> for a perturbation +source B. The energy Ward relation is

    d_t chi_hB + chi_divJ,B = -i delta(t)<[h,B]>.

1,188 finite-time derivative/divergence controls, probing each energy site with eleven actual strain/lapse profiles, pass to 1.1e-14. For the current-divergence probe at one site the contact is genuinely nonzero, -1.77406095084. We compute it independently from the canonical quadratic commutator and transition amplitudes; integrating the retarded Ward relation across the initial discontinuity reproduces it at four times to 2.9e-15. Dropping the contact would falsely violate energy conservation. A uniform lapse source merely rescales the background H and cannot excite its vacuum: its pair-transition norm is 4.9e-15. Actual constant-lapse evolution tests leave the covariance invariant.

## 3. Actual common metric histories and static seagull terms

For a constant common metric history deformation of amplitude eps lasting time t, the exact Gaussian covariance is

    C(t)=exp(Omega G(eps) t) C0 exp(Omega G(eps) t)^T.

The derivative of the normalized branch-difference phase with probe exp(i delta O) is <O> on this evolved common state at delta=0. Therefore central differences of the above covariance compute the real-time metric in-in first variation, without replacing stress by a scalar source. For each probe pair compare with the actual Kubo expression

    d_eps <O_a(t)> = 2 Im sum_n (O_a,n0)* O_b,n0 [1-exp(-i Delta_n t)]/(i Delta_n).

264 comparisons over lapse, six homogeneous strain directions, local shear/lapse, periodic strain and mixed profiles, three times and eight probes agree in actual Gaussian time evolution to 2.97e-7 at eps=1e-4. Symplectic preservation is checked. The derivative is exactly the in-in susceptibility; we do not claim a nonlinear full two-branch effective action from the linear probe.

For the static *metric* Hessian, one must include the actual second derivative of H (seagull/contact). The analytic formula is

    d² E0/ds² = <partial² H> - 2 sum_n |O_n0|²/Delta_n.

All eleven metric profiles match independent ground-state energy finite differences (largest error below 6e-7). Example homogeneous strain_00: contact 34.17748936, pair response -18.61231721, total 15.56517215; homogeneous lapse: contact 34.17748936 and vanishing transition response. Thus a stress-only correlator without its metric contact is not the full vacuum strain energy.

## 4. General induced-inertia sign gate

For any fixed positive-inner-product quantum Hilbert space, differentiable velocity-independent H(s), nondegenerate gapped ground, and self-adjoint O_a=partial_a H, the real symmetric even-frequency subgap retarded susceptibility has spectral form

    chi_ab(omega) = -2 sum_n Delta_n Re[(O_a,n0)* O_b,n0]/(Delta_n²-omega²).

For complex transition amplitudes a separate odd-frequency antisymmetric Berry response may occur. Expansion at low frequency gives chi(omega)=chi(0)-omega² M+..., with

    M_ab=2 sum_n Re[(O_a,n0)* O_b,n0]/Delta_n³.

For any real strain tangent u, u^T M u=2 sum_n |sum_a u_a O_a,n0|²/Delta_n³ >= 0. This is the usual vacuum adiabatic mass from virtual transitions. It is the induced *positive* kinetic inertia in the effective slow-parameter Lagrangian (with perturbing Hamiltonian +s O); static contact derivatives affect the potential, not the frequency² term. Uniform lapse multiplies H and supplies a null dynamical direction.

In the actual six-dimensional homogeneous spatial strain sector the inertia eigenvalues are approximately

    .03361585, .03361585, .08246345, .14280462, .14280462, 2.45959416.

On the unit volume tangent (s_00,s_11,s_22)=(1,1,1)/sqrt(3), inertia is +2.38615431; on the unit diagonal traceless shear it is +.12417138. The ADM combination at unit lapse for g=exp(2S), however, is tr(dot S²)-(tr dot S)²: -2 on volume and +1 on shear. No constant sign or scale turns the positive induced inertia into this indefinite gravitational kinetic metric. Low-frequency response is independently evaluated at four frequencies and converges to the spectral Gram matrix.

This sharply complements the earlier tree-history Weyl phase, which can have both signs because it compares *different orderings* rather than deriving ordinary adiabatic inertial response from a positive passive vacuum. A positive-metric fixed finite carrier Hamiltonian with velocity-independent geometric controls cannot acquire the missing negative conformal direction from this virtual-transition mass alone. This does not conflict with conventional induced gravity: covariant constraints may remove the gauge conformal component; regulator-dependent bare or counterterm metric derivative terms, explicit metric velocity dependence, different geometric state spaces or gapless limits need not satisfy the fixed-Hilbert vacuum mass assumptions. A true microscopic theory must derive these ingredients or an equivalent mechanism. The positive spectral result also does not deny the well-known Einstein term in the Euclidean heat expansion; equating it to the above causal passive inertia without further assumptions is precisely the issue.

## 5. Spatial deformation is not closed merely because energy continuity is exact

On a 1D slice of the same discrete canonical architecture, take a candidate field diffeomorphism generator p^T B q with B=diag(v)D_centered, giving delta q=Bq, delta p=-B^T p. Compare the simultaneous supplied metric Lie tangent s=D_centered v. The kinetic field variation is -B-B^T, and metric variation is -diag(s); their sum is not zero. In fact its off-diagonal components are proportional to v_x-v_y, while the metric kinetic perturbation is diagonal. This is an explicit failure of exact spatial gauge Ward invariance for the chosen finite field stencil, not a proof against every discrete gravitational scheme.

Use v=sin x at fixed period 2pi, with n=9,17,33,65,129 and the same nearest-neighbor metric gradient law. Full kinetic operator mismatch norms rise from 1.4922 to 1.9654 (no uniform cutoff-level restoration). Yet on fixed smooth Fourier modes -2..2 the projected kinetic mismatch drops from .430818 to .002371, and potential mismatch from 1.330428 to .097399. Thus low-momentum recovery is distinct from exact finite deformation closure. The obstruction concerns this centered field generator and local diagonal metric tangent; a different gauge representation or perfect-action nonlocal completion could avoid it.

## Scope and replay

Run OPENBLAS_NUM_THREADS=1 python metricinfluence.py. The finite positive harmonic field supplies exact energy continuity, actual causal stress/lapse responses and contact terms, but not the whole diffeomorphism algebra or the indefinite ADM kinetic term. A native metric-dependent signed tree carrier, actual dynamical shift, first-class constraints, velocity/counterterm sector and Newton/cosmological normalization remain open. Results contain replayed matrices and numerical residuals rather than a claim of completed Einstein gravity.
