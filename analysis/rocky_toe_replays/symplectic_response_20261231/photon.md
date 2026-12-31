# The exact positive-path dynamical susceptibility certificate for compact Wilson light

Current master 2f2aca0 (Life v0.97). This follows the stochastic and coherent compact-lift no-gos in the previous two passes, but uses neither of them. The main new route is a ground-state transformed *time-dependent* diffusion and a conditional-displacement phase. It yields exact finite-time electric spectral tests, sharp moment-inversion bounds and an admissible periodic phase approaching the optimal response. It is not itself a proof of fixed-coupling deconfinement. Related background: [Kogut–Susskind](https://doi.org/10.1103/PhysRevD.11.395), [Pollock–Ceperley winding-number response](https://doi.org/10.1103/PhysRevB.36.8343), [weak-coupling Hamiltonian variational QED](https://doi.org/10.1103/PhysRevD.19.619), [Fröhlich–Spencer Euclidean massless phases](https://doi.org/10.1007/BF01213610). The last establishes important related Euclidean weak-coupling structure; we do not assume its estimates transfer uniformly to the anisotropic continuous-time Wilson Hamiltonian.

## 1. Positive ground-state path dynamics gives the exact electric correlator

For a finite periodic cubic spatial lattice, take actual pure compact Wilson H=U||E||²/2+K Σ(1−cos CA), with link angle torus and E=−i∂_A. Let HΩ=E0Ω with Ω the positive normalized actual ground, invariant under the local gauge group and harmonic shifts. The ground-state transform gives a stationary reversible diffusion on the compact angle torus,

 L=−Ω^(-1)(H−E0)Ω = (U/2)Δ+U∇logΩ·∇,
 ρ=Ω²,   dA_s=√U dW_s + b(A_s) ds,  b=U∇logΩ.

The notation b in this report denotes the vector drift, not principal plaquette angles. This is an auxiliary *imaginary-time* actual-ground stochastic process, not real-time physical motion. It is exact for finite volume. Pick real unit transverse link f. Follow the continuous path on the covering space from any initial representative (shifting it by a constant integer lift changes no displacement). X_t=f·(A_t−A_0). This uses path continuity, not stochastic winding selection based on separate samples. In equilibrium E X_t=0.

Let C_E(t)=<E_f Ω, exp[−t(H−E0)] E_f Ω>. Then the stationary displacement variance V_f(t)=E X_t² obeys

 V_f(t)=Ut − 2U² ∫_0^t (t−s) C_E(s) ds,
 V_f'(t)=U−2U²∫_0^t C_E(s)ds,
 V_f''(t)=−2U² C_E(t).

Proof: the displacement characteristic E exp(i a X_t) equals <1, exp(t L_a)1>_ρ with the periodic tilted generator
 L_a=L+i a D−(U/2)a², D=U f·∇+b_f.
Integration by parts under ρ gives D^*=-D and D1=b_f. Twice differentiate the semigroup at a=0 using the exact Duhamel expansion. The direct quadratic term gives −Ut in the characteristic's second derivative, while the double linear term gives +2∫(t−s)<b_f,e^{sL} b_f>_ρ ds from antiselfadjointness. Finally Ω b_f=U∂_f Ω=iU E_f Ω; take minus the characteristic second derivative. The construction holds on the full link torus; gauge invariance ensures drift/electric mode in the physical neutral sector. No stochastic lift has been differentiated.

Consequently V is concave with nonnegative slope, since the susceptibility bound χ_E<=1/(2U) follows from the electric twist energy. The asymptotic slope is exactly
 lim_(t→∞) V'(t)/U=lim V(t)/(Ut)=1−2Uχ_E=E0''(twist)/U.
Equivalently the curvature of the positive-path displacement variance gives the full imaginary-time electric spectral transform. Fourier polarization gives the full matrix. In principle this offers a positive-weight direct dynamical estimator of the electric spectral response, without obtaining an explicit compact phase by sector rounding. Ground sampling/trajectory generation still requires actual Ω or its imaginary-time path representation.

## 2. A constructive periodic phase from conditional displacement

The conditionally averaged path displacement
 m_t(A)=E[X_t|A_0=A]=∫_0^t (e^{sL} b_f)(A) ds
 is a globally smooth real periodic function, gauge invariant for f transverse, even though the individual path displacement has winding. Unlike the previous static lift expectation, this is the integrated *actual dynamical drift*. It is automatically an admissible weighted-Hodge phase, not an externally supplied principal chart.

Define the inverse electric spectral measure ν(dω)=2U Σ_{n>0}|<n|E_f|Ω>|²/ω_n δ_(ω_n)(dω), and its mass S=2Uχ_E∈[0,1]. Put q_t(ω)=1−e^(−tω). Integration by parts and the ground transform give the exact identities

 E_ρ f·∇m_t =−∫ q_t dν,
 E_ρ ||∇m_t||²=∫ q_t² dν.

Indeed <b_f,m_t>_ρ= U² Σ |e_n|² q_t/ω_n and <m_t,−L m_t>_ρ= U² Σ |e_n|² q_t²/ω_n; then use b_f=(U/2)∂_f logρ and the Dirichlet form U/2||∇||². Thus its Hodge lower-bound quotient is explicit,

 2U χ_E >= G_t = (∫q_t dν)²/(∫q_t² dν) >= ∫q_t dν = 1−V'_f(t)/U,

when the denominator is nonzero. The last follows q²<=q; if zero then the observable has no response. At finite volume G_t→S as t→∞ by dominated convergence. This constructs a phase without differentiating random integer-sector lifts or imposing a flat Berry field. It does not show the long-volume response is large; it gives an explicit family of correctors controlled by actual dynamical correlations.

## 3. Sharp finite-time inversion and acoustic spectral test

The time-averaged displacement deficit d_f(t)=1−V_f(t)/(Ut) is a positive-probability statistic satisfying

 d_f(t)=∫F(ω t) dν,  F(x)=1−(1−e^(−x))/x = ∫_0^1(1−e^(−u x))du,
 0<=d_f(t)<=1−V'_f(t)/U<=S.

For transverse unit plane wave f, C^T C f=λ f, previous exact Ward f-sum gives the known second moment
 ∫ω² dν = U K c λ = M,    c=<cos B>, λ=4 Σ sin²(k_j/2).
This supplies substantially more information than the direct d<=S bound. Since F is increasing concave and sqrt is concave, F(t sqrt x) is concave in x>=0. Jensen under probability ν/S gives

 d_f(t) <= S F(t sqrt(M/S)).

The RHS increases strictly with S for M,t>0 (differentiate: F−xF'/2>0 via concavity F(0)=0). Thus solving this scalar inequality gives a sharp lower bound on S from measured d and exact Ward second moment. It is saturated by a single-frequency measure at ω=sqrt(M/S); it is a moment bound, not an assumed monochromatic spectrum. There is no need to approximate the derivative V' or run to infinite imaginary time.

At acoustic time t=τ/√λ, and R>0, the inverse spectral weight above R√λ is at most UKc/R² by the same Ward moment, so
 ν([0,R√λ]) >= [d_f(τ/√λ)−UKc/R²]_+ / F(Rτ).
Indeed on that interval F<=F(Rτ), while on its complement F<=1. Consequently a volume-uniform positive displacement deficit at this scale forces nonzero actual inverse electric weight in frequencies O(√λ)~O(|k|). For two transverse polarizations one can use the full displacement covariance matrix and its least eigenvalue; the Ward second moment is bounded uniformly by UKλ times identity. This certifies two independent soft responses; it does not identify sharp delta poles or establish Lorentz covariance. Conversely a fixed positive gap m for all response weights implies S<=UK c λ/m², hence both the time-averaged and slope deficits vanish uniformly O(λ) for all t. This gives a direct discriminator from a gapped compact block without assuming a lift.

One may also compare the scaled displacement curve V(τ/√λ)√λ/U to a candidate acoustic spectral measure in x=ω/√λ. Its second derivative with respect to τ is −∫x e^(−τx)dν, so continuum curve convergence can test the finite-positive-x spectral profile by Laplace uniqueness. An atom escaping to x=0 is invisible to this acoustic-scale observable; a sharp-pole claim needs independent control of slower spectral mass.

## 4. Exact connection to continuous-time winding motion

For clarity the ordinary compact winding is related without arbitrary lift differentiation. Choose any bounded representative a0(A) of the instantaneous torus angle. Continuous covering displacement equals a0(A_t)−a0(A_0)+2π w_t with integer path winding vector w_t. For fixed finite volume the bounded endpoint term divided by √t tends to zero; since V_f(t)<=Ut, Cauchy shows its covariance with the winding part divided by t also vanishes. Therefore

 (4π²/U) lim_(t→∞) t^(-1) Var(f·w_t) = 1−2Uχ_E.

Replacing a0 by either of the previous randomized admissible integer link lifts changes only endpoint bounded-in-L² terms at fixed volume, not the limit. This is an exact way to state the remaining dynamical problem: weak compact coupling must suppress *directional spacetime winding diffusion* below the free rotor value by a uniform amount. The prior equal-time lift soft covariance and O(h) string density do not control trajectories or correlations of winding slips. No uniform-in-volume limit interchange is claimed. In a finite study, the direct finite-time deficit tests above avoid the interchange and avoid differentiating winding.

## 5. Computational verification

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python photon.py. For a single square plaquette, Gauss constraint leaves one exact integer circulation n with H=2U n²+K(1−cos θ), E_f=2n, λ=4; this is a genuine finite pure compact Wilson comparator. Set U=1 and K=.2,2,10. Use electric cutoff |n|<=30 (convergence is excellent for these finite couplings, not formal interval certification). Numerically compute actual spectral ν; Ward second moment and the independent one-dimensional effective diffusivity identity D/U=1/(<ρ><1/ρ>) verify the long-time slope. At five times (.05,.2,1,2,4) compare exact displacement spectral formula with finite difference of <Ω,exp[−t(H(s)−E0)]Ω> using the tilted actual rotor; all residuals <6e−6. Independently evolve 18,000 positive stationary Doob diffusion trajectories per coupling with Euler dt=.002 (not exact time-discretization), and compare variance at three times against spectral prediction within seven MC standard errors plus .008. The circle displacement scales Δθ/2 to preserve normalized link f. All checks pass. At K=.2 the inverse electric mass is .01965895 and diffusion fraction .98034105. The finite comparator is gapped, not an infrared simulation.

Further test four sizes L=16,64,256,1024 using synthetic acoustic, gapped and mixed positive spectral measures obeying the normalized Ward second moment. The Jensen inversion is exactly saturated by each monochromatic comparator. The mixed branch verifies the low-frequency lower mass bound. These tests exercise response logic independently; they are not evidence that the actual thermodynamic Wilson model has the supplied synthetic spectrum.

The finite-time stochastic representation and corrector are actual-Hamiltonian identities. Their key new practical feature is that an infrared susceptibility lower bound can be certified using nonnegative path-variance statistics at times comparable to the target acoustic period, with a sharp Ward-based inversion, rather than proving a static integer lift differentiable. A rigorous weak-coupling spacetime winding-suppression estimate on large Wilson lattices remains the critical next target; complete Coulomb phase, physical photon and Lorentz limit are not claimed.
