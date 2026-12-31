# Autonomously coupled geometry and recovery: exact coherent work-ledger cancellation and a non-Abelian energy spectrum

The preceding force/recovery model treats the geometry quench as an external change of Hamiltonian, followed by an energy-conserving recovery from a newly independent battery. It proves that exact coherent relocation of arbitrary input states is impossible under those assumptions: different logical branches deposit different energy, inconsistent with an input-independent finite-mean environment after perfect recovery.

Here we change the physical system precisely where that theorem applies. The geometry switch itself must be reciprocal and energy conserving with a retained work ledger. The recovery is then allowed to act on that same correlated ledger, rather than an independent post-quench battery. We construct exact coherent cancellation for arbitrary logical input with only a finite NUMBER-state battery, and embed it into an autonomous, geometry-dependent, uniformly coupled closed graph Hamiltonian. This does not contradict the prior no-go; it is a concrete mechanism avoiding its independence assumption.

## 1. A reciprocal raw geometric event is an energy-shell isometry

Use the previous physical memory: H_g=Δ Q_g, Q_g=|b_g><b_g|, P_g=I−Q_g, with rank-three dark P_g in four-dimensional memory. Let the battery have D≥2 equally spaced levels |n>, energies nΔ. Include the actual geometry state |g> as a quantum register, not an external parameter. The bare conserved energy/charge is the single global operator

    H0/Δ = Σ_g |g><g|⊗[Q_g⊗I + I⊗N_B].

Its spectrum is integral. Thus all transition terms are required to preserve the same U(1) charge H0/Δ; battery charge and bright excitation are exchanged reciprocally. This is a specified conserved energy-like charge, not a claim that it is measured physical electromagnetic charge or that a compact photon has been derived.

For every interior total-energy shell n=1,…,D−1, define the exact shell embedding

    F_(g,n)|ψ> = P_g|ψ>⊗|n> + Q_g|ψ>⊗|n−1>.

It is an isometry from the whole four-level memory space into the n shell of geometry g; the two terms are orthogonal and both have total energy nΔ. In fact its range fills that shell. A candidate physical memory operation V associated with a geometry transition g→h has the energy-preserving lift

    L_(h←g)(V) F_(g,n) = F_(h,n) V.

On interior shells this is a unitary between complete fixed-charge sectors. Expanded in physical bright/dark projectors it produces exactly the battery shifts needed to account for transitions. For example the raw geometry change with V=I takes previous dark |v> into a new basis at h without rotating its physical state. Its bright component must debit one battery energy level; no energy appears from an invisible externally powered deformation. At the two ladder boundaries the dimensions are three (total zero, all dark) and one (top total energy, all bright); we supply separate energy-preserving unitary completions there and initialize only an interior shell. This makes the full finite-dimensional network globally Hermitian and unitary, not just a restricted formal nonunitary shift.

Crucially, **composition is exact on every interior total-energy shell**:

    L_(k←h)(W) L_(h←g)(V) F_(g,n)
      = F_(k,n) W V
      = L_(k←g)(WV) F_(g,n).

