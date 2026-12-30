# Marked comparison clocks: bare-count no-go, full propagator from endpoint pairs

This extends the exact comparison-passage construction in parallel commit 49544efae035bde16c2b28663d5ddd796979d1e6, Life section 08zzg, rather than assuming a new geometry. Use the supplied spherical polar weights (M_{ij}), chord failure (R_{ij}=(1-x_i\cdot x_j)/2), vertex volumes (V_i), (D=\operatorname{diag}V), and (L=\operatorname{diag}(M\mathbf1)-M). Their exact identity is (3V_i=2\sum_j M_{ij}R_{ij}).

## 1. Geometry is invisible in the entire unlabelled count record

The calibrated lazy transition matrix is (Q=I-(2\eta/3)D^{-1}L), at common attempt parameter (0<\eta<\min_i h_i), where (h_i=3V_i/(2\sum_j M_{ij})). Split it into the failed and nonfailed transition kernels
$
F_{ij}=\frac{2\eta}{3V_i} M_{ij}R_{ij},\qquad S=Q-F.
$
Both are nonnegative; (F\mathbf 1=\eta\mathbf 1) and (S\mathbf 1=(1-\eta)\mathbf1). Thus for every initial distribution (\mu) and every binary word (b) of length (N), with (m) failures,
$
\Pr(b)=\mu K_{b_1}\cdots K_{b_N}\mathbf1=\eta^m(1-\eta)^{N-m},\quad K_1=F,K_0=S.
$
The entire failure process is exactly IID Bernoulli, not merely constant on average. Waiting times are geometric; count variance is (N\eta(1-\eta)), and the tilted kernel has Perron eigenvalue (1-\eta+\eta e^s). At fixed admissible \(\eta\), no count-only statistic distinguishes any pair of geometries in this model, at any order. This is an exact information-loss obstruction to interpreting the count alone as geometry or gravitational time dilation. The calibration itself remains supplied.

## 2. Timestamped failure edges recover all spatial propagation

At stationarity (\pi_i=V_i/v\), (v=\sum V_i\). Both (F,S) are reversible: \(\pi_i F_{ij}=\pi_j F_{ji}\), etc. In particular (\pi F=\eta\pi).

Observe only failed comparisons, retaining their timestamp and both pre- and post-transition endpoints; no successful transitions need be recorded. For integer \(k\ge1\), sum all intermediate marks and positions:
$
\Pr(X_{t+1}=i,X_{t+k}=j, b_t=b_{t+k}=1)
=(\pi F)_i(Q^{k-1})_{ij}(F\mathbf1)_j
=\eta^2\pi_i(Q^{k-1})_{ij}.
$
The conditioning denominator is exactly \(\eta^2\), since marks are IID. Hence
$
\boxed{\Pr(X_{t+1}=i,X_{t+k}=j\mid b_t=b_{t+k}=1)=\pi_i(Q^{k-1})_{ij}.}
$
Lag 1 gives the stationary vertex-volume ratios, lag 2 gives every entry of (Q), and higher lags give its full propagator. From these probabilities one reconstructs (D^{-1}L=3(I-Q)/(2\eta)) and thus its mean-zero inverse. Absolute volume scale is not identified by these dimensionless records. This does not require consecutive failures in event index; all pairs at a fixed tick separation enter, regardless of marks between.


## 2a. Full edge metric and embedding from marked comparisons

The individual conditional failed-edge frequency is
$p_{ij}^{F}=\Pr(X_t=i,X_{t+1}=j\mid b_t=1)=\pi_i F_{ij}/\eta.$
Thus $F_{ij}=\eta p_{ij}^{F}/\pi_i$ is known from the marked frequencies. On every actual off-diagonal edge, the ratio of this kernel to the lag-two recovered propagator gives
$\boxed{R_{ij}=\frac{F_{ij}}{Q_{ij}},\quad x_i\cdot x_j=1-2\frac{F_{ij}}{Q_{ij}}.}$
The full unit-sphere edge metric is identifiable. No direct access to chord strengths or polar weights was needed in this inversion.

For a convex simplicial 4-polytope containing the origin in its interior, assume the labeled tetrahedral facet complex is supplied. Each tetrahedral facet consists of four linearly independent vectors, since its affine supporting hyperplane excludes the origin. The dot products on its six edges, together with unit norms, therefore give a positive-definite Gram matrix. Choose a Cholesky realization of one facet, fixing an arbitrary O(4) frame. For a neighboring tetrahedron sharing three independent vertex vectors, the fourth unit vector has three known dot products with the shared vectors. Its orthogonal projection onto their span is uniquely determined, and the residual component has known magnitude with two possible signs. The conical radial realization of the boundary is a complete simplicial fan, so the new fourth vertex is on the opposite side of that shared span from the old fourth vertex. This picks the sign uniquely. Connectedness of the dual facet graph propagates this argument over all vertices. Thus an embedding compatible with the given facet combinatorics and exact edge Gram values is unique up to O(4); the dimensionless angular scale is fixed, absolute physical length is not. The numerical replay traverses that dual graph starting from only the known edge Grams and one Cholesky facet, without supplying nonedge dot products. Across the four meshes, worst edge Gram error is 2.17e-15, and worst error reconstructing the complete all-vertex Gram matrix (including every nonedge) is 3.42e-14.

