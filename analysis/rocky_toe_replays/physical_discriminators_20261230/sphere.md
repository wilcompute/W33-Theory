# A genuine S3 refinement: exact McKay harmonic operators, shrinking geodesic range, and an exponential ultraviolet obstruction

## Intake

Read preceding Rocky `analysis/rocky_toe_replays/response_signs_20261230/mckay.md`, `mckay_orbits.md`; parallel Pass13148–13151 (especially variable-length/curved blocks and growing worlds at 136acf3f, section 08zzc_rest.tex). Finite SU2 subgroups alone cannot refine S3 (unbounded groups lie on one or two great circles). Previous central multi-orbit test did not implement geodesic transport on a dense sphere. The following gives a controlled, different construction. It supplies the sphere geometry and quadrature rather than deriving births or geometry.

Primary literature: Bär, *The Dirac operator on space forms of positive curvature*, https://www.jstage.jst.go.jp/article/jmath1948/48/1/48_1_69/_article/-char/en; Fang–Levitin–Vassiliev, *Spectral analysis of the Dirac operator on a 3-sphere*, https://arxiv.org/abs/1605.08589; J. F. Meier, eigenspaces over S3, https://arxiv.org/abs/1103.4097; spherical convolution/Funk–Hecke primary mathematical context, https://arxiv.org/abs/1803.10515. The continuous round sphere Dirac spectrum and character recursion are established mathematics. The discrete quadrature construction, exact branch and null census, exponential regulator obstruction and range estimate here are explicitly model-level deductions.

## 1. Positive quadrature with a group-equivariant dense refinement

Use S3=SU2, quaternion x, normalized Haar measure. In Hopf coordinates x=(sqrt(t)e^{iφ},sqrt(1−t)e^{iψ}), t is uniform in [0,1] and both angles uniform. Choose n=floor((p+3)/2) Gauss–Legendre nodes in t, m=2p+4 equally spaced nodes in each angle, and product weights. The rule is exact for every real coordinate polynomial of degree at most 2p+3: expand a monomial in complex z1,z2 and conjugates; the discrete angular sums vanish unless each exponent matches its conjugate (m greater than degree); the survivor is a polynomial in t of degree at most p+1, integrated exactly by 2n−1≥p+1. Thus all spherical spinor matrix elements needed below are exact; no approximate row normalization is introduced. Positive quadrature exact to unbounded degree implies density by polynomial approximation of a continuous bump function in any hypothetical empty ball. Explicit upper cover bound is largest nearest-node distance in α=arcsin sqrt(t) (including endpoints) plus π/m, using sphere metric dα²+sin²α dφ²+cos²α dψ².

Left-rotate the entire quadrature by every element of binary icosahedral group 2I and divide weights by 120. Each rotated rule remains exact by Haar invariance. This is now a union of regular 2I orbits carrying exact discrete group action, in contrast to enlarging a finite subgroup of SU2. Duplicate nodes may be retained as labelled ports or merged with the weights added. Neither changes the low harmonic identities. This is a genuine spatial covering refinement with bounded angular spacing tending to zero, not a triangulated finite-element world and not spontaneous growth.

## 2. Exact finite operators and directed McKay harmonic chain

Normalize k_p(x,y)=c_p^(-1)[(1+x·y)/2]^p with c_p=B(p+3/2,3/2)/B(3/2,3/2). Define A_xy=sqrt(w_x w_y) k_p(x,y), K=A⊗I_2, U multiplication by S(x) (the defining unitary spin representation), B=U†KU. Since the kernel is polynomial in its arguments, weighted samples of harmonic functions are exactly isometric up to degree p+1; A acts with the continuum central eigenvalues. For spherical harmonic degree l the SU2 representation has dimension d_l=l+1 and the scalar space dimension d_l². With θ=angle between x,y, character χ_l=sin((l+1)θ)/sinθ, scalar eigenvalue is normalized integral of cos^(2p)(θ/2) χ_l/(l+1) against (2/π)sin²θ dθ. Expanding cos^(2p)(θ/2) by binomial Fourier coefficients gives the difference of binomial(2p,p−l) and binomial(2p,p−l−2), divided by its l=0 value and l+1. Simplifying gives

    λ_l = p! (p+2)! / [(p−l)! (p+l+2)!], 0≤l≤p,
    λ_{p+1}=0,
    λ_{l+1}/λ_l=(p−l)/(p+l+3).

