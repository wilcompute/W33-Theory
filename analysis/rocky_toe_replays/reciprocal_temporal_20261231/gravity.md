# Reciprocal matter repair by geometry momentum, and the next local bracket obstruction

## Baseline and scope

The prior native Freudenthal comparator (endpoint-coupled gravity; 7 squared edge lengths per cell, g=I-J/4) has exact linear constraint preservation, normalized long-wave Einstein spatial and DeWitt kinetic tensors, and an exact arbitrary-lapse leading normal-normal gravitational bracket. Its ordinary seven-link, endpoint-averaged scalar matter Hamiltonian exhibited a rank-seven vs rank-three shared-shift obstruction and an exact four-lapse-pair witness. This pass provides an explicit finite-range, inversion-even and time-reversal-even **cubic geometry-momentum/matter repair** which cancels that obstruction for arbitrary lapses at scalar-quadratic order around flat q=p_g=0. It also derives a separate stronger obstruction to the next spatial-normal bracket. No complete nonlinear gravity, autonomous information law, or experimentally observed TOE is claimed.

## 1. Previous Laurent identities and the matter obstruction

In Fourier variables z, w for vertex lapse fields, let p=z^e, t=w^e for each binary edge direction e. Define S(z)=diag(1+z^-e), D(z)=diag(1-z^-e). The supplied linear curvature gradient is r(z)=H(z)c(z), where c_e=l_e²(1+z^e). Its symmetric vertex kinetic is M=S† A S+D† B D. The previous normalized endpoint choice obeys the exact identities

 u_e(z)=(A S r)_e=z^e+z^-e−2,
 v_e(z)=(B D r)_e=z^e−z^-e+e·W(z),

where W is a native fourteen-shift odd vector difference polynomial, W=−2ik+O(k³) for z=exp(ik). Define Δu=u(z)−u(w), Δv=v(z)−v(w), ΔW=W(z)−W(w), and P=(zw)^e. For the physical ADM curvature potential sign −C_g, the leading gravitational normal bracket is D_g(ξ) with ξ=+g^-1ΔW/2. This relation is exact and local even when P=1.

The native scalar comparator consists of one canonical pair φ_x,π_x per vertex, volume v0=1/2, and positive edge weights w_e=3/8 for Hamming weight 1 or 3, 1/8 for weight 2. Its local lapse Hamiltonian is

 H_m(N)=Σ_x N_x π_x²/(2v0)+Σ_(x,e) w_e(N_x+N_(x+e))(φ_(x+e)−φ_x)²/4.

Let J_e(x)=(π_x+π_(x+e))(φ_x−φ_(x+e)). The bare matter normal bracket is

 {H_m(N),H_m(M)}=Σ_(x,e) [w_e/(2v0)](M_x N_(x+e)−N_x M_(x+e)) J_e(x).

For Fourier lapses the coefficient is (p−t)(zw)^x. At opposite frequencies its seven independent directional-current channels cannot be represented by a common three-component gravitational shift. Importantly, that obstruction applied to a matter Hamiltonian independent of gravitational momentum.

## 2. Exact reciprocal normal-bracket repair

Define the cubic interaction (linear in p_g, bilinear in φ,π)

 H_mix(N)=Σ_(x,e) N_x w_e/(8v0) [
       (A S p_g)_e(x) (J_e(x)−J_e(x−e))
      +(B D p_g)_e(x) (J_e(x)+J_e(x−e)) ].

Both factors are finite-range vertex stencils. Under inversion x→−x, the squared-length momentum p_e(x) maps to p_e(−x−e), S is even and D odd; J_e(x) maps to −J_e(−x−e). Consequently the H_mix density is inversion-even. Time reversal flips p_g and π but not φ, making H_mix even. It vanishes in value at p_g=0, but its derivative with respect to p_g remains nonzero, so matter drives the geometry coordinate velocity. This is a chosen reciprocal Hamiltonian coupling, not an independently forced microscopic interaction.

