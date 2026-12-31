# Distributed work liquidity repairs local charge eligibility without destroying the coherent recovery ledger

The preceding single-battery Gauss-ring model showed nonmonotonic connectivity caused by a finite work window: increasing energy could close formerly available exchanges, remove all holonomy cycles, then reopen them. This pass replaces the centralized work bank with a qutrit battery on every link and allows only nearest-neighbor work transfer. The key result is an exact **work-liquidity theorem**: static local work capacities fragment charge dynamics, but mobile local work tokens recover precisely the expected total-energy eligibility graph. A second constructive result enables the active battery itself to exchange work while the geometry recovery is still unfinished, without observing or disrupting its coherent bright/dark ledger.

## 1. Local work capacities and actual reciprocal charge eligibility

Keep the previous finite comparator: four-site ring, two hard-core charges, physical Gauss states

    E_i−E_(i−1) = n_i−b_i mod3,   b=(1,0,1,0),

with link electrical energy e_i=centered(E_i)^2, and total electric energy e(g)=Σ e_i for physical configuration g. A local charge hop 10→01 across i shifts E_i→E_i−1 and changes only e_i by δ∈{-1,0,1}. All 18 Gauss configurations and 24 oriented nearest-neighbor hops are independently generated from this rule. The physical dark memory uses the prior geometry-dependent bright ray and polar transport. This is a supplied finite Z3 gauge and internal memory comparator, not a claim of continuum gauge dynamics.

Replace the old single work ledger by four local 3-level integer-energy registers, one per link, at energy Δ b_i. On a completed geometry keep b_i=1+x_i, x_i∈{0,1}. Thus one quantum of reserved local work is retained at each link, which can be borrowed when its charge attachment temporarily excites the bright memory. The extra binary x_i represents mobile slack work. The total energy on a completed dark state, in units Δ, is

    N_tot = 4+M,     M=e(g)+Σ_i x_i.

For a local clockwise charge hop on link i, eligibility requires x_i−δ∈{0,1}; on raw attachment set y_i=x_i−δ, leave other slack registers unchanged, then the temporary bright component borrows one more quantum from the active link. Its actual physical battery label is

    b_i = 1+y_i−a,    a=0 for dark, 1 for bright.

Both branches lie in the genuine three-level bank. Every other local b_j is unchanged during the raw event. Subsequent polar recovery clears the bright excitation and refunds that temporary quantum. The completed electric work Δδ remains exactly paid by the local bank. The same adjacency/occupancy/Gauss tests generate eligibility; there is not an external sequence of enabled bonds.

The single shared internal memory admits one active attachment at a time, whose neutral latch labels the active gauge hop. This is still a supplied local-cell serialization rule, not a claim of arbitrarily many parallel memory recoveries from one logical register.

## 2. Static distributed banks can block otherwise available charge motion

If no bank-to-bank work transfers are allowed, the local quantity

    h_i=e_i(g)+x_i

is separately conserved at every completed charge hop, including its final work compensation. Thus two physical configurations at the same total M can lie in different reachable classes due to local bank allocations. This is a concrete fragmentation mechanism rather than an insufficient total energy budget. It is important because total stored energy alone need not make the next physical exchange affordable.

A particular example in the actual finite ring: M=2, gauge configuration numbered 0 in the reproducible enumeration, slack vector (0,0,0,1). No charge hop is eligible at that initial state, although the total energy window allows other charge configurations. Moving that single slack token to its adjacent link, (0,0,1,0), immediately enables charge motion. The verifier finds this example by scanning the generated graph and independently reconstructs the shortest activation path; no prescribed initial schedule drives the new route.

## 3. Exact work-liquidity theorem

Allow one additional local reversible bank operation: neighboring slack tokens swap 10↔01 at equal energy, with no charge or geometry change. This is an ordinary hard-core exclusion transport rule, not an external rebalancing controller. The graph of all allocations of K identical binary tokens on any connected transport graph is connected: one can move a token across a neighboring vacancy along paths to attain any desired occupation pattern (equivalently, adjacent transpositions generate the required permutation of a binary string). Thus in our ring all bank allocations of a fixed number K of slack tokens interconvert.

Project the full eligible event graph onto completed matter/electric configurations g, ignoring the slack allocation. For fixed M the accessible configurations must satisfy

    0≤M−e(g)≤L  (L=number of banks).

Conversely take any ordinary local Gauss-preserving hop g→h with BOTH endpoints in this window. Let K=M−e(g), δ=e(h)−e(g)∈{-1,0,1}. If δ=+1, endpoint feasibility implies K≥1; by nearest-neighbor bank swaps one can bring a token to active link. If δ=−1, endpoint feasibility implies K≤L−1; one can bring a vacancy to active link. If δ=0 no extra slack constraint is needed. The actual local charge hop is now enabled and yields a valid target token allocation. Repeat for every edge of any desired quotient path. At the final configuration, any target allocation with the same K can again be reached by bank transport.

