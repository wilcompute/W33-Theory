# Momentum-selective mirror self-energy: exact dark Wilson corners, spectral scaling, and charge/determinant obstruction

The preceding full-Wilson local five-charge wall work proved that a finite continuous zero-frequency self-energy supported only on the mirror B_last cannot remove all extra nodes, and that a simple positive Laurent self-energy pole at nonzero Wilson corners necessarily creates original-slab poles there. We now construct an explicit **local finite-range dispersive-auxiliary comparator** that places a self-energy pole at the origin but not at any unwanted corner. It succeeds in hiding the unwanted exact-corner poles from the elementary propagator and suppresses their low-energy residue to arbitrarily high order. We then calculate why this does not establish physical particle decoupling: conserved charge and the auxiliary determinant give a sharp independent discriminator. This is a supplied quadratic pole representation, not a derivation of the actual many-body sextic mirror self-energy.

## 1. Local momentum-selective pole

Use the same full Wilson slab per one of the five distinct anomaly-free charges q=(-9,-5,-1,7,8):

  D(k)=Σ σ_i sin k_i, s=|sin k|, M(k)=Σ_i (1−cos k_i), W=M I−S,

with S the open down shift over L normal layers. Chirality A has +D, B has −D, and normal hopping from B to A is W. Introduce a supplied spinful auxiliary orbital a with +D(k), on the mirror, of the same charge q, and a real scalar coupling

  v(k)=Δ ∏_{i=1}^3 [(1+cos k_i)/2]^p,   Δ>0, p positive integer.

This is a finite trigonometric polynomial: in real tangent space its hopping has coordinate displacement at most p in each direction. It is invariant under proper cubic symmetry, local for fixed p, and charge-preserving with the same charge assignment on a and b. Static gauge-covariant versions can dress these hoppings by charge-dependent Wilson lines; no dynamical gauge theory is supplied. Integrating the free a exactly yields the elementary Dyson self-energy on B_last,

  Σ(z,k)=v(k)^2 (z−D(k))^−1.

At the origin, v=Δ, D=0, so Σ(z,0)=Δ²/z. At each other Wilson corner v=0 exactly, so the self-energy pole residue vanishes there. Near a corner with r nonzero π-components, v=O(|δk|^(2pr)), and ||Σ(0,k)||=O(|δk|^(4pr−1))→0; near origin the spin-valued static limit need not be finite and scalar. This avoids both sufficient-obstruction hypotheses of the preceding packet. It does not assume a constant atomic self-energy pole.

Reorder the A+a orbitals together in the plus-chirality space. Write the rectangular normal coupling

  C(k)=[ W(k); v(k)e_last^T ],    size (L+1)×L.

The extended Hamiltonian is

  H_ext(k)=[[I_(L+1)⊗D, C⊗I₂],
            [C^T⊗I₂, −I_L⊗D]].

C has full column rank at every k: W is invertible whenever M>0; if M=0 (origin only), W=−S has one-dimensional right kernel e_last and v=Δ lifts it. Thus all singular values σ_j(C)>0. Singular-value decomposition gives the exact spectrum, one unpaired Weyl spinor E=±s and L massive pairs E=±sqrt(s²+σ_j²), each latter sign twice. This is a globally valid all-momentum algebraic solution of the auxiliary embedding, not near-origin perturbation theory.

At M>0, the unpaired normal vector (A,a) is proportional to

  (−v(W^T)^−1 e_last, 1),       B=0.

Its original-slab spectral weight is exactly

  w(k)=v(k)^2 K(k)/(1+v(k)^2 K(k)),
  K(k)=Σ_{j=1}^L M(k)^(−2j),

from the finite inverse shift series. At origin the unpaired vector is exactly A_0 and w=1. At every nonzero Wilson corner v=0, M>0, hence w=0: the full extended quadratic Hamiltonian still has a zero doublet, but that doublet is purely auxiliary. There is **no exact-corner pole** in the elementary slab resolvent there, since its residue is zero. The original mirror at the origin is paired with a. Importantly these are statements about the elementary spectral measure, not the full charged spectrum.

