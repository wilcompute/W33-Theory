# Thermal memory role recycling, finite reset bounds, and the clock entropy-energy envelope

Intake [Pass 13125](https://github.com/wilcompute/W33-Theory/commit/dd3f67dd58542da182f072cb3b57f078e3b9e610) and [Life v0.20 shared record rail](https://github.com/wilcompute/W33-Theory/commit/c7b50a575becc8e707f948e3f0ac07c00bb230d3); [Pass 13126](https://github.com/wilcompute/W33-Theory/commit/3c50d202c9999f7a447a9786bb998fac70b98579) reserved at lookup. Prior finite-rail capture showed reversible growth and a split-history capacity constraint. This pass separates physical energy exchange, memory recycling by role change, and entropy of coherent versus classical clock records.

## A genuine local, reversible role recycler

Take a rail of cells with static d-level data registers and a mobility marker in states D (available), H (active head), P (passed). Initially H occupies cell zero carrying an arbitrary memory state ρ, possibly entangled with inaccessible reference R; all later cells D carry independent thermal state τ=e^(−βh)/Z at the same local data Hamiltonian h. Use the position-uniform, time-independent local transition H,D↔P,H at amplitude J, identical for all two-cell data configurations. The head's program payload (if present) moves with H unchanged. The data registers may be regarded as active memory versus dormant cell according to whether H occupies them. The transition is Hermitian, energy conserving on the data if h is identical and marker energy is resonantly compensated; there is no schedule of external SWAPs. The exact invariant marker graph is an endpoint-start uniform path, and its Hamiltonian is tensored with the identity on static data.

This is literally memory role reassignment, not destruction of the old memory. For any head position j>0 the current active data is a fresh thermal cell, while the original state and any reference correlations stay at cell zero. The operational active-memory reduced channel (measure head position and read its local register, or trace after coherent address-controlled routing of the readout) is exactly

    R_t(ρ)=p_0(t)ρ + (1−p_0(t))τ

on ordinary input states, with channel decomposition p_0 Id +(1−p_0)Tr(·)τ valid even on inputs entangled with R. Here p_0 is the head-return probability. If initial input is the maximally mixed d-level state, probability of active memory in the blank ground is p_0/d+(1−p_0)τ_0. For an arbitrary input it is at least (1−p_0)τ_0. The head may return; this restores access to the old record rather than generating a fresh repeated reset. Conditional on the head being elsewhere, the old data at zero is no longer part of the active memory but remains in the physical environment. Tracing the head for the stated channel is essential, not proof that coherently addressed alternatives have no other correlations.

On the half-line the return amplitude tends to zero by the absolutely continuous sine-mode spectral measure, giving asymptotically thermal active memory with no time-dependent control. The finite M-cell path mean-return probability is exactly 3/[2(M+1)] from the simple spectrum and endpoint sine modes (compare [Godsil, average mixing](https://arxiv.org/abs/1103.2578)). It does not converge irreversibly at fixed M. The replay for M=256 with J=1 gives p_0(50)=2.3805621e−6 and mean-return .0058365759; for d=9 and τ_0=.99, maximally mixed input has blank probability .98999790775 at t=50. Deterministic thermal blankness is not reached.

This model is actual reversible local head motion with a memory-reset *channel on the moving role*, not heat dumped between two fixed geometric sites. Total static-data energy does not change. An active/environment energy partition may change because the head changes which site is called active. Do not call this a physical heat flow. A continuing device needs fresh cells or a mechanism to remove old records; backward motion reuses only those states already present, not new blanks.

## Physical matched-spectrum SWAP reset and exact one-cell optimum

A separate, stationary physical reset uses memory M and bath cell B with identical h, degenerate excited levels of energy Δ>0, unique ground blank of energy zero, same d. Let S be their SWAP. The fixed local Hamiltonian J S commutes with h_M+h_B and produces a SWAP up to phase at t=π/(2J), returning to identity up to phase at t=π/J. Thus at the first reset time memory becomes τ, and B receives the original state exactly. If R and M were maximally entangled, after SWAP M is independent thermal while R and B have exactly that original entanglement. This moves physical energy between fixed M/B as well as information, unlike the head-role model.

Thermal reset error as a blank preparation is ε=1−τ_0, where τ_0=1/[1+(d−1)e^(−βΔ)]. This full SWAP is *optimal worst-input blank fidelity* among all unitaries on M+B with one independent thermal d-level cell and no other resource. To see the upper bound, take input I/d. The joint eigenvalues are τ_i/d each repeated d times. The blank-memory subspace has rank d, so by the Ky Fan variational eigenvalue bound its occupancy after any unitary is at most the sum of the top d eigenvalues, τ_0. The worst-input bound follows by including I/d as a candidate. SWAP attains τ_0 for every input. At finite gap and temperature τ_0<1, so exact pure reset with this single-cell resource is impossible. More broadly, a full-rank initial M+B state cannot be supported on a rank-d blank subspace under unitary evolution. Supplying additional cold ancillas changes the premise.

Fix desired ε with 0<ε<(d−1)/d and use uniform input I/d. Then

    βΔ = ln[(d−1)(1−ε)/ε]
    βQ_B = βΔ[(d−1)/d−ε]
    S(τ) = h_2(ε)+ε ln(d−1)  (natural logarithms)
    βQ_B = ln d−S(τ)+D(I/d || τ).

The last equality is exact by Gibbs definition; Q_B is actual change in fixed bath energy. The two terms are the memory entropy decrease and bath relative-entropy penalty. The general finite-bath Landauer equality adds the final memory-bath mutual information if it is not a full SWAP [Reeb and Wolf](https://arxiv.org/abs/1306.4352); here final M/B marginal is product even for initial reference-entangled state. For an initially maximally entangled R-M state the local memory entropy and Q_B are exactly the same as for I/d, but the initial mutual information 2 ln d between R and M transfers completely to R and B. Conditional entropy S(M|R) increases from −ln d to S(τ), illustrating why a coherent record cannot be equated with classical dephasing heat. The bath must retain those correlations unless another system takes them or accesses R; a clean-looking active memory is not restored global purity.

At d=9, ε=.01, βΔ=6.67456139 and βQ_B=5.86619785; entropy decrease is 2.12042863 nats and D penalty 3.74576922. This fixed-H, single-cell exact-swap strategy needs an increasingly large gap as ε→0 and its heat diverges. It is not a lower bound on cost of arbitrary quasistatic multi-reservoir erasure protocols. Degenerate thermal memory at Δ=0 has τ=I/d and gives no useful blank reset by this test; pure degenerate blank ancillas are instead a supply of free energy/purity that must be accounted for.

## Capacity and energy of a coherent unary clock

For a captured record distinguish L+1 split labels s and a nonnegative unary count n. Let mark energy be μ n with μ>0 (a battery can supply exactly that amount without changing total energy). For mean marker energy E=μ〈n〉, write nbar=E/μ. The maximum entropy of such a record, including the possible split label, obeys

    S_record ≤ ln(L+1) + g(nbar),
    g(nbar)=(nbar+1)ln(nbar+1) − nbar ln nbar.

Proof: compare to uniform split times geometric count distribution q_n=(1−r)r^n with r=nbar/(nbar+1); positivity of relative entropy gives the bound for any density matrix on the record basis. The diagonal distribution attains equality at that reference distribution. The degenerate nbar=0 limit means deterministic count zero; this bound concerns the record register only, not every physical microstate. Dephasing the record also obeys the same upper bound. A coherent pure count superposition or a definite high count can have entropy ZERO despite nonzero and even very large E. Hence no assumption that one written exchange necessarily produces one bit of entropy can survive this model. In contrast, a fully classical log of m independent split choices has worst-case dimension (L+1)^m and entropy m ln(L+1) if uniformly distributed. Recycling its work space while preserving all log information cannot reduce that output capacity requirement. Reversible compute-copy-uncompute retains an output [Bennett 1973](https://www.cs.princeton.edu/courses/archive/fall04/cos576/papers/bennett73.html); finite clean workspace is not an infinite erased-history sink.

## Replay

Run node dec29l_quiet.mjs (optional --write regenerates dec29l_quiet.json). The exact reference transfer test uses integer-scaled densities for maximally entangled R,M and rational Gibbs weights (4,1,...,1) at d=2,3,5,9 and checks all reduced matrix entries after swap. It then tests the heat/entropy identity for d=2,3,9,33 and ε=.1,.01,.001, evaluates geometric entropy saturation at six count means and finite path head returns for M=16,64,128,256. All algebraic proofs above are independent of floating-point transcendental diagnostics. No physical reservoir creation, universal proper time, irreversible unitary, or concurrent many-job allocator is derived.