Therefore the connected components of the full charge-plus-bank graph project EXACTLY, with no additional splitting, onto the induced gauge graph with window 0≤M−e(g)≤L. The proof is constructive and works for any connected bank transport graph paired with the stated charge/one-unit electric transitions, not just the four-site ring. It does not assert ballistic time or guarantee fast mixing; the routing may take many local exchanges. It also assumes the explicit one-quantum local reserve at each link. That reserve costs L energy quanta and cannot be silently discarded when comparing battery sizes.

The local allocation counts in the test ring give:

| M | Completed allocations | Static-bank components | Mobile-bank components | Gauge configs in largest mobile component |
|---:|---:|---:|---:|---:|
|0|1|1|1|1|
|1|8|4|1|5|
|2|24|10|1|7|
|3|40|16|1|11|
|4|52|19|1|18|
|5|64|16|1|17|
|6|60|10|1|13|
|7|32|4|1|11|
|8|7|1|1|7|

At M=4 all 18 physical gauge configurations are accessible in one mobile component. Static banks leave 19 components, though some specially initialized static allocation component also reaches all 18 gauge labels (hence it would be incorrect to claim every static initialization blocks winding). The liquidity theorem says the additional distinctions between allocations disappear when reversible local work transfer is enabled. It does not guarantee de-fragmentation of the gauge graph itself when the energy window excludes vertices.

This is a sharper interpretation of finite work capacity than the previous centralized finite bank's reentrant topology: a global energy window can be correct as a connectivity quotient only when actual local mechanisms redistribute the necessary work. Total energy does not automatically function as a physically spendable resource on every link.

## 4. Active correlated work transfer repairs premature ledger measurement

Previous coherent work-ledger cancellation failed if the raw bright/dark work record was measured before recovery. Here nearby batteries may move work while an attachment is still active, including bank transfers involving the active battery itself. A naive attempt to reuse the ordinary completed-bank eligibility test on the actual active n_B label is wrong: during a raw attachment, the same logical slack is stored in distinct physical battery levels in the bright and dark branches. Testing actual n_B would branch on the syndrome, potentially reveal it, or permit one branch of a bank transfer and block the other.

The precise coherent repair is to test the logical slack observable at the active link,

    x_i = N_Bi + Q_h − 1,

where Q_h is the bright projector of the destination geometry. At the other links the ordinary test x_j=N_Bj−1 applies. The two active bright/dark branches now have the same logical slack eigenvalue y_i by construction. A local token swap between i,j moves one physical energy quantum between their banks in BOTH branches, controlled coherently by the corresponding projectors. If the active link sends a token, its dark/bright levels (2,1) become (1,0); if it receives, (1,0) become (2,1). Thus all physical levels stay available and total bank-plus-bright energy is exactly conserved. The same local exchange fixes the ambiguity in work eligibility without reading the bright syndrome. That controlled projector operation is an explicit supplied repair coupling; a bare battery-only hop lacks it.

In logical work coordinates define F_ell(g,y) as the actual branch-resolved energy-shell isometry for the attached h, active link i and slack allocation y. The conditioned work token transfer obeys exactly

    W_(y'←y) F_ell(g,y) ψ = F_ell(g,y') ψ,

so it acts as identity on the internal old logical state, while changing the physical battery tuple. Recovery obeys

    C_y F_ell(g,y) ψ = T_hg ψ ⊗ |1+y>.

