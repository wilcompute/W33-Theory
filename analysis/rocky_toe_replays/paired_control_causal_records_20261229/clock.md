# A shared quantum record helps, but does not suffice, for erased gear-clock recovery

Intake [Life v0.13](https://github.com/wilcompute/W33-Theory/commit/613b375220c1640db52a2aa78c8407ec9de63900) including coherent recovery bounds and reciprocal clock interference; continuation of the immediately preceding shared-qutrit Weyl gear packet. Reference for the surrounding environment-assisted correction context: [Gregoratti and Werner](https://arxiv.org/abs/quant-ph/0403092). The channel, exact optimum and reversible count repair below are different finite controlled constructions.

## 1. The actual outgoing gear gives a nontrivial erasure channel

In the preceding p=9,q=3 strongly phase-locked gear, one shared ternary residue s dynamically records Weyl-order phase. The exact gauge frame is ω^s X^a Z^b. In the lock manifold a=3ℓ,b=ℓ it reduces to ω^s Z^ℓ. At equal hopping, the first nontrivial effective outgoing amplitudes from (ℓ,s)=(0,0) have record vector d_raw=(0,4,4) at ℓ=0 and g_raw=(2,1,1) at each ℓ=±1. Norms squared 32 and 6,6 give probabilities p₀=8/11 and p₊=p₋=3/22. Here we study actual erasure of the clock ℓ while the residue qutrit and arbitrary payload survive. The outgoing is an effective leading-order dressed-history postselection, not a full finite-time bare-state claim.

Write |d>=d_raw/sqrt32, |g>=g_raw/sqrt6. A common record phase ω^s can be removed by a fixed local unitary, irrelevant to the optimum. Since tracing the clock makes its three labels incoherent, the output of this erasure is precisely
    N(ρ)=p₀ |d><d|⊗ρ + p₊ |g><g|⊗ZρZ† + p₋ |g><g|⊗Z†ρZ.
The two nontrivial errors carry identical side information, and |<d|g>|²=1/3.

## 2. All-recovery upper bound and constructive optimum

For an arbitrary recovery CPTP map R from record⊗payload to payload, expand every Kraus operator in a trace-orthogonal qutrit Weyl basis:
    K_a=Σ_P <k_(a,P)|⊗P.
Taking the payload partial trace of Σ_a K_a†K_a=I gives Σ_(a,P)|k_(a,P)><k_(a,P)|=I_record. The logical entanglement fidelity (input maximally entangled with an external inaccessible qutrit) is exactly
    F_e(R N)=Σ_l p_l <r_l| M_l |r_l>,
    M_l=Σ_a |k_(a,Z^(−l))><k_(a,Z^(−l))|.
This follows from Tr(P Z^l)/3, which vanishes except for the inverse Weyl. The operators M_l are a partial POVM with sum≤I; completing it cannot lower the nonnegative score. Conversely any record POVM followed by its corresponding Z^(−l) correction realizes this same fidelity. This proves, without assuming the decoder is classical, that the optimum over all CPTP recovery maps equals the optimal record-state discrimination probability for these three weighted errors.

Because |r_+>=|r_->=|g> and p_+=p_-, no measurement can distinguish their labels. Their two POVM effects may be added and assigned to + without changing success; the binary weights are p₀=16/22 and p₁=3/22, NOT 6/22. Put D=p₀|d><d|−p₁|g><g|. In the orthonormal (d,e) plane, where g=d/sqrt3+sqrt(2/3)e,
    D=(1/22)[[15,−sqrt2], [−sqrt2,−2]].
Its eigenvalues are (13±3sqrt33)/44. A Helstrom positive-eigenspace decision guesses 0; the negative space guesses +. Thus
    F_e^opt = (19+3sqrt33)/44 = .8234929077.
The decoder actually uses record information, improving on the no-record optimum p₀=.7272727273, but cannot restore a full unknown payload. The uniform Haar pure-state mean fidelity is (3F_e+1)/4=.8676196808 for this decoder; entanglement fidelity is the main reported measure, not a worst-case success guarantee.

The same optimum can be achieved coherently by R=Π_+⊗I+Π_-⊗Z^(-1), acting jointly on record and payload, extending Π_± to partition the unused record direction arbitrarily. Keep or trace the record afterward; the logical channel is the same as for the Helstrom measurement followed by the chosen Weyl correction. This is a fixed time-independent reversible correction gate, not a requirement for a measured classical label. An external erasure flag is assumed known. A reversible trigger can use a two-state stage: on active flag, swap stages while applying R forward or R† backward, making an involutive conditional implementation. That finite transition does not autonomously detect an unknown fault or create permanent latching/irreversibility.

Compare erasure in the opposite subsystem: erasing record while retaining the clock is exactly correctable on the full lock-history subspace by controlled Z^(−ℓ). This follows because the only s-dependent effect on the payload is a scalar. In the ideal symmetric ground lock history all ℓ have equal probabilities and all conditional records are the same uniform phase reference, so losing ℓ gives F_e^opt=1/3 even if the record survives. This is the leading lock-manifold ground (finite-J leakage outside lock is not included). A quiet history ground can carry arbitrary encoded payload without being robust to losing the underlying control label.

## 3. An autonomously maintained extra count register fixes the failure

Add one ternary count register t to the previous residue qutrit. Initialize t=b (e.g. both blank). Whenever the B counter ticks ±1, simultaneously tick t by the same signed amount; A leaves t unchanged. Both edge maps and their inverses are fixed by the native transition. This is coherent reversible basis-label copying, not cloning an arbitrary quantum state. The exact invariant t=b mod3 holds on the entire reachable subgraph. Adding this register does not lengthen a gear path or alter its graph spectrum on that initialized component: the embedded reachable graph still has 81 vertices.

After known erasure of the lock clock, use the same fixed controlled correction Z^(−t). Since a=3ℓ and t=b=ℓ, the corrected payload is the original one times ω^s independently of the unknown clock history. Thus F_e=1 for every unknown payload and any coherent or incoherent lock-history superposition in the initialized component. The full quantum count record can stay entangled with the clock before loss, but it is now operationally distinct from the order-residue record. Off-lock excursions can introduce X^a and are not covered by this one-count repair; a stronger repair would have to retain a mod3 as well or constrain the readout to the exact lock sector. No assertion of arbitrary fault-tolerant gates.

## 4. Conditional record-capacity obstruction

If the goal is *only* to restore the particular known coherent outgoing state's logical information, three orthogonal labels would suffice: a supplied ℓ-controlled re-encoding could replace these conditional pure records by distinct clock labels, discarding their original operational interpretation. This is not a lower bound of eight over arbitrary quantum encodings.

Instead demand an independent, perfectly readable residue for every actual outgoing history label, AND exact clock-erasure recovery even if those residue histories are dephased into an unknown mixture. For ℓ=0 there are two residual symbols; for ℓ=± each contains all three. Exact error-correction on this enlarged class requires orthogonal record supports for distinct nontrivial Weyl errors, by the all-recovery discrimination argument. Independent perfect residue readout within each support requires at least 2+3+3=8 orthogonal states; including the quiet ℓ=0,s=0 label requires 9. Two qutrits attain the nine-state bound through the (s,t) update above. This conditional capacity cost explains why a one-qutrit phase residue can coherently compensate holonomy yet fail to preserve enough clock labels for recovery after subsystem loss. It does not imply that general W33 logical codes need this overhead under different noise and readout assumptions.

Replay in Node.js: exact algebraic Helstrom eigenvalues, a numerical primal/dual positivity certificate (agreeing trace and decoder score), and exhaustive graph exploration of the reversible augmented cover. It checks all visited forward/reverse transitions, the t=b invariant and computational-basis Weyl correction on every lock transition, which by linearity covers coherent unknown qutrits. No experimental hardware claim or complete autonomous fault detector.


