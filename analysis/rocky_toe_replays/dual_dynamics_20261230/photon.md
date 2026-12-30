# Compact history lift: exact retention and erasure of infrared Fisher information

Baseline 75944d6 (Life 0.77, hodge_clock photon packet): finite bounded-range slice-local Gibbs density has O(k²) Fisher and the local Gaussian history network produces a sqrt(lambda) boundary stiffness at growing depth. This pass addresses what compactification and gauge-frame erasure do to that stiffness. We obtain a constructive local lifted Gaussian history and two exact, different compactification results. They are not a proof for the native fully interacting compact Hamiltonian with dynamical monopoles.

## 1. Local history construction and its physical scope

On each spatial layer take real link lift W_t, with local divergence constraint D W_t=0 and zero harmonic flux/coordinate sector. Use the local quadratic extension action

    S= (1/(2 alpha)) Σ_t [||W_(t+1)−W_t||² + ||C W_t||²],

with free far end and the same boundary convention as the previous packet. On each transverse eigenmode C^T C=lambda, integrating D extension layers produces the exact stiffness q_D(lambda)/alpha with q_D=F_lambda^(D+1)(0), F_lambda(q)=lambda+q/(1+q). Infinite depth q_inf=(lambda+sqrt(lambda(lambda+4)))/2~sqrt(lambda). Thus the boundary covariance on transverse nonzero modes is alpha/q_inf(lambda), or exactly alpha/sqrt(lambda) in its continuous extension comparator. Both have bounded ultraviolet values and the same infrared behavior. The local action can be written using compact frame variables A_l, phi_v and integer link lifts n_l:

    W_l = A_l−(d phi)_l+2π n_l.

Changes of compact representatives shift n_l, leaving W invariant. Joint vertex gauge transformations of A and phi leave the dressed phase e^(i(A−d phi)) invariant. Integer link lifts are retained in the local history; summing them tiles the real lift space (with the stated constraints). After the history is integrated, retaining the boundary frame phi while erasing the integer branch n produces the coordinatewise wrapped Gaussian distribution of W_0.