### Uniform massive-band gap independent of normal thickness

Fix any positive Δ and finite p. Choose 0<s0<1 sufficiently small, c0=sqrt(1−s0²), v0=Δ[(1+c0)/2]^(3p), m0=3(1−c0) so min(1,v0)>m0. If s≥s0, all massive energies have magnitude at least s0. If s<s0, all |cos k_i|>c0. In any nonzero-corner sign sector, at least one cos negative implies M≥1+c0 and σ_min(W)≥M−1≥c0. In the all-positive sector, M≤m0 and v≥v0. At M=0 but the same v, σ_min(C_0)=min(1,v), so σ_min(C)≥min(1,v0)−m0 by the singular-value triangle inequality. Hence an explicit **volume- and L-independent** massive-band gap is

  g0=min(s0,c0,min(1,v0)−m0)>0.

For the tested Δ≥.3, p≤3, s0=.2 suffices. This leaves exactly eight ungapped full Weyl doublets at the eight corners; all other bands are rigorously separated. No free high-band gap collapse is being used to obscure doubling.

## 2. Arbitrarily soft elementary spectral leakage is still not a mirror gap

Near a nonzero corner c with r π-components, write δ=k−c. For each π component (1+cos(π+δ_i))/2=δ_i²/4+O(δ_i⁴), while the other factors tend to one. Therefore

  w(c+δ)=Δ² 16^(−pr) K_c ∏_{i in π components} δ_i^(4p) [1+O(|δ|²)],
  K_c=Σ_{j=1}^L (2r)^(−2j).

This multiplicative expansion is valid even on form-factor nodal planes by continuity (there weight is exactly zero). Generic directions give power 4pr. For a physical lattice spacing a→0 and fixed physical momentum p_phys near a corner, δ=a p_phys and elementary weight O(a^(4pr)). Thus any fixed finite-energy elementary spectral measurement can become insensitive to the unwanted corner branches in the continuum comparator. The exponent can be raised arbitrarily by increasing fixed finite tangent hopping range p. This quantifies one route to an apparently single Weyl propagator without actual decoupling.

A strict positive elementary spectral gap in an open neighborhood of a nonzero corner does not follow. Every open corner neighborhood contains k with v(k)≠0 and s arbitrarily small, and the original spectral measure has a positive pole residue there. More generally, a nontrivial finite-range scalar v is an analytic trigonometric polynomial, and cannot vanish identically on an open neighborhood without vanishing everywhere. Thus within this simple auxiliary architecture a finite-range form factor cannot produce a strict elementary gap in the undesired cones; it can only suppress their residue.

The integrated low-energy elementary weight of one sign of the unpaired band near corner c, using dk/(2π)^3, has exact asymptotic

  I_c(ε)= C_r ε^(3+4pr) [1+O(ε²)],
  C_r=Δ²16^(−pr) K_c/(2π)^3
      × [Γ((4p+1)/2)^r Γ(1/2)^(3−r) / Γ(1+(3+4pr)/2)].

The Dirichlet-ball integral follows by integrating ∏ |x_i|^(4p) over the unit 3-ball, since s=|δ|+O(|δ|³). The origin instead has w→1 and leading ε³/(6π²). The code tests radial exponents and the ball integral independently (Monte Carlo). This is a quantitative spectral rather than combinatorial distinction.

## 3. Conserved charge makes the hidden states physically visible

If a is a **physical** auxiliary fermion of the same charge as required to couple to b while preserving global U(1), then each normalized unpaired state has charge q, regardless of w. The physical charge operator acts as qI across A,B,a. In a gauge-covariant extension, the uniform-current velocity of a simple nondegenerate unpaired band is exactly ∂_(k_i)E by Hellmann–Feynman; for E=+s, it is sin k_i cos k_i/s, independent of w. The finite-difference operator current controls in the verifier check this directly with the full normalized eigenvector. Consequently hiding a pole from one subset of elementary operators cannot hide its thermodynamic conserved charge response in this explicit local charged Hamiltonian.

