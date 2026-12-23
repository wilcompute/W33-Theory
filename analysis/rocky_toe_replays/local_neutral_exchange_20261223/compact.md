# Unsynchronized external monopoles in an arithmetic-neutral compact gauge sector

## Scope and literature

Extends [finite mixed-current fugacity](https://github.com/wilcompute/W33-Theory/blob/master/analysis/rocky_toe_replays/polar_fugacity_arithmetic_20261222/compact.md) and [polar cut gas](https://github.com/wilcompute/W33-Theory/blob/master/analysis/rocky_toe_replays/polar_fugacity_arithmetic_20261222/POLAR_CUT_GAS.md). The previous comparison allowed nonzero mixed currents but assumed identical external monopoles on every sheet and synchronized harmonic flux classes. We now allow different external monopoles and fluxes, replacing their synchronization with an arithmetic constraint on their average branch. The construction is not the fully unrestricted product compact gauge model. Context: [Guth's Villain nonconfinement theorem](https://doi.org/10.1103/PhysRevD.21.2291); [Sulejmanpasic and Gattringer, modified Villain models](https://doi.org/10.1016/j.nuclphysb.2019.114616).

## 1. Arithmetic-neutral branch model

Retain internally flat gauge, closed mixed integer lift b, then use the gauge b=0. On a connected finite fibre graph Y of N vertices with Laplacian L, the external real link lifts a_y and integer plaquette branches n_y have the action

    S = beta/2 ||d a-2pi n||² + kappa/2 <a,L a> + eta/2 <n,L n>.

Beta,kappa>0 and eta>=0. d is external link-to-plaquette coboundary. The diagonal link-lift redundancy remains compact. Impose the alternative arithmetic branch condition

    sum_y n_y = N nbar, nbar integer plaquette cochain.

Unlike identical monopoles, this allows arbitrary relative fields z=n−nbar 1 in the zero-sum integer lattice Lambda_0=(Z^N∩1^perp)⊗C²(X;Z). In particular, choose any nonzero integer plaquette cochain m and two distinct sheets i,j: z_i=m,z_j=−m. Then external d_2 z_i and d_2 z_j can differ, including a single plaquette slip with nonzero external monopole boundary. Independent harmonic relative fluxes are allowed as well. Meanwhile the common nbar is an unrestricted Villain branch. The earlier synchronization model and this arithmetic-neutral model are alternative constraints, not nested in both directions: synchronized exact differences need not have integer mean.

Before setting b=0, use a primitive t for the closed mixed lift b=d_Y t and impose the condition on n_y−d_X t_y, with signs matched to the mixed orientation. Changing the primitive by a common t changes the mean by an integer exact cochain, preserving integrality. Since the fibre is connected, one can express the zero-sum part locally using an auxiliary integer fibre edge flow f with d_Y^* f=z independently per external plaquette; a spanning tree gives an integer flow for every integer zero-sum z. In such an implementation require a shared integer nbar propagating along fibre edges. Counting each flow configuration separately would introduce an extra measure factor; use the divergence image or quotient its cycle redundancy. This does not derive the constraint from unconstrained Wilson dynamics.

## 2. Exact factorization, no relative penalty needed

Write a=A1+r, sum r=0. Unlike generic fractional mean branches, the arithmetic-neutral decomposition has a bijective integer factor nbar∈C²(X;Z), z∈Lambda_0. It gives the exact common compact Villain action with coupling N beta and a relative Gaussian action. Set D=d^*d, M=beta D+kappa L on zero-sum fibre links, and integrate r conditionally on z. Its mean is 2pi beta M^-1 d^*z and covariance M^-1. The integer Q is

    Q = eta L + (2pi)² [ beta I−beta² d M^-1 d^* ].

On a relative eigenvalue lambda>0 and externally exact plaquette eigenmode s>0, Q=eta lambda +(2pi)² beta kappa lambda/(beta s+kappa lambda)>0. On orthogonal plaquette modes Q=eta lambda+(2pi)² beta>0. Thus Q is strictly positive on full relative plaquette space even when eta=0, for finite kappa>0. No hidden hard constraint on relative external monopoles or harmonic modes enters.

For a contractible oriented Wilson current J in sheet y, v_y=e_y−1/N, the full expectation is

    W_y(C)= W_Villain,Nbeta(C) exp(−V/2) chi_Lambda_0(alpha),
    V=<v_y⊗J,M^-1(v_y⊗J)>,
    alpha=2pi beta d M^-1(v_y⊗J).

The relative lattice theta characteristic uses weight exp(−z^*Qz/2). There is **no mean-shift phase**: nbar already integer. Poisson summation and sign symmetry of the centered dual lattice give chi(t)>=exp(−t^*Q^-1 t/2)>0 exactly, with chi<=1. The same algebra used in the previous synchronization proof now yields a stronger bound independent of eta. In each exact external mode (s>0) and fibre eigenmode lambda, suppress the common |v_y⊗J|² factor:

    V coefficient = 1/(beta s+kappa lambda),
    alpha²/Q <= beta s/[kappa lambda(beta s+kappa lambda)].

Their sum is at most 1/(kappa lambda), with equality in the quadratic estimate at eta=0. In a longitudinal or harmonic link mode alpha vanishes; the relative variance obeys the same bound. Hence, for every simple contractible loop, not just rectangles,

    W_Villain,Nbeta(C) exp[- G_y |C|/(2kappa)] <= W_y(C) <= W_Villain,Nbeta(C),
    G_y=(L^+)_{yy}.

More generally replace |C| by ||J||² for repeated paths. The known Villain perimeter comparison of Guth applies to rectangles for N beta>1/.168. With N=27360, beta>0.0002175578 suffices at any positive kappa and any eta>=0, allowing unsynchronized external and relative mixed monopoles. At eta=0 the defect term is absent, not merely weak. This theorem is about the supplied arithmetic-neutral branch law on a four-dimensional Euclidean base; it does not recover the independent full model or a real-time photon pole.

The replay on a path-three fibre above one open square checks direct integer theta sums on (a,b,−a−b) for 90 combinations of beta, kappa, eta and queried site. Every comparison passes. Relative defect probability reaches 94.8962%; no dilute gas approximation. The truncation is a numerical check, not the proof.

## 3. Exact first neutral-cut excitations and much sharper dilute bounds

The actual polar fibre has Mlow=23625 degree-four vertices, 28350 edges between these low vertices, and previously proven oriented cuts C4=47250, C6=56700, C8=558145350. In contrast to the unrestricted integer-gradient quotient described in the preceding report, a nonzero neutral integer vector z=(z_y) with sum zero must contain both positive and negative entries. Shifting its minimum to zero gives at least two nontrivial superlevel cuts. Integer coarea yields J(z)=||d_Y z||²>=sum_j |∂S_j|. Each cut is at least four.

At energy 8 there are exactly two cuts both of size four. They must be singleton/complement pairs, and integrality of the mean forces z_i=+1 and z_j=−1 with distinct degree-four sites. Energy 8 holds exactly if their edge boundaries are disjoint, i.e. sites nonadjacent. At energy 10 the alternative two-cut combination 4+6 cannot have sum of their side sizes divisible by N, since side sizes are 1 or N−1 and 2 or N−2, respectively. Thus energy 10 is precisely adjacent +/- pairs. All energies are even by degree parity. The neutral gradient sector's coefficients are

    Z_neutral(eta) = 1 + 558060300 exp(−4eta) + 56700 exp(−5eta) + O(exp(−6eta)).

These count integer gradients before the extra integrated relative positive Q term, not the full gauge partition's exact coefficients.

Let A be the oriented cut-sum upper bound of the previous report. Since no one-level configuration belongs to this zero-sum lattice, discard nesting and sum sequences of length >=2:

    Z_neutral <= 1 + A²/(1−A), A<1.

Dropping the nonnegative Gaussian effective action from the decoupled relative theta gives a full relative partition ratio bounded by [1+A²/(1−A)]^P for P external plaquettes. This is uniform in base size as a free-energy density estimate. For eta=15, A<=4.432615e−9 and log ratio per plaquette<=1.965e−17. On a 16^4 base (P=393216), the probability of any relative violation is at most 7.726e−12. For eta=20 those bounds are 4.030e−26 and 1.585e−20. Notice the actual nonconfinement theorem already holds at eta=0 where this low-density bound is unnecessary.

## 4. Exact remainder of the unrestricted problem: fractional magnetic residue field

For arbitrary unrestricted n_y, define r_p = sum_y n_y modulo N, 0<=r_p<N. Decompose nbar=n_0+r/N with n_0 integral, and z on the shifted zero-sum lattice Lambda_r with each component congruent to −r/N modulo integers. This is exact on each plaquette. The action still splits by real fibre orthogonality. The partition in a fixed residue is a product of diagonal Villain with fractional flux offset r/N and relative theta on the shifted lattice. Each partition factor is bounded above by its unshifted version after the same Gaussian integrations as in the previous soft-defect analysis. But the Wilson factors have coset phases; their signs can differ across sectors. In general the diagonal fractional flux cannot be shifted away on real links (it may have nonclosed external monopole curvature).

Explicit counterexample to treating residue sectors by a positive comparison: two-sheet path over one open square. Here M=4 beta+2 kappa, Q=4pi² beta*(2 kappa)/M +2 eta, t=8pi beta/M, a∈Z+r/2, z=(a,−a). The diagonal field contributes exp[-1/(4 beta)] (-1)^r and relative Gaussian exp[-1/M]. The conditional W is

    W_r=(-1)^r exp[-1/(4beta)−1/M] *
          (sum_a e^(−Q a²) cos(t a))/(sum_a e^(−Q a²)).

At beta=.1, kappa=1, eta=1, W_0=.0538436 whereas W_1=−.0468627, and their weighted unrestricted average is .0190598. Thus one cannot infer the unrestricted Wilson loop lower bound by dropping nonneutral sectors, even though their partition contributions are positive and small in a sufficiently penalized regime. The neutral constraint removes precisely these fractional-residue phases. This supplies an explicit finite fixture falsifying a tempting comparison argument, not a claim of confinement or deconfinement at finite residue fugacity.

## 5. Remaining objective

A full theorem must control the fluctuating Z_N-valued fractional magnetic two-form residue together with the diagonal monopoles. Its nonclosed sectors cannot be absorbed into the neutral Gaussian theta inequality. The previous polar cut gas supplies small density/free-energy control but no volume-uniform perimeter law for unrestricted residues. Such a perimeter result would require a spatial polymer estimate on these coset phases or another genuinely nonperturbative argument. No physical constants or electromagnetic fine-structure value are predicted.

Replay: Node dec23ac_compact.js; 90 path-three theta comparisons, arithmetic count, two-sheet sign counterexample, and five finite-cut bounds. All replay calculations executed.
