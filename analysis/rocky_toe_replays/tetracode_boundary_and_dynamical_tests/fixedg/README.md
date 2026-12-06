# Fixed-coupling hard-wall obstruction and exact spectral moments

The joint weak-coupling pole proof compared to a noncompact Gaussian with small global error. This pass proves why that comparison cannot just be extended to fixed g and supplies direct bounds for the **true** hard-wall ground. Work in the neutral continuum-link coexact oscillator at cubic periodic even L, with fixed order of limits: at each L first remove clock discretization (K→∞), then consider L growth at fixed g. The phase variables are measured in link units. No identification with a fixed-K Coulomb phase or a theorem excluding a renormalized photon is claimed.

Write A for the real coexact link space, C for plaquette curl, Ω=(C†C)^(1/2) on A, and h for the admissibility wall (π/3 in the earlier model). The domain D={A: |CA|∞<h} is bounded, convex, central, and translation invariant. The free Hamiltonian is −(g²/2)Δ+||CA||²/(2g²); B is its ground energy and f its normalized positive Gaussian, with μ=f² of covariance (g²/2)Ω^−1. The uniform bound ||Ω||≤2√3 follows from the cubic curl symbol. The actual hard-wall Hamiltonian is its Dirichlet restriction to D.

## A volume-extensive wall correction

Select the xy plaquettes whose x coordinate is even, at every y and z. Let U be their N=L³/2 curl rows. The whole xy row family maps into coexact space; its Gram Fourier symbol is |d_x|²+|d_y|² with d_j=e^(ip_j)−1. Subsampling x by two averages the symbols at p_x and p_x+π, namely 2+|d_y|²≥2. Thus UU†≥2I exactly on the sampled plaquette lattice. Set y_j=U†(UU†)^−1 e_j. Then U y_j=e_j and Σ_j y_j y_j† has norm ≤1/2. For any sufficiently regular scalar u this yields ||∇u||²≥2Σ_j |∂_(y_j)u|².

Take any wall-admissible normalized state f u, extended by zero. Gaussian ground transformation and fiber conditioning give
```
<f u,(H_wall−B)f u> = (g²/2)∫||∇u||² dμ.
```
Along the affine fiber z+t y_j, choose z in ker U_j so that the coordinate t=U_j A. The conditional Gaussian variance is σ_j²=g²/(2 y_j†Ω y_j). Since ||y_j||²≤1/2, the precision factor y_j†Ω y_j≤√3. Conversely 1=|U_j y_j|²≤(U_j Ω^−1 U_j†)(y_j†Ω y_j) and U_j Ω^−1 U_j†≤2√3 by the operator bound C Ω^−1 C†≤2√3 I. Thus g²/(2√3)≤σ_j²≤√3 g². The probability of lying outside [-h,h] for any mean on any of those fibers is at least
```
p₀=erfc(h*sqrt(sqrt(3))/g)>0.
```
The function u vanishes outside that interval. Conditional Cauchy–Schwarz yields Var(u)≥p₀ E|u|²; conditional Gaussian Poincaré yields E|∂_t u|²≥Var(u)/σ_j². Integrate over all complementary coordinates, sum j, and extend from smooth compactly supported states by form density. This proves **E_wall−B≥L³ p₀/(2√3)** for all fixed g>0 and even L.

There is also exponential orthogonality to the original Gaussian: Cov(UA)=(g²/2)U Ω^−1U†≥g²/(2√3) I, so conditionally on any prior selected coordinates each remaining selected coordinate still has variance at least g²/(2√3) (Schur complement, or minimizing the quadratic form of an affine residual). Iterated Gaussian conditioning bounds μ(D)≤(1−p₀)^N. The overlap of f with any normalized Dirichlet state is at most μ(D)^(1/2)≤(1−p₀)^(L³/4). The very small value of p₀ for weak fixed g does not change its volume scaling. This is a **failure of global Gaussian perturbation**, not a photon obstruction: energy density renormalization and thermodynamic weak convergence of correlation functions are distinct from global state overlap.

## The true hard-wall ground: exact f-sum, covariance bound, and centroid

