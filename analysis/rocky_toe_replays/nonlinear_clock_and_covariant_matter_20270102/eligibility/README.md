# Clock-speed/rank-selection tradeoff on dynamically overlapping triples

Extends the previous `clock_arity_light_vacuum_20270102/eligibility` packet (repo search returned its README at master d128f73b8). The earlier construction allows overlaps between distinct ordered triples; the local fermion port graph penalizes duplicate singleton addresses, with `H_matter(x) >= c d(x) I` at half filling, c=(3-sqrt(5))/2, d=N-#distinct labels. It selected rank-pure order at fixed all-address recolor normalization J/N and small J, but its second-order transposition clock has gap 3(J/N)^2(N-3). Can the slowdown simply be repaired by a larger kinetic normalization?

## 1. Nonperturbative obstruction: speeding up the one-slot clock melts selected rank

Let N=3T, each triple an ordered injection into N labels, A the adjacency of all legal single-slot recolors. The positive kinetic operator is

    K(t_N) = t_N [N(N-3) I - A]
           = t_N sum_{i=1}^T L_i,

where L_i is the Laplacian of the N-label three-position arrangement graph. Each port graph has maximum degree three; the one-particle discrepancy Laplacian is between 0 and 6I. At the prescribed N-particle filling the joint matter Hamiltonian is between 0 and 6NI. All arguments below apply to the full joint geometry+Fock operator H=K+H_matter and do not assume projected adiabatic matter.

### Arrangement-graph gap