For example at zero chemical potential and low temperature T, the exact unpaired-band static susceptibility per tangential volume is

  χ(T)= 2 q²/T ∫_BZ f(s/T)(1−f(s/T)) dk/(2π)^3,

where f(x)=1/(e^x+1). All eight cones have speed one and contribute equally. Since ∫_0^∞ x² f(x)(1−f(x)) dx=π²/6, the leading continuum susceptibility is

  χ(T)=8 q² T²/6+O(T⁴),

with massive bands exponentially suppressed at fixed L by g0. For the five flavors sum q²=220, so the intended single-family coefficient would be 220/6, whereas the full extended model gives 8·220/6. Neither anomaly freedom nor arbitrarily small elementary residue changes this factor. Direct BZ quadrature at T=.03 gives χ/(q²T²)=1.341223 versus asymptotic 8/6=1.333333; the remaining error is finite-temperature lattice curvature and quadrature. This charge response is proved for the explicit charged quadratic comparator; in an interacting theory the auxiliary pole representation is not automatically a physical independent field, and its actual vertex/charge response must be calculated rather than assumed.

## 4. Auxiliary determinant matters: dropping it cancels even the physical leading cone

The exact finite matrix Schur identity at every k and complex z where inverses exist is

  det(z−H_ext) = det(z−D_aux) det G_elem^-1(z,k),

where G_elem is the elementary slab block propagator with the above momentum-selective self-energy. The full determinant factorizes by the exact spectrum as (z²−s²)∏_j (z²−s²−σ_j²)^2. Since det(z−D_aux)=z²−s², division gives the exact determinant of the elementary inverse

  det G_elem^-1(z,k)=∏_{j=1}^L (z²−s²−σ_j(k)²)^2.

There is **no Weyl determinant factor**, despite the original elementary resolvent having a genuine physical pole at the origin. There its pole is canceled in the determinant by a mirror Green zero. At any common scalar charge chemical potential μ the identity continues with z→z+qμ. Hence a thermal/gauged determinant based on *only* the Schur effective inverse, discarding the auxiliary determinant, has the massive-band free-energy response; at fixed L susceptibility is exponentially small as T→0, with no leading q²T²/6 physical Weyl coefficient. Keeping the auxiliary determinant gives eight charged cones. The exact ratio thus distinguishes two inequivalent functional measures that can be associated with the same elementary inverse.

This is a direct concrete warning: choosing a momentum-selective self-energy to manufacture a desired elementary propagator does not fix the dynamical gauge response or the physical degrees of freedom. In the actual Gaussian completion the auxiliary determinant is required by integrating out the charged a field; omitting it defines a different nonlocal model and does not prove a legitimate microscopic chiral regulator. Likewise a true many-body self-energy does not by itself dictate the partition function or vertices. A successful local interacting sextic wall must independently derive a mirror spectral/charge gap and a consistent microscopic Ward-current response, not merely suppress elementary doubler residues.

## 5. Reproducibility and primary research context

Run OPENBLAS_NUM_THREADS=1 python chiral.py. Tests 360 normal-thickness/filter-power/coupling/corner combinations, exact zero-mode multiplicities and original residues; 144 random momenta with independent full-matrix current finite differences; 27 radial scaling cases and 9 ball-integral controls; uniform massive gap lower bounds for 45 parameter choices; 900 direct Schur determinant checks and continuum charge susceptibility. All assertions passed. The actual interacting sextic atom is not claimed to have this Σ; this is a deliberately exact finite-range pole comparator inspired by the self-energy necessity theorems. Related primary work: Wang et al. https://arxiv.org/abs/1109.6292 on auxiliary pole expansions, Golterman/Shamir https://arxiv.org/abs/2311.12790 on gauge responses of propagator zeros and https://arxiv.org/abs/2505.20436 and https://arxiv.org/abs/2603.15985 on interacting Nielsen–Ninomiya constraints. The project-specific contribution is the explicit Wilson-compatible momentum filter, exact residue exponents and full-spectrum/thermodynamic determinant distinction.
