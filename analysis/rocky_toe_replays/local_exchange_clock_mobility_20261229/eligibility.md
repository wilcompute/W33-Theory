# Autonomous reversible eligibility versus commuting-sheet compression

Prior context: [the orientation-rendezvous pass](https://github.com/wilcompute/W33-Theory/commit/19a975c99f6272481f7f6b74bf33fdd1c3007f6c) established disjoint eligible exchanges and their exact order-independence, but also found that bare kinetic energy favored inactive orientations. Compare the local-clock construction of [Breuckmann and Terhal](https://arxiv.org/abs/1311.6101). Here the event pair itself is intentionally incompatible, and the local reversible rules either create an order record or carry the obstruction as a dynamically written phase register.

## A symmetric winner latch, with no predefined order

Use local configuration states 0, A, B, AB, BA and payload actions X and Z on a shared qubit. Supply two reversible partial updates, completed to involutions on ineligible states by the identity: A swaps 0↔A and B↔BA; B swaps 0↔B and A↔AB. Ineligibility means a self-loop (no hopping term), not a nonunitary projection. Each nontrivial undirected edge applies its event unitary on the qubit (which is its own inverse). At 0 both are eligible; after either transition the second may follow, but the first may not be reversed while the second remains completed. This last constraint follows from the branch label written by the local transition. No globally chosen A-first or B-first schedule appears.

The history graph is exactly P5, the path AB--A--0--B--BA. The time-independent Hamiltonian is the positive connection Laplacian, with one term per nontrivial local transposition. It is gauge-equivalent to the ordinary path Laplacian tensored with payload. Its ground space carries the entire logical qubit, and the ground probability of both events done (either record) is 2/5. The gap is 2−2cos(π/5)=.381966. These are equilibrium history weights, not monotonic forward evolution or a claimed autonomous readout mechanism. A large energy bias between terminal order records would insert an extra supplied preference.

The latch is an explicit supplied local rule, not a derivation of the latch from the Pauli gates alone. It dynamically stores whichever history happened first, rather than choosing a preferred order. The cost is real: a unitary cannot take the two orthogonal terminal record states with arbitrary payloads to the very same pure payload state with the same blank record. Even when the actions differ only by a scalar phase, coherent histories must retain their distinguishability, alter some transition, or carry the flux as in the next construction.

## A reversible holonomy update that keeps the square

Let a,b be event completion bits; one phase bit p is updated at each event:
    A: (a,b,p) → (a XOR 1,b,p), apply X
    B: (a,b,p) → (a,b XOR 1,p XOR a), apply Z.
The maps are involutions, including reverse events; p is written by the transition rule rather than by an externally supplied final correction. The four-step loop toggles p. In the gauge R(a,b,p)=(-1)^p X^a Z^b both gates transport the gauge frame itself exactly. The configuration graph is C8, so the connection Laplacian has gap 2−sqrt(2) and two zero histories (arbitrary payload). The final-mask fraction in its uniform ground histories is 1/4, distinct from the latch. This remedy allows both directions through the square, not ordered eligibility.

## Register locality and gap do not follow from the abstract sheet count

Take M independent event pairs, all on mutually disjoint payload qubits, with X_i and Z_i anticommuting within a pair. There are two rules of interest:

* Each pair has its own p_i updated by its own B_i. A strictly pair-local operation stores a phase bit in its patch. The graph is C8^M (Cartesian product), with 8^M configurations and gap 2−sqrt(2), independent of M.
* All B_i instead write a common parity bit p. The gauge is (-1)^p times the tensor product of the X_i^a_i Z_i^b_i frames. The graph has only 2·4^M configurations. Fourier decomposing the parity bit, the even block is the M-fold square graph with gap 2, and the odd block is a sum of M antiperiodic square Laplacians, each with lowest eigenvalue 2−sqrt(2). Thus the total gap is min{2,M(2−sqrt(2))}. In particular it rises to 2 for M≥4.

This reveals an exact spectral benefit of globally compressing the holonomy register. But it is not a local resource improvement: all M distant operations now write the same physical bit and their interaction graph has unbounded coordination as M grows. If the independently traversed loops are themselves meant to become readable local records, the 2^M possible visit parities must be distinguishable; a single shared parity bit retains only their XOR, not the individual record. That is a conditional orthogonal-record capacity bound, not a claim that every payload-preserving quantum encoding requires M bits.

More generally choose an arbitrary fixed order on Pauli generators P_i with pair anticommutation bits C_ij. Canonical frame R(s,p)=(-1)^p P_1^s1 ... P_m^sm. Firing event i toggles s_i, applies P_i, and XORs p with sum_{j<i} C_ij s_j. This is a fixed involution whose plaquette flux is C_ij, including reverse steps. Splitting the parity into bits per conflicting pair makes these updates local to the conflict graph (assuming bounded degree and localized payload gates), at a storage cost paid on each conflict edge. A shared-bit scheme needs only the image of the phase holonomy, but the abstract minimal sheet count alone says nothing about bounded-degree realization.

The exact replay checks both involutions, pair-specific commutators, the connected parity cover through M=4, the exact twisted-square polynomial, and the path connectivity. Gaps follow analytically from path/cycle spectra and the parity Fourier decomposition. No autonomous microscopic rule selecting actual K7 orientation, no physical gravity claim, and no emergence of irreversible time from these finite Hermitian systems.