Hence the work/recovery diamond COMMUTES:

    C_(y') W_(y'←y) F_ell(g,y) ψ
       = W_completed_(y'←y) C_y F_ell(g,y) ψ
       = T_hg ψ ⊗ |1+y'>.

This is exact, for arbitrary logical superpositions and independent reference entanglement. A token can enter or leave the active lender bank during the raw bright excursion, and recovery still returns the correct logical state and new bank allocation. The work record has not been measured or erased; it is coherently transformed. Neighboring work swaps not touching that bank are trivially compatible as well.

The expanded autonomous graph allows these work transfers at attached nodes. Reversal of the raw charge hop is allowed only if the current slack allocation can pay its reverse electric change; recovery is allowed independently of that inverse affordability. No history is discarded: all adjoints are present, and even the work transfers on attached states can reverse. The verifier proves by actual local physical battery tuples and memory projection matrices all 32 nontrivial work/recovery squares touching the active work ledger in the selected shell.

## 5. Lifting all geometry holonomies through local work motion

Every closed quotient charge path in the admissible energy window can be lifted to a closed path of the enlarged completed-state graph: route token/vacancy to the bond before each hop, attach and recover, then route final bank allocation back to its initial one. Because every work-only move acts as identity on logical memory, its dark holonomy equals the polar transport product along the original quotient charge path. Conversely any completed-state history with attachments and coherent work transfers projects to a sequence of completed charge hops, reverse hops or work-only backtracking; its holonomy is the same as that sequence. Thus the attainable geometric holonomy of the expanded state graph is precisely the holonomy of its gauge/window quotient (with the supplied polar-memory connection). Extra liquidity does not invent new logical action from a hidden work tape.

At M=4 the complete gauge graph has 18 vertices, 24 oriented hop edges and cycle rank seven. The constructed fundamental-loop memory matrices have maximum pairwise commutator Frobenius norm .708001, non-Abelian in the internal geometric memory despite the Abelian Z3 flux field. Local work liquidity allows access to that graph from any completed allocation, with no externally specified sequence of energy rebalancing steps. Closed completed paths give back every bank's initial work allocation after final reversible token redistribution, while nontrivial logical holonomy persists.

## 6. Actual autonomous multi-event dynamics

For each local rule add the corresponding matrix element with uniform coefficient and its adjoint on the appropriate physical cell states:
* attach when local occupation and active bank capacity permit;
* recover or its reverse when the matching latch is present;
* transfer slack token on neighboring links, using the coherent corrected eligibility while attached.

This defines one time-independent Hermitian graph generator on the explicitly selected physical energy bundle. It does not prescribe which transition occurs next, or require an external queue to transfer work before a desired charge hop. All eligible branches compete coherently under the same supplied coefficient; multiple work moves can occur during a charge-latch excursion. Continuous time, ring geometry, conditional recovery and energy units remain supplied.

For M=4 there are 52 completed allocations and 68 attached allocations, each with a three-level dark/ledger fiber. The code constructs the actual 360-dimensional reduced invariant-bundle Hamiltonian using the physical old-dark basis at each completed/attached state, verifying every edge is unitary on that fiber and implementing all work shifts as explicit physical battery tuples. It constructs the joint pure-state amplitudes in each physical tuple and evaluates actual electric, bright and battery charges, not just an assumed energy label. An initial unknown logical qutrit is propagated coherently. At dimensionless Jt=3, all 18 gauge configurations have nonzero completed support within the threshold and

    mean electric energy =1.8318083376 Δ,
    mean battery energy  =6.0938035431 Δ,
    mean bright energy   =.0743881193 Δ,

whose sum is exactly (M+4)Δ=8Δ. All completed branches carry their dark memory and correct reserve-plus-slack bank levels. The graph component theorem is structural reachability; it does not assert arbitrary target transfer succeeds at a particular time or that the closed evolution irreversibly halts. The verifier evaluates the invariant physical bundle, not the entire unconstrained many-register Hilbert space.

This demonstrates a genuinely richer case than a single externally apportioned battery: charge alternatives create further work possibilities, work mobilization enables previously blocked charge alternatives, and recovery need not freeze reserve circulation. It clarifies one precise way a local event eligibility can emerge from conserved resource availability. The couplings that transport actual gauge charge, reshape the dark projector and control the active bank remain supplied candidate microscopic operators, not a derivation of all forces from the information system.

## 7. Reconciliation and verification

Project searches for “distributed battery local charge eligibility”, “work capacity local battery transport gauge”, “attachment battery recovery winding” show the recent [physical charge-electric work calculation](https://github.com/wilcompute/W33-Theory/blob/10baf78eb0721ad1d76a6df8858dc31c5e8c9466/analysis/rocky_toe_replays/force_recovery_20261231/photon.md), the previous single-bank finite Gauss-ring and autonomous attachments in this ongoing packet series, and prior retained-register capacity proofs. The new results here are the exact work-liquidity quotient theorem, active-bright-corrected bank eligibility and commuting recovery square, and the generated autonomous distributed-work graph, not another version of the earlier finite battery work identity. The established background includes [disorder-free lattice gauge fragmentation](https://arxiv.org/abs/2003.04901) and [symmetric simple exclusion graph structure](https://link.springer.com/article/10.1007/s10955-024-03312-w). We do not identify our finite capacity fragmentation with all physical localization phenomena.

Replay OPENBLAS_NUM_THREADS=1 python process.py. Enumerates all nine slack-energy shells, static/mobile and expanded attached component graphs independently, verifies quotient connectivity, shortest work activation of a frozen state, 40 actual raw energy-shift identities at M4, 32 coherent active-work/recovery commutation squares, seven quotient fundamental holonomies, and the 360-dimensional autonomous invariant bundle. Physical link shifts preserve the exact Z3 Gauss law; no physical charge values, continuum particle/gauge dynamics, experimentally measured force or completed TOE derived.