With PT=zw the factor of J_e(x−e) under the Fourier lapse product is P. The leading cross bracket of −C_g and H_mix contributes

 − w_e/(8v0)[(1−P) Δu_e +(1+P) Δv_e] J_e(x) (zw)^x.

Use the scalar Laurent identity

 (1−pt)[p+p^-1−t−t^-1]+(1+pt)[p−p^-1−t+t^-1]=4(p−t).

Then raw matter plus cross bracket simplifies exactly to

 − w_e/(8v0)(1+P) (e·ΔW) J_e(x) (zw)^x.

This is the symmetric matter displacement generator

 D_m(ξ)=−Σ_(x,e) w_e/(4v0) (e^T g ξ_x) [J_e(x)+J_e(x−e)]

with **the very same ξ=+g^-1 ΔW/2** as pure gravity. Thus the seven matter current directions reduce consistently to three geometry shifts in the normal bracket. No inverse differential operator, denominator in Fourier phase, limit, or fitting is required. The proof covers arbitrary vertex lapses by linearity. The scalar generator has the correct continuum normalization: Σ w_e ee^T=v0 g^-1, so with slowly varying φ and π, D_m≈Σ π ξ·∇φ. At q=p_g=0 the cross term involving the linear curvature is the only additional O(φπ) term arising from H_mix; other mixed terms are higher order or vanish there. This does not prove the O(qp), p_g-dependent matter brackets or full nonlinear closure, and the cubic coupling by itself does not ensure boundedness of the full Hamiltonian at arbitrary amplitudes. The previously certified pure kinetic stability is not a proof of interacting global stability.

36 random arbitrary real lapse and field configurations on 3³, 4³ and 5³ periodic lattices were checked by direct local gradients and independent finite differences in p_g. Maximum full corrected bracket residual 1.69e−14, independent bare scalar gradient residual 2.13e−14, inversion residual 3.55e−15, time reversal exact numerically, finite-difference cross residual 5.56e−12. In the old four-pair zero-gravity-shift witness, the scalar bracket before correction was −921/1096 ≃−0.8403284671532848; correction is equal and opposite and the new total is zero. The exact Laurent identity constitutes the proof, not the tests.

## 3. A stronger next obstruction: constant spatial shift versus variable lapse

The just-constructed momentum generator with constant ξ reduces to

 D_m(ξ)=Σ_x π_x (L_ξ φ)_x,
 L_ξ=Σ_e [w_e/(2v0)] (e^T g ξ)(T_e−T_-e),

where T_eφ(x)=φ(x+e). It is real skew-adjoint and translation-invariant. Consider flat q=p_g=0, φ=0, and arbitrary π. The mixed H_mix term vanishes, and the supplied pure gravitational constant-shift generator vanishes at linear order (G(0)=0). With the supplied quadratic momentum-independent D_m, the scalar part of the next spatial-normal Poisson bracket is

 {D_m(ξ),H_m(N)}=−(1/v0)Σ_x N_x π_x (L_ξ π)_x.

This is bilinear in π at distinct sites. In contrast H_m(δN) at φ=0 is diagonal in π for an onsite kinetic and field-independent lapse resmearing. Explicitly take ξ=e_z, N=δ_0, π_0=1, π_(0,0,1)=±1. The left bracket gives ∓9/16 exactly; every H_m(δN) gives identical values for both sign choices. At this phase point D_m itself vanishes, so a supplied pure shift on the right cannot fix it.

Could another local geometry-momentum term in D repair it? A stronger small-lapse argument rules out **any uniformly finite-range cubic p_g π² correction to the displacement generator while retaining this quadratic matter representation and regular scalar lapse Hamiltonian**. Let λ(s) be the symbol of L_ξ. For lapse N_k, matter momentum pair s,t=−s−k, the Poisson coefficient is proportional to λ(s)+λ(t)=λ(s)−λ(s+k). A common field-independent lapse resmearing gives a coefficient depending on k only, not on s. A new finite-range p_g π² term in D brackets with linear −C_g(N_k) to give a coefficient proportional to r(k). The exact Laurent identities r(1)=0 and ∂r/∂z_a|_(z=1)=0 imply O(k²). Every fixed finite-range coefficient is bounded in k and cannot compensate an O(k) s-dependent derivative.

