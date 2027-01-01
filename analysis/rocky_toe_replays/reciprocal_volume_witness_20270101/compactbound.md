# Posterior spectral certificates for compact photon probes

Continues Life 0.165 `transferphoton.py` and 0.163 `diagonalphoton.py`. The former's positive variational flux transfer had small energy error but large electric covariance error; its energy bounds alone could not justify a photon pole. Here we construct a *finite-volume* mathematically rigorous certificate of the actual ground-state imaginary-frequency susceptibility and even a nonzero lower bound on its transformed spectral width. We use only sparse matrix products, one positive approximate ground vector and a spanning tree of the physical configuration graph; no excited-state diagonalization is required. The approximate vector and projected linear solve may be supplied by other numerical algorithms. Standard underlying tools are the [ground-state transform for discrete Schrödinger graphs](https://www.mat.tuhh.de/veranstaltungen/isem26/_media/lecturenotes.pdf), and the matrix inverse-form viewpoint described by [Li, Sra & Jegelka, Gaussian quadrature for matrix inverse forms (2016)](https://proceedings.mlr.press/v48/lig16.html); the explicit integer posterior tree and two-sample width tests below are specific extensions.

All boxes are open and fully neutral, with link flux E in {-1,0,1}, electric U=1, magnetic K=2. In the following numerical certificates we scale energies by two: M=2H, so its entries are integers (diagonal sum E_l² and oriented plaquette shifts −2). Imaginary frequency ν quoted here uses M units: response in H units satisfies χ_H(ν/2)=2χ_M(ν). Our fixed rational directional probe f=F/||F|| approximates the deterministic lowest nonzero transverse curl eigendirection to <10^-7; the exact certificate pertains to this explicit rationally specified probe.

## 1. Ground interval and excited-state certificate from a positive rational proxy

Let M be real symmetric stoquastic, off-diagonal M_ij≤0, with connected configuration graph. A vector w with strictly positive integer components gives the Collatz–Wielandt lower bound
    l=min_i (Mw)_i/w_i ≤ E0,
and variational upper bound u=wᵀMw/(wᵀw)≥E0. Every local component inequality is checked in exact integer arithmetic.

For x_i=w_i q_i, direct expansion gives the exact quadratic identity
    xᵀ M x = Σ_i [(Mw)_i/w_i] x_i² + Σ_{i<j} c_ij (q_i−q_j)²,
    c_ij=−M_ij w_i w_j≥0.
Give the graph weight π_i=w_i² and choose a rooted spanning tree. If d_i is vertex depth and e any oriented tree edge, define
    L_e = Σ_{i descending from e} π_i d_i.
Weighted variance is min_a Σ π_i|q_i−a|², and is bounded above by fixing a=q_root. Telescoping along tree paths and Cauchy–Schwarz then give
    Var_π(q) ≤ Σ_e L_e |q_parent−q_child|²
             ≤ C_tree Σ_{i<j} c_ij|q_i−q_j|²,
    C_tree=max_e L_e/c_e.
Thus the transformed Laplacian has its second eigenvalue at least γ=1/C_tree. By minimax, E1(M)≥l+γ, regardless of the true excited spectrum. The graph tree is constructed by BFS from max amplitude and all edge conductances are verified. π_i, subtree loads and ratios are computed exactly with unbounded Python integers/Fractions. This gives a genuinely constructive sparse certificate; the estimate may degrade at large volumes.

Let r=||(M−u)w||/||w||. If l+γ>u, expansion in the true energy basis yields
    sin(angle(w,ψ0)) ≤ r/(l+γ−u).
Both w and the unique Perron ground ψ0 can be chosen positive, so normalized-vector discrepancy δ≤sqrt(2)r/(l+γ−u). We compute the Rayleigh residual squared by exact integer sums and round square roots up on a rational grid. Consequently no assumption of small energy error or known physical gap enters the state error certificate.

## 2. Rational posterior susceptibility solve

For X=Σ f_l E_l, b=Xψ0, exact charge conjugation means ⟨X⟩=0. Define A=M−E0 and
    χ(ν)=2 bᵀ A (A²+ν²)^−1 b.
In the integer proxy w, charge conjugation is enforced exactly by reversal symmetrization; its probe also has mean zero. Set b_w=Xw/||w||, and use a rounded rational energy shift c near u. Then A_c=M−c and norm of A_c/(A_c²+ν²) is ≤1/(2ν), including when the shifted matrix has negative eigenvalues. The scalar function derivative |d[x/(x²+ν²)]/dx|≤1/ν². Because A and A_c differ only by scalar shift, their matrix response difference satisfies the same Lipschitz bound, without invoking general operator-Lipschitz assumptions.