This is a local Gaussian-lift record construction with supplied frame and sheet variables, not the native compact integer-electric-field theory. In particular dn=0 is automatic for the corresponding integer plaquette sheets d n_link, magnetic monopoles are excluded, and harmonic sectors have been separated. It is closely related to the established modified Villain strategy (Sulejmanpasic–Gattringer https://arxiv.org/abs/1901.02637; Anosova et al. https://arxiv.org/abs/2201.09468). It supplies a local action yielding a compact *record-retaining* boundary density and allows the wrapping issue to be addressed exactly. It does not prove that the associated marginal sqrt-density has a local native rotor Hamiltonian, nor that local compact gauge dynamics produces this history.

## 2. Exact Gaussian wrapping information identity

Let X be a centered Gaussian with covariance Sigma on its support subspace, Q=Sigma^+ (inverse there), and Y its coordinatewise wrapping modulo 2π. For a translation parameter along f in that support, differentiating the wrapped likelihood yields the conditional-score identity

    score_Y = E[f^T Q X | Y],
    I_Y(f) = f^T Q f − E Var(f^T Q X | Y).

The equation is also valid for singular Gaussian support and translation within it by the conditional differentiation of the dominated pushforward experiment. It is the precise amount of missing branch information, not a small-angle approximation.

To bound this loss construct a periodic estimator of every lifted coordinate:

    h_i(Y_i)=exp(Sigma_ii/2) sin(Y_i).

Since sin(Y_i)=sin(X_i), elementary Gaussian characteristic-function differentiation gives E[h_i X_j]=Sigma_ij and E[h_i h_j]=sinh(Sigma_ij). Thus its centered estimation-error covariance is exactly

    K_ij=E[(h_i−X_i)(h_j−X_j)]=sinh(Sigma_ij)−Sigma_ij.

The linear Gaussian component cancels identically; the first nonzero residual is cubic, not linear. Conditional expectation minimizes mean-squared error, so

    0 ≤ f^T Q f−I_Y(f) ≤ f^T Q K Q f.

For translation-invariant vector covariance Sigma(k)=alpha P_T(k)/sqrt(lambda(k)) (or alpha P_T/q_inf), the diagonal variance is uniformly bounded on cubic tori in d≥2. More importantly, normalized Hausdorff–Young on the finite torus gives

    Σ_x |Sigma_ij(x)|³ ≤ [(1/V)Σ_k |Sigmahat_ij(k)|^(3/2)]².

The right hand side is uniformly bounded because lambda^-3/4~|k|^-3/2 is integrable in d≥2 and discrete sums are bounded by shell counts. Since |sinh z−z|≤C_M|z|³ for |z|≤M, the matrix K has a uniform absolute row-sum bound, independently of volume, at any fixed alpha>0. For a normalized transverse mode Q f=q_f f, q_f~sqrt(lambda)/alpha, this proves

    q_f−C q_f² ≤ I_Y(f) ≤ q_f,
    I_Y(f)/q_f → 1.

Thus actual compact coordinate wrapping at fixed, even broad, Gaussian variance preserves the entire acoustic Fisher coefficient, not merely a lower exponent. This holds when the direction-resolving frame is retained. The periodic sine correction is link-local in that supplied frame; without the frame it is not a gauge-invariant observable. This is why the following result is crucial.

## 3. Gauge-frame erasure can destroy the same acoustic coefficient

Now discard the frame and average the wrapped boundary link law over all compact vertex gradients and harmonic shifts. This corresponds to neutral harmonic-shift-invariant gauge observables. It is a different statistical experiment, not a gauge change preserving the supplied reference. We show rigorously that at sufficiently broad fixed Gaussian scale this frame-erased experiment has only O(k²) Fisher.

For the continuous-depth Gaussian transverse covariance Sigma_T=alpha P_T/sqrt(lambda) on d-dimensional periodic cubic lattice, sqrt(lambda)≤2sqrt(d), hence Sigma_T≥t P_T on nonzero transverse modes for t=alpha/(2sqrt(d)). For the discrete-depth infinite-extension q_inf use instead t=alpha/max_k q_inf(lambda). Split the transverse Gaussian as independent residual plus projected iid N(0,t) noise. Because averaging over vertex and harmonic shifts erases the longitudinal and harmonic projections of the iid noise, the fully averaged compact law is exactly the convolution of the residual compact law with the gauge-and-harmonic-averaged *iid* wrapped Gaussian link law. This follows equally from the characteristic functions, whose surviving integer characters are orthogonal to the erased subspaces. Parameter-independent convolution cannot increase translation Fisher.

Relative to normalized Haar, the iid wrapped Gaussian density is

    w_t(theta)=1+2 Σ_(m≥1) exp(−tm²/2) cos(m theta).

Put S_t=Σ_(m≥1) exp(−tm²/2), q=4 S_t<1, and p=1−q. Then w_t=p+q r_t with r_t=(w_t−p)/q≥1/2 a smooth density. Its directional circle Fisher J_t is finite, with

    J_t ≤ 2 [2 Σ m exp(−tm²/2)]²/q².

This is an exact probabilistic mixture into Haar links and occupied non-Haar links. Reveal the iid Bernoulli flags with occupancy q to the observer; this can only increase Fisher since the flags are translation independent. Given flags, the pre-average density is a product over occupied links of r_t and Haar on the others. Gauge averaging means translation by f is equivalent to f+d chi for any vertex potential chi (depending on flags but not the angles). Data processing then bounds its conditional Fisher by

    J_t min_chi Σ_(occupied links e) |f_e+(d chi)_e|².

Haar links contribute exactly zero, however large the compensating gradient there. On a finite occupied cluster whose vertex offsets admit a consistent lift to the lattice cover, choose chi to subtract the constant vector value of the normalized smooth plane wave at a cluster root. Its gradient is that constant cochain on every occupied edge. Therefore the residual on an edge is at most const |k| times the cluster diameter divided by sqrt(V). A tree cluster in fact allows cancellation of any f exactly. On clusters too large to lift without ambiguity take chi=0 instead. Extra harmonic averaging can only further decrease Fisher.

For q(2d−1)<1, a union bound over self-avoiding occupied paths gives an exponentially decaying cluster-radius tail, uniformly in volume and on the torus until wrapping radius. Expected squared cluster diameter at any given edge is uniformly bounded. A cluster capable of wrapping the periodic lattice has path diameter Ω(L); its probability is exponentially small in L, and its unchanged plane-wave residual contributes O(exp(−cL))≤O(|k|²) for nonzero allowed k≥2π/L. Averaging the conditional bound over flags gives

    I_gauge-erased(f_k) ≤ C(t,d) |k|²

for every normalized nonzero transverse plane wave, while the frame-retaining law at the same alpha has I_frame(f_k)~|k|/alpha. This is a rigorous erasure obstruction, not a perturbation theory or area-law assumption. An explicit sufficient threshold follows from S_t≤e^(−t/2)/(1−e^(−t/2)):

    t > 2 log(1+4(2d−1))

ensures subcritical occupancy. In d=3 this is t>2log21≈6.089, or alpha>2sqrt3·2log21≈21.09 in the continuous extension comparison. The threshold is merely conservative and does not assert a transition there. For weak broadening below this sufficient threshold, the frame-erased Fisher may or may not retain its acoustic coefficient: not settled here.

The theorem is about the wrapped Gaussian boundary law, not the interacting Wilson vacuum or its actual compact Coulomb phase. Pure compact Villain models have an established weak-coupling nonconfining regime (Guth https://doi.org/10.1103/PhysRevD.21.2291) and modified Villain models can remove monopoles exactly; neither result is a theorem that the specific native finite-mass oscillator Hamiltonian equals this boundary experiment. Our result instead demonstrates why reconstructing a Gaussian covariance before erasing the frame/lift records does not establish a physical gauge-invariant photon. Exactly the same Gaussian information can survive ordinary coordinatewise wrapping yet be destroyed by gauge quotienting.

## 4. Computational certificates

Run OPENBLAS_NUM_THREADS=1 python photon.py. Four bivariate wrapped Gaussian cases (eight directions) were directly integrated by periodic grid quadrature and explicit integer-lift summation; the missing-information equality and sine-estimator risk bound passed. This is numerical quadrature, not an interval-certified integration.

Fifteen scalar cubic Gaussian cases through L128 and eight vector transverse cases through L64 computed the full covariance and exact sine-estimator error kernel via FFT. For vector scale 2, smallest nonzero mode L8 retained-fraction lower .9853256, L64 .9980109, while the transverse risk bound stayed near .04. For scalar scale2, L128 lower .99673496. These are lower bounds for the **frame-retaining** observation, not measured compact gauge Fisher.

The iid wrapped density threshold was checked numerically with actual periodic residual densities and bounded residual Fisher. Six finite flagged-subgraph experiments (3D periodic L8,16,32, occupancies .08 and .15, 80 samples each) explicitly constructed the componentwise gauge correction and measured its residual, illustrating the O(k²) mechanism. These graph tests verify the constructive upper-bound procedure, not exact numerical Fisher of the gauge-erased density. The rigorous asymptotic theorem rests on the path-count bound, not the samples.

No full CI or hardware experiment. The key next task is either proving preservation of the infrared coefficient after frame removal in the low-broadening regime, or deriving a gauge-invariant compact native parent with an autonomous record mechanism whose physical observables retain the necessary information. The open monopole and finite-mass interacting issues are not bypassed.
