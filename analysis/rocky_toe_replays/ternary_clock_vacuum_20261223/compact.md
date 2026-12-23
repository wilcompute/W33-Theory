# Fractional relative branch refinement, one-defect swap routing and bounded-cost coherent transfer

## Context

This extends [the exact modular transition-order and cut-integral obstruction](https://github.com/wilcompute/W33-Theory/blob/200e3b8077f2a667eac5de3460675aaca1c71bc6/analysis/rocky_toe_replays/dynamic_modular_eligibility_20261223/compact.md), [the finite modular penalty law](https://github.com/wilcompute/W33-Theory/blob/19a975c99f6272481f7f6b74bf33fdd1c3007f6c/analysis/rocky_toe_replays/native_exchange_eligibility_20261223/compact.md), and [the neutral branch comparator](https://github.com/wilcompute/W33-Theory/blob/daf701e121430647c74fe49c3719522864a9acd1/analysis/rocky_toe_replays/local_neutral_exchange_20261223/compact.md). Native fibre N=27360, E=85050, analytic scalar Laplacian gap >=.15, graph median distance 102686. Previous scalar gradient barrier >=1026J for a common integer branch step; strict separate-unit virtual transition order 130046, combined unit order 102686. Here first strengthen barrier to full gauge-invariant external monopole current, then construct a different arithmetic-neutral microscopic law with a bounded activation route and a bounded-energy coherent history comparator. The new relative fractional quantization and controlled gates are explicit modeling changes, not consequences of ordinary pure compact U(1).

## 1. Gauge-invariant activation obstruction robust to all external branch spreading

Let n_y be integer external plaquette lifts and b_{uv} mixed integer lifts on fibre edges, before fixing b=0. Define K_mix=d_Y n−d_X b and integer external monopole current omega=d_X n. The exact identity d_X K_mix=d_Y omega follows from d_X²=0 (choice of product orientation signs). Consider a fixed external elementary cube c whose common monopole current is changing from 0 to 1 across every sheet. For any fibre edge e=(u,v), its current difference is a signed sum over the six cube faces,

    omega_v(c)−omega_u(c) = sum_{p in boundary c} ± K_mix(e,p).

Because the entries K_mix are integers, the full mixed gradient penalty obeys

    J||K_mix||² >= J sum_e |omega_v(c)−omega_u(c)| = J TV_Y(omega(c)).

Proof: triangle inequality and x²>=|x| for integer x. It holds with arbitrary sheet-dependent mixed lifts and with arbitrary modifications to the remaining external plaquettes, so it is not a gauge-fixed branch barrier.

At some stage of any unit-total-current-change path, sum_y omega_y(c)=N/2. Choose an integer median m of the N values. Then sum_y |omega_y−m|>=|N/2−Nm|>=N/2. Discrete coarea gives TV_Y(omega)>=h_Y sum_y |omega_y−m|, where h_Y=min_{0<|S|<=N/2} cut(S)/|S|. The prior analytic Laplacian gap lambda>=.15 gives cut(S)>=lambda |S|(1−|S|/N)>=lambda|S|/2 via Rayleigh on centered indicator, hence h_Y>=.075. Therefore

    full gauge-invariant mixed penalty barrier >= J lambda N/4 = 1026 J.

The same proof if primitive total integer current change bounded by T uses some stage within T/2 of N/2, giving >=J lambda (N−T)/4 (for T<N). Thus allowing nonmonotone integer changes, extra exterior cells, changes of mixed integer lift, or moving the monopole differently before reaching a specified final cube does not avoid this barrier with fixed J>0. It says nothing about fractional currents, collective macroscopic primitive operations, supplied counterterms, or dynamical violation of penalties. Replay exhausts 117649 small six-face integer assignments for the elementary inequality.

## 2. Constructive alternative: refine only the relative integer branch lattice

Replace n_y∈Z by n_y=q_y/K, q_y∈Z, K a positive integer, and retain arithmetic neutrality of the mean nbar∈Z:

    sum_y q_y = KN nbar.

Use Z_{KN} rather than Z_N auxiliary edge flow b to impose this locally via B1 b=q mod KN, with the same affine flow quotient. The common large integer link lift changes n_y by an integer external exact cochain (q_y shifts by K times that cochain), preserving common U(1) compactness and mean branch integrality. Independent relative compact gauge transformations are already fixed as in the preceding branch models. This altered microscopic model allows fractional relative monopole currents and relative plaquette sheets; it is not simply a relabeling of the old integer pure gauge model. Additional physical restrictions could forbid such excitations. Exact Gauss sector enforces integer **mean**, not each fractional sheet branch.

### Exact static compact theorem survives

Write n=nbar 1+z, with z∈(1/K) Lambda_0 and Lambda_0 the full zero-sum integer relative plaquette lattice. The previous proof uses no spacing assumption on that lattice: common compact action still Villain,N beta, relative links have M=beta d*d+kappa L, relative integer theta metric Q=eta L+(2pi)²[beta I−beta² d M^-1 d*], positive even eta=0 for finite kappa>0. Wilson source alpha=2pi beta d M^-1(v_y⊗J_C), variance V=<v_y⊗J_C,M^-1(v_y⊗J_C)>. Thus

    W_y(C)=W_Villain,Nbeta(C) exp(−V/2) chi_{Lambda_0/K}(alpha).

Poisson-Jensen lower and upper 1 for centered lattice characteristic are uniform in K. Same modewise V+alpha^T Q^-1 alpha <= G_y||J_C||²/kappa gives the previous exact perimeter comparison for every K and positive kappa,beta, eta>=0. In particular N beta>1/.168 sufficient in four-dimensional base via [Guth](https://doi.org/10.1103/PhysRevD.21.2291) under exact mean integrality. No proof for finite soft Gauss penalty in thermodynamic limit; the finite soft route below is a dynamics comparator, separate from the exact conditional Euclidean theorem.

As K→∞ on a FIXED finite base, the relative theta tends to ordinary Gaussian. Indeed Poisson dual lattice is 2pi K Lambda_0^*, so nonzero dual terms are suppressed exp(−cK²) at fixed positive Q and fixed source alpha (constants depend on finite system). At eta=0 the modewise V+alpha^T Q^-1 alpha equals G_y||J_C||²/kappa exactly, so limiting relative Wilson dressing is exactly exp[−G_y||J_C||²/(2kappa)]. This does not take a thermodynamic limit simultaneously or identify physical short-distance fractional monopoles. The path-three fixture at beta=.2,kappa=1,eta=0 gives relative factor .495661 at K=1, .329824 at K=2, .329192987807909 at K=4, Gaussian limit .329192987807906. Nonzero relative-sheet probability approaches one as lattice refines. Thirty numerical comparisons across beta, eta, K pass the bound.

## 3. Exact one-defect modular SWAP and bounded activation path

Soften Gauss with a finite flat penalty Delta per nonzero residual vertex g=B1 b−q mod KN. Consider oriented edge u→v. The following local basis permutation is an involution:

    b_e -> b_e + g_u − g_v (mod KN), q unchanged.

Indeed g_u' = g_v, g_v'=g_u, all others unchanged. It is equivalent to reflection of b_e given other local variables, so invertible without copying unknown quantum state; can use controlled group arithmetic at the two endpoint stars. This is an arbitrary residue translation as one local SUM-class operation, rather than the unit shift alphabet of the prior exact order theorem. It preserves the number of nonzero Gauss violations and swaps their labels.

A token path: start q=b=0. Root a fibre spanning tree. For layer k=0,…,K−1 increment root q once, then depth-first traverse the tree. When traversing an edge, move the sole accumulated modular violation via the above SWAP; when first reaching a new vertex in this layer, increment its q once. Return root after traversing each edge twice; repeat. At every stage q takes values k and k+1, and only ONE vertex carries all modular violation. Root residual after a full layer is −(k+1)N mod KN. After K layers q_y=K (physical n_y=1), exactly zero residual, valid new common branch. All other labels may be gauge-quotiented as in the preceding arithmetic flow theorem. Counting a SWAP with zero label as an allowed identity operation, steps

    L = K (N+2(N−1)) = K(3N−2).

Gradient energy (in the original physical n normalization J=eta/2) is <=JE/K² at all steps, and flat modular penalty <=Delta. Both bounds hold on the supplied basis history exactly. At K=ceil sqrt(E)=292, modulus KN=7,989,120, gradient upper=.997490 J; hence total path activation <=.997490J+Delta, independent of extensive native E in this chosen refinement family. This is a real bounded-local-energy path, in contrast with the original integer theorem. Thirty-five explicit finite tree/cycle and K routing fixtures verify all SWAP involutions, locality of other residuals, a single violation, exactly common endpoint, exact length and gradient bound.

The obstruction has not disappeared by an encoding trick: it is weakened because physical relative quantization has genuinely changed. The gauge-invariant integer-TV proof in section 1, applied to q-current and scaled mixed lifts, gives barrier lower J lambda N/(4K²) per unit-q layer midpoint. Native displayed lower at K=292 is .0120332J. In strict unit modular shift model (without SWAP as a primitive), prior flow support-cycle elimination applies on modulus KN, final demand K on each of N vertices; every support component must have number of vertices divisible by N, so connected tree, each edge cost K times old value. Exact minimal separate-unit order is K*130046=37,973,432, combined-unit order K*102686=29,984,312. Refinement therefore worsens strict virtual gate order and is not a claim of enhanced spontaneous tiny-h tunnelling. The new arbitrary modular SWAP route has L=23,966,776 steps, an upper bound not proven optimal. Enlarged local alphabet and supplied path are genuine costs.

## 4. Bounded-energy coherent history transfer comparator

Use the explicit above path G_j (unit increments or modular SWAP) and its basis configurations psi_j=G_j…G_1 psi_0 for fixed initialized branch. Add a unary domain-wall history clock with values j=0,…,L; each wall projector P_j is a local neighboring clock-bit condition in its legal subspace. Couple consecutive histories by

    H_hop = sum_{j=0}^{L−1} J_j ( |j+1><j|⊗G_{j+1} + h.c. ).

This is the standard Feynman propagation implementation; compare [Breuckmann–Terhal local clocks](https://arxiv.org/abs/1311.6101), [Creffield et al. clock-gap context](https://doi.org/10.1103/PhysRevA.97.062306), and [Christandl et al. perfect state transfer](https://doi.org/10.1103/PhysRevLett.92.187902). Clock neighboring events in the DFS occur at the same or adjacent native fibre vertices, so clock-bit adjacency along the supplied route can be laid out with local event support and revisits. This needs O(KN) clock/controller registers, not a single primitive four-state clock.

Keep actual diagonal branch penalties H0 (gradient and flat violation). On the initialized history sector their eigenenergies E_j are known from the constructed path, 0<=E_j<=.997490J+Delta with K=292. Add local wall-clock potential −sum_j E_j P_j. Its coefficients are bounded independent of native fibre volume in the chosen refinement family. On that history sector this cancels every step's detuning exactly. Conjugating by the block-diagonal history map of accumulated swaps and increments gives simply the tridiagonal clock hopping. Choosing J_j=h sqrt[(j+1)(L−j)]/M, M=max sqrt[(j+1)(L−j)], implements the usual spin-L/2 rotation, attaining exact endpoint transfer at time pi M/(2h)=O(L/h). For native path, M≈L/2 and time≈18,823,463/h. This is polynomial rather than exponential in the number of bounded-cost branch operations, with all hopping coefficients <=h. Neither a real-time simulation of this enormous history chain nor a hardware gate threshold is claimed; the spectral solution is algebraic.

This is a supplied history-controller and counterterm mechanism. It assumes initialization in a legal history sector; it does not ensure all other sectors have positive energy, spontaneous ground-state preparation, or derivation of clock rate from primitive exchange. Counterterms E_j use exact knowledge of each specific basis history, so arbitrary superposed data histories with different energies need separate treatment. The key advance over earlier history transport is the explicit O(1) local compensation bound rather than macroscopic activation energies. The controller may be an external circuit or explicit additional autonomous Hamiltonian register; it is not yet self-generated dynamics. A full finite local Gauss symmetry preserving H would still forbid switching common branches if every physical matrix element changes only bounded total charge, as earlier hard-neutral theorem proved.

### Strict integer branch driven comparator (contrast)

Even in original unrefined binary n, choose a target legal final flow representative and product of on-site n swaps and per-link modular translations; each factor acts on its own register. Supply a local Hermitian logarithm H_D of this product (sum of commuting local logarithms with bounded norms, arbitrary residue shift admitted). Under always-on local commuting diagonal H0 the explicitly time-dependent drive H(t)=H0+exp(−itH0)H_D exp(itH0) has exact evolution exp(−itH0)exp(−itH_D). Each conjugated local drive term is supported only on adjacent overlapping penalties and has unchanged norm. Thus a coherent external pulse realizes target gate without relying on virtual tunnelling. But for independent population inversion of binary n from all-zero state, at p=1/2 the expected gradient energy of the product state is EJ/2=42525J, and intermediate modular penalty can also be extensive. This is not a bounded activation path or autonomous law; it illustrates why gate depth or real-time control alone does not solve the energy barrier.

## 5. Remaining limitations

The strongest gauge-invariant integer obstruction shows one cannot silently remove activation through a choice of vector potential or spatial spreading. The alternative fractional relative branch law and explicit history compensation give a controlled constructive way around activation/tiny-h tunnelling only by new degrees of freedom and supplied controls, and preserve the conditional compact diagonal Wilson theory on its hard mean sector. The finite-fugacity fixed-penalty Coulomb theorem, physical status of fractional relative monopoles, autonomous choice of history clock and compensation, and coupling to chiral matter remain open. No derived physical constants, experimental rates, or completed TOE.

Replay compact.js: 117649 integer cube inequalities, 35 finite DFS swap fixtures, 30 theta comparisons, native arithmetic and exact perfect-transfer time normalization evaluated in V8. Literature context: [modified Villain compact gauge theory](https://doi.org/10.1016/j.nuclphysb.2019.114616). No full historical audit, CI, or hardware.