## 3. Green functions as equilibrium fluctuation observables

For a mean-zero real vertex observable (f), define (G_Q=(I-Q)^{-1}) on the \(\pi\)-mean-zero space. Finite-dimensional reversible Markov covariance summation gives the exact asymptotic variance per tick
$
\sigma_f^2=\langle f,f\rangle_\pi+2\sum_{k\ge1}\langle f,Q^k f\rangle_\pi
=2\langle f,G_Qf\rangle_\pi-\langle f,f\rangle_\pi .
$
For any source vector \(q\), define \(q_c=q-\pi\sum q_i\) as a column and (f=D^{-1}q_c). The equation (L G_Q f=(3/2\eta)q_c) yields
$
\boxed{\sigma_f^2+\langle f,f\rangle_\pi
=\frac{3}{\eta v}q_c^T L^+q_c.}
$
Every term of the stationary autocorrelation sum can instead be measured between marked failure edges by Section 2; the relation supplies an equilibrium noise-to-static-Green estimator rather than the hitting-time estimator already in the repo. The Markov covariance identity is established probability theory; the project-specific result is this calibrated failure endpoint readout with its exact geometry and normalizations.

## 4. A sampling-induced false arrow of time

Let (R_S=(I-S)^{-1}\). The chain obtained by noting the *post*-failure endpoint at successive failures is (K=R_S F); the chain for *pre*-failure endpoints is (K_{\rm pre}=F R_S). Since (F,S) are self-adjoint in (L^2(\pi)), (K^*=F R_S=K_{\rm pre}). Both are stationary stochastic matrices. Yet (K) is generally not reversible because (F) and (S) need not commute. Every full stationary marked path has exactly the same probability as its reversed path with reverse marks, by detailed balance separately for F and S. The positive KL entropy production measured from post-endpoints alone compares the wrong reversed convention; the physically reversed sampling starts at the opposite endpoint. Further, (R_S) is positive definite in (L^2(\pi)) since the spectral radius of (S) is (1-\eta). Hence (K) is similar to the self-adjoint matrix (R_S^{1/2}FR_S^{1/2}) and has real eigenvalues even when it looks irreversible. The exact Green factorization on the mean-zero space is (G_Q=G_K R_S), because (I-K=R_S(I-Q)).

## 5. Finite numerical replay

The standalone script independently reconstructs edge dual faces and vertex dual volumes via Qhull in the polar tangent subspaces. Three seeded irregular spherical sets (16,32,64 points) and the regular 600-cell (120 points,720 edges) share the common \(\eta=0.01\). Each tests all 256 binary words of length 8 from a deterministic initial vertex, marked pairs at lags 1,2,3,8, explicit Green reconstruction and finite-window occupation variance convergence through 4096 ticks.

Maximum metric identity residual: 1.07e-14; all word residuals ≤6.67e-16; stationary marked kernel reversal residuals ≤1.12e-16; endpoint-pair reconstruction residuals ≤1.12e-16; full Q reconstruction residual ≤3.34e-16; Green reconstruction residual ≤2.95e-13; fluctuation identity residual ≤7.11e-15. The first irregular chain has apparent entropy production 0.0124823 nats/failure, the second 0.0204185 and third 0.0155631, while the regular case has 6.53e-18. The underlying stationary marked process remains exactly reversible in all cases. Finite-window variance/CLT variance ranges from 0.99098 to 0.99534 after 4096 ticks. All results are double precision, with analytic derivations above, not interval certificates.

## 6. Physics limitation and next idea

The supplied calibrated comparison process reconstructs an elliptic scalar Green function, not real-time gravitational or photon propagation. Detailed-balance relaxation has real decay eigenvalues; in the small-lattice-spacing diffusion limit the slow eigenvalue deficits scale like a Laplace eigenvalue. This does not establish a light cone, two transverse polarizations, Lorentzian signature, quantum commutator or universal stress coupling. A real-time theory would need an independent coherent conjugate degree of freedom or other reversible hyperbolic completion, not just reinterpret these decay rates as frequencies. A scalar fluctuation reconstruction and a sampling-convention arrow therefore cannot serve as the missing physical law by themselves.

Literature used for context: Huang and Mao, *Variational Formulas of Asymptotic Variance for General Discrete-time Markov Chains*, https://arxiv.org/abs/2012.13895 ; Maxwell and Woodroofe, *Central limit theorems for additive functionals of Markov chains*, https://doi.org/10.1214/aop/1019160258. The finite geometric record identities here are derived directly.