Solve (A_c²+ν²)y≈b_w numerically with CG, round to a rational vector, and evaluate its residual exactly with sparse integer matrix products. In implementation b_w is rescaled to a rational vector (the product of exact norms is reinserted as a rational squared factor); choose a rational shift with denominator 10^9 and a solve grid denominator 10^13. If s is the exact norm bound on that normalized solve residual, there are three certified errors:
    solver ≤ ||b_w|| s/ν,
    shift ≤ 2||b_w||² max(|c−l|,|c−u|)/ν²,
    state ≤ (2||b_w||+||X||δ)||X||δ/ν.
These follow respectively from the operator norm above, commutative shift Lipschitz, and bilinear norm inequality. Every numerator of the rational residual calculation uses arbitrary-precision integer accumulation; norms are rational upward square-root bounds. The final interval is rounded outwards to 10^-12. Ground proxies are generated with a numerical eigensolver but **the certificate itself is independent of its correctness**. `direct` result is an additional numerical cross-check using a conventional ground/response calculation, not used as a rigorous input.

| box | exact Gauss dimension | certified γ of transformed Laplacian | ground-vector error bound | true χ_M(1) enclosed |
|---|---:|---:|---:|---:|
| 2×2×2 | 69 | .3890719014 | 6.98e−12 | [.237060000876, .237060001050] |
| 2×2×3 | 1815 | .0968040412 | 1.62e−10 | [.221886758675, .221886760880] |
| 2×2×4 | 48273 | .0301191527 | 2.28e−9 | [.211186145700, .211186198120] |

At largest box, the ν=1 width is 5.242e−8; ν=4 width is 8.088e−9. All nine conventional direct response cross-checks lie inside the certified intervals. Note that γ bounds a comparison gap; an actual ground-to-first gap lower is l+γ−u, not γ alone.

## 3. Two-frequency rigorous spectral-width discriminator

For the exact spectral measure dμ(ω)=Σ_n |⟨n|X|0⟩|² δ(ω−(E_n−E0)), define the positive first moment m1=∫ω dμ. We certify it independently via exact Ward identity
    m1 = 1/2 ⟨[X,[M,X]]⟩.
Its matrix elements are −M_ij (X_i−X_j)²/2. Since the probe entries are rational up to the common √(F·F), the proxy expectation is exactly rational. The maximal absolute row sum bounds the operator norm and the true expectation differs from the proxy by at most 2δ times this norm.

Use normalized probability measure dP=ω dμ/m1. Then χ(ν)/(2m1)=E_P[(ω²+ν²)^−1]. Let T=(ω²+ν1²)^−1 and D=ν2²−ν1²>0. Thus
    z1=χ(ν1)/(2m1)=E(T),
    z2=χ(ν2)/(2m1)=E[φ(T)],
    φ(t)=t/(1+Dt).
The Jensen deficit j=φ(z1)−z2 is nonnegative and vanishes **exactly** for a single energy pole in the probe (degeneracy at the same frequency is immaterial). Moreover −φ''(t)=2D/(1+Dt)^3. Taylor's theorem over 0≤T≤ν1^-2 yields
    j/D ≤ Var_P(T) ≤ j(1+D/ν1²)^3/D.
A rigorous strictly positive lower bound follows solely from two distinct frequencies and the m1 interval; no actual excited-state diagonalization or pole model. Given χ and m1 intervals, use z1_low=χ1_low/(2 m1_high), z2_high=χ2_high/(2 m1_low), monotonic φ gives j_low=max(0,φ(z1_low)−z2_high); similarly for upper. We use ν1=1,ν2=2 in M units.

| dimension | certified lower Jensen deficit | certified minimum Var_P((ω²+1)^−1) |
|---:|---:|---:|
| 69 | 6.6180783e−5 | 2.2060261e−5 |
| 1815 | 9.6855479e−5 | 3.2285160e−5 |
| 48273 | 1.2025844e−4 | 4.0086147e−5 |

Thus the finite probe's positive-energy spectral measure **cannot be a single exact pole**, independently of model fitting or numerical eigenvalue tolerances. The transformed variance upper bound on the largest box is .00256583 (broad; it is not a sharp physical linewidth). Lower bounds increase over this one-axis sequence. This is not an isotropic IR sequence, so it does not exclude a sharp emergent photon in an appropriate scaling limit. Earlier work shows these strips have positive minimum transverse curl floor; actual spectral width may depend on scaling frequency with momentum in growing isotropic boxes.

## 4. What has and has not been achieved

This closes the loophole of inferring physical covariance/response from energy agreement alone in finite volumes. Exact integer certificates, narrow two-sided response bounds and a strict positive spectral-width discriminator are now feasible before performing large excited-state solves. Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python compactbound.py. Since the certificate construction starts from floating numerical eigenvectors and linear solves, diagnostic residuals and widths may vary across BLAS implementations; the exact interval-validity and Jensen positivity assertions are independently rerun on every platform. Compare the actual response estimates and dimensions, not the implementation-dependent roundoff certificate sizes. No volume-uniform bound on γ or susceptibility, magnetic deconfinement, Lorentz speed or pole residue is proved. A scalable tensor network can supply the positive proxy, but extending its graph-conductance or energy-state certificates beyond enumerable configuration spaces remains open.