For ξ=e_z and k along z, ∂λ/∂k_z at s=0 is +i, whereas at s=(0,0,π) it is −i, since every contributing edge has e_z=1 and the cosine changes sign. Thus the difference is first order 2ik (formal Laurent derivative 2, exact symbolic check). Both even-box momenta are accessible on arbitrary large even tori. This rules out any fixed finite-range correction of the stated p_gπ² type: the mismatch cannot vanish for all arbitrarily small lapse momenta at fixed lattice spacing.

The same reason applies if the ππ scalar kinetic is generalized to a regular translationally invariant finite-range kernel smeared locally by N, with Fourier coefficient K(k;s,−k−s) and K(0;s,−s)>0 for all s. The bracket multiplies K by λ(s)−λ(s+k), so dividing by K preserves the O(k) discrepancy, and finite-range curvature-cross repairs remain O(k²). More generally a differentiable periodic nonzero translation symbol could only satisfy the common-resmearing condition if ∂λ/∂s were independent of s; periodicity forces a constant symbol (zero for a skew difference). This is a finite-wavelength Leibniz-type obstruction, not a failure of the low-momentum continuum tensor. It assumes the supplied scalar shift representation and regular single-site canonical scalar, translation invariance and fixed local coefficients, a field-independent lapse resmearing at the considered order, and the unchanged flat gravitational linear curvature constraint. It is not a no-go for embedding variables with different shift action, nonlocal or band-limited product, extra auxiliary fields, or a radically changed microscopic law.

## 4. Implications and replay

The previous seven-current obstacle is now constructively removed at its precise scalar-quadratic normal-normal order by a local cubic reciprocal interaction. This also makes clear why solving the rest of the lattice hypersurface algebra is a separate and difficult problem. A working next architecture must change the finite-lattice shift/product representation, not merely tune increasingly many local coefficients coupling curvature momentum to matter. The small-lapse test pinpoints the obstruction at O(k) in lapse wavevector, while curvature corrections from r begin at O(k²). One promising route is a covariant embedding coordinate or enlarged field algebra in which the correct shift representation acts on variable geometry and its projection to scalar fields, rather than using fixed periodic scalar differences on a rigid lattice. This is a proposed research direction, not a claimed repair.

Relevant primary literature: Kato, Sakamoto and So, No-Go Theorem of Leibniz Rule and Supersymmetry on the Lattice, https://arxiv.org/abs/0810.2360, addresses translation invariance/locality/Leibniz in lattice products; Bonzom and Dittrich, Dirac’s discrete hypersurface deformation algebras, https://arxiv.org/abs/1304.5983, gives exact representations in specified geometric sectors. The present normal-bracket compensation and curvature-order obstruction are specific to the native endpoint Freudenthal comparator, not general novelty claims about the lattice Leibniz obstruction.

Run OPENBLAS_NUM_THREADS=1 python gravity.py. Requires NumPy and SymPy. It reconstructs the previous rational curvature and endpoint kernel from scratch, verifies the bivariate Laurent repair, tests all symmetry and real-space brackets above, and checks the exact small-lapse order witness. Replay matches gravity.json; all assertions pass.

Parallel context checked at master 00f0ee0 (Life v0.85, preceding arbitrary-lapse packet). Its universality.md obtains a local quartic fixed-charge conformal compensator selecting the uniform rescaled modulus and common massive scalar/Maxwell acoustic cone on supplied geometry. That is complementary: the present scalar repair/obstruction concerns independent-lapse Poisson algebra and reciprocal momentum coupling at finite wavelength, which is not implied by conformal mass-shell matching. Neither result removes the other's scope limitations. No completed new Claude Pass13156 was visible at this commit.
