# Bounded matter patches and macroscopic relative reservoir: exact block-Coulomb comparator, activation tradeoff and three native families

## Context and scope

Continues the previous compact fractional charge-lattice obstruction and conditional Villain perimeter theorem (see [fractional activation packet](https://github.com/wilcompute/W33-Theory/tree/master/analysis/rocky_toe_replays), previous compact reports). A globally refined magnetic lattice Z·1 + A/K forbids a genuine unit-diagonal electric character supported on any proper subset for K>1. We now construct a blockwise alternative with finite matter patches and a large reservoir, classify its actual compact charge lattice and residual gauge kernel, prove a block activation obstruction and then a controlled escape when the number of charge-local patches is fixed. Primary general context: [Gaiotto et al., generalized symmetries](https://doi.org/10.1007/JHEP02(2015)172), [Arkani-Hamed–Cohen–Georgi, dimensional deconstruction](https://arxiv.org/abs/hep-th/0104005), [Guth's conditional Villain perimeter theorem](https://doi.org/10.1103/PhysRevD.21.2291). All branch and Higgs architecture choices remain explicit.

## 1. Blockwise arithmetic-neutral lattice and genuine bounded-support charges

Partition connected fibre Y into blocks B_b of size m_b, sum m_b=N. Each block's period lattice L_b=Z1_b + A_(m_b−1)/K_b, with integer block mean n_b and zero-sum fractional relative branch. L_0=direct sum L_b. Impose integer **global** mean as well:

    L_B={n∈L_0:sum_b m_b n_b=0 mod N}.

This is full rank, includes all common integer lifts, and decomposes as Z1 plus a full relative lattice in 1^perp. Let g=gcd_b m_b. L_0/L_B≅Z_(N/g) by the residue map n↦sum m_b n_b modN (the image is multiples of g). The compact torus character lattice is

    L_B^* = L_0^* + Z(1/N)1,
    L_0^* = direct sum_b [ Z u_b + K_b P_b Z^(m_b) ],
    u_b = 1_b/m_b, P_b=I_b−1_b1_b^T/m_b.

Pairing with L_B shows u_b is a genuine electric character, supported only on block B_b, with unit global diagonal charge. This does not depend on K_b and avoids the previous global support no-go. Note a single site source e_y for m_b>1 still fails within a refined block, except for appropriate multiples. If u_b is not introduced as a fundamental matter field, an actual composite construction is needed.

### Dressed composite option

For a single matter block of size m, consider partons of charge e_i/m, each not genuine in G_(m,K). Enlarging electric character lattice to admit them replaces compact torus by a finite cover: its magnetic lattice L'⊂L_(m,K) with n_i/m∈Z all i. For n=q/K with sum q divisible mK, the kernel L_(m,K)/L' is

    H={r∈(Z_(mK))^m:sum r=0 modmK}≅(Z_(mK))^(m−1).

Each parton transforms by the character exp(2pi i r_i/(mK)). Their product over all m is exactly H-neutral and has combined charge u_b; for odd m, a composite of m fermionic constituents can be fermionic. This is a precise finite discrete dressing/selection mechanism. It does not establish that the constituents can propagate as isolated local particles in the quotient, that an internal H gauge dynamics binds the composite at low energy, or that its chiral representation is correct. The ungauged cover does have different magnetic lattice; quotient/dressing and binding cannot be inferred from mere charge addition. For the full hybrid lattice, block-local composite u_b remains genuine after global mean restriction (a further magnetic sublattice).

## 2. Exact conditional N-fold Coulomb theorem with genuine bounded-block probe

Use same gauge-fixed finite mixed-stiffness Villain comparator as before, but magnetic lifts in L_B. Its real decomposition n=nbar 1+z has nbar integer and z in some centered full-rank relative lattice Λ_B; independent product by the lattice splitting. Gauge field a=A1+r, relative stiffness κL. For a conserved contractible simple Wilson loop J and any genuine electric character e with q=sum e_i, its diagonal factor sees charge q, and relative source v=P e. After integrating the relative real links, same V and alpha formulas hold:

    M=β d*d+κL, Q=η L +(2π)^2[βI−β²d M^-1 d*],
    V=<v⊗J,M^-1(v⊗J)>, alpha=2πβ d M^-1(v⊗J).
    W_e = W_Villain,Nβ,q · exp(−V/2) chi_ΛB(alpha).

Poisson-Jensen for arbitrary centered full lattice Λ_B gives chi≥exp(−alpha^T Q^-1 alpha/2)>0. On every exact external mode s and nonconstant fibre mode λ, at η≥0,

    1/(βs+κλ)+βs/[κλ(βs+κλ)] = 1/(κλ),

the same variance plus characteristic quadratic estimate. Therefore

    W_Villain,Nβ,q exp[-(v^T L^+v)||J||²/(2κ)] ≤ W_e ≤ W_Villain,Nβ,q.

For e=u_b, q=1; ordinary four-dimensional Villain criterion Nβ>1/.168 implies conditional rectangular perimeter lower bound. Native β>0.0002175578 suffices under the supplied hard arithmetic constraints. All relative block-flux and intra-block fractional modes are included; η may vanish. This is the established gauge-fixed/noncompact-relative comparator with magnetic lattice restrictions. The lattice also defines a genuine compact torus character e=u_b; an actual fully compact relative action with appropriate Higgs/mixed lift summation would need its own proof. No unrestricted finite-penalty thermodynamic claim.

Relative block-uniform charges need NOT pay the former K² contact cost: their coupling is independent of K. Tree-level relative contact/diagonal ratio bound follows as before with G_bb'= (P u_b)^T L^+P u_b'. A finite-size block charge thus retains unit long-range diagonal coupling and a bounded contact coefficient.

## 3. Actual native three-patch construction and equal Green response

Reconstructed augmented polar graph (N=27360,E=85050). Its 23625 degree-four vertices have 1575 components of 15 sites each (9 flags plus 6 triangle centers, subdivision K3,3). Select components 0,7,16, greedily maximizing distance to prior chosen sets (ties smallest index). Complement is one connected reservoir of 27315 sites, verified by connected-components traversal. The corresponding singular two-spaces are {0,1,2,3}, {0,1,32,33}, {0,1,102,103} in the prior polar integer representation. Non-common basis vectors 2,32,102 have pairwise nonzero form B and are independent modulo common point 1 (xor=68, neither 0 nor1). All are singular and orthogonal to the common singular point. Thus permuting the three extra generators fixes their quadratic Gram data and induces an isometry of this four-dimensional subspace. By Witt extension in the nonsingular ambient binary split quadratic space, each permutation extends to an orthogonal symmetry. Hence the three chosen blocks admit all S3 permutations (extensions need not form a chosen strict group section), preserving their complementary reservoir. This is actual native symmetry, not a fitted family label.

For each block define u_b uniform on its 15 sites, zero elsewhere. Compute x_a=L^+P u_a by sparse conjugate gradient, G_ab=<P u_b,x_a>. Results:

    diagonal a=.0979559735700404
    all off-diagonal b=.000150526138634813
    singlet a+2b=.0982570258473100
    doublet a−b=.0978054474314056.

Equality of diagonals and of offdiagonals follows EXACTLY from the S3 permutation action, not numerical agreement. Computed values floating; maximum linear residual 1.265e−14 and a posteriori error estimate ||P u|| ||r||/.15<2.177e−14 ignoring arithmetic roundoff. Thus same universal long-range photon residue 1/N for each diagonal-unit source, relative massive contact self coefficient vs photon 2680.075 p²/m² and off-diagonal 4.118395 p²/m². Sufficient 1% massive self correction condition p/m<.00193164. The relative Green singlet/doublet splitting is only about .46%, not a three-tier mass hierarchy. This furnishes an actual incidence-derived three equal-charge patch symmetry. Distant choices alone do not derive chiral families or their kinetic/flavour interactions.

## 4. Compact Higgs quotient and remaining unavoidable collective charges

The compact L_B group covers L_0 group by Z_(N/g). Condensate native intra-block root charges K_b(e_i−e_j) generate K_b A_b (each block connected), and interblock difference Higgs u_b−u_c on any connected block graph generates all integer block-charge vectors sum zero. Quotient neutral-electric character lattice by these condensate charges:

    H_rem ≅ (product_b Z_(m_b)) × Z_(N/g).

Proof: in each relative block, K_b W_b/K_b A_b ≅ Z_m_b via sum of integer weight representative modm_b. Block-total neutral currents are generated by u_b−u_c. The extra quotient generator v=1/N1−u_b0 has exact order N/g mod old lattice; (N/g)v=Σ_b (m_b/g)u_b−(N/g)u_b0 is an integer neutral block combination and therefore a Higgs charge. This splits the finite quotient. Compact Higgs kernel U(1)_diag × H_rem (as compact Abelian group), no conclusion about deconfined topological order or dynamics.

Entire fibre partition into 1575 low components and 3735 singleton hubs gives finite H_rem=Z15^1575 × Z27360. The sparse matter-patch plus reservoir case m=(15,15,15,27315), g=15 gives

    H_rem=Z15^3 × Z27315 × Z1824.

One can eliminate each small block residual Z15 by supplying block-supported weight Higgs K_b P_b e_i (support all 15 sites); the reservoir residual is much more difficult. Moreover if e=e^0+(t/N)1 vanishes at even one coordinate in a block of size m, every coordinate of e^0 there is congruent to −t/N mod integers, and block electric total must be integral. Hence m t/N∈Z. Vanishing at even one reservoir coordinate forces 608|t, since gcd(27315,27360)=45. Such charges generate at most order3 subgroup of extra Z1824, so at least order608 quotient remains. Vanishing on any matter-block coordinate forces t≡0 mod1824. Full removal of the extra collective cyclic factor therefore requires extensive support reaching all reservoir vertices and all small blocks for a generator with primitive class. This is independent of gradients. A complete physical theory needs a collective Higgs/dressing mechanism or acceptable residual gauge sector; not all discrete factors automatically become physical massless particles.

## 5. Sharp block-locality versus monopole activation bound

For a fractional sheet branch path from all common 0 to all common 1, suppose block b has integral mean n_b at all valid configurations; allow finite soft block mean constraint, with cost ≥Delta per block violation (local modular incidence implementation guarantees at least one vertex defect for fractional mean). Let max block size m_max and V number of blocks with nonintegral means. At midpoint global mean 1/2, variance of sheet values ≥Σ_b m_b(n_b−1/2)^2 by Jensen; all valid blocks contribute ≥m_b/4. Hence for the graph scalar gap λ>=.15,

    H_grad+H_Gauss >= J λ (N−m_max V)_+/4 + Delta V
                    >= N min(J λ/4, Delta/m_max).

This holds whatever the intra-block K_b, including unbounded fractional refinement, because only the block means need remain integral in valid sectors. If each microscopic move changes the total by at most h, the midpoint mean may differ by h/(2N); replace 1/4 by (1/2−h/(2N))². Thus with uniformly bounded blocks and fixed positive penalties no globally synchronized common step avoids extensive activation.

A gauge-invariant actual cube monopole analogue holds even with physical mixed-lift changes and external spreading: K_mix=d_Y n−d_X b implies d_X K_mix=d_Y omega, omega=d_X n fixed cube. Cauchy-Schwarz over its six faces gives ||K_mix||²>=||d_Y omega||²/6. Mark a block bad if any of the six external face mean constraints violates; if none, its cube monopole mean integer. Number bad ≤total face-block violations counted in action. Same variance argument gives barrier

    H_mixed+H_block >= N min(J λ/24, Delta/m_max)

at exact halfway. This bound does not rely on integer sheet values (fractional ones allowed), no gauge-fixed artificial barrier. It distinguishes bounded-charge local block architecture from the earlier single-fibre global refinement escape.

## 6. Fixed-number matter patches evade extensive block bound constructively

Actual three 15-site matter patches plus connected macroscopic reservoir gives only B=4 blocks. Keep K uniform across all q=K n in soft-constraint paths, including reservoir (and singleton blocks if used). For each block impose auxiliary modular B1_block b=q mod m_b K, and a SEPARATE global auxiliary modular B1_global c=q mod NK. Connected graph and connected blocks realize the two divisibility conditions at zero defects. At finite flat Gauss energy Delta per violated vertex:

- Execute K layers globally; within layer k, each q increments once, from k to k+1, so physical differences never exceed 1/K on any fibre edge.
- In each block use the earlier exact modular endpoint-defect SWAP to maintain one accumulated local violation and DFS through its vertices; return root after each layer.
- Before any q increment, move the one global defect token to that vertex along a shortest path on the full fibre, using the separate global SWAP register. Each increment changes both residues at that vertex. Tokens are allowed to be zero, and the two independent edge registers do not interfere.
- At final all q_y=K, each block total m_b K and global total N K, all tokens vanish, so true common branch endpoint with both hard constraints restored.

Every intermediate has at most one defect per block plus one global defect, so activation

    <= J E/K²+(B+1)Delta.

At K=292, B=4, native upper .997490 J+5 Delta. Three genuine block unit probes remain only 15-site support; the reservoir is large, so the extensive all-small-block lower bound no longer applies. This is not an emergent unique choice of three families; a supplied patch/reservoir hierarchy is doing the work.

Bound step count: K(3N−2B) local block increments+DFS swaps plus <=diam(Y)(NK−1) global token swaps by prior diameter<=8. Total <=87,877,976. Separate local residue register sizes matter mK=4380, reservoir 7,975,980, global NK=7,989,120. At fixed finite local controls and supplied history, the prior bounded-energy clock-compensation comparator converts such a path into polynomial-time resonant transfer rather than tiny-h high-order tunnelling (controllers are not derived and extra sectors may have different energies). Soft path itself does not prove fixed-penalty Coulomb thermodynamic behavior. Quantum code/noiseless gates and microscopic gauge transfer matrix remain to be verified.

## Replay and limitations

Native Python replay reads prior graph reconstruction, verifies 1575 cell blocks and connected reservoir, computes Green responses and checks quadratic data of families. The supplied Python replay evaluates native constants; block arithmetic and route bounds are proved analytically. No complete interacting chiral theory, actual composite binding, unique Higgs selection, residual-sector elimination or unrestricted fixed-penalty Coulomb theorem. All proposed alternatives are explicit conditional mathematical models.