The scalar projectors are P_l(x,y)=(l+1)sqrt(w_xw_y) C_l^1(x·y); orthogonality follows by exact quadrature and the addition theorem. The SU2 tensor rule V_l⊗V_1=V_{l−1}⊕V_{l+1} now gives mutually commuting central K and twisted B on the actual sampled space. Every directed joint edge (l,l+1) and reverse, l=0,...,p, occurs with dimension (l+1)(l+2). One proof is to evaluate the simultaneous central spectral projections in the continuum and transfer their sampled ranges isometrically by the degree bound; the range of either operator lies within sampled degree≤p+1, and the orthogonal complement is killed by both. The spectrum includes an exact joint-null space of dimension

    2N−2(p+1)(p+2)(p+3)/3.

No implicit high-frequency physical identification is made. This is an infinite A-chain (continuum SU2 McKay graph), not the finite E8 graph itself. Restriction to 2I is exactly equivariant and organizes representations but is not a derivation of exceptional matter.

## 3. Continuum modes and exact positive-kernel obstruction

The Hermitian difference D_p=(p+3)(B−K)/2 has energies

    E_l^± = ±(l+3/2) [(p+3)/(p+l+3)] λ_l,  each multiplicity (l+1)(l+2).

For every fixed l, λ_l→1 and the bracket tends to one, giving the correct round S3 eigenvalues ±(l+3/2). The Killing quartet is exact at every finite p. More specifically, for fixed harmonic bands (p+3)(I−A) tends to positive Laplace–Beltrami L with eigenvalues l(l+2); (U†LU−L)/2 is, up to orientation, the round spin Dirac operator. In the left-invariant frame E_i with E_i U=U S(e_i), product differentiation gives (U†LU−L)/2=3/2−Σ S(e_i) E_i, the invariant-frame spin connection included. Thus the construction approaches the intended *operator* on fixed smooth bands, not just an accidental matched list. It is not convergence of the low-ordered spectrum, because the UV branch folds back.

Indeed λ_p=1/binom(2p+2,p), exponentially small. The l=p edge yields energy magnitude (p+3)λ_p/2 with total signed multiplicity 2(p+1)(p+2). At p=64 this is 3.5780e−37 with 8580 states, in addition to the joint-null space. Any antisymmetric polynomial regulator h_p(K,B), including D_p(1+rW), that has bounded degree and coefficients growing at most polynomially in p obeys |h_p(λ_p,0)|≤poly(p) λ_p→0 (antisymmetry gives zero constant). More generally any antisymmetric uniformly polynomial-Lipschitz function on [0,1]² fails. Therefore the earlier finite-2I commuting Wilson repair does not scale to this dense refining positive-kernel family. This is an exact obstruction for the specified class, not all possible local Dirac discretizations.

## 4. True shrinking geodesic range and what truncation cannot repair

The weighted Schur test bounds the norm of the omitted kernel outside angle δ by the maximum weighted row sum,

    ||A−A^(δ)|| ≤ c_p^(-1) cos^(2p)(δ/2)
               ≤ C p^(3/2) exp(−p δ²/4).

Here c_p∼const·p^(−3/2), and the inequality uses log cos t≤−t²/2 for t∈[0,π/2]. This is valid on every positive quadrature since the weights sum to one. Select δ_p=sqrt(24 log p/p) (capped at π). A^(δ_p) is strictly zero beyond geodesic radius δ_p→0, with operator-norm error O(p^(−9/2)); consequently the Hermitian D difference has error O(p^(−7/2)). Exact commutation can be lost in truncation, but Weyl bounds preserve the intended fixed-band energies as well as many spurious near-zero energies. Localizing the kernel alone cannot cure the doubling/pollution. Bounded microscopic coordination is not proved, as the number of nodes in each shrinking geodesic ball can grow.

## 5. Exact spectral repair, and why it is not yet physical

At each p construct f on the distinct λ_l and zero by f(λ_l)=l(l+2)/2, l=0,...,p, and f(0)=(p+1)(p+3)/2. This function is implementable by interpolation or exact known projectors. The difference f(B)−f(K) is genuinely Hermitian on the original spinor space and gives every intended directed mode exactly ±(l+3/2). Only joint-null states remain zero; adding (p+5) times their exact projector lifts those ambient states and preserves both signs of every desired branch. This is an explicit spectral comparator, not a local Wilson Hamiltonian. By the mean-value/Lipschitz bound, any such f requires slope at least (p+3/2)/λ_p across the smallest kernel eigenvalues. At p=64 this is 10^39.79 and p=128 exceeds 10^78.47. Consequently the repair necessarily amplifies a tiny kernel perturbation in scalar spectral transfer; it cannot be inferred from the original positive local exchange without accounting for extreme sensitivity or a different microscopic operator. The supplied projector is nonlocal. The strongest next target is a finite-element or discrete spin connection transport operator not obtained solely by symmetric-polynomial functions of this positive scalar kernel.