The work ledger can be borrowed and returned in one coherent compound transformation. This is related to the general coherent ladder unitary lift of [Åberg](https://arxiv.org/abs/1304.1060), but here finite interior shell embeddings and geometry dependence are explicit, and the result is exact even for a completely incoherent number-state battery in that shell.

## 2. Geometric work is recovered exactly if its ledger is not prematurely discarded

Take a raw transition from bright e to bright b=cosθ e+sinθ v, exactly as in the preceding force analysis. For initial logical v, the raw reciprocal event produces

    cosθ |v_θ,n> + sinθ |b,n−1>,

while every other orthogonal dark vector remains in its dark direction with battery n. For a maximally mixed logical qutrit, the actual mean battery debit is Δ sin²θ/3, equal to the previous external quench work; now the debit is carried explicitly in the quantum state and total charge stays fixed.

Let T_(hg) be the supplied polar comparison unitary from dark P_g to dark P_h (and bright to bright). Apply its energy-conserving lift at the new geometry h to perform recovery. The exact composition rule gives

    L_(h←h)(T_(hg)) L_(h←g)(I)
      (|ψ>⊗|n>) = (T_(hg)|ψ>)⊗|n>

for every ψ in the old dark subspace. The memory arrives in the new dark subspace, all battery work is restored and there is **no logical error, battery phase resource or residual environment correlation**. The battery can have remained a pure number state initially because the raw event creates precisely the energy-coherent correlation needed by the recovery. This is not a general bare-carrier gate with a finite independent battery. It relies on the geometry itself being included and retaining its correlated work ledger across the compound event.

There is an exact counterfactual experiment: dephase the battery number between the two steps, thereby converting the transient work record into a classical record before recovery. With c=cosθ,s=sinθ and d=3, the resulting unconditional Bell fidelity is

    F_read = [(d−1+c²)²+s⁴]/d²,

and residual bright system energy is Δ·2c²s²/d, as can be seen by writing the two distinct work-number branches explicitly. For θ=π/4 the coherent unobserved ledger gives F=1, but the prematurely measured/dephased ledger yields F=13/18 and residual bright energy Δ/6. Thus exact energy registration can obstruct rather than enable coherent recovery when its backaction is ignored. This illustrates why a work record may need to remain quantum information until the compound physical exchange is finished. It is not a claim that all environment measurements or adaptive recovery must fail.

The verifier constructs all full finite work-lift unitaries for D=2,3,5, four deformation angles and every interior shell, checks them against full Hamiltonian commutators and exact reciprocal transfer, then actually projects onto intermediate battery number sectors, applies the same recovery, and computes Bell fidelities and energies from the resulting physical vectors. Every coherent cancellation and dephased formula agrees.

## 3. An autonomous coupled geometry Hamiltonian, no separate head

Take actual geometry rays as vertices of a figure-eight: two bright-ray triangles sharing root e. For one loop use v=e0 and for the other use v=(e0+e1)/sqrt2 in the noncommuting case, or v=e0 for the commuting comparator. Each geometric triangle is

    e → (e+v)/sqrt2 → (e+i v)/sqrt2 → e.

As in the previous operational memory report, the polar product on each loop gives a phase exp(iπ/4) on its chosen dark line. Each geometric edge gets subdivided by one explicit raw/recovery eligibility configuration: g→[h,raw]→h. The intermediate flag is an actual geometry/edge stage label (its bright ray is that of h). It is not an independently moving programmable clock. The full graph has eleven vertices: five completed geometry configurations (shared root plus two in each triangle) and six intermediate configurations. Even if two rays coincide in the commuting comparator, their geometric route labels are physically distinguished by the same graph incidence; comparisons use this fixed graph. The eligibility pattern, projectors and interactions are supplied, so this is a closed native graph comparator, not a derivation of graph selection from a geometry-free primitive.

For every graph edge a↔b apply the appropriate work lift W_ba (raw identity transfer or polar recovery). Use one uniform hopping strength J and define the time-independent total Hamiltonian

    H = H0 + J K,
    K = Σ_(a,b) [ |b><a|⊗W_ba + |a><b|⊗W_ba† ].

Each sector intertwining identity ensures [H0,K]=0 exactly. There is no imposed sequence of raw and recovery pulses or external time-varying Hamiltonian. The actual vertex adjacency makes a local transition eligible; amplitudes evolving from a vertex can explore either loop and can reverse. Continuous Schrödinger time and the fixed Hamiltonian are still physical inputs, not derived from exchange count.

There is an exact invariant bundle on each interior shell: at a completed vertex g the allowed memory subspace is P_g with battery number n; at an intermediate state [h,raw] associated to g→h it is F_(h,n) P_g. The raw edge maps the two corresponding fibers isometrically; the recovery edge maps onward to F_(h,n)P_h; reverse transitions perform their inverses. The whole direct sum is therefore invariant under H. In particular regardless of the quantum superposition of paths and loop windings, measuring a completed geometry reveals the memory in its correct dark subspace and the battery EXACTLY at its initial number n. At intermediate geometry, actual work is borrowed and remains coherently available for recovery.

For D=3 the full autonomous network is 132-dimensional. Its interior dark/ledger invariant bundle has dimension 33. We directly diagonalize H and propagate a full logical qutrit isometry from the root at seven times. Every completed-vertex component has dark memory and restored battery, even though intermediate vertices carry a physically measurable work debit. For example at dimensionless time Jt=2, in the noncommuting graph the probability of being at an intermediate geometry is .800010 and the mean work debit .136345 Δ, while at Jt=5 the analogous numbers are .394670 and .077369 Δ. The total state is reversible and includes all correlations; no measurement of the intermediate record is required to schedule further transitions.

There is no guaranteed finite absorbing completion; amplitudes recur and reverse. This is a closed geometric continuous-time quantum walk with work-conserving edge maps, not a deterministic irreversible task manager. Extracting a final classical result or harvesting net work still requires a readout/control apparatus and its thermodynamic accounting.

## 4. Observable autonomous spectrum detects joint holonomy

The two rooted holonomies on the dark qutrit are A=I+(z−1)P_v and B=I+(z−1)P_w, z=exp(iπ/4). Their individual traces in both the commuting and noncommuting comparator are 2+z (identical), as are each loop's separate eigenvalues and the complete graph's bare topology. Yet simultaneous transport on the graph detects their relative orientation.

In the commuting case w=v; in the noncommuting case |<v,w>|²=1/2. Then the actual 33-dimensional effective Hamiltonian K on the invariant bundle has distinct spectra (maximum sorted energy difference .03691504·J). The distinction is not produced by an externally selected Wilson loop order: the closed time-independent Hamiltonian itself includes amplitudes for both loops.

The first difference in full invariant-bundle trace moments is exactly at order 12. Here is the combinatorial reason. The subdivided graph has two independent simple six-cycles. A closed walk of length <12 cannot wind nontrivially around both. If it winds at most one, its trace depends only on that individual holonomy, which is identical in the two comparators. At length 12 the only newly distinguishing walks wind once around each of the two cycles, in either orientation. For signs σ,τ∈{+1,−1}, the change in tr(A^σ B^τ) is

    −(z^σ−1)(z^τ−1)/2,

since tr(P_v P_w) changes from 1 to 1/2. Summing over orientations gives −2(1−cosπ/4)^2. There are two orders at the common root. For the full graph trace each root-based word accounts for six cyclic starting positions, because the total 12-step closed walk passes through the common root twice. Therefore

    tr(K_noncomm^12) − tr(K_comm^12)
        = −24(1−cosπ/4)^2
        = −2.058874503... .

This is checked against the actual 33×33 invariant-bundle matrices, as are equality of all preceding trace moments. Thus the autonomous energy spectrum can detect a joint geometry relation concealed by every individual loop's trace, despite exact reciprocal work cancellation. It is a geometric Wilson-loop spectral test, not a proof that gravity energy has this graph spectrum. For example the comparator with nonorthogonal projectors is chosen and the first trace difference reflects their relative overlap; it does not establish that arbitrary unknown non-Abelian gauge data can be reconstructed from one spectrum.

## 5. Prior work, verification, and remaining resources

Repository searches for “coherent battery work ledger geometry transport”, “history Hamiltonian work battery energy shell”, and “autonomous geometry recovery holonomy battery” identified earlier [local reversible ledger charging](https://github.com/wilcompute/W33-Theory/blob/745f8f97c3b556fba2f2a4498dd1426f98957e28/papers/life/sections/08h_mixed.tex) and [coherent geometry/head resource accounting](https://github.com/wilcompute/W33-Theory/blob/745f8f97c3b556fba2f2a4498dd1426f98957e28/analysis/rocky_toe_replays/relational_resources_20261229/prep.md). The prior immediate packet showed finite independent coherent work-battery error and a general exact-recovery obstruction. The new mechanism treats the raw geometry move and recovery as a single reciprocal coherent process through the same ledger, with finite exact interior-shell composition. It complements rather than invalidates that independent-battery obstruction. Quantum graph transport with matrix holonomy is known in other settings; see for example [non-Abelian gauge field optics](https://www.nature.com/articles/s41467-019-10974-8). The distinct project result here is the combined finite work ledger, invariant physical recovery bundle and explicit autonomous spectral discriminator under exact charge conservation.

Replay OPENBLAS_NUM_THREADS=1 python process.py. Checks full finite-shell lift matrices at D=2,3,5 for four deformation angles and all interior shells; actual raw and dephased recovery energy accounting; two complete 132-dimensional autonomous Hamiltonians and their invariant dark/ledger bundle evolution; all lower trace moments and the exact twelfth-moment difference. The user goal of linking force and recovery is supported here in a strictly scoped way: transient geometric energy cost is a real coherent ledger transfer, recoverable exactly only when the correlation is retained, and joint geometry leaves an observable autonomous energy spectrum. The projector Hamiltonian, edge eligibility structure, uniform exchange coefficient and integer battery spacing are still supplied. No physical photon mode, link charge law, gravitational force or complete TOE is derived.
