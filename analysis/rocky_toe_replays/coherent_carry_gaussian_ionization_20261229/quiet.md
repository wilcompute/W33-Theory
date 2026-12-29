# One shared record rail suffices for autonomous collision capture

Intake [Life v0.19](https://github.com/wilcompute/W33-Theory/commit/057152fa01f5e9c41b22044373b9ff81ed977ef2) (uniform collision capture, local eligibility ecology, cyclic digits), and [Pass 13125 reservation](https://github.com/wilcompute/W33-Theory/commit/73a30e74513e467f625a91029bbe4ef742d73a9a). The previous capture theorem attached an independent tape to every possible collision bond. That apparent positional infrastructure is not necessary.

## Translation-uniform shared auxiliary rail

Take the previous length-L interval of two data fronts, with left/right ownership markers A,B, initially blank interior, immutable end seeds. All context transport uses the same gauge-dressed local transitions at coupling J. Lay ONE auxiliary rail of identical cells above the intersite bonds s=0,...,L and extending past the right seed. Each rail cell carries a lock bit and a three-state register D (blank), H (moving head), P (written trail). Initial rail is all blanks, all locks zero. Add three types of Hermitian local rewrite:

1. At any bond with adjacent A|B ownership, flip its local unlocked blank rail cell to locked H (and reverse), with amplitude J. Reverse is enabled only when that same H sits on its lock. The lock inhibits data-front erasures/growth on its two adjacent data sites. The ownership split remains written.
2. At every neighboring pair of rail cells, apply H,D ↔ P,H with amplitude K, independent of position and context; lock bits are not changed. This moves the head and writes or erases trail. Because the rail begins blank left of its lock, reverse movement stops exactly at that lock.
3. All remaining original data-front moves are those of the previous two-front core, with an extra condition that the target's two adjacent lock bits are zero. The gauge-dressed target-data operation remains W_context or its adjoint.

Every rule is local (at most three neighboring data markers plus two nearby locks, and one target carrier for the data operation; two rail cells for transport). Rules are uniform in position apart from the immutable boundary seeds; there is no external pulse sequence, front-position schedule, or per-bond separate branch tape. The auxiliary rail geometry and its local lock/transport species remain supplied.

The reachable sector is exact. Inactive rail means all blanks, all locks zero and one core state (a,b). Active rail means fully written ownership A^s B^(L−s), exactly one lock at s, one head at h≥s, trails at s,...,h−1, and all other rail cells blank. At root h=s, one edge returns to core; all other active states move only to neighboring h. Every complete collision bond can activate and no other can. A second activation is impossible in the reachable sector: there is only one A|B bond and it is locked. No other front transition survives.

Thus the invariant graph for an infinite rail is IDENTICALLY the previous triangular core with independent abstract semi-infinite tails. The tails are not separate physical objects. They are mutually orthogonal because the frozen ownership and lock positions differ. Even at the same physical head location h in the same shared rail, different s remain distinguishable. With length T=L+R+1 finite rail and R cells beyond the interval, the abstract tail at split s has length T−s. The exact reachable dimension is

    (L+1)(L+2)/2 + (L+1)T − L(L+1)/2.

The physical rail uses L+R+1 identical cells instead of order (L+1)R separate tape cells. For a single active job, only one contiguous portion is written. Effective Hilbert channels cannot be collapsed merely because the hardware is shared: the split residue is retained in orthogonal data/lock records.

## Autonomous growth in probability and finite-resource control

The previous proof for uniform J>0,K≥2J applies verbatim to this exact infinite graph. Row norm ≤2K, no square-summable eigenstates by tail recurrence and inward uniqueness; elimination of uniform tails gives absolutely continuous core spectral measures. Consequently unlocked-core probability tends to zero pointwise, and the collision is captured with probability tending to one. The relevant graph scattering context is [Varbanov and Brun](https://arxiv.org/abs/0906.2825).

There is a stronger actual record-growth statement: for any fixed d, the subspace of inactive core plus all active configurations with written length h−s+1≤d is finite-dimensional. The initial state's spectral measure is absolutely continuous, and each cross spectral measure to any fixed basis state is absolutely continuous by spectral-projector Cauchy-Schwarz. By Riemann-Lebesgue every one of those finite many amplitudes tends to zero. Hence the written record count diverges in probability in the infinite shared rail, without a supplied advancement schedule. This is not monotone sample-path ticking; the microscopic Hamiltonian is reversible, retreat still permitted and reversing the full state restores the blank rail. The statement uses an effectively unbounded fresh resource and not a finite cyclic clock.

For finite rail the shortest tail length is R+1, so the core-return polynomial comparison to the infinite graph is exact through order 2R and norm bound 2Σ_{n>2R}(2Kt)^n/n! on the difference of core-return amplitudes. Finite rail therefore supports an arbitrarily accurate finite observation window if sufficiently overprovisioned (eventual recurrences remain mandatory).

Replay: node dec29k_quiet.js exhausts actual local transition rules for 35 layouts L=1..7,R=1..5, verifying invariants, all reachable degrees and exact dimension. It then constructs the equivalent finite graph and integrates through t=50 with uniform J=1,K=2, R=360, degree-13 Taylor dt=.1, checking norm error under 1e−9. This is a numerical comparator, not a directed calculation. At t=50 unlocked probabilities at L=4,8,16 are .00035665987,.00316149645,.01637711115; these agree with the prior physically separate tails in the regime where finite truncation is negligible.

## Fuel requirement and reusable memory obstruction

As above each written rail cell may transfer μ energy from its initially charged battery to its marker/head/trail energy, at exact resonance. Rail rewrite H,D→P,H increases written count by one and releases μ; reverse restores it. Root activation consumes one new mark likewise. Since head and trail have equal marker energy, movement has no other battery cost. No energy is created. Inactive unused rail cells remain a fresh supply that can be interrogated locally. For fixed per-write mismatch δ≠0, the invariant Hamiltonian is H=H_hop+δ D with D the written count (zero on core), and ||H_hop||≤2K. Initial norm ||H ψ0||=sqrt(2)J. Conservation and triangle inequality give

    Pr(D≥d) ≤ min(1, [(sqrt(2)J+2K)/(|δ|d)]²).

This holds at all times in finite or infinite rail (the initial state is in the domain of the unbounded D), excluding the unbounded record-growth conclusion at fixed uncompensated mismatch. Fresh blank resources and energy resonance are distinct conditions.

For repeated independent merge jobs, if each job has L+1 possible split histories and one insists the completed data/temporary workspace be identical and reset after every job, reversibility must send the (L+1)^m orthogonal input history sequences into orthogonal retained external records after m jobs. Required output/residue dimension is at least (L+1)^m, or m log2(L+1) bits worst-case. This information cannot be recycled away using a fixed finite shared rail alone unless inverse uncomputation also removes the externally distinguishable history distinction or another system receives it. This is a capacity statement under explicit reset and retained-record premises, not a general entropy production theorem; reversible compute-copy-uncompute can reuse work space while keeping a new output register [Bennett, logical reversibility](https://www.cs.princeton.edu/courses/archive/fall04/cos576/papers/bennett73.html).

This removes the separate attached-lead hardware assumption from the one-interval example, and proves an autonomous locally enabled growth process with real fuel accounting. It does not derive auxiliary rail species, unbounded blank resources, a physical proper-time law, or a fully concurrent multi-job allocator.

The L=32 shared rail completed too: 393 cells, t=10,20,30,40,50 core probabilities .6772612651,.3682480896,.2386912443,.1436984496,.08593115756. Last locked completion .91406884244; separate-tail comparator required 33×360 rail cells, not counting locks. Exact graph matching plus finite resource overhead reduction, not a large-L runtime guarantee.
