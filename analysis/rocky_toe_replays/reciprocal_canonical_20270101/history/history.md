# Strict local realization of reciprocal history scheduling, and an exact bounded-degree locality obstruction

The previous `history` pass derived an autonomous rank-clock coupling for arbitrary finite causal posets from counts a(I) of compatible past histories and b(I) of possible futures. The exceptional recursive E6/E7 minuscule histories did not require state-dependent weights, but the next 232-history level did. This time we ask whether those global counts are necessary primitive inputs. We first prove that a direct fixed-radius mark-only realization is impossible. Then we construct an enlarged, strictly nearest-neighbor reversible token tape where those same weights arise as low-energy overlaps, without supplying either count to the microscopic Hamiltonian. The construction also supplies an exact discrete exchange-count clock without the continuous perfect-transfer weighting.

## 1. Exact fixed-radius obstruction even with known global rank

Consider a main chain of L events v_1<...<v_L followed by the event e. Attach two side chains, each of m events, to main events v_a and v_b with a<b<L; the side chains are mutually incomparable after their attachment points and neither is required for e. The undirected Hasse degree is at most three. Compare two valid ideals:

* I_a includes the main chain and the entire side chain attached at v_a, but not the other side chain or e.
* I_b includes the main chain and the entire side chain attached at v_b, but not the other side chain or e.

Both have global rank r=L+m, the same total event count R=L+1+2m, and e is available. The only differences in physical marks are on the two remote side arms. Let a(I) denote the number of linear extensions of the completed ideal and b(I) the corresponding number of remaining completions. For I_a, a(I_a)=C(L−a+m,m) because the first a main events are forced before the side arm becomes available and the rest is interleaving two chains. Adding e gives a(I_a+e)=C(L+1−a+m,m). The future has one independent event e and the other m-event chain, so b(I_a)=m+1, b(I_a+e)=1. The same formulas with b replacing a hold for I_b.

The exact previously derived squared history-clock coupling is consequently

    h_a²=(L+m+1)(L+1−a)/(L+1−a+m),
    h_b²=(L+m+1)(L+1−b)/(L+1−b+m).

For any integer observation radius d≥1 choose L=m=3d, a=1,b=2d. In the **same graph** and the same location e, the radius-d ball and all its completion marks are identical in the two cases. Both R and r are identical, so even providing the global exchange count and total event number does not distinguish them. The Hasse attachment points lie outside the ball. Yet

    h_a²=(6d+1)/2,
    h_b²=(6d+1)(d+1)/(4d+1),
    h_a²/h_b²=(4d+1)/(2d+2) → 2.

Thus no strictly fixed-radius mark-only local coupling rule can reproduce the exact history-count law for arbitrary bounded-degree causal orders. This is not a complexity-theoretic assumption. It is a direct indistinguishability obstruction on an explicit family of graphs. For any one common estimate of the two positive amplitudes, the minimax relative error is at least (h_a−h_b)/(h_a+h_b), which approaches 3−2√2 ≈17.16%; for the squared amplitudes it approaches one third. A common global energy normalization does not alter this ratio. Hidden memory, local signals propagated over time, an entangled schedule reference or a different approximate effective law can evade the restricted obstruction; the theorem does not prohibit every local microscopic theory.

The verifier checks the formulas against exact all-ideal path-count dynamic programming for d=1,2,3,4 and checks identical radius-d balls and max Hasse degree three through d=256 (2,305 events). At d=256, weights are exactly 1537/2 and 395009/1025, ratio 1025/514, with amplitude relative mismatch ≥.1708637.

## 2. Local token tape: global history counts as overlap, not primitive coupling

Let σ be a linear extension (a complete legal order) of the poset. Encode σ into a one-dimensional tape of R uniquely labeled event tokens plus one cut marker. The legal Hilbert sector comprises all |σ,r>, r=0,...,R, where r is the marker position and the R event tokens retain their order. The visible ideal I is the set of tokens left of the marker.

Define a local positive Hamiltonian H0 from every pair of adjacent event tokens. If they are incomparable, include the exchange Laplacian

    |uv−vu><uv−vu|,

