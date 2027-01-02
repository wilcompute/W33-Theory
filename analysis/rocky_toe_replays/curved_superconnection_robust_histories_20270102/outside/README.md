# Robust quantum/classical temporal memory frontier and an operational four-slot witness

The preceding `reciprocal_vacuum_twisted_frames_20270102/outside` packet proved that a deterministic stabilizer comb with canonical Bell dimension D=q^e and classical cardinality C=q^c at a cut is exactly realizable with d coherent levels and f classical values iff f floor(d/D)≥C, with simultaneous cutwise achievability. Exact zero-error resource counting alone does not tell us what measurement precision can distinguish inadequate memory. This extension gives a quantitative, dimension-only fidelity certificate against *arbitrary* approximate competitors, even nonstabilizer ones.

The general memory-cost context is [Bisio–D'Ariano–Perinotti–Sedlák, Memory cost of quantum protocols](https://arxiv.org/abs/1112.3853). The canonical stabilizer normal form and exact Pareto proof are prior repository work. Related experimental constructions include the prior `local_causal_phase_seams_20261231/temporal.md` single-carrier discrimination and event-ready shared-memory witness. The following joint Bell+classical bound is different: it detects the simultaneous need for quantum data and distinguishable classical flags, not merely a single Bell witness.

## Robust frontier

Let r=d mod D, s=floor(d/D). Define

    B(D,C;d,f) = [min(C,fs) + (r/D) min(f,max(0,C-fs))]/C.

Then for the normalized Choi state J of a target stabilizer comb and any causal process J' whose cross-cut hybrid memory has at most f classical values and quantum dimension d at each value,

    F(J,J') ≤ B(D,C;d,f),

where F is **squared Uhlmann fidelity**. Consequently their trace distance obeys

    (1/2)||J-J'||_1 ≥ 1−sqrt(B).

This bound is robust to mixed, adaptive, arbitrary nonstabilizer competing memories, provided every cross-cut shared resource is counted and the later intervention inputs/reference states are fresh and independent of the earlier engine. It does not rely on the approximate process obeying the stabilizer normal form.

Proof: use the known target's local decoders on both Choi regions. They extract a uniform perfectly correlated classical label α∈{1,…,C} and a pure maximally entangled D×D Bell factor. In the competing process, condition on its extracted past label α and internal classical memory value j. Its future decoder (including all prescribed fresh Choi inputs) defines a CP trace-nonincreasing instrument Λ_(α,j) from the d-dimensional memory to the D-dimensional future factor, selecting the future flag α. The positive Bell test effect is

    X_(α,j) = (id ⊗ Λ_(α,j)^*)(Φ_D).

Its trace equals Tr[Λ_(α,j)^*(I_D)]/D. The probability of passing the joint Bell AND flag test in that branch is at most h_(α,j)=min(1,Tr X_(α,j)). Because the future instrument sums to a trace-preserving channel, sum_α h_(α,j)≤d/D for each j. These bounds hold for all conditional matter/reference states, not only for separable ones.

For each α choose a j maximizing h_(α,j), and let n_j be the number of labels assigned to j. Thus

    Σ_α max_j h_(α,j) ≤ Σ_j min(n_j,d/D),   Σ_j n_j=C.

Maximize this integer budget: fill s full D-level labels per flag, then at most one fractional label worth r/D per flag. Additional labels beyond those cannot increase the score. This gives the numerator of B exactly.

For the competing Choi state, let p_α be the marginal probability of the past label and q_α the probability of matching that label AND passing the Bell test, so q_α≤p_α max_j h_(α,j). Perform these fixed measurements, with failure outcomes included. The target distribution has q_α=1/C for all α and no failure. Fidelity is monotone under CPTP maps, hence by Cauchy–Schwarz,

    F(J,J') ≤ (Σ_α sqrt(q_α/C))² ≤ (Σ_α max_j h_(α,j))/C ≤ B.

Fuchs–van de Graaf yields the trace-distance lower bound. If the past label is externally imposed uniformly, directly Σ q_α≤B, rather than using its possibly biased marginal. In the exact case B=1 iff the previous integer packing criterion holds.

For the abstract canonical Bell+flag state-preparation task, the bound is tight: encode each completely served label in a full D-level block and the fractional one in the residual r-level block of a flag's memory. Prepare a truncated Bell state on that block, with squared overlap r/D with the target. Use either uniform α (joint-event optimum) or weights p_α∝h_α (Uhlmann-fidelity optimum). A trace-preserving decoder maps each block to its label and its embedded D-level factor. This achieves B for these state resources. It does NOT prove that every causal comb has an approximate channel realization attaining B: fixed incoming reference marginals or causal constraints may impose stronger limits. No extra cross-cut reference is made available to the competing device.

Examples for a target D=C=3:
- A single qutrit, no classical side register (d=3,f=1): F≤1/3, trace distance≥0.42265.
- Five coherent levels, two classical values (d=5,f=2): F≤8/9 even though the plain dimension product fd=10 exceeds DC=9 and the old operator-Schmidt inequality is weaker.
- Two coherent levels, three classical values (d=2,f=3): F≤2/3.
- One qutrit plus three classical values, or nine coherent levels without a classical register, can attain perfect fidelity.

The 2,400 exact small integer allocations and 255 instances where this bound improves the simple dimension product are independently checked in `robust_memory.py`. Thirteen explicit CPTP decoder families, truncated Bell preparations and their target-support fidelity matrices test the construction. This is numerical only for the density matrices, with exact rational combinatorial bounds.

## A four-slot operational discriminator

The previous two-slot census had no class with both quantum and classical memory simultaneously necessary. A simple four-slot causal process does. Slot 1 accepts half of a qutrit Bell pair and retains it, returning a fixed |0>. Slot 2 accepts an independent uniformly random classical ternary input α, retaining only the label and returning |0>. Slot 3 releases the original quantum memory (discarding the new input), and slot 4 releases α (discarding the new input). No external pre-shared state of the device and reference is assumed; the reference is retained only by the tester and not accessible to the device.

The stabilizer label subspace is generated by the two Bell correlations I1--O3, the two fixed output Z labels O1,O2, and the classical Z correlation I2--O4. Its causal filtration is exact. The successive (D,C) costs are (3,1), (3,3), (1,3), with trivial endpoints.

Record whether the final Bell projector on the unaffected reference and output 3 succeeds AND output 4 equals the secretly randomized input 2. The ideal score is 1. For a competing device with only an internal qutrit and no classical side memory, the joint score cannot exceed 1/3. Two classical values and one internal qutrit give at most 2/3; two internal levels and three classical values also give at most 2/3. This is a fixed physically admissible test with a quantitative gap, not just an abstract comparison of two simultaneous qutrit states. It certifies the dimension of operational temporal memory for the supplied process. It does not discriminate every model with a single underlying photon, since ordinary storage modes and hidden permitted registers can implement the same behavior.

Replay `four_slot_witness.py`: exact finite-field causal and cut-rank checks plus the ordinary Bell/flag test. `finitefield.py` is copied from our preceding exact hybrid-memory packet as a self-contained reference helper. The physical four-slot preparation is an experimental proposal, not a hardware measurement.

## Robust cost of never discarding records

The previous exact archive result can also be made stable under errors. For a target stabilizer prefix Choi state of rank R=q^a, its spectrum is uniform on that support. Any competing rank-K state has squared fidelity at most min(1,K/R). Indeed choose the competing support projector P: `Tr(P J_A)≤K/R`; the two-outcome measurement {P,I−P} sends the competing state to (1,0), and fidelity monotonicity gives this bound. A uniform state on K target support dimensions attains the inequality as a rank-limited state comparator.

For a pure globally reversible realization, with a live physical hybrid memory of dimension at most fd and a retained archive of dimension K (all initial purification and discarded-history modes counted), the prefix's Choi rank is at most fdK. Thus a full-process squared fidelity η demands

    fdK ≥ η q^a.

Similarly, if approximating the specified canonical hybrid past state of the prior pass, with rank q^(a−e), the archive alone must obey K≥η q^(a−e). These are rank bounds, not assertions that all such approximations can be implemented causally with matching memory at every cut. An uncounted mixed initial environment, cross-cut resource or discarded history invalidates the pure-world accounting.

A memoryless completely depolarizing qutrit history, with live dimension one, requires at 99% squared fidelity an archive dimension at least ceil(0.99×3^(2k)) after k slots. One percent approximate error barely reduces this exponential storage burden. This gives the never-forgetting proposal a precise error-dependent resource implication but no universal cosmological entropy-production law. Replay `robust_archive.py` verifies the optimal rank comparator and large integer lower bounds through 64 slots.

For repeated completely randomized trials with an event recorded on every run (no postselection on the hidden label), the competitor's conditional success probability remains at most B after every previous history, as long as the tested cross-cut resource bound still applies and the fresh inputs are independent. Consequently its score sum is upper-tail dominated by Binomial(N,B); this follows by sequentially coupling each conditional Bernoulli outcome to an independent uniform random number (or by backward recursion). The verifier also gives exact rational tail bounds at 20, 50 and 100 trials for four restricted architectures. Instrument calibration, fresh-input independence and exclusion/counting of other retained device records are necessary for the physical witness. A small observed p-value against this class is not evidence against ordinary QED or a one-photon interpretation with additional resources.
