# Autonomous local quiet succession and the finite memory resource theorem

Baseline 49bbb38 (Life v0.88 conserving quiet heirs and causal stabilizer histories); parallel Pass13157 reservation cfe6f95 (neighbors-only births, the price of memory). Pass13156 had preserved information in an heir but found the heir loud. The prior packet gave an optimal number-conserving, finite-depth packet-distribution circuit. Here we remove its externally timed individual pulses by constructing a strictly local time-independent Hamiltonian with an internal cursor. We also prove a sharp capacity obstruction to indefinitely resetting a finite record bank. These are controlled oscillator and clock models; they do not derive the primitive physical law selecting a birth.

## 1. Local packet walk without switched gates

Use the preceding result: M equal-frequency oscillator record modes, initially only the root occupied by arbitrary rho and M-1 blank vacua. On Shannon-style number labels n>=1, a local bounded Hermitian exchange G_ij=i sum_n (|0,n><n,0|-|n,0><0,n|) rotates all packets by the same angle, commutes with oscillator number, and annihilates the vacuum. For a rooted spanning tree, assign each child its subtree-size fraction by sin(theta)=sqrt(m_child/rem), where rem is its parent's remaining assigned size. This coherently produces V|n>=M^(-1/2) sum_i |n;i>, V|0>=|vac>. All local occupation and nonvacuum bounds are simultaneously optimal, as in the previous packet.

A *depth-first* traversal implements the same code: on first descending edge parent->child apply that edge's packet rotation; process the child's subtree; return by identity; proceed to next child. The parent retains its unassigned amplitude while the child is processed, so subtree induction works without simultaneously touching different children. The walk returns to the root after G=2(M-1) adjacent moves, of which exactly M-1 are nontrivial. Append one further identical tree traversal in which every record gate is identity. Let L=4(M-1) be the total advances, U_j the record gate on advance j->j+1 (j from 0 to L-1), and x_j the physical cursor site at that stage.

At every physical site install a cursor-local vacuum label and one distinct internal visitor label for each occurrence of that site in the walk. The full clock contains a **single** cursor excitation; basis |j> means that excitation is at site x_j in its visitor label. These are distinct clock states even on returning to the same site. Each nonroot has at most twice its tree degree many visitor labels, and the root at most twice its degree plus one. Including the clock vacuum, local dimension is at most 2 Delta+2 for bounded graph degree Delta, independent of M. The one-cursor physical subspace is invariant under the following time-independent Hamiltonian:

H_cursor = sum_{j=0}^{L-1} J_j ( |j+1><j| tensor U_j + |j><j+1| tensor U_j^dagger ).

Here |j+1><j| denotes the local hop between the two adjacent physical sites x_j and x_{j+1}, with the appropriate local visitor labels. Thus each term acts only on those two sites' cursor and oscillator spaces. It is realized by swapping a local occupied cursor label and neighboring cursor vacuum into the reversed occupancy with updated visitor label. An edge is traversed only four times (two down/up traversals), so the number of terms per edge is bounded. Every term commutes with total record oscillator number and total cursor number, and its norm is |J_j| since U_j is unitary; local interaction strength remains bounded by O(Delta J) for |J_j|<=J. The cursor labels may be chosen degenerate in free energy in this supplied comparator. The oscillator energy is exactly conserved at every time, not only endpoints. Program couplings, label routing, blank storage and the initial cursor are supplied; after initialization the Hamiltonian is static and no individual gate requires a timed control pulse.

This is an application of Feynman's reversible Hamiltonian clock (primary presentation https://opg.optica.org/abstract.cfm?uri=iqec-1984-TuAA2) and engineered perfect-transfer weights (Christandl et al., https://arxiv.org/abs/quant-ph/0309131). Its project-specific content is the constant-local-state compilation of the quiet-heir tree, the number conservation and the completion window, not a new discovery of the general Hamiltonian computer.

## 2. Exact clock transport and a long completion window

Define V_0=I and V_{j+1}=U_j V_j. The block-diagonal history transform F=sum_j |j><j| tensor V_j converts H_cursor to the scalar weighted chain (F^dagger H_cursor F=H_chain tensor I). Choose

