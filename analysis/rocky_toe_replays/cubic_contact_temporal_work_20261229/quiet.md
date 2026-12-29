# Quiet history clocks can create a perfectly readable conditional label, not elapsed time

Compare [Life v0.12](https://github.com/wilcompute/W33-Theory/commit/559f6434b1cbde6df87557f59a00d2d6374318bc) and [Pass 13123](https://github.com/wilcompute/W33-Theory/commit/9dd4254143f83f6bc9a116f829f3bde2aadca202); the latter studies event-counted time and falling walkers, a distinct clock from the supplied three-label quiet history considered here. Pass 13124 was reserved at lookup. The following exact control uses the quiet diagonal exchange witness J=diag(−1,0,1), not all J.

## Optimal conditional record from one native bond

Let t_a=π/4+aπ/2 for a=0,1,2,3 and v_a=(cos(t_a/2),sin(t_a/2)). These are precisely the four quiet rays of the diagonal witness. Write x_a=v_a^⊗4, E=(ZZ−XX)/2 on the middle pair, and normalize E by its operator norm, which is one. The bare Gram matrix has circulant first row (1,1/4,0,1/4): adjacent v overlaps in magnitude are 1/sqrt(2), opposite rays have zero overlap. Its eigenvalues are 3/2,1,1/2,1. These four branch labels are not perfectly readable in one bare block.

But E²=(I+YY)/2. For real v_a,v_b with angle separation Δ, the middle-pair matrix element of E² is half of cos²(Δ/2)−sin²(Δ/2), because <v_a|Y|v_b> is imaginary and its square is negative. It vanishes for adjacent branches; opposite branches vanish already in the two untouched outer spins. On the diagonal it is 1/2. Consequently

    <Ex_a,Ex_b> = δ_ab/2.

The four middle-clock history data states are orthonormal after normalization. This holds exactly, not an approximate readout. There is a valid probabilistic discrimination instrument with success Kraus E (contraction), followed by a projective measurement onto those four orthonormal images; its success probability is 1/2 uniformly, and it never reports a wrong label. This is optimal among uniform-success unambiguous filters taking the same input rays to orthogonal label states: contraction requires G_bare−pI≥0, hence p≤1/2. The bound also follows for any multi-outcome unambiguous instrument by including its success label coherently and treating failure as an orthogonal flag. This is not deterministic discrimination, nor does it clone nonorthogonal inputs. It uses the native orientation information already in J, not a branch choice.

## Exact clock density and stable readable reference

For earlier history embedding T, put z_a=Ex_a and y_a=P12 z_a. Quietness makes the double-flip amplitude zero. The native exchange expectation on the diagonal rays is zero. In the local v,v_perp basis on middle spins, E(vv) therefore consists of the two single-flip amplitudes of magnitude 1/2. P12 selects only the flip on spin 2 and has squared overlap 1/2 with v⊗v_perp. Hence ||y_a||²=1/8; <x_a,y_a>=<x_a,z_a>=0; <z_a,y_a>=1/8 because P12 is a projection. The norm squared of T x_a is 13/8. For every branch the clock marginal is exactly

    ρ_clock = (1/13) [[8,0,0],[0,4,1],[0,1,1]].

Clock0,1,2 probabilities are 8/13,4/13,1/13. Thus the clock density, including coherences and not merely populations, does not identify the quiet direction at all. But the JOINT measurement of clock and data has a perfectly readable orthogonal branch label on clock1, probability 4/13. A branch occupying M independent dressed blocks has failure probability (9/13)^M for the experiment that checks each block's clock and reads its data only when the clock equals one. Conditional on success, all labels agree. In a coherent superposition the measurement instead selects a branch; it is not evidence of premeasurement classicality. This gives an explicit operational, asymptotically reliable reference with local disturbance confined to interrogated blocks. Supplied block readout permissions remain necessary. A successful orthogonal label may subsequently be copied coherently using a label-controlled unitary; bare nonorthogonal directions have not been cloned.

The conditional terminal states are not orthogonal in general: the replay gives normalized terminal Gram first row (1,−1/2,0,−1/2) in this coherent phase convention. Phase signs depend on spinor conventions, but magnitudes do not.

## Why the history does not itself imply a physical unitary clock

A common unitary V on data cannot send x_a to the normalized z_a, even up to separate phases, because their pairwise overlap magnitudes differ (1/4 becomes zero for neighbors). Reweighting clock amplitudes to equal probabilities does not repair this obstruction. One could realize the transition with an enlarged unitary plus success/failure record, which is precisely a conditional channel mechanism. Moreover the full FF parent annihilates every dressed vacuum. For every time-independent observable A and every ground superposition ψ, <ψ|A(t)|ψ> is constant under the parent and <ψ|i[H,A]|ψ>=0. In particular all clock label currents vanish. The history labels encode correlated conditional snapshots, but counting a clock label as a dynamically produced physical exchange in the stationary ground is not justified. A model of physical ticks would need actual record-producing events or relational conditioning, with failure and memory carried explicitly; merely matching the static history constraints is insufficient.

Connection to established relational-clock distinction: [Page and Wootters 1983](https://doi.org/10.1103/PhysRevD.27.2885). The argument here does not rule out quantum clocks with an actual branch-independent relational unitary. The no-broadcasting limitations for continuous asymmetry [Marvian and Spekkens](https://arxiv.org/abs/1812.08766) are distinct from this finite-set discrimination test.

## Replay

Run node dec29e_quiet.js. It numerically cross-checks the analytical exact Gram identities, including the terminal signs, the norms and all clock coherences for all four branches (tolerance 1e−12). The analytic trigonometric and Pauli identities above establish the exact result independently of machine precision.

