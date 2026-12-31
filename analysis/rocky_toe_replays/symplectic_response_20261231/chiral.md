# The many-site wall: a locality–doubling tradeoff and a controlled interacting surface

The prior full normal-chain packet proved a uniform-in-thickness 1024-dimensional physical Weyl Fock-band theorem at one supplied tangential twist, using the complex anomaly-free five-charge multiplet (-9,-5,-1,7,8) and its exactly gapped gauge-invariant onsite sextic mirror atom. Here we distinguish the mathematical zero-mode projection from a local tangential interaction, prove a sharp projection locality obstruction when the Wilson mass changes across the band, and extend the finite-volume Fock-band bound to actual real-space interacting mirror atoms. This extension is controlled but necessarily retains doublers in the norm-small regime. We also test the complete nearest-neighbor exchange between two interacting atom cells in a 20-mode CAR model.

## 1. Exact normal projection with static gauge variables

Let r=M/J on tangential one-particle Hilbert space, a finite-range self-adjoint Wilson operator (including static gauge links). The truncated SSH/Wilson coupling T maps A_j to A_{j+1}−r A_j for normal layers j=0,...,L−2. Its kernel is exactly the isometric image of

  Z_j=r^j F_L(r),   F_L(r)=[Σ_{a=0}^{L−1} r^{2a}]^(−1/2), j=0,...,L−1.

Indeed recurrence fixes all A_j from A_0; Σ_j Z_j† Z_j=I, and T Z=0. If ||r||≤ρ<1 the positive nonzero singular values of the physical dimensional T (with coefficient J) are at least J(1−ρ): write T=J(S_right−r S_left) on the two normal index spaces, and use ||T†y||≥J||S_right† y||−Jρ||S_left†y||=J(1−ρ)||y||. No translation invariance of r is needed.

### Exponential locality when the Wilson norm is small

Suppose r has tangential hopping range one in a specified graph metric; r^m then has zero entries beyond graph distance m. For ρ<R<1 one has the analytic function inside |z|≤R,

  F_L(z)=(1−z²)^(1/2)(1−z^(2L))^(−1/2),
  |F_L(z)|≤ C_R = sqrt((1+R²)/(1−R²)).

Choose the analytic branches positive at z=0; for L=1 the identity gives F_1=1. Cauchy bounds the Taylor coefficients by C_R R^(−n), uniformly in L. For distance d(x,y) this proves an explicit matrix-element estimate

  |(Z_j)_{xy}| ≤ [C_R ρ^j/(1−ρ/R)] (ρ/R)^max(0,d(x,y)−j).

The exact normal isometry is uniformly exponentially local in both normal depth and tangent distance in this small-norm regime. This bound holds also for matrix blocks with a finite internal dimension. It is not valid across r=1.

If a tangential kinetic operator D fails to commute with r because of static gauge curvature, its compressed physical operator is Σ_j Z_j†D Z_j, generally not D. For C=[D,r], telescoping gives ||[D,r^n]||≤nρ^(n−1)||C||. The Cauchy coefficient bound yields ||[D,F_L]||≤B_F||C|| with B_F=C_R/[R(1−ρ/R)²]. Since ||F_L(r)||≤1 for self-adjoint r, summing yields

  ||Σ_j Z_j†D Z_j−D|| ≤ [ρ/(1−ρ²)²+B_F/(1−ρ²)] ||[D,r]||.

Similarly leakage of D^{⊕L} out of the kernel is bounded by
sqrt(Σ_j (jρ^(j−1)+ρ^j B_F)²) ||[D,r]||, independently of L. Thus the exact free kinetic separation from the prior twist comparator need not survive noncommuting gauge variables, but this controls the purely static operator error. No dynamical gauge or interaction continuum claim is made.

## 2. Wilson crossover forbids a uniformly local all-momentum projection

For translation invariant r(k), at any momentum where r=1 with nonzero directional derivative r', the normalized kernel is uniform z_j=1/sqrt L. Directional differentiation gives z'_j=r'(j−(L−1)/2)/sqrt L. It is orthogonal to z. Hence the derivative of the rank-one normal projector P_L(k)=z z† has exact operator norm

  ||∂_k P_L|| = |r'| sqrt((L²−1)/12).

This grows linearly in L. If the real-space Fourier kernel of P_L had a volume- and L-uniform exponential decay bound in operator norm on its normal block, the first absolute Fourier moment Σ_x |x| ||P̂_L(x)|| would be bounded uniformly (polynomial volume growth); but differentiating its Fourier series shows that moment is at least the displayed derivative. Contradiction. The argument also applies to restrictions to a one-dimensional momentum slice through a simple crossover. Therefore one cannot promote the exact truncated normal zero-mode projection to a uniformly exponentially local physical-band transformation across the crossover. This is an obstruction to that projection, not to locality of the original Wilson Hamiltonian itself. Analytic continuation is consistent: for r(k)=1−cos k, denominator Σ_j r(k)^(2j) has a root at r=e^(iπ/L) with complex k=arccos(1−e^(iπ/L)), imaginary part asymptotic π/L (the P_L entry P_00 alone has the corresponding pole).

