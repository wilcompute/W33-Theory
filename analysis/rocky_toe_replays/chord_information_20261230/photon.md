# Full compact finite-mass dielectric: exact spectral Ward identity and twist curvature criterion

Baseline b5620eade, preserving the parallel chord_exchange_20261230 sphere flow, polar volumes and disturbed-cell birth tests; none concerns compact electromagnetic transfer. This extends physical_discriminators_20261230/photon_heavy.md beyond a thermodynamic growing-mass limit. It is an exact operator and thermodynamic susceptibility control at FIXED positive finite oscillator gap and coupling, on the unrestricted compact neutral rotor model; it does not prove existence of the interacting Coulomb pole.

## 1. Exact full-frequency magnetic and electric Ward identity

Finite oriented complex with vertex-edge incidence D and plaquette curl C, DC^T=0. H = ||E-gX||²/(2 eps)+K sum_p(1-cos(CA)_p)+ (||p||²+Omega²||X||²)/2. The gauge field is compact, E integer, Gauss D E=0 (all allowed harmonic sectors); neutral X,p are real canonical on links. No monopoles or winding sectors projected out. eps,K,Omega>0, g real.

Take real normalized singular vectors f,b satisfying C f=sqrt(lambda)b, C^T b=sqrt(lambda)f for lambda>0; hence Df=0. Real cosine/sine Fourier mode pairs suffice on periodic lattices. Set e=f·E and magnetic observable m=b·sin(CA), cbar=sum_p b_p² <cos(CA)_p> in the stationary vacuum. Because the matter electric term commutes with E,

    [H,e]=i K sqrt(lambda) m,
    [e,[H,e]]=K lambda sum_p b_p² cos(CA)_p.

For energy differences Delta_n>0, write w_e=|<n|e|0>|², w_m=|<n|m|0>|² (degenerate zero transitions of m vanish). Then Delta_n² w_e=K² lambda w_m and 2 sum Delta_n w_e=K lambda cbar. In the vacuum, define continuous-time Euclidean spectral transform S_O(i nu)=2 sum Delta_n w_O/(Delta_n²+nu²), connected. Therefore

    S_m(0)=cbar/K,
    S_m(i nu)=cbar/K - nu² chi_e(i nu)/(K² lambda),
    chi_e=S_e.

This exact identity is not a Gaussian small-angle replacement of sine by CA; it follows from the compact commutator, including oscillator backreaction. In particular the magnetic static susceptibility fixes cbar, and its normalized frequency deficit obeys delta_m=nu² chi_e(i nu)/(K lambda cbar). It gives independent electric and magnetic measurements a shared, no-fit Ward consistency check. If cbar>0, the magnetic static susceptibility probability is dmu_m=(2w_m/Delta)/S_m(0); equivalently the normalized first-moment electric spectral measure. For any threshold M, its weight at Delta<M is at least max(0, [delta_m - nu²/(M²+nu²)]/[1-nu²/(M²+nu²)]). In particular if nonzero momenta approach zero with lambda~|k|², nu=s sqrt(lambda), and chi_e(i nu) has a positive lower limit while cbar remains bounded above and positive, then a positive fraction of static magnetic susceptibility lies at energy O(sqrt(lambda)). This establishes a *visible soft branch* given a single finite-mass infrared electric-susceptibility lower bound, not a sharp pole. Apply the previous three-frequency positive-measure Jensen criterion (here continuous x=nu², a=Delta²) for sharpness. For an existing gap m0 independent of volume, this criterion instead implies delta_m=O(lambda) and chi_e(0)<=K cbar lambda/m0². A finite-volume gap at one momentum does not settle this limit.

The exact oscillator equations give another Ward relation. Put Omega_L²=Omega²+g²/eps and x=f·X. From Heisenberg `xddot=-Omega_L² x+(g/eps)e`, for every transition

    (Omega_L²-Delta_n²) <n|x|0>=(g/eps)<n|e|0>.

Thus below Omega_L the physical field E_phys=(e-g x)/eps has transition amplitude equal to electric displacement times (Omega²-Delta_n²)/[eps (Omega_L²-Delta_n²)]. This is a genuinely interacting dynamical dielectric response relation, all frequencies except the specified isolated denominator. At exact resonance the first matrix identity is valid but the ratio is not. A low-energy pole has the exact dielectric coefficient eps_eff=eps+g²/Omega² independently of the heavy-matter approximation. No new mode count follows: oscillator-only dark modes or multiple gauge poles are possible.

## 2. Compact twist positivity with finite oscillator environment and exact charge bounds

