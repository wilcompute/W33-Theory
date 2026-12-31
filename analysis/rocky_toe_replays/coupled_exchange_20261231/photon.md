# Coherent compact lifts, fractional Berry response cost, and a smooth phase-erasure no-go

Continuation of previous soft stochastic lift and intrinsic integer-jump theorem in dec31g/photon.md; current master e1ea6f7 (Life v0.95). We aim at the actual compact Wilson electric susceptibility without differentiating stochastic sample paths. New: an explicitly smooth coherent integer-lift preparation; an exact periodic-vector Berry metric cost theorem; and a sharp infrared no-go for the scalar phase obtained by coherent erasure of this lift. None asserts a fixed-coupling photon pole. Background: [Schoenberg, cardinal spline basis](https://doi.org/10.1137/1.9781611970555.ch2), [Pai and Zhang, quantum geometry isoperimetry](https://arxiv.org/abs/2503.16604), [Kogut–Susskind rotor Hamiltonian](https://doi.org/10.1103/PhysRevD.11.395). The specialized identities below are proved directly.

## 1. Smooth coherent lift amplitudes are possible

On periodic cubic L^3, N=L^3, let C be real curl, A compact link angles, b=wrap(CA), and a*=C^+ sin b. In a real link chart a0 define t=(a*−a0)/(2π). For each link take the centered cubic cardinal B-spline probabilities p_n(t)=B3(t−n). For t=x in [0,1] the only nonzero probabilities, n=−1,0,1,2, are
  ((1−x)^3, 4−6x²+3x³, 1+3x+3x²−3x³, x³)/6.
Under t→t+j shift n→n+j. Direct polynomial expansion verifies
  Σp_n=1, Σn p_n=t, Σ(n−t)^2 p_n=1/3.
The real normalized amplitude vector η(t)=Σ sqrt(p_n(t))|n> is C¹ in the infinite integer-label Hilbert space, even when a support endpoint enters or leaves (square-root of a cubically vanishing probability, hence exponent 3/2), and
 ||dη/dt||²=Σ(p'_n)^2/(4p_n)<=41/24.
For the outer two components their terms sum to 3/8; the two interior probabilities are >=1/6 and derivative magnitudes <=2/3, giving the stated bound. The actual sampled maximum is below .785.

Prepare the product η of these link states. Each integer measurement outcome produces exact compact lift B*=C(a0+2π n), hence every sample has correct holonomy, dual divergence and harmonic sector. The smooth coherent state has conditional lift mean C a*=P_T sin b and exact covariance
  Cov(B*|A)= (4π²/3) CC^T.
This is valid already without gauge averaging; the basis-distribution kernel may depend on gauge, but averaging over Haar vertex phases makes it gauge invariant without changing covariance. The stochastic sample paths still necessarily jump, as the preceding theorem showed. What is new is that the *amplitudes* are C¹ and their per-link quantum metric is bounded. Stochastic sample nondifferentiability did not imply nonsmooth purification.

Introduce real normalized transverse plane-wave link direction f, and the phase-modulated lift state
 ψ_f(A)=Σ_n sqrt(p(n|A)) exp[i f·(a0+2π n)] |n>.
Locally, in a fixed real chart and with Berry convention Im<ψ|dψ>, the real amplitude contributes zero, the explicit phase derivative gives exactly f·dA. The quantum metric comes from derivatives of the amplitude. However, when a0→a0+2πj, this vector transforms by the integer-label shift |n>→|n−j>, not scalar periodicity in a fixed physical Hilbert frame. A retained coherent lift register equipped with these transition maps and connection is therefore extra geometric structure, not a derivation of the flat electric response of the original rotor alone. On a link-circle its Berry holonomy is exp(i2π f_e).

## 2. Exact Berry metric lower bound for genuinely periodic retained ancillas

Suppose instead ψ(A) is ANY normalized differentiable Hilbert-valued function, genuinely 2π-periodic in a fixed frame on each compact link, with exact Berry components Im<ψ|∂_eψ>=f_e constant. It may use arbitrary interacting ancillary degrees, finite or infinite dimension, supplied or generated. Quantum metric g_ee=||∂_eψ||²−|<ψ|∂_eψ>|². With other coordinates fixed, expand on one link circle ψ(A_e)=Σ_{n∈Z} v_n exp(inA_e). Parseval gives Σ||v_n||²=1, average Berry f_e=Σ n||v_n||², and average squared derivative Σ n²||v_n||². Because the Berry component is pointwise constant, Haar-averaged metric is exactly the variance of this integer random variable. Therefore
 (1/2π)∫ g_ee dA_e >= {f_e}(1−{f_e}).
Integer variance bound follows immediately from E[(n−floor f_e)(n−floor f_e−1)]>=0. This bound is sharp as a circle result: a vector in two orthogonal integer Fourier modes with weights 1−{f_e},{f_e} realizes exactly the prescribed constant Berry component and the lower metric. For many coordinates tensor-product such vectors attain the additive Haar bound (not necessarily gauge invariant).

Use the actual Wilson ground uniform one-link conditional Haar floor δ>0 proved earlier. Conditional integration, then summing over links, yields
  E_rho Σ_e g_ee >= δ Σ_e {f_e}(1−{f_e}).
For a real unit plane wave on a transverse polarization, max|f_e|=O(L^−3/2), so for sufficiently large L the sum is ||f||_1−1=Θ(L^(3/2)). For a single cosine polarization of fundamental wave number the coefficient of sqrt N tends to 2sqrt2/π. Thus externally retaining a genuinely periodic coherent ancilla with **exact fractional flat Berry connection f** incurs divergent average kinetic quantum-metric cost at fixed finite coupling, despite target Berry field norm one. The circle bound has no assumption of product ancillas or local coupling. It does not prove that approximate/nonconstant Berry fields, a chosen changing Hilbert-bundle connection, or scalar phase variational correctors are impossible. The exact connection is crucial; a variance bound on mean Berry alone would not imply this metric inequality when local Berry fluctuations are large.

This theorem is separate from the previous stochastic derivative no-go: smooth coherent amplitudes do exist, but obtaining perfect flat fractional response in a globally periodic fixed frame requires a kinetic geometric cost.

## 3. Erase the lift coherently: a valid periodic scalar phase, but no infrared gain

Take coherent overlap K_f(A)=<η|ψ_f>=E_n exp(i f·(a0+2πn)). Under an integer chart change this is invariant, so unlike the retained vector it is a genuinely periodic scalar. Factor it as
 K_f=e^{i f·a*} Z,   Z=∏_e χ(t_e,θ_e),
 χ(t,θ)=Σ_n p_n(t) exp[iθ(n−t)], θ_e=2π f_e.
Gauge averaging K over vertex phases leaves the same mean factor and averages Z. This produces an exactly gauge-invariant smooth scalar.

We establish uniform bounds on its phase. For |θ|<=1/2 the exact centered mean/variance of the cubic distribution and |n−t|<=2 give
 |χ−1|<=θ²/6, |Im χ|<=|θ|³/9, |∂_tχ|<=4|θ|³.
The last follows by differentiating: ∂χ=−iθχ+Σ p'_n e^{iθ(n−t)}. Differentiated normalization, first and second centered moments give Σp'=0, Σp'(n−t)=1, Σp'(n−t)^2=0. The Taylor remainder is bounded by |θ|³ Σ|p'| |n−t|³/6 <=(32/9)|θ|³ because each |p'|<=2/3. Adding |θ(χ−1)| gives the stated conservative constant. Thus |∂logχ|<=5|θ|³, |argχ|<=|θ|³/8. For unit f with ||f||_infty=O(N^−1/2), Σ|θ|³<= (2π)^3||f||_infty, Σθ²=4π². All product phases lie within ε=O(N^−1/2) of zero; product moduli are bounded below by exp(−4π²/3). For sufficiently large L, gauge-average product cannot vanish, and its small continuous phase is globally defined.

Write the real periodic scalar phase Φ= f·a*+arg E_g Z. Derivative of t with respect to A has operator norm <= (1+||C^+||||C||)/(2π)=O(L), since smallest nonzero curl singular value is 2 sin(π/L). Consequently every product log derivative has bound
 ||∇ log Z|| <=5 ||D t|| (Σθ^6)^(1/2)
                 <=5 ||D t|| (2π)^3 ||f||_infty²=O(L/N).
Upon gauge averaging, the ratio dividing by E Z has a factor at most sec ε, because product phases are all within ±ε and the average moduli are positive. Therefore the globally real periodic phase obeys the uniform estimate
 ||∇Φ−∇(f·a*)||=O(L/N)=O(L^−2).
The coherent lift overlap asymptotically recovers the transverse sine mean phase; the tiny correction does not provide a new infrared mechanism.

Recall the actual Wilson Hodge lower-bound quotient G(Φ)=|E f·∇Φ|²/E||∇Φ||², giving 2U χ_E(f)>=G. For real transverse plane wave f, C^T C f=λ f, λ=4Σ sin²(k_j/2). The exact mean phase derivative is
 ∇(f·a*)= C^T diag(cos b) C f / λ.
Its numerator satisfies E f·∇(f·a*)=c=<cos b>≤1. The prior actual Wilson Haar-floor estimate gives E||C^T diag(cos b) C f||²>=2 δ^13 λ (each derivative involves at most 13 links, distinct plaquette cosines orthogonal under Haar). Hence ||∇(f·a*)||_{L²(rho)}>=sqrt(2 δ^13/λ), which diverges at fixed weak coupling on the fundamental soft sequence. The uniform O(L^−2) correction cannot cancel this cost; triangle inequality gives
 G(Φ) <= (c+O(L^−2))²/(sqrt(2δ^13/λ)−O(L^−2))² = O(λ).
This is an exact no-go for obtaining a nonvanishing variational electric susceptibility certificate from the smooth cubic-lift overlap phase. It does NOT upper-bound the optimum over all periodic phases. It demonstrates that even precisely infrared-quiet lift fluctuations and smooth coherent erasure can leave the original compact phase problem unchanged. The mechanism is high-frequency scattering from the actual cos b fluctuations, not stochastic path discontinuities.

## 4. Controls and boundaries

Replay OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python photon.py. Three spline moment polynomials checked exactly with SymPy; 10,001 samples verify square-root derivative-metric bound; 50 characteristic tests each use all samples. Four periodic synthetic compact field configurations at L=8,16,32,64 test the scalar overlap and gradient with two supplied Haar gauges; the exact proof uses full averaging, not just these samples. At L64 the overlap modulus .001388198, gradient correction 1.106e−10, native mean-phase gradient norm 6.6386. At L16 analytic vs central finite-difference phase gradient error 1.98e−11; chart period error 4.44e−19. Nine exact-sharp two-Fourier-mode Berry controls and 100 random orthogonal Fourier distributions verify integer variance theorem numerically. The one-polarization Haar metric lower cost at L=64 is 459.59165 before actual density floor δ. These numbers are comparator checks, not actual large-volume vacuum samples or empirical evidence of a pole.

Conclusion: a smooth coherent compact-lift purification exists, but a retained perfect flat fractional Berry response has a precise topological kinetic cost in a fixed periodic frame. Scalar erasure avoids that extra resource yet produces a phase with vanishing infrared Hodge gain. To prove the actual fixed-coupling photon pole, we still need a fundamentally different compact phase corrector or a direct dynamical theorem; neither stochastic/quantum lift smoothness nor covariance alone suffices.