J_j=lambda sqrt((j+1)(L-j)),
lambda=J/max_j sqrt((j+1)(L-j)),

so no clock edge exceeds strength J. The chain is 2 lambda times the spin-L/2 J_x operator. Starting at |0>, its stage probabilities at time t are exactly

Pr(j)=binom(L,j) sin^(2j)(lambda t) cos^(2(L-j))(lambda t).

Hence at T=pi/(2 lambda) the cursor reaches |L> with unit probability, and the record is exactly the desired packet encoding for **every** input and reference, with only a common phase on the clock. The time obeys T~pi L/(4J)=O(M/J). Time reversal gives the inverse operation. This one-cursor sequential implementation is slower than the parallel externally scheduled tree depths O(radius), but removes the switched-gate controller in favor of a static local Hamiltonian.

A useful distinction is that record completion already occurs at j>=G=L/2; the entire second half of the cursor path is idle with respect to the record. For all t in [2T/3,4T/3], the binomial parameter sin^2(lambda t)>=3/4. Hoeffding's bound therefore guarantees

Pr(record completed)>=1-exp(-L/8).

After ignoring the cursor the record/reference fidelity to the desired encoded state is at least that probability, since every term from the completed stages has the same exact record/reference state and all other contributions are positive. This is a readout window of duration 2T/3, not a pulse timed to an instant. The exact done probability can be calculated by binomial tail for any M. The provided unitary never erases the original quantum record. It also conserves number throughout the readout window. It is not a permanent halt: using a clock completion while letting the same closed Hamiltonian continue may undo the record operation on the returning clock.

There is an elementary no-halt theorem. If a finite time-independent unitary has a permanently stable done subspace (invariant under the Hamiltonian), its orthogonal projector commutes with the Hamiltonian. Initial overlap with that subspace is exactly conserved, so a computation beginning entirely outside cannot enter it at a finite time. More generally if a state lies in a specified subspace for an open interval of times, analyticity in finite dimension puts it there for all times. Permanent completion therefore requires a continuing cursor into new resources, a measurement/output handoff, a changed Hamiltonian or other nonstationary boundary conditions. The completion window avoids claiming irreversible halting in closed reversible dynamics.

## 3. Finite memory cannot autonomously recycle independent witnessed records

A separate exact resource theorem applies even to arbitrarily ingenious succession schedules. Suppose k independent messages of dimension D are maximally entangled with disjoint inaccessible references. Each is supplied in a fixed total-number n>=1 sector (e.g. a single excitation across D input modes). The end process resets the original message carriers to fixed blanks and leaves only M equal-gap memory oscillator modes to hold the records. Assume that all other registers, including cursor, workspace and any battery, return to a state independent of the messages and cannot carry side information to a decoder. Number conservation with no net extra stored excitations requires the bank to contain exactly N=kn quanta. Its available Hilbert dimension is

C(M,N)=binom(M+N-1,N).

An exact encoding preserving all k reference entanglements requires C(M,kn)>=D^k. This count is also sufficient for an abstract fixed-number isometry: choose D^k orthonormal Fock states in the storage sector and extend the isometry (with original carriers blank) within the full conserved-number sector to a unitary. This sufficiency does not assert a local autonomous synthesis. The bank may be initially blank but the former input modes must not be silently counted as independent memories if they retain records.

For fixed M, C grows polynomially as k^(M-1), whereas D^k grows exponentially for D>1. Hence a fixed-size number-conserving bank cannot store an unbounded sequence of independent quantum endings even though every oscillator has infinitely many levels. Allowing arbitrary energy rather than number conservation, a standard Gibbs entropy bound gives k log D <= M[(1+E/(M omega)) log(1+E/(M omega))-(E/(M omega))log(E/(M omega))] for mean excess energy E. This follows from maximal thermal entropy of each oscillator at fixed mean, subadditivity and concavity; it too excludes indefinite quiet storage in a finite bank at bounded local energy.

An explicit asymptotic density follows for fixed-number records from Stirling's formula: if M/k approaches a>0, then (1/k) log C tends to

