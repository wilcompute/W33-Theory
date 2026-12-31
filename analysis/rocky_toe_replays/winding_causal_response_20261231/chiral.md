# Exact Green-inertia obstruction for the local five-charge mirror wall, and two atomic self-energy failures

The previous finite full-Wilson construction rigorously gapped the five-charge mirror atom on an even periodic tangential lattice only in a shrinking weak-coupling window. The issue is what can happen at fixed coupling in the thermodynamic momentum torus. This pass establishes a conditional exact obstruction that does not assume a weak perturbation, momentum-independent self-energy, or a separately supplied Weyl effective Hamiltonian. It also constructs two complementary explicit failure mechanisms of simple atomic Green-function embeddings. It is not a universal no-go for interacting symmetric mass generation.

## 1. Local-interaction support of the exact inverse propagator

Work on the same supplied full Wilson slab of finite normal thickness L, but continuous tangential crystal momentum k∈[-π,π]^3 (thermodynamic translationally invariant surface). Each flavor is a two-spin Weyl wall with complex charges q=(-9,-5,-1,7,8). The charge sums and cubes vanish; no q=0 or pair q_i+q_j=0 exists. Assume gauge charge is unbroken (here global U(1), no actual dynamical gauge field is included), translations and proper cubic rotations with spin action are unbroken. Normal and anomalous exact elementary propagators are then charge diagonal and anomalous propagators vanish by charge. No use is made of a quadratic approximation to the many-body interaction.

At each charge q, the free h(k) has the A/B block form

  h(k) = [[I⊗D(k), W(k)⊗I₂],
          [W(k)^T⊗I₂, −I⊗D(k)]],
  D(k)=Σ σ_i sin k_i, W(k)=M(k)I−S,
  M(k)=Σ_i (1−cos k_i),

with S the open normal down shift. All interactions act on the local mirror chirality B_{L−1}(x), as in the sextic model. Split the elementary variables into this interacting B_last (denote b) and all other Gaussian modes f. Gaussian integration implies the exact connected two-point block identities at complex frequency z where inverse blocks exist:

  G_ff = g_f + g_f T G_bb T† g_f,
  G_fb = g_f T G_bb,       G_bf = G_bb T† g_f,

where g_f=(z−h_ff)^−1 and T is the free hopping from b to f. They follow equally from the exact equations of motion of f. Inverting the block matrix gives

  G^-1(z,k)=z−h(k)−P_b Σ(z,k) P_b,

where Σ(z,k) is a 2x2 matrix confined to b: no other block of the exact elementary Dyson self-energy can be changed by the interactions. This is a statement about the external support, not locality in k or frequency: internal loops can produce arbitrary nonlocal Σ. It is valid where defined, and extends to limits where finite. Cubic rotations force Σ(0,0) proportional to identity on the irreducible two-dimensional spin representation if that limit exists.

## 2. Inertia obstruction independent of coupling strength

Suppose the zero-frequency elementary Green inverse of a putative interacting slab is finite and Hermitian on the nonphysical momentum region; this is automatic for a gapped momentum away from any Green zero, via the spectral representation. Assume its self-energy is continuous in k wherever needed on a path from near origin to a nonzero corner, and that at the origin the mirror Green has a finite nonzero value (no mirror pole and no zero). At k=0 the interacting b has no single-particle coupling to any other mode since D=M=0; hence its exact Green inverse is just −Σ(0,0), so Σ(0,0)=μI for some real μ≠0. Define H_top(k)=−G^-1(0,k)=h(k)+P_bΣ(0,k)P_b.

At k=0, the normal J-dimers contribute equal positive and negative eigenvalues; b contributes two eigenvalues μ of one sign, while A_0 is exactly zero. For sufficiently small k≠0, eliminate all other levels by the Hermitian block Schur complement. Their inverse remains bounded (gap min(1,|μ|) at k=0); A_0 couples to them with amplitude O(M)=O(|k|²). Thus the physical 2x2 block is D(k)+O(|k|⁴), with exactly one eigenvalue of each sign for sufficiently small nonzero k. Consequently the number of positive and negative eigenvalues of H_top near the origin is (2L+1,2L−1) when μ>0 and the reverse when μ<0.

At any nonzero Wilson corner, D=0 and M=2r (r=1,2,3). Hence W is invertible and

  H_top = [[0, W⊗I₂], [W^T⊗I₂, B]],