The tradeoff has immediate physical meaning. A single Wilson left chirality near the origin requires the normalized normal zero mode to decay left, r<1, while at all unwanted corners it must decay towards the right, r>1. A continuous r then crosses one. If we instead enforce ||r||<1 globally to recover uniform locality and small mirror coupling, every corner remains left localized. For D=α Σ σ_i sin k_i on a periodic cubic lattice with even side lengths, all eight exact Weyl nodes survive in the unperturbed physical block. The interaction corrections bounded below do not establish removal of those extra nodes; the norm-small model converges back to the doubled free dispersion as L→∞. Conversely allowing a crossover leaves the original local mirror interaction viable but precludes the simple uniform local-band reduction. Treating independent momentum atoms would not be a local real-space approximation to it.

## 3. Real-space many-site finite-volume theorem in the controlled (doubled) regime

Take N tangential cubic sites, α-scaled Wilson M and naive tangent D so Mmax=6α and smax=√3 α; J normal hopping. Assume Mmax/J=ρ<1. There is an exact truncated free physical sector Z for **all** N momenta. Since static translation-invariant D commutes M, its compressed Hamiltonian is exactly D. Its remaining massive single-particle modes have gap at least J−Mmax. Place the previous sextic five-charge atom locally on B_last(x) at every real-space site x, not on momentum modes. The unperturbed bath (bulk Gaussian vacuum + product atom vacua) is uniquely gapped by at least d0=min(J−Mmax,g d_A), d_A>1010/1081. Reintroduce B tangential kinetic and coupling to projected massive modes. Even though interactions mix momenta, the full many-body operator norm of the B kinetic is bounded by 5N smax (fill at most one positive energy per flavor and momentum, and similarly negative). Massive coupling is bounded by 10N Mmax by decomposition into each momentum and spin/flavor hopping; this norm bound does not require a product state by momentum. Min-max ensures a unique bath ground gap

  Δ ≥ d0−2(5N smax+10N Mmax).

The exact remaining physical-mode coupling has one-particle singular amplitudes v(k)=M(k) r(k)^(L−1) F_L(r(k)); each is ≤Jρ^L. Thus its global Fock norm ν≤10N Jρ^L. The physical Weyl Fock band has dimension 2^(10N) and total width ≤10N smax. If δ=Δ−10N smax>2ν, full Hamiltonian has a separated lowest band of that dimension, gap ≥δ−2ν and eigenvalue shifts at most ν²/(δ−ν) by the same Schur proof as the prior normal-chain packet. Parity gives zero projected first-order mirror exchange. The result now has genuine local interacting multiple tangential sites, not independent-momentum interaction. Our finite-volume examples take α=.001/N to satisfy the deliberately crude norm conditions up to side 8; this makes the tangent speed decay with N, and preserves eight doubled nodes. It is not a thermodynamic fixed-coupling theorem, nor a regulator of a single Weyl multiplet. Stable-product-state results such as https://arxiv.org/abs/math-ph/0412040 and https://arxiv.org/abs/1109.1588 motivate replacing the extensive norm bound by local estimates, with additional care for the fermionic and gapless sectors. That is a separate future step.

## 4. Actual two-cell interacting surface and controls

The script reconstructs the sextic atom, then places two such atoms on neighboring tangential sites with **all ten** ordinary flavor- and spin-preserving intercell CAR hoppings t(c_A†c_B+h.c.). The full dimension is 2^20=1,048,576; total charge zero and S_z=0 select 5026 occupation states, constructed explicitly with fermionic signs. The global ground remains in this sector for |t|<d_A/20 by exact min-max: the product has unique ground and ||V||≤10|t|. The full gap bound d_A−20|t| is rigorous, whereas the sector's second eigenvalue is a numerical test. Second-order ground shift is computed independently as the exact finite Lehmann convolution −2t²Σ_j Σ_{a,b} w^+_{j,a} w^-_{j,b}/(Δ^+_{j,a}+Δ^-_{j,b}); charge and S_z eliminate cross terms with distinct channels. This tests actual local intercell interaction and response, unlike the previous isolated atom or single-channel exterior simulation. It proves no extended chiral wall continuum.

Primary mirror context: https://arxiv.org/abs/0706.1043 and https://arxiv.org/abs/0901.3402 (mirror anomaly/gap caveats); https://arxiv.org/abs/2608.29963 (Majorana-chain SMG numerical tests). Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python chiral.py for the crossover derivative and Fourier first moment through L64, complex poles, 12 gauge-dressed local operator tests, 16 many-site bound examples and four full two-atom-sector ED controls.