s(a,n)=(a+n)log(a+n)-a log a-n log n.

Thus the minimum asymptotic storage-mode count per independent record is the positive solution a_*(D,n) of s(a_*,n)=log D. This is not a coding rate for arbitrary dynamics, just the sharp fixed-sector dimension threshold. Examples: D=2,n=1 gives a_*=0.29381537; D=3,n=1 gives .64179412; D=5,n=2 gives .74851401. At k=128 the exact minimum counts are 41,87,100 modes respectively (finite-size thresholds exceed the asymptotic ratios). As k grows the total actual number energy is still kn omega; code compression is not energy erasure.

There is even a one-excitation no-recycling obstruction for arbitrary vacuum-or-one-quantum records. The k-input *total number one* sector already has dimension k, corresponding to the identity of the one step whose record is excited. Under the same assumptions a bank of M modes has single-excitation dimension M, so M>=k is necessary even though all competing histories store only one quantum of energy. In general a finite input Fock cutoff 0<=n<=Q gives input sector dimension [z^N](1+z+...+z^Q)^k, and each such coefficient must fit in C(M,N) if every independent input basis state is to survive.

## 4. Quantitative failure if the bank is too small

If a reference is initially maximally entangled with a D_tot-dimensional input, all information passes through a C-dimensional memory sector, and the decoder has no side channel or previously shared ancillary entanglement permitting additional communication, the unconditional entanglement fidelity is at most

F_e <= min(1,(C/D_tot)^2).

Proof: for any positive rho_RM with dim M=C, rho_RM<=C rho_R tensor I_M (by Cauchy-Schwarz on a rank-one decomposition), and rho_R=I_R/D_tot by no-signaling. After the decoding channel Lambda, take the overlap with the target maximally entangled state. Positivity gives F_e <= C Tr[Lambda(I_M)]/D_tot^2 = C^2/D_tot^2. This is a bound for a complete memory bottleneck, including all recoverable output from the closed process, not a claim about a chosen subregion when a second record remains elsewhere. For k repeated fixed-number messages use D_tot=D^k and C=C(M,kn). When M is fixed, unconditional fidelity therefore vanishes exponentially in k (up to polynomial factors). For the single-excitation history code with k=80 and M=40 the bound is 1/4; with M=1 it is 1/6400. Preserving a classical count of the total energy is not preserving the quantum label of which event happened.

## Numerical verification and relation to the previous gapless birth theorem

birth.py constructs six local cursor graphs, including W33's degree-four point-line incidence graph. It checks full time-independent history Hamiltonians directly in small packet sectors, and larger examples via their exact history decomposition. The W33 case has M=80, L=316, a maximum local cursor Hilbert dimension 10 including vacuum (bounded by 2 Delta+2), T J=248.96998. The fixed readout window has length 165.98/J, and the analytic failure probability within the whole window is bounded by exp(-316/8)~7.00435e-18 (not a numerical double precision measurement of that tail). The cubic radius-four graph M=129 has L=512, maximum local cursor dimension 14, T J=402.90849. Direct small history Hamiltonian vector residual <=6.94e-14; all binomial readout probability residuals <=5.25e-14. Exact integer threshold computations cover 24 fixed-energy cases through k=128; 12 one-excitation resource cases and three entropy-density roots are included. The exponent bound is analytic, not inferred from the six graphs.

A geometry ending can first use the previous reversible local gapless symplectic patch map (which may require non-number-conserving squeezes and work to detach the coherent record), then use the static cursor to distribute that oscillator into a blank memory bank with equal frequency. This second stage leaves the remaining geometry/reference reduced state unchanged and conserves the record excitation energy. Work for the first stage, control configuration, the existence of blank memory cells and the mechanism that initiates the next cursor are not derived. In particular the record bank cannot be returned to empty and reused for independent messages indefinitely without exporting their coherent information or paying a fresh space/energy resource. This makes the limits precise rather than presupposing an infinite memory or a permanently halting computer. No derivation of observed gravity, particle constants or the complete TOE is claimed.