with **arbitrary finite Hermitian** B (in fact B is supported on b, but not needed at this step). Completion of the square via x' = x+(W^T⊗I₂)^−1 B y/2 changes its quadratic form to 2Re(x'†(W⊗I₂)y). This invertible congruence proves inertia (2L,2L), independent of B. A continuous path of finite invertible Hermitian matrices cannot change inertia. Therefore every such path from the small-k sphere to a nonzero corner must encounter a zero eigenvalue of H_top or a failure of finite continuous Hermitian inverse.

A zero eigenvalue of finite H_top implies singular/differentially nonanalytic propagator; if all charged fermion excitations at that momentum had a positive gap, the zero-frequency Green would be finite by Lehmann representation, so it cannot be invertible with inverse singular. The other possibility is a Green zero (divergent inverse), or another nonanalyticity that violates the hypothesis. Thus a fully gapped mirror with only the intended physical pole cannot have a finite continuous everywhere invertible mirror self-energy of this kind. It needs nontrivial Green-zero/singular structure (or different symmetry/interaction support/architecture). In particular merely demonstrating a unique onsite mirror atom with nonzero G(0) is not sufficient.

The theorem is flavor-by-flavor; anomaly cancellation across the five charges does not cancel this inertia argument. It does not rule out gapped mirror sectors with intercell correlations generating singular Σ or charge-preserving interactions elsewhere in the slab. The finite torus in the previous proof has discrete momenta, so this continuity result does not contradict that finite-volume gap; its collapsing weak window is a reminder why interpolation between discrete momenta matters.

## 3. Regular scalar atomic self-energy explicitly creates Fermi pockets

For a comparator replace the exact Σ(0,k) by frequency-independent constant μ I on B_last. This is the zeroth-frequency part of a regular atomic self-energy embedding, not a derivation of the true Σ. For the earlier sextic atom G_j(0) generically nonzero, scaling the atom by g gives `μ_j=−g/G_j(0)`; the static coefficients can be very large. In a helicity σ=± sector at k with s=|sin k|>0,

  det H_σ / det h_σ = 1−μ σ s K(k),
  K(k)= [(s²I+WᵀW)^−1]_{L−1,L−1}.

This is the rank-one determinant lemma and exact free block inverse. Near k=0, sK∼1/s, while at a nonzero corner s=0, K finite. For σ=sgn μ, every origin-to-corner continuous path therefore has at least one additional zero. For large |μ|, near a corner M_c=2r, K_c=Σ_{j=1}^L M_c^(−2j), since the inverse normal shift is a finite geometric sum. Locally in a radial displacement ρ from the corner, M=M_c+O(ρ²), s=ρ+O(ρ³), K=K_c+O(ρ²); the simple crossing produces a Fermi surface at

  ρ=(|μ| K_c)^−1 + O(|μ|^−3),

uniformly in direction for a fixed L. The intermediate value argument works at any nonzero μ, whereas this pocket expansion requires large μ. This is a precise strong scalar-coupling failure: the exact corner gap itself does not guarantee absence of nearby zeros.

## 4. Constructive Green-zero atom and pole-embedding counterexample

To test the opposite case, supply a gauge-invariant local GHZ atom

  |Ω>= (|empty>+|filled>)/sqrt(2),    H_A=−Δ |Ω><Ω|, Δ>0.

The two states have charge zero because Σq=0, spin zero and even parity (ten complex modes). The ground is unique with excitation gap Δ. Its one-body density matrix is I/2 and anomalous correlations vanish, so every independent Majorana grade-two coefficient in H_A is zero. The projector is a higher-order interaction (not the previous pure sextic construction). Every one-particle addition/removal state is orthogonal to Ω, and norms equal 1/2. Consequently its exact normal Lehmann Green function is

  G_A(z)= (1/2)/(z−Δ)+(1/2)/(z+Δ)=z/(z²−Δ²) times identity,

and the self-energy against bare zero orbital is Δ²/z. It has exactly the pole needed to give a Green zero at z=0 despite a fully gapped atom. This is a useful symmetric local atom exhibiting the required singularity, but still not a solution for its intercell wall dynamics.

Embedding this isolated-atom pole into the full free slab as if it were the full self-energy (a Hubbard-I type comparator) is **identically equivalent**, at nonzero z, to adding one auxiliary spinful zero-energy orbital a per flavor on the mirror, coupled by Δ to B_last and eliminating a. The extended quadratic Hamiltonian is

  H_ext = [[I⊗D, W⊗I₂, 0],
           [Wᵀ⊗I₂, −I⊗D, Δ e_last⊗I₂],
           [0, Δ e_lastᵀ⊗I₂, 0]].