where |uv−vu> means |u,v>−|v,u>. If they are directly ordered, no swap is permitted. The marker interrupts token adjacency, so H0 never changes the visible ideal. In a legal extension, adjacent comparable events must be linked by a Hasse cover: any intermediate required event would have to sit between them, contradicting adjacency. Thus on the preserved legal sector the test only needs the pair's direct compatibility table, not transitive path counts or global history occupancies. Adjacent swaps of incomparable tokens connect all linear extensions of any finite poset (transform one extension toward another by moving its next desired token left across incomparable tokens). With marker fixed, each component is the Cartesian product of the legal prefix and suffix extension graphs. Consequently the null space of H0 contains exactly one normalized uniform state per ideal,

    |I>_tape = [a(I)b(I)]^(−1/2) Σ_(σ:prefix I at |I|) |σ,|I|>.

Neither a(I) nor b(I) appears in H0. A local exchange ground-space construction naturally produces the counting normalization. This is related to adjacent-transposition Markov chains for sampling linear extensions ([Bubley–Dyer, 1999](https://doi.org/10.1016/S0012-365X(98)00333-1)); our use of the local Laplacian as a coherent ideal-dressing Hamiltonian and its coupling to the marker is separate.

Next permit the marker to swap with either neighboring event token; on tape bond r the positive swap amplitude is g sqrt((r+1)(R−r)). Introduce V as this local, static perfect-transfer hopping Hamiltonian. As before the underlying position weights are the [Christandl perfect-state-transfer chain](https://arxiv.org/abs/quant-ph/0309131); the new element is that each hopping edge changes the ideal through a *locally available* event token selected by the dynamically preserved tape. Every marker and token swap preserves the legal sector.

Let P project onto the H0 ground space, and let I→J be one eligible event at rank r. The two tape ground states overlap through marker transfer for precisely a(I)b(J) extensions: pick an arbitrary legal past prefix I, the next event J−I, and an arbitrary legal completion of J. Hence

    _tape<I|V|J>_tape
      = g sqrt((r+1)(R−r)) a(I)b(J) / sqrt(a(I)b(I)a(J)b(J))
      = g sqrt((r+1)(R−r)a(I)b(J)/(b(I)a(J))).

This is exactly the reciprocal history-count weight from the previous pass. All microscopic H0 terms are identical conditional two-token exchanges, and V uses only the supplied fixed tape position factors, with no history-count-dependent parameters. The apparent nonlocal ideal-only dynamics comes from eliminating a physically retained coherent reference, not from a mysterious instantaneous action.

The terms are strictly nearest-neighbor on the enlarged tape with local alphabet size R+1, using a compatibility table of event identities. They are *not* strictly local in the original causal-order graph after eliminating the tape. The preserved sector has one copy of each token, and valid initial order, which are supplied constraints. For a bounded-degree Hasse graph, a fixed-qubit gate-level implementation can put the token identity and its immediate predecessor/successor identities in a binary block of O(log R) qubits. Adjacent blocks can compare identities to the neighboring list using reversible XOR/equality/Toffoli gates, compute a symmetric permission bit, conditionally swap the two words, and uncompute the permission bit (the predicate is unchanged by exchange). Internal routing within adjacent blocks gives only local finite-qubit gates at additional depth. This is a straightforward reversible compilation of the local predicate, not a tested fixed-dimensional static Hamiltonian or a proof that its perturbative compilation preserves the stated gap.  In particular this does not claim a universal fixed-size elementary exchange law. For a finite given poset no globally counted amplitudes are needed.

## 3. Full finite-penalty dynamics and exact unprojected rank clock

Take H=Δ H0+V with static Δ≥0. The entire rank-uniform subspace

    |u_r> = Z^(−1/2) Σσ |σ,r>,     Z=#legal extensions,

is invariant even at finite Δ, including Δ=0. Each |u_r> is killed by H0 because it is uniformly weighted in every ideal block; V acts as the exact supplied spin-chain adjacency on the marker position independent of σ. Its image in the dressed ideal basis is precisely Σ_|I|=r sqrt(a(I)b(I)/Z) |I>_tape. Therefore the ideal marginal and the exact ordinary binomial rank law emerge without any Zeno limit for this initialized rank subspace. At T=π/(2g) the tape completes, and twice T returns it up to common phase. This result retains the hidden schedule reference. Replacing the pure uniform tape by a classical random legal extension yields the same population marginals but does not produce the same coherent ideal ground-space dynamics.

For a generic individually initialized dressed ideal (not the rank-uniform combination), V can excite H0 modes. We therefore separately bound and simulate the genuine projected dynamics. Put g=1/R so ||V||=1 exactly, and let δ>0 denote the smallest nonzero H0 eigenvalue. Split evolved state as p=Pψ, q=Qψ (Q=1−P), initially q=0. Write A=PVP, B=PVQ, C=QHQ≥(Δδ−1)Q. For c=Δδ−1>0, integrate the exact q(t) equation by parts to obtain

    ||q(t)|| ≤ [2+2t]/c,
    ||p(t)−exp(−itA)p(0)|| ≤ [2t+t²]/c.

Here ||A||,||B||≤1 and ||p'||≤2 were used. Summing bounds the full state error by (2+4t+t²)/c. Thus the unrestricted dressed-ideal simulation tends to the reciprocal history law at finite time as Δ grows. This is a direct strong-coupling estimate in this finite model, in the spirit of [Facchi–Pascazio quantum Zeno subspaces](https://doi.org/10.1103/PhysRevLett.89.080401). There is a useful rigorous polynomial control of this penalty gap. The primary [Bubley–Dyer paper](https://www.math.cmu.edu/~af1p/Teaching/MCC17/Papers/linext.pdf) proves path-coupling contraction 1−1/K for its lazy adjacent-transposition chain on n-element linear extensions, with position probabilities f_j=j(n−j)/K and K=(n³−n)/6. Contraction applied to a nonconstant Lipschitz eigenfunction gives spectral gap at least 1/K. The weighted discrete Laplacian is I−P_f=(1/2)Σ f_j L_j, bounded above in quadratic form by floor(n²/4)/(2K) times the unweighted Laplacian H0=ΣL_j. Since both have the same uniform kernel, the unweighted nonzero gap is at least 2/floor(n²/4)≥8/n². Each fixed-ideal tape block is a Cartesian product of two such extension graphs of sizes at most R; its Laplacian is their sum and the smallest nonzero eigenvalue is the minimum of the nontrivial factor gaps. Hence δ≥8/R² uniformly across nontrivial blocks. This bound is deliberately conservative but implies Δ=O(R⁴/ε) is sufficient in our finite-time error estimate for t=O(R) and target amplitude error ε (with ||V||=1). The initialized rank subspace, of course, needs no large Δ at all. The scaling pertains to the projected evolution, not a bound on uniform-state preparation through the interpolating Hamiltonian. In particular projected ideal dynamics is not exactly physical at arbitrary Δ for arbitrary input.

## 4. Removing even the continuous-time position weights: local reversible exchange-count head

For a discrete repeated exchange architecture, give the marker an R/L direction flag. The identical adjacent gate on all tape bonds is the involution

    |M_R,a> ↔ |a,M_L>

for every event-token label a. It acts as identity on all other pair states. A layer consists of these gates on alternating disjoint even or odd bonds, followed by an on-site flag flip M_R↔M_L. Start with the marker at the left endpoint tagged R, and alternate even and odd layers. In each forward layer the marker deterministically crosses one token to the right, because after the bond swap the flag flip restores R and the next active bond has opposite parity. At the far endpoint the next active bond is absent, so the flag alone reverses direction. The leftward process is the exact inverse route. After R forward layers every event has been recorded, and after 2R+2 layers the tape and initial flag are restored.

This is a reversible, strictly local gate-level schedule with no size-dependent transfer amplitudes or externally chosen next event. The legal tape itself is the input schedule reference; it can carry a coherent superposition of histories. It supplies an exchange-count clock with one completed event per forward layer, not a Hamiltonian derivation of universal proper time. The checkerboard tick, initial head orientation, boundaries and tape preparation are still supplied. A unitary has been specified, not a mechanism for irreversible absolute time selection.

## 5. Preparing the uniform input with count-free local interactions

The uniform legal extension state initially needed at rank zero is itself the unique ground state of the adjacent-swap H0 block with marker held at the left. It can be prepared using only a local diagonal mismatch Hamiltonian selecting one chosen legal extension and H0. Interpolate from the mismatch field to H0 while the marker is held fixed. At interpolation s=0 the chosen product tape is a unique ground state; for every s>0 the Hamiltonian is irreducible stoquastic within the legal sector and has a unique positive ground state. In a finite system the gap remains positive across the closed interval by eigenvalue continuity and uniqueness; this does not give an efficient asymptotic lower bound. Thus a finite adiabatic preparation exists without globally supplied extension counts.

We explicitly simulated midpoint propagation of the 78-dimensional E6 extension block. Its minimum gap across 101 sampled interpolation values was .386943. Starting from a canonical legal extension, the final uniform-state fidelity was .87350 at duration12, .98797 at duration48, and .99716818 at duration96 with 3,072 steps. The half-step comparison at duration96 agrees at the 5e−7 level. The preparation ramp is externally scheduled, not itself an autonomous arrow. An initially ordered legal tape and local control resources are required. No claim of preparing uniform ground states at finite time exactly from arbitrary incoherent states is made.

## 6. Numerical replays and resource cost

The replay derives legal extension tapes via adjacent compatible swaps, not global permutation enumeration. It constructs all local tape Laplacian edges and marker edges before independently computing the ideal path counts to verify the projected amplitudes. Seven complete cases were run: 4-event chain, 4-event antichain, 3-event V, minimal 4-event N obstruction, the six-event Ferrers model, D5 and E6. Largest explicit tape dimension is 1326 (E6 with 78 legal extensions × 17 marker cuts). All projected amplitudes agree with the count formula within 5e−16; full uniform-rank invariance residual is zero. All actual finite-Hamiltonian transfers and recurrences at Δ=0,1,4 pass; largest endpoint amplitude residual 4.28e−13. The local discrete head is independently checked over every legal extension (3,302 exact inverse checks); the tape graph includes 6,994 directed compatibility-swap checks and 1,524 marker edges.

For E6 the smallest nonzero penalty gap is .37711678. For a non-rank-uniform initialized dressed ideal, t=1, the full-vs-projected error is:

| Δ | error | leakage norm |
|---:|---:|---:|
|0|.635357|.598890|
|2|.499453|.474389|
|8|.266042|.251768|
|32|.041569|.037336|
|128|.014510|.013676|

All analytical bounds at Δδ>1 hold. The close match of projected matrix elements is not confused with exact unrestricted full-Hamiltonian evolution at finite penalty.

The local tape removes the need to feed global counts into couplings, but the tape contains those correlations as a real extra resource. Its legal-sector Hilbert dimension is Z(R+1), and each tape site has R+1 token/marker labels (R+2 for the direction-tagged discrete head). The recursive history sequence gives:

| Events | Ideal histories | Legal extensions | Tape dimension |
|---:|---:|---:|---:|
|6|10|5|35|
|10|16|12|132|
|16|27|78|1326|
|27|56|13,110|367,080|
|56|232|34,331,977,926,000|1,956,922,741,782,000|

The last two tape dimensions are exact counting results, not explicit simulation of those enormous Hilbert spaces. Local representation uses R+1 physical tape sites with a growing alphabet, rather than materializing a Hilbert vector of Z(R+1) classical coordinates. Its physical ground preparation and runtime cost beyond E6 have not been established.

Replays: `OPENBLAS_NUM_THREADS=1 python history.py > history.json`. NumPy/SciPy only. All source-graph constraints, event/marker degrees of freedom and initialization remain supplied. The result is a local microscopic comparator in which global history-count couplings arise from coherent configuration overlaps. It precisely identifies why a fixed-radius instantaneous mark-only rule fails and how an enlarged reversible schedule reference can repair it. It is not a derived relativistic spacetime, an irreversible material arrow or a completed TOE.