Here the neutral oscillator can be integrated in imaginary time WITHOUT taking its mass to infinity. Work in the neutral physical gauge quotient torus, whose cotangent lattice is integer divergence-free electric configurations; longitudinal neutral oscillators are spectators. For any real transverse twist theta, define H(theta) by replacing E with E+theta inside (E-gX)^2. Trotter-split oscillator kinetic+potential, real magnetic potential V(A), and covariant rotor kinetic at fixed X. In the lifted torus heat kernel at each time slice, the integer winding displacement is v_j, with Gaussian factor exp(-eps||v_j||²/(2a)), phase exp(i(g X_j-theta)·v_j) using time step a. The transverse coordinate metric and winding lattice are Euclidean induced in ker D; gauge quotient is a flat compact torus. The closed oscillator kernels form a centered positive Gaussian measure on the time variables X_j (Omega>0). Integrating it converts exp(i g sum X_j·v_j) to exp(-g² v^T Cov(X) v/2), strictly positive real for every lifted gauge path. Real bounded V(A) adds no phases. The remaining twist phase is exp(-i theta·sum v_j), with sum the full winding. Every path weight apart from twist is positive; triangle inequality gives 0<Z_theta<=Z_0 at every finite inverse temperature after Trotter convergence. This is not a general monotonicity theorem comparing arbitrary magnetic fields; it uses the centered Gaussian neutral environment and constant twist specifically. Therefore the lowest neutral energy twist function F(theta) satisfies F(theta)>=F(0). Ground degeneracies can be handled in free-energy form; the following curvature statements assume a nondegenerate finite-volume vacuum or differentiable branch.

The completed square and shear of photon_heavy.md are exact for every theta, not just theta=0. Put eps_eff=eps+g²/Omega² and c=g/(eps Omega_L²). Conjugating by exp(i c sum (E+theta)p) gives

    H'(theta) = ||E+theta||²/(2 eps_eff) + H_osc(Omega_L)
               + K sum(1-cos(CA+c Cp)).

The interaction retains all compact sectors and is NOT unitary-removable. It has no theta dependence except the shift E+theta in the electric term. The inversion E,p,A,X -> -E,-p,-A,-X leaves H'(0) fixed; use a symmetric neutral ground density to eliminate the expectation of E. The variational principle then yields

    0 <= F(theta)-F(0) <= ||theta||²/(2 eps_eff).

Let theta=s f for normalized transverse f, and set F_f(s)=F(sf). Rayleigh perturbation, noting e is invariant under the shear, gives the exact static electric susceptibility relation

    F_f''(0) = 1/eps_eff - chi_e(0)/eps_eff²,

whence 0<=chi_e(0)<=eps_eff, uniform in all volumes at fixed finite g and Omega. This proves a nontrivial speed/spectral consistency constraint: combining Sec.1, any normalized magnetic static response with all spectral weight approaching one acoustic speed v=Delta/sqrt(lambda), and cbar->cstar>0, must obey v²>=K cstar/eps_eff. Proof: chi_e(0)=K lambda cbar integral Delta^-2 dmu_m; Fatou applied to scaled energies gives the lower bound K cstar/v². If a fraction w>0 concentrates there, the bound is v²>=w K cstar/eps_eff. At nu=s sqrt(lambda), a sharp acoustic susceptibility limit concentrated at v yields chi_e(i nu)->K cstar/(v²+s²). Thus cbar and the electric response must match *the same* pole, not independently fitted photon/charge speeds. If an electric susceptibility saturates eps_eff and the limiting inverse-square moment converges (no hidden soft tail), equality follows. We do not establish the lower bound in Sec.1: showing that F_f'' remains separated from 1/eps_eff uniformly in the infrared or showing a finite scaled-frequency susceptibility is a new rigorous target. The gapless branch is not proved. The insulating twist endpoint F_f''=1/eps_eff has chi_e(0)=0, compatible with no photon.

There is an exact static charge consequence at any finite g,Omega. For fixed integer q with total charge zero (or grounded boundary), choose an integer electric flow E0 with D E0=q. Define E_L=D^T(DD^T)^+q, P_T=I-D^T(DD^T)^+D, and theta=P_T E0. Then E=E0+integer cycle lattice; E_T=theta+integer cycles, not globally shifted to an improper fractional momentum. Project X,p longitudinally/transversely by orthogonal splitting. Longitudinal oscillator can be displaced exactly by g E_L/(eps Omega_L²), with unchanged zero-point energy, leaving ||E_L||²/(2 eps_eff). The transverse problem is exactly F(theta); choice of E0 modulo an integer cycle does not change its spectrum. Consequently

    E_ground(q)-E_ground(0)= q^T (DD^T)^+ q/(2 eps_eff)+F(theta)-F(0),
    q^T (DD^T)^+ q/(2 eps_eff) <= E_ground(q)-E_ground(0)
         <= min_{integer E0: D E0=q} ||E0||²/(2 eps_eff).

These volume-independent structural bounds retain every compact sector and finite-mass matter. They are not an interaction-energy (1/r) theorem: the twist remainder can contain a confining string and need not vanish in the thermodynamic limit. They extend the pure compact longitudinal bound in compact_binding_local_factor_20261229/photon.md to the genuine *finite* neutral polarization model.