Let f_h=f u_h be the positive normalized Dirichlet ground. The ratio u_h is log-concave by the killed OU representation of e^(−t(H_wall−B)) after the f-transform. For finitely many sampling times the Gaussian transition factors depend on linear differences y−exp(−Δt Ω)x and are jointly log-concave; multiplying by convex-domain indicators preserves this, then integration over the sampled positions preserves it by Prékopa. Refining times gives the killed survival function (the diffusion is nondegenerate and D is convex with regular boundary), and the positive, principal-eigenfunction limit after long-time normalization preserves log-concavity. The latter limit can be taken pointwise in D via the positive heat kernel and the L² spectral projection. In particular the probability measure μ_h=f_h² has strong log-concavity with precision at least 2Ω/g². Apply the [Brascamp–Lieb variance inequality](https://doi.org/10.1016/0022-1236(76)90004-5), by convex approximation if necessary, to get Var_(μ_h)(v)≤(g²/2)∫∇v†Ω^−1∇v dμ_h. Ground transformation now with f_h implies H_wall−E_wall has gap at least ω_min=2 sin(π/L) in the neutral sector.

For the gauge-invariant normalized transverse curvature coordinate F_k at nonzero lattice momentum, ∇F_k is a coexact eigenvector of Ω of eigenvalue ω_k and norm ω_k. Central symmetry gives <F_k>=0. Define moments m_j=<F_k f_h,(H_wall−E_wall)^j F_k f_h>. The same inequalities give
```
m_0 ≤ g² ω_k/2,
m_1 = g² ω_k²/2,
m_1/m_0 ≥ ω_k.
```
The second identity is exact by the ground-state Dirichlet form applied to the linear multiplier F_k, including for a complex Fourier coordinate (sum real/imaginary parts). It does not use a free trial state, and states no equality for m_0. A first moment and an upper bound on static weight cannot distinguish a delta peak from a broad measure; spectral residue and rescaled width at fixed g remain unresolved. The replay verifies the alias identities and constants underlying the first result; no full wall spectrum is computed.

## Complementary upper bound without small global cutoff error

For small fixed g there is also a uniform upper estimate E_wall−B≤C_h g² L³ exp(−c_h/g²). This confirms the effect is small **per site**, even though it is extensive and the Gaussian overlap vanishes. Choose an even log-concave cutoff χ, equal to 1 on |s|≤h/2 and 0 beyond |s|≥h, with bounded first derivative. For example −log χ=[(|s|−h/2)_+/(h−|s|)]² on |s|<h, where the positive-part ratio is convex and nondecreasing in |s|. Take u=Π_p χ(F_p), Z=∫u²dμ. For each p write Z_p=∫Π_(q≠p)χ(F_q)² dμ and its normalized measure μ_p. It is centrally symmetric and has the same lower precision 2Ω/g². Exponential tilts by tF_p preserve that lower precision. Brascamp–Lieb bounds the second derivative of the log moment-generating function by (g²/2)C_p Ω^−1 C_p†≤√3 g², yielding μ_p(|F_p|>h/2)≤2exp[−h²/(8√3 g²)]. Thus Z/Z_p=E_(μ_p)χ(F_p)²≥1−2exp[−h²/(8√3 g²)], uniformly in p and L. A link derivative touches only four plaquette factors; the square is bounded by four times the sum of the four squared product-rule terms. Summing over links counts each prescribed plaquette term only a bounded number of times. Its integrated contribution divided by Z is at most ||χ′||∞² (Z_p/Z) μ_p(|F_p|>h/2). The same Gaussian ground transform evaluated on the normalized cutoff trial therefore gives the bound. The key distinction is removing one factor at a time rather than estimating the norm lost by all walls at once.

## Exact volume-averaged bare-frequency residual

For real orthonormal coexact normal modes v_j with Ωv_j=ω_jv_j, set F_j=ω_j v_j·A, ψ=f u_h. Multiplication by F_j preserves the Dirichlet operator domain: its Laplacian on F_jψ consists of F_j Δψ plus the square-integrable first-derivative term. Hence the exact commutator yields (H_wall−E_wall−ω_j)F_jψ=−g²ω_j f ∂_(v_j)u_h. Summing its squared norm with weights ω_j⁻² and invoking the free Gaussian ground transform gives
```
Σ_j ω_j^(-2) ||(H_wall−E_wall−ω_j)F_jψ||² = 2g²(E_wall−B).
```
The energy upper bound makes this residual sum per unit volume exponentially small at weak fixed g; the lower bound makes it strictly positive. It is an average over all modes, not an infrared pole bound. In particular this cannot be used to control a momentum that shrinks as 1/L without separate mode-resolved estimates.

