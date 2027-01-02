# Real charge removes compact-link fragmentation, but a neutral reference and its photon must be reconsidered

This follows the degree-seven doubled cubic model with binary link occupation and degree-three Gauss target in [the preceding compact fragmentation packet](https://github.com/wilcompute/W33-Theory/tree/83f599b7f8638fb423942592c7da866445a83ee6/analysis/rocky_toe_replays/exchange_selected_clock_memory_20270102/gauge). The predecessor proved that balanced cyclic stripes have zero winding yet no alternating squares, and that bounded-range pure-gauge operations can initially act only near O(1) triple interfaces. The new question is whether *physical* mobile charge can remove this obstruction. Repo searches for alternating cycles, Gauss charges and worm updates recovered earlier Monte Carlo controls in `off_rk_cubic_and_local_recoil/ice_rk.cpp`, `finite_link_spectra_and_curved_refinement/ice_rk.cpp`, and `spin1_spectra_live_regge_native_winding/spin1_qlm.cpp`. The mechanism has established precedent in [Prokof'ev and Svistunov, worm algorithms](https://arxiv.org/abs/cond-mat/0103146) and virtual ring exchange in [Hermele, Fisher and Balents, Pyrochlore photons](https://arxiv.org/abs/cond-mat/0305401). We do not claim invention of worm algorithms, charged quantum links or ring-exchange perturbation theory. The new certificates use a physical local matter register on the actual doubled graph, rather than a Monte Carlo move or externally imposed Wilson loop.

## 1. A local charged extension

Each vertex receives a charge qutrit with states q=-1,0,+1 and truncated shift R^+|q>=|q+1> (zero past +1), R^-=(R^+)†. On link A→B with occupation n=0,1, take

    G_A=q_A-(sum_incident n - 3),
    G_B=q_B+(sum_incident n - 3),
    W_AB=S^+ R_A^+ R_B^- + S^- R_A^- R_B^+ .

Every term commutes with both Gauss generators exactly: raising the link changes the two electric divergences by (+1,-1), and the accompanying charge shifts match those changes. The physical subspace has q_A=degree(A)-3, q_B=3-degree(B). All eight nonzero entries of the local 18-state operator have identical initial/final Gauss eigenvalues. R is a supplied three-state charged matter degree of freedom; it is not a fermion field, and no CAR or chiral property is inferred. The diagonal bare charge energy is Delta sum_v q_v^2; spin-half (n-1/2)^2 is constant, so this particular scalar electric energy does not penalize the length of a string. Additional magnetic or electric interactions can change the barrier.

## 2. Complete finite-volume connectivity (including different windings)

Take any binary occupancies n and m satisfying neutral Gauss. Give every changed link its direction A→B if occupied in n, or B→A otherwise. At each vertex the directed out-degree equals in-degree, because both configurations have equal degree. A finite balanced directed multigraph decomposes into simple directed cycles (including parallel-link two-cycles when present). Each is alternating in occupation. Toggle one edge, creating a positive/negative pair, continue toggling edges sequentially along the cycle, and annihilate on its last edge. Every proper partial cycle has exactly one pair and every completed cycle has zero charge. The process yields m from n, with exactly Hamming(n,m) flips. Thus the full pure-gauge configuration set, even across winding sectors, is connected via local Gauss-invariant moves with **at most one pair present at any step**. The bare diagonal energy barrier is precisely 2 Delta for distinct neutral states, independent of path length and system size; if independent positive ring potentials are added, this is not a bound on their contribution. This is a configuration graph result, not a polynomial mixing-time or spectral-gap claim.

More strongly, take a general admissible configuration n with |q|<=1 and any neutral m. The same changed-edge graph has directed divergence q. If any q nonzero, there must be a directed path from a +1 source to a -1 sink: otherwise the union reachable from the set of positive sources would have strictly positive net outward divergence while no edges leave it. Choose shortest such path among all sources and sinks, so its interior contains only neutral vertices. Toggle its links, moving positive charge to the negative endpoint and annihilating the pair. Remaining changed edges preserve the original orientation convention, and their divergence equals the updated charge. Repeat; remaining balanced differences are cycles. Hence the full physical configuration space is connected if a neutral configuration exists. On any finite graph the stoquastic hopping Hamiltonian -t sum W_AB (t>0), plus arbitrary diagonal potential, then has a unique positive ground state by Perron-Frobenius on this sector. This does not establish a thermodynamic spectral gap, physical relaxation, or that the ground charge density is small.

`mobile.py` independently converts all 576 ordered pairs of the 24 neutral K4,4 degree-three states. On even 3D doubled cubes through L=16 it converts the two opposite cyclic stripe orientations, and converts a zero-winding stripe into a saturated (+,+,+) configuration of winding (L^3,L^3,L^3). The largest case changes 12,288 bits with a single pair. It also constructs 24 random balanced conversion cases. The charge path verifier starts with a removed occupied link and holds its negative endpoint fixed. Breadth-first search in the original directed alternating graph (excluding that endpoint) reaches every other vertex across all twelve block/random stripe controls through L=16: 8,191 possible positive endpoint sites in the largest tests, max shortest path 25 hops. All paths replayed for L<=4; twelve to thirteen representative paths replayed for each larger control. These are finite certified mobility tests, not a uniform bound on the true interacting quantum group velocity. Winding conversion is possible even without a separate noncontractible Wilson operator, because the matter charge physically traverses the torus.

## 3. Catalan virtual histories reappear as induced Wilson amplitudes

The local autonomous Hamiltonian -t sum W_AB with positive bare charge mass Delta is reciprocal. In a degenerate perturbative calculation a simple alternating cycle of length l can first be flipped at order l. For each shortest history, the set S of already toggled edges consists of disjoint path segments; their endpoints carry unit charges. Its intermediate energy is Delta |boundary S|. The sum over shortest histories, in units t^l/Delta^(l-1), has recurrence

    F(empty)=1,
    F(S)=sum_{i in S} F(S-i)/|boundary S|,    0<|S|<l.

For proper S whose path components have lengths r_j, this satisfies F(S)=product_j Cat_(r_j)/2^(r_j). To verify the recurrence, deleting an edge splits its component into two paths, giving sum_{a=0}^{r-1}Cat_a Cat_(r-1-a)=Cat_r. Summing over final edge gives C_l=l Cat_(l-1)/2^(l-1)=binom(2l-2,l-1)/2^(l-1). All paths have the same negative sign for matrix element in the stated weak-coupling control: -t per hop, -(Delta |boundary S|)^-1 per resolvent.

    H_eff(n,m) = - C_l t^l/Delta^(l-1) + higher orders.

If only histories containing one pair are retained, there are l choices of first edge, 2^(l-2) choices of which endpoint extends next, and one final edge. Their contribution is l/2 in same units. Thus allowing multiple pairs changes the coefficient, but not the first possible order. This is exactly the previous Catalan denominator combinatorics now applied to actual constrained gauge strings. At l=4 the full/one-pair coefficients are 5/2 and 2; at l=6 they are 63/8 and 3. Exact rational DP through l=16 verifies the formula. On the frozen stripe, contractible cycles still require at least six toggles (prior certificate); the local charged Hamiltonian now derives the requisite ring process from elementary moves. Noncontractible winding processes require length at least L, yielding high-order matrix elements. These are shortest-order coefficients for a **finite** cluster with charge-only bare denominator, not a uniform convergence result, and do not assert an autonomous Coulomb phase.

## 4. Exact weighted RK alternative and an extensive neutral-vacuum obstruction

As a separate positive solvable comparator, define E(n)=Delta sum q_v^2 and z=exp(-2 beta Delta), beta>=0. Replace each local pair of states x,y joined by W_AB by the rank-one positive matrix

    t [[a,-1],[-1,1/a]],  a=exp[-beta(E(y)-E(x))/2].

Energy differences involve only the two endpoint charges, hence the projectors are strictly local. Their joint ground has amplitudes g(n) proportional to exp[-beta E(n)/2]. Connectivity above proves uniqueness at finite volume. This is a supplied detailed-balance quantum parent, not the same Hamiltonian as the preceding bare charge-energy perturbation.

The disjoint central A_x-B_x links form a perfect matching of N cells. From each neutral configuration, independently toggle any subset S of these central links; the result remains within |q|<=1 and has |S| pairs, energy 2 Delta |S|. The map from (initial neutral state,S) to resulting configuration is injective because the nonzero-charge cells reconstruct S and hence the initial state. Thus the norm partition sum and neutral-sector probability obey

    Z >= Z_neutral (1+z)^N,
    P(Q≡0) <= (1+z)^(-N).

The more direct conditional charge-density bound is also volume independent. Condition on all noncentral bits. Each central pair has independent residual choices; if both endpoints can be neutral at one choice, flipping it makes one pair at the other choice, giving expected charge squared sum 2z/(1+z). If neither choice yields zero, the sum is at least one, which is >=2z/(1+z); if only one choice is allowed, it cannot be neutral. Sum over cells:

    (1/(2N)) sum_v <q_v^2> >= z/(1+z).

Therefore this *exact* RK matter-repair state cannot retain appreciable weight in the globally charge-free sector at fixed nonzero fugacity and increasing N. Conversely, insisting on appreciable neutral-sector weight requires z=O(1/N) or beta Delta >= (1/2)log N - O(1). Neither statement says coherent gapped matter must be absent in a physical Coulomb phase: a nonzero local charge fluctuation probability can include virtual pairs, and the physical meaning of the RK fugacity differs from thermal density of freely moving quasiparticles.

`charged_rk.py` checks all 7,343 physical K4,4 states and 37,744 undirected local toggle edges in a single component, and exhaustively tests 91-state and 6,081-state doubled-cube thin tubes with fixed spin-half links. The exact charge and partition polynomials satisfy both inequalities at z=1,1/4,1/100. For L=2, z=1/4 the charge density is 1611/4381 (~.3677), while P(neutral)=1400/4381 (~.3196); these are positive state probabilities, not thermal physical charge masses.

## 5. The physical photon test is still substantive

For a diagonal electric Fourier probe O(k), the exact RK spectral first moment is

    <g| O† H O |g> = t sum_{undirected allowed x,y} sqrt(p_x p_y) |O(x)-O(y)|² .

In the previous pure-gauge thin tube, every local ring preserves the uniform transverse electrical flux, forcing an f-sum O(k²) and excluding finite-weight linear dispersion in that particular state. In the charged parent single-link updates change even the uniform transverse electric flux. The same f-sum includes a nonzero k=0 contribution. For L=2, z=1/4 and O(k)=sum_x exp(ikx)(n_+y−n_-y) (normalization omitted), both k=0,pi have variance 5038/4381 and f-sum 17380/13143 in units t; normalized mean 790/687. This does not prove a photon gap or a nonzero residue at finite k: a gapped matter contribution can coexist with a low-energy photon. It does rule out silently reusing the *pure-gauge* conservation argument after mobility is introduced. One must separate the low-energy transverse spectral weight from the gapped charge sector and establish an actual 3D Coulomb phase at a fixed microscopic coupling. This is a natural next step, not yet achieved.

## Replay and scope

Run `python mobile.py` then `python charged_rk.py` from this directory. Both use only the standard library and generate matching JSON artifacts. Model choices include bounded charge qutrits, nonnegative bosonic shift matrix elements, bare charge penalty, and separately the detailed-balance RK terms. Full finite configuration connectivity and bare activation energy are proven, not claims of unconfined asymptotic quantum particles, finite-time macroscopic equilibration, experimental electromagnetism or a physical TOE.

## 6. An extensive short-time activation coefficient

The pure-gauge stripe previously had O(1) energy variance because only finitely many bounded support terms could act off-diagonally. In the real-charge hopping control H=Delta sum q^2 - t sum W, on *every* neutral occupation product state each of the E=7N links now creates a different orthogonal charged basis state with amplitude -t. Consequently

    Var_n(H)=E t^2,
    1-P_neutral(tau)=E t^2 tau^2+O(tau^4),
    <sum q²>(tau)=2E t² tau²+O(tau^4),
    P(link e changed from initial bit)=t² tau²+O(tau^4).

The first three are finite-volume Taylor coefficients, not uniform probability bounds. The last coefficient is for a local observable. Since all terms of H are real in the product basis, odd terms in its real probability expectation vanish. For any fixed local degree, uniform bounded interaction norm and fixed Delta,t, repeated commutators of a local link projector with H involve only the expanding support neighborhood. In particular its fourth derivative is bounded independently of L, by the product of local operator norms and a constant depending only on coordination and derivative order. Taylor's theorem therefore bounds the local probability from below by t² tau²/2 at a sufficiently small fixed nonzero tau independent of L. At such fixed time the expected fraction of links different from the original stripe is uniformly positive, contrasting with the prior pure-gauge LR bound requiring order-L time for positive-density changes. This is genuine finite-density local activation by charge, not necessarily neutral-sector melting: the changed bits are accompanied by charges, so it does not conclude conversion to a new neutral state, diffusion, large-time mixing, or photon formation.