## 6. A constructive local-range escape with intentional doubling

There is a useful genuine spectral-convergence repair if the Hilbert space may be doubled. This is not the exponentially ill-conditioned scalar inverse above. Use the previous shifted central operator

    W_p = (p+3)/2 [(1+λ_1)I−K−B],
    H_p^double = D_p⊗σ_z + p^(−1/2) W_p⊗σ_x.

Both are Hermitian, and W_p≥0 because the maximal joint eigenvalue sum is 1+λ_1. The auxiliary Pauli factors anticommute; K and B commute before range truncation. On each directed pair (l,l+1), the absolute eigenvalue of the doubled operator is exactly

    E_double,l = sqrt(E_l²+W_l²/p),
    W_l=(p+3)(1+λ_1−λ_l−λ_{l+1})/2.

Each original directed pair contributes ±E_double,l; the two directed pairs together therefore have multiplicity 2(l+1)(l+2) per sign. This deliberately retains two continuum copies. For fixed l, W_l→l(l+3), so p^(−1/2)W_l→0 while E_l→l+3/2. Crucially there is **no ultraviolet pollution**. If λ_l≥1/2 then E_l≥(l+3/2)/4, since (p+3)/(p+l+3)>1/2. Otherwise λ_{l+1}≤λ_l<1/2, and W_l≥(p+3)λ_1/2=p/2, so E_double,l≥sqrt(p)/2. For any L, all l≥L satisfy the lower bound min((L+3/2)/4,sqrt(p)/2), while joint-null space has absolute energy (p+3/2)/sqrt(p). Hence all diverging-l states and joint-null modes leave every bounded spectral window, and low branches converge with their correct doubled multiplicities. This upgrades the fixed-band statement to full bounded-window spectral convergence with intentional doubling.

Use truncated K,B at the radius in Section 4 (retain the diagonal constant W_p). Their D and W perturbations are O(p^(−7/2)), and multiplying W by p^(−1/2) only improves the estimate. Thus the doubled Hermitian operator has strictly shrinking geodesic interaction range, and Weyl comparisons prove it retains the no-pollution bounded-window spectral limit even though commuting blocks need not survive truncation. No enormous inverse slope or nonlocal projector is required; shrinking radius is not fixed graph coordination. This is an actual local-range convergence mechanism, not a complete solution to the single-species or chiral problem.

Direct doubled full matrices at p=1,2,3 have spectrum error below 3.6415e-14; these calculations independently test the anticommuting repair on the sampled spinor matrices. At p=64, actual high branch and joint-null energy predicted by exact eigenformula are 8.1875 instead of 3.58e−37 and 0. At p=256 the first four doubled energies are 1.5000, 2.4740, 3.4221, 4.3346, tending to 1.5,2.5,3.5,4.5, and the UV energy is 16.09375. Larger p tables are analytical branch replay, not dense-matrix calculations. The local construction supplies the auxiliary doublet, scale coefficient and sphere; deriving these microscopically remains open.

## 7. Reproducible checks

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python sphere.py. Five independent exact-Hopf quadratures p=1,..,5 (72,128,300,432,784 sites) tested row normalization, full harmonic projector orthogonality, complete signed spin spectrum and direct K/B commutators. Largest joint overlap residual 5.68e−14; largest K/B commutator norm 7.77e−16; maximum full bare spectrum discrepancy 7.89e−15, complete spectral repair discrepancy 1.20e−13. Symmetrized 2I quadratures actually formed at p=2 and 6 with 15,360 and 122,880 labelled sites; 16 random-center polynomial and first-harmonic checks residual <1.56e−15. Their maximum sampled nearest angular distances decreased from 0.5522 to 0.1723 and 0.2289 to 0.1000 respectively (not a certified covering radius). The covering proof is the positive quadrature argument above, not these sampled values. Branch tables through p=256 use exact binomial formula and recurrence, not enormous dense matrices.

All script assertions passed. No full CI, hardware, dynamical gravity, autonomous birth, single-species chirality or physical fermion continuum calibration is claimed. The supplied doubled shrinking-range operator has the mathematically controlled round-sphere bounded-window spectral limit proved above.