## 3. Verification

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python photon.py. Actual compact square, physical cycle m integer bounded M=9 or 12 for numerical convergence, e=2m, lambda=4. All 10 controls at positive K, 8 finite parameter settings and two higher-cutoff repeats; oscillator Fock dimensions 24 and 36. Full matrix diagonalization and eigenvector transition tests, 50 frequencies, 40 nonzero twists, 20 exact-charge-sector energy comparisons by longitudinal shift; the finite-dimensional commutator [H,e] is exact at the rotor cutoff because all retained changes have the specified unit integer step. Max Ward vertex residual 3.92e-12, spectral formula residual 5.78e-15, twist curvature finite difference agreement 8.70e-8. For eps1.4,g.9,Omega1.3,K1.8, normalized chi_e/eps_eff=.8786879094; K=.3 gives .1141366378, K=6 gives .9986326789, K=20 nearly saturates (.9999998029). These are single-cell examples; larger K saturation on a *fixed graph* does not prove infrared saturation at fixed K. The strongest oscillator-displacement case g2,Omega.7 has Fock-equation error 7.03e-4 at N24 reduced to 3.68e-6 at N36; report cutoff effects rather than claiming exact truncated CCR. Rotor boundary probabilities under 2.11e-12, oscillator last-two-level probabilities under 3.75e-11 before this refinement. Full oscillator identity is analytic from CCR.

At eps1.4,g.9,Omega1.3,K1.8 adjacent square pair energy .2061837093 vs exact Coulomb lower .1995434509, upper .2660579345; opposite vertices .2795480350 vs lower .2660579345, upper .5321158690. This illustrates the nonzero transverse compact correction that is missed by silently removing integer flux sectors.

Prior art: standard spectral linear response (Kubo https://doi.org/10.1143/JPSJ.12.570); compact weak-coupling deconfinement theorems in pure model (Fröhlich–Spencer https://doi.org/10.1007/BF01213610); oscillator ring flux/topological phase treatment (Guinea https://arxiv.org/abs/cond-mat/0112099), Feynman–Kac–Itô magnetic inequality background (https://arxiv.org/abs/quant-ph/0204042). The specific compact finite-mass Ward identities, oscillator twist integration, charge/response bounds and executable tests above are this project’s results, not a theorem of interacting fermionic QED or a derivation of the exchange Hamiltonian. Whole-repo CI and optical experiments not run.


## Stronger update: exact frequency-dependent dielectric bound and oscillator response

The static twist calculation extends to every Euclidean frequency without any magnetic small-field approximation. Take a real periodic Euclidean source h(t) along physical transverse electric directions and subtract h(t)·E from H. Complete the square exactly:
\[
\frac{(E-gX)^2}{2\epsilon}-hE=\frac{(E-gX-\epsilon h)^2}{2\epsilon}-ghX-\frac{\epsilon h^2}{2}.
\]
In a finite-temperature Trotter integral, lift each rotor heat kernel to its real Gaussian increments v. Its phase is i(gX+epsilon h)·v. The neutral oscillator's positive Gaussian measure is the *bare* oscillator measure with covariance G=(-partial_t^2+Omega^2)^(-1); the rotor coupling is already in the phase, so the covariance must not be replaced by Omega_L. Integrating over X with the real source gh and imaginary source igv leaves the original positive rotor path weight, multiplied by exp[(h,(epsilon+g²G)h)/2] and a unit-modulus source-dependent phase. One therefore has
\[
|Z[h]|/Z[0]\le \exp\left[\tfrac12(h,(\epsilon+g^2G)h)\right].
\]
The source is periodic and the thermal derivatives evaluated at zero; differentiating the logarithmic inequality twice in every real Fourier direction yields the exact finite-temperature Kubo susceptibility bound and then the vacuum limit:
\[
0\le\chi_e(i\nu)\le \epsilon+\frac{g^2}{\Omega^2+\nu^2}.
\]
This establishes not just the static dielectric ceiling but its entire imaginary-frequency dependence at fixed nonzero mass and coupling. It is independent of rotor compactness effects and volume (other than existence of the given physical mode). No positivity lower bound follows from this argument.

There is also a second exact spectral response matrix. Use the oscillator transition equation from above together with the mixed f-sum 2 sum Delta Re(X_f*E_f)=< [X_f,[H,E_f]] >=0, and the neutral f-sum 2 sum Delta |X_f|²=1. With B=Omega_L²+nu² and a=g/epsilon, the real symmetric susceptibilities obey
\[
\chi_{Xe}=a\chi_e/B,\qquad \chi_{XX}=1/B+a^2\chi_e/B^2.
\]
The formal Schur complement is the bare conditional response 1/B whenever chi_e is nonzero. Both identities include contributions from every excitation, regardless of whether Delta lies below the oscillator resonance. For a neutral stiffness matrix Omega² I+v² C^T C, the same arguments apply in a curl eigenmode with Omega² replaced by Omega²+v² lambda; more generally the dielectric upper bound is an operator bound with the oscillator's full Euclidean Green matrix.

The new executable controls check these expressions at 50 frequencies across the same ten finite systems. Dynamic dielectric upper bounds passed, maximal observed ratio 0.9999998028846578. Maximum absolute mixed susceptibility discrepancy 1.900e-8, oscillator susceptibility discrepancy 1.761e-8 (finite rotor/Fock cutoff). These small finite-size residuals support the exact identities, not fixed-volume extrapolation to a Coulomb phase. The needed step remains a transverse susceptibility *lower* bound uniform along lambda→0 for sufficiently weak fixed compact coupling and finite matter mass.
