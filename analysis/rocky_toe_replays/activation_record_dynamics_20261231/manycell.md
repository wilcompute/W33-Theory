# Autonomous conserving phase-token cells: propagation, interaction, self-start and holonomy

Baseline master 02adb49, previous energycomb/paircompile packet: a system qutrit paired with a bus qutrit and memory bit carries an exact two-stage odd-parity comb using a fixed number-preserving 18-state permutation and seven pair transpositions on the S-B-Q path. We use its *actual* blank and active encoded subspaces as single-cell states; the intercell interaction below is a newly supplied local Hamiltonian, not a derivation from W33 or from the seven individual subgates. Primary context: Lieb–Robinson finite velocity (https://doi.org/10.1007/BF01645779), autonomous Hamiltonian QCA (https://arxiv.org/abs/0802.0886; those require a prepared circuit program), standard interaction-bound lattice pairs (https://arxiv.org/abs/0805.1812). This project-specific model does not impose a timed subgate order.

## 1. Physical cell isometries and autonomous neighbor eligibility

Use physical levels (system S, bus B, memory bit Q), dimensions (3,3,2), additive conserved charge E=S+B+2Q. The prior compact blank is (B,Q)=(2,0). Its three blank codewords and the images under the verified first tick are

    V0|0>=(0,2,0), V0|1>=(1,2,0), V0|2>=(2,2,0);
    V1|0>=(1,1,0), V1|1>=(0,1,1), V1|2>=(1,1,1).

The six words are orthonormal and E V_p|a>=(a+2)V_p|a> for p=0,1. The old fixed tick exchanges these two sets on the uninterrupted subspace. Thus a physical dimension-18 cell contains a virtual logical qutrit label a and a two-state phase (blank 0/active 1), whose alternatives have the same physical charge. This is not three extra hidden qubits: the active phase is the physically distinct memory/bus support of the existing bank. The code subspace is only six-dimensional; arbitrary interventions can leave it.

An open chain of n such cells has a fixed, translation-invariant nearest-neighbor phase-token Hamiltonian on the encoded subspace,

    H_hop = J sum_i [sum_(a,b) |0,b;1,a><1,a;0,b|_(i,i+1) + h.c.].

Extend each edge term by zero on the physical orthogonal complement. It acts only between active and blank neighbors, swapping the complete logical cell labels; equivalently it is a whole-cell swap conditioned on their unequal encoded phases. Since every nonzero matrix element preserves a+b+4, the commutator with additive physical charge vanishes exactly. Each term is a bounded local two-cell interaction. It may be many-body in the underlying S,B,Q constituents, so the former pair-only compilation is not asserted for this new continuous Hamiltonian. Eligibility is the state-dependent local condition (one active, one blank), not an externally toggled gate list. Neighborhood, strength J and continuous evolution parameter are supplied.

## 2. Exact scalable fixed-token sector and propagation cone

With k active cells, hopping exchanges only active/blank neighbors. On an open line active labels cannot pass other active labels, and blank labels cannot pass other blank labels. Fix the two lists of labels in their initial order (these can be coherently entangled with references). Every phase configuration x then determines one unique interleaving permutation of these ordered labels. Conversely all binom(n,k) phase configurations are reachable by nearest-neighbor swaps. Any two paths to the same x give the same data permutation, even if they have different lengths.

The controlled permutation from this ordering intertwines H_hop and the phase-only hard-core hopping J A on the k-active configurations tensor the identity on the ordered logical data. Explicitly, H_hop acts on the ordered data only by this configuration-dependent embedding. On an open chain the usual Jordan–Wigner map identifies A with the k-fermion restriction of the single-particle hopping matrix. For ordered occupied site sets X,Y,

    <Y|exp(-it J A)|X> = det[U_(y_i,x_j)(t)]_{i,j=1}^k,

where U=exp(-it J A_path). Thus the entire fixed-density quantum schedule and data transport are exactly computable from one-particle propagation, even at large n. No external ordering of local exchanges is used; the quantum walk superposes admissible paths. The label transport in this separable comparator is not a universal interacting quantum gate set.

For one active token on an infinite line, the Fourier band is E(q)=2J cos q, maximal group velocity 2|J| in cell-spacing/time units, and position amplitude (-i)^d J_d(2Jt) at displacement d (Bessel J_d). If starting active logical label is an unknown qutrit entangled with an external reference, and all blanks carry a fixed inert label, that logical qutrit is encoded at the unique active position. Conditioned on an active-location readout its channel is exactly identity, not a cloned state at multiple locations. The probability of delivery to site d is |J_d(2Jt)|^2. The continuous-time light cone is **not strict**: the Dyson series gives magnitude at distance d bounded by sum_{m>=d}(2|J|t)^m/m!, so exponentially small tails persist. Finite-range full interactions obey the ordinary Lieb–Robinson bound as well. This is a dimensionful lattice velocity from a supplied hopping rate, not the derivation of the speed of light or event-count time without a duration parameter.

## 3. Interacting memories and a genuine autonomous controlled phase

Add the always-on local contact term on neighboring *active* cells,

    H_contact = g sum_i P1_i P1_(i+1) n_i n_(i+1),

where n is the diagonal logical qutrit number (0,1,2). This is exactly additive-charge conserving in the physical codewords and does not require timing a separate pulse. In the ordered-label frame it is a position-dependent interaction between neighboring active data labels. For two ordered logical labels a,b and their occupied positions, it reduces to a scalar contact V=g a b acting when the two tokens are adjacent; for coherent a,b input it couples phase motion to the logical superposition.

On a three-site path with exactly two active tokens, the phase coordinates (12,13,23) have Hamiltonian

    [[V,J,0],[J,0,J],[0,J,V]].

The dark clock state (|12>-|23>)/sqrt(2) is an exact eigenstate of energy V for *every* logical a,b. Consequently in the supplied common dark encoding the phase state remains unchanged and the logical qutrit pair evolves as exp(-i g a b t). At time 2pi/(3g) this is a two-qutrit controlled-Z up to sign, producing maximally entangled qutrits from two equal superpositions (all three Schmidt coefficients 1/sqrt(3)). This is a true entangling interaction with an autonomously stationary phase configuration in a prepared state, not merely two externally selected ticks. The duration/readout and the special coherent phase eigenstate remain resources; it is not spontaneous detection of a desired gate.

The same contact term gives a closed two-token bound-state branch on an infinite line. At total momentum K, relative separation r>=1, let t_K=2J cos(K/2). The relative equation has hopping t_K and boundary potential V at r=1. Ansatz f_r proportional to z^(r-1) yields

    z=t_K/V,    E_pair(K)= V+t_K^2/V,
    bound state iff |V|>|t_K|.

Normalizability follows from |z|<1, and the explicit state has group velocity -2J^2 sin(K)/V. Thus internal logical charges select whether a mobile phase-token dimer exists and its band dispersion. This is an established type of lattice contact bound state specialized to the project cell, not a model of observed particle species or four-dimensional Lorentz dynamics.

## 4. Self-starting pair birth and the exact vacuum holonomy group

Hopping alone conserves active count and cannot start from all blanks. Add a second fixed local energy-degenerate term,

    H_birth = h sum_i [sum_(a,b)|1,a;1,b><0,a;0,b| + h.c.].

It makes or removes an adjacent pair of active phases, leaving logical labels at their original sites. All charge matrix elements remain exact, since changing phase does not change a cell's physical additive energy. Unlike the old externally toggled clock, the all-blank state has allowed transitions without a supplied active seed. Starting from all blanks its first-order transition amplitude to each adjacent active pair is -i h t; total initial pair production probability = (n-1) h^2 t^2 + O(t^4). This state is a prepared supply of cells/blank inventory, not creation of Hilbert space from nothing. Charge stays fixed; full closed-system Hamiltonian energy is conserved even though active count fluctuates.

With H=H_hop+H_birth the schedule graph has local equal-phase double flips (birth/death), and unequal-phase double flips (token hop, exchanging the qutrit labels). This graph has nontrivial holonomy: a closed path returning every phase to zero may permute data. On the open path **the exact group of all such vacuum holonomies is A_n**, the alternating group on the n logical cell labels.

Proof: each elementary phase operation reverses parity of the number of active sites on the even sublattice, because exactly two adjacent sites flip. Any phase-closed path therefore has even length. The total number of birth/death operations is even because they change total active count by ±2 and this count returns to zero. Thus the number of hops is even. Each hop transposes two labels; births/deaths preserve them, so all vacuum holonomies are even permutations. Conversely on any three consecutive blank sites there is a four-operation loop

    000 -> 110 -> 101 -> 011 -> 000,

which involves one birth, two hops, one death and implements the adjacent three-cycle of data labels. Its inverse is the reversed loop. The set of adjacent three-cycles generates A_n for every n>=3 (by conjugation it generates the cycles needed to build any even permutation). The n=2 case is trivial. Hence no external schedule must distinguish the two stages, yet the autonomous path algebra contains a nontrivial precisely certified logical data action.

This proof concerns the group of individual histories, NOT deterministic gates realized by unobserved continuous evolution; the fixed H coherently sums histories with different coefficients. The result is analogous to transport connection holonomy, but the connection here is defined by local phase/memory rules. It also prevents applying the flat fixed-token free-fermion data conjugacy to the birth model, since a closed phase path can change data.

### Leading physical amplitude of the geometry loop

Let P project onto all blank phases, H=H_hop+H_birth, and L=n-1 edges. Direct four-step expansion gives exact operator identity on the logical data:

    P H^2 P = L h^2 I
    P H^4 P = [h^4 (L^2+2(L-1)(L-2)) + 2(L-1)h^2 J^2] I
               + h^2 J^2 sum_(i=1)^(n-2) (C_i + C_i^-1),

where C_i is the adjacent 3-cycle. Explanation: four birth/death histories either visit the vacuum halfway (L^2 choices) or create two disjoint pairs then remove them in either order (2(L-1)(L-2)). Two births/deaths plus two hops have 2(L-1) reversed identity histories and exactly two oriented triangle/transposition-cycle histories per triple. No odd order returns to vacuum by sublattice parity. Thus the vacuum→vacuum propagator contains the coherent adjacent-three-cycle terms already at order t^4 h^2 J^2/24, even though no individual loop is externally enacted. No approximation was used in this coefficient count.

One optional energetic selection comparator adds a supplied penalty Delta sum P1_i independent of the additive charge, with Delta>0. Each intermediate state on the nontrivial shortest loop has exactly two active phases of energy 2Delta. In the finite-chain small-coupling Schur-complement series, the first nontrivial logical effective interaction is -h^2 J^2/(8Delta^3) sum_i(C_i+C_i^-1). Lower-order and energy-dependent folded corrections through fourth order are proportional to identity (because the lower-order return histories are identity). This leading term is a perturbative consequence of the exact counted histories, not a thermodynamic-limit theorem, and the norm of perturbation grows with length so convergence is not uniform at fixed Delta from this argument. The standalone verifier checks the exact path counts underlying the coefficient, not a complete interacting low-energy spectrum.

## 5. A separately solvable self-starting phase control

A related equal-strength birth+hop comparator omits logical-data swapping and applies X_phase on both neighboring cells for any phase pattern:

    H_commuting = h sum_i X_phase_i X_phase_(i+1) tensor I_data.

The terms commute, although we evolve under a single fixed Hamiltonian, not externally timed gates. Acting on all blanks, each edge contributes cos(ht) I-i sin(ht) X_i X_(i+1). On an open path edge subsets map bijectively to even-parity vertex patterns under the incidence map over F2, so their amplitudes have no interference ambiguity. At t=pi/(4h) the phase distribution is exactly uniform over all 2^(n-1) even-parity patterns. Interior activation probability at arbitrary time is 2 sin^2(ht) cos^2(ht), boundary probability sin^2(ht). Local phase correlations are finite range in this commuting control. Data labels remain fixed; it is not equivalent to the genuine transport/birth Hamiltonian in section 4, whose loops can permute them. It provides an independent exact calibration of spontaneous eligibility activation with no initialized active token.

## 6. Replays and boundaries

OPENBLAS_NUM_THREADS=1 python manycell.py. Checks exact physical 18-level code, 324-dimensional edge energy commutators, fixed-token path-independent permutation labels and all matrix determinant entries through n=8, k<=3; full augmented phase/permutation reachable components through n=6 certify A_n vacuum holonomy counts and all fourth-moment coefficients; even-parity incidence/calibration through n=10; dark phase entangler for all nine logical label pairs, two-particle boundary eigenvectors at 16 parameter settings, and 201-site comparison to the Bessel wave. The fixed-token spectral and birth loop theorems are exact for arbitrary chain length; finite matrix evaluations use double precision.

The model has state-dependent asynchronous quantum histories, an exact propagation law, contact-dependent phase interactions, self-starting pair activation under a chosen Hamiltonian, and a closed-loop permutation group. It does not derive that Hamiltonian or chain from W33. The intercell terms are explicitly supplied bounded two-cell operators (not claimed individually compiled into the native elementary pair alphabet on S,B,Q). The timing parameter of Hamiltonian evolution survives; ideal blank-cell preparation, local phase-degenerate levels, optional contact/penalty coefficients and reference measurements are inputs. No statement about spontaneous origin of physical spacetime or actual mass, quantum clock speed, or a completed TOE follows from these comparators.