At the origin, B_last and a pair together and A_0 remains the physical zero doublet. At each nonzero Wilson corner W is invertible, and an exact zero doublet satisfies B=0, A=−Δ(Wᵀ)^−1 e_last⊗a. For normalized states its original-slab norm squared is

  w=Δ² K_c / (1+Δ² K_c),   K_c=Σ_{j=1}^L M_c^(−2j).

It is strictly positive for every Δ>0. Thus it gives a genuine pole in the original elementary slab resolvent in this approximation (its positive spectral residue is not canceled by the isolated atom's zero), despite being partly auxiliary. Projecting the first derivative of H_ext onto the exact zero doublet gives the Weyl cone w Σ_i σ_i cos(k_c,i) δk_i. Its speed relative to the original supplied cone is w, and chirality is (−1)^r at corners with r π-components. For large Δ, w→1 and this relocated doubler is almost all original slab; for small Δ it is mostly auxiliary but never absent at finite Δ. The origin has w=1 and all eight chiralities sum to zero.

This second control shows why isolated-atom Green zeros alone cannot prove mirror removal. A single local self-energy pole, treated independently of the dynamical wall, supplies compensating nodes in the bare spectral approximation. The true interacting self-energy could have more complicated momentum/frequency structure or nonperturbative composite excitations; the no-go does not rule these out. It identifies what a successful thermodynamic calculation must check: the actual elementary and composite spectral responses, singular self-energy geometry, and a uniform mirror spectral gap while coupling to gauge fields.

## 5. Replay and primary literature

Run OPENBLAS_NUM_THREADS=1 python chiral.py. It tests 90 regular-self-energy cases through L12, three corner orders and six positive/negative scalar μ values, verifies the distinct inertias with additional continuous random spin matrices, solves the determinant-lemma crossings and verifies ordinary eigenvalue zero residuals. The GHZ atom has all 190 grade-two expectations zero and exact addition/removal weights, and the pole-embedding verifier tests 160 thickness/gap/corner combinations, checks two zero modes, original spectral weight and velocity Gram, and computes the oriented triple trace to certify chirality. Everything here is either an analytic conditional theorem or a finite exact/numerical comparator; there is no claim of solving the uncontrolled full interacting propagator.

Relevant primary literature: Golterman/Shamir https://arxiv.org/abs/2505.20436 and https://arxiv.org/abs/2603.15985 formulate related general interacting Nielsen–Ninomiya constraints; Gurarie https://arxiv.org/abs/1011.2273 and Essin/Gurarie https://arxiv.org/abs/1104.1602 discuss Green zeros and bulk-boundary invariants. The result here is a direct support-and-inertia proof for this specific full Wilson boundary architecture, plus explicit analytic failure of regular and pole atom embeddings. It complements rather than replaces those established frameworks.

## 6. Exact corner-pole theorem even for the actual frequency-dependent self-energy

A stronger consequence of the support identity is available without the atomic approximation. At a nonzero corner D=0 and W is invertible; include spin in W. Suppose the **true** Dyson self-energy on B has a simple Laurent pole Σ(z)=R/z+B(z), where R is nonzero positive semidefinite and supported on the mirror b, and B(z) stays bounded as z→0 along imaginary frequencies. (Positivity of the residue is explicitly a theorem hypothesis.) Direct Schur elimination of the A block gives the exact identity

  z G_AA(z)=I−W[W†W+R+z B(z)−z²I]^−1 W†.

Consequently

  lim_{z→0} z G_AA(z)=I−W(W†W+R)^−1W†
                       =I−(I+W^(−†) R W^−1)^−1.

This is positive semidefinite and has rank rank(R). Since Lehmann Green functions have a finite spectral measure, this nonzero residue is a zero-energy elementary spectral atom (a pole on A), not just an eigenvalue of a static surrogate. For R=Δ² P_b its nonzero spin weights reduce exactly to the w formula above. All bounded regular frequency corrections drop out. Thus in the present B-only interaction architecture a successful self-energy with simple positive Green-zero poles must avoid nonzero Wilson corners if those corners are to remain gapped. Uniform placement of the simple pole in momentum cannot work, even if the dynamical self-energy were known exactly. The general inertia result requires some singularities *along paths* to the corners, while this corner theorem forbids placing these particular singularities *at* the corners. Their topology and momentum selectivity matter. The additional 24 matrix tests vary thickness, corner mass, pole rank and arbitrary bounded Hermitian regular terms, verify positive residue and exact rank, and test the Schur limit.