Let f be a function on three ordered distinct labels. Lift f to a function of the first three entries of a permutation of N labels. The complete-transposition Laplacian on permutations has gap N (Aldous interchange theorem; Caputo, Liggett, Richthammer, https://arxiv.org/abs/0906.1238). Its restriction to the lift consists of external transpositions (exactly the arrangement graph edges) and three internal coordinate swaps. Tail-tail swaps act trivially.

Simulate each internal swap by three external recolors, using a temporary absent label c:

    (a,b) -> (c,b) -> (c,a) -> (b,a).

Average over all N-3 temporary labels. Cauchy–Schwarz bounds the squared endpoint difference by three times the sum of squared step differences. For a specified directed external edge, at each step there are at most two choices for the other coordinate, and given these the remaining original tuple and temporary label are determined. Thus at most six directed path occurrences (measured maximum four). The internal Dirichlet form is at most 18/(N-3) times the external form. Consequently

    gap(L_i) >= g_N = N/(1+18/(N-3)).

This conservative analytic comparison suffices, requires no arrangement-spectrum classification, and is independently checked on N=6,9,12,18,24. Observed actual gap equals N-3 in those cases. See also Chen, Ghorbani and Wong, *Cyclic decomposition of k-permutations and eigenvalues of the arrangement graphs*, https://arxiv.org/abs/1308.5490 for the established arrangement-graph spectral setting.

### A genuinely quantum-to-classical defect comparison, not an entropy guess

Let |u_i> be the uniform superposition of all ordered injections on triple i. Its projector P_i is the zero-energy projector of L_i. The product uniform geometry state tensored with any N-particle matter trial has K=0, matter energy at most 6N. Every joint ground state therefore obeys

    sum_i e_i <= 6N/(t_N g_N),   e_i = <I-P_i>,

since H_matter is nonnegative. More generally the same argument holds for any state of total energy <=6N.

Measure triples in the address basis one at a time. The conditional reduced state of triple i depends on prior outcomes, and its conditional e_i averages to the unconditional e_i because these projectors commute with measurements on other triples. An address measurement on any conditional state of overlap 1-e with |u_i> has total variation distance from the uniform triple distribution at most sqrt(e) (pure-state fidelity/trace-distance bound). Sequential maximal coupling to independent uniform triples gives a classical joint coupling with expected number of unequal triples at most

    sum_i sqrt(e_i) <= sqrt(T sum_i e_i).

The independently coupled triples are genuinely independent: at each step their conditional marginal is chosen to be uniform regardless of the previous pairs. The duplicate defect d changes by at most 3 when one triple is replaced. Therefore, with no assumptions of independence on the physical geometry distribution,

    | E[d]/N - (1-3/N)^T | <= sqrt(18/(t_N g_N)).

The comparison term is exact because each of N labels has probability (1-3/N)^T of being unused by T independent uniform triples. Also the independent product's defect fraction concentrates by the bounded-difference variance estimate Var(d/N) <= 9T/(2N²) (Efron–Stein), and the above coupling bounds mean absolute difference of the two defect fractions by the same right side. Thus when t_N N -> infinity, the actual rank-defect fraction converges **in probability** and in expectation to 1/e, not zero. This conclusion permits Fock-geometry entanglement and an arbitrary bounded-degree conditional matter parent of nonnegative O(N) norm. No perturbation theory enters it.

### Consequence for virtual exchange clocks

The previous finite-N second-order gap was 3 t_N² (N-3). Holding this expression's scale nonzero as N grows requires t_N at least of order N^(-1/2); then t_N N -> infinity and rank purity necessarily disappears. More generally for t_N=J N^(-alpha),

* alpha<1: exact rank-defect density tends to 1/e;
* alpha=1: previously certified rank selection for sufficiently small J, but the second-order clock scale vanishes like 1/N;
* alpha>1: the second-order scale is slower still.

Hence simply turning up the same normalized global recolor does not yield both the previously proven rank-selection mechanism and a finite perturbative clock. This does not claim a theorem on all-order physical propagation: the second-order gap itself is a nonuniform perturbation result, not the actual gap at large rescaling. The rank-melting conclusion is exact nevertheless. No assumption that labels are gauge anonymous is made.

## 2. A minimal conservative-exchange repair and its precise physical limit

Give the N existing slots an arbitrary connected bounded-degree graph G. Introduce a local two-slot involution S_uv which swaps the labels on its ends if both resulting triples remain internally distinct, and otherwise fixes the configuration. Validity and the inverse can be checked on at most six slots. It preserves the multiset of labels and d. Its Hamiltonian term

    K_swap = J_s sum_{uv in E(G)} (I-S_uv)

is positive and annihilates the uniform superposition of all injective assignments. It has strictly fixed local amplitude J_s. Add to the previous full joint Hamiltonian at t_N=J/N, with the same small-J condition. The previous rank lower bound and variational upper bound remain valid: K_swap>=0 and the injective uniform state times its common filled-dimer matter ground is a trial with total energy J(N-3), since recolors have no injective-to-injective offdiagonal entries. Thus

    <d> <= sqrt(2)J/[c-(3+2sqrt(2))J]

uniformly, while the microscopic local label-swap amplitude J_s remains nonzero. This is an exact coexistence of rank selection and local elementary conservative swapping in an enlarged kinetic ansatz. It does not prove the persistence of a sharp low-energy tag band at positive J.

At J=0 the selected rank-pure sector is exactly invariant and factorizes into common filled-dimer ground and all permutations. On that sector, K_swap is the interchange Laplacian of G. The total ground state is unique for connected G, since d>0 costs at least c, excited dimer matter costs at least 2, and the interchange graph is connected. The one-tag embedding satisfies the exact identity

    K_swap T = J_s T L_G

where T maps a tag wavefunction f to the permutation wavefunction f(position of one distinguished label); after normalization T is isometric. Aldous' theorem gives its gap as the gap of G. For nearest-neighbor path slots the gap is 2J_s(1-cos(pi/N)); for periodic cubic slots it is 4J_s sin²(pi/L). Thus finite local motion can coexist with a vanishing global long-wavelength gap, as expected in extended space. This is an ordinary quadratic Laplacian mode (not an emergent relativistic photon, a mass shell or a finite global tick).

All tag intertwining identities on permutation spaces through N=7 and all corresponding path-interchange gaps are verified, plus local arrangement comparison through N=24 and exact N=6 uniform defect mean by enumeration. Run:

    python clock_tradeoff.py

The repair supplies an extra two-slot conservative operation and connected graph; it is not yet derived from elementary one-slot recolors, nor does it derive physical three-space. Choosing J_s=J is allowed but does not by itself derive a common microscopic vertex rule. A promising target is therefore a local, number-conserving exchange mediator (with real vacancies or paired transport) whose first surviving graph action realizes S_uv, rather than simply increasing destructive recolor strength.

No measured particle or TOE claim.

## 3. A concrete fixed-rate one-token mediator, not an imposed direct SWAP

The extra conservative primitive admits an elementary realization on an isolated slot edge. Put one initially empty address buffer alongside the two data slots. Two distinct label tokens a,b occupy two of these three local positions. A microscopic move swaps the empty position with either occupied position along the local triangle, preserving the complete label multiset exactly. The six configurations of the two tokens and one vacancy form a six-cycle. With the same matrix element t per elementary vacancy swap and a penalty D when the buffer is occupied, the local quantum Hamiltonian is

    H_edge = t L(C6) + D P(buffer occupied).

The two buffer-empty configurations are opposite vertices of the cycle and are linked by two three-hop paths. Unlike one-slot recolors, intermediate operations never duplicate any label: one address temporarily occupies the buffer instead of its data slot. Reflection-even/odd blocks containing the buffer-empty states are each two-dimensional, with diagonal entries 2t and D+(2∓1)t, and off-diagonal -sqrt(2)t. The exact low eigenvalues are

    E_even = [D+3t - sqrt((D-t)^2+8t^2)]/2,
    E_odd  = [D+5t - sqrt((D+t)^2+8t^2)]/2.

Their splitting tends to 4t^3/D^2 at large D/t. No N enters this local scale. The remaining reflection-antisymmetric arm modes have energies D+t,D+3t and lie above these two lowest eigenvalues (possibly tied at D=0). The ground's temporary buffer occupation is O(t^2/D^2), but address-count conservation including the buffer is exact even at t=D. All six configurations, all 12 directed elementary transitions, and sixteen spectral points checked by exact matrix construction and numerical diagonalization. This shows one elementary number-conserving vacancy move can supply a coherent local exchange at finite rate. It is a local comparator: many shared-slot mediators at fixed density, preserving the original fully populated triple matter law while several buffers are occupied, and deriving the graph that carries those mediators remain open. It removes the isolated exchange's need for an N-address virtual recolor, not the full extended-geometry construction.
