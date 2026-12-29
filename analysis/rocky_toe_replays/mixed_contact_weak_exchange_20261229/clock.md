# Reciprocal ternary Weyl gear makes an actual quantum record

Intake: [Life v0.13 and reciprocal clock interference](https://github.com/wilcompute/W33-Theory/commit/613b375220c1640db52a2aa78c8407ec9de63900). Prior 3:1 gear under a sharp phase-comparison penalty lost its leading transport with anticommuting Pauli payload; here the actual native event rule writes a shared qutrit and one can explicitly test its relationship to a quantum record. The graph gauge approach is connected to [unitary-labeled history graphs](https://arxiv.org/abs/1609.08571). This is a finite comparator, not a physical TOE derivation.

## 1. Reversible ternary payload and record transport

Use p=9,q=3 local cyclic counters a,b and one shared qutrit s∈Z3. For Weyl matrices X|j>=|j+1>, Z|j>=ω^j|j>, ω³=1, we have ZX=ω XZ. Fix two reversible edge updates (with inverses supplied by their adjoints):
    A:(a,b,s;ψ) → (a+1 mod9,b,s;Xψ),
    B:(a,b,s;ψ) → (a,b+1 mod3,s+a mod3;Zψ).
The reverse B decrements b and subtracts a from s. These are local permutations on the interacting counter pair and record, together with a unitary payload operation; no final correction operation is selected after the history. The wrap consistency holds precisely because both counter periods are divisible by three.

Use a reciprocal sharp mismatch penalty Δ(1−P), where P selects a−3b=0 mod9, independent of s. The autonomous, time-independent Hamiltonian is that penalty minus J_A times A+A† minus J_B times B+B†. The two record-writing operators are not disjoint; their shared register is an explicit physical resource. The gauge frame
    R(a,b,s)=ω^s X^a Z^b
obeys R(next)=U_e R(current) for every oriented update including wrap and reversal. Consequently the full 243-dimensional Hamiltonian is exactly unitarily equivalent to a scalar 81-state cover graph Hamiltonian tensored with the three-dimensional payload. It retains arbitrary ternary payloads; this is not the conjugate-payload Bell-state repair that retains only a single direction.

## 2. Leading effective lock dynamics contains a separate record transition

The lock sector consists of nine configurations (ℓ,s), with a=3ℓ,b=ℓ, each ℓ,s in Z3. Expand the gapped off-lock resolvent in the hopping, beginning from small J_A,J_B relative to Δ, as in the previous 3:1 gear analysis. At order three a B-only winding of ±3 ticks returns to the same clock and same record; the payload is Z³=I. Hence it contributes a common energy correction, not a quiet-payload split.

At order four the four shortest paths advancing the gear by (3,1) write s increments 0,1,2,0 (B is inserted after zero, one, two or three A ticks). With common denominators Δ³ their amplitudes add positively in the gauge frame, giving amplitudes of 2:1:1 on the three distinct record endpoints. Without that record, the coherent Weyl phases would instead combine as 2+ω+ω²=1. The physical payload on the resolved gear outputs is the expected Z times the recorded phase.

A second fourth-order process moves the record but not either clock: traversing a plaquette of the event-history graph toggles s by +1 or −1, and each direction has four irreducible loops based at the starting lock. There is no intervening lock on these elementary squares, and the exact denominators are again Δ³. Therefore, up to common energy corrections, the effective lock Hamiltonian's leading terms are

    H_eff = −(4 J_A² J_B²/Δ³)(S_s+S_s†)
            −(J_A³ J_B/Δ³)[S_ℓ (2I+S_s+S_s²)+adjoint]
            + O(J^5/Δ^4).

All terms use only fixed local transition paths. The comparison convention J=max(J_A,J_B) bounds the higher-order scale at fixed finite graph. The exact integer verifier counts all irreducible paths through order four and checks both gear directions. The omitted diagonal terms (including energy-dependent Feshbach effects) are common through order four by translation symmetry; evaluating the eigenvalue argument near the common shift does not change the fourth-order splitting.

For J_A=J_B=J, Fourier-transform ℓ and s separately. In units J⁴/Δ³ the s-momentum zero branch has energy −8−8cos(k_ℓ), whereas the two nonzero s branches have +4−2cos(k_ℓ), up to the same common shift. The centered nine eigenvalues are 0,12,12,18,18,21,21,21,21. In particular the first gap is 12J⁴/Δ³. Full scalar 81-state diagonalization yields first gaps divided by J⁴ of 12.59,13.16,13.69,14.16 at Δ=1 and J=.02,.04,.06,.08, consistent with leading asymptotics. The arbitrary payload remains degenerate exactly by the gauge transform.

## 3. A real coherent record, but not a classical history register or time arrow

Use an initial dressed low-energy lock state |ℓ=0,s=0> with payload chosen to be a Z eigenstate of eigenvalue 1. In the effective model, evolve for a short time τ and condition on leaving the known initial configuration, taking τ→0 before normalization (this is a postselected theoretical observable, not required for the underlying Hamiltonian). The outgoing first-order amplitude has record vector (0,4,4) when ℓ is unchanged, and (2,1,1) for each of the two changed ℓ states. These record vectors are nonparallel: the effective interaction genuinely correlates the quantum clock and the shared qutrit. On the physical lock sector the gauge phase is ω^s, a local record unitary for this payload, so it does not change this entanglement diagnostic. A bare undressed starting state would also have rapid off-shell transients and is not the stated postselection.

The outgoing norm squared is 32+6+6=44. The probability of gear motion conditioned on departure is therefore 12/44=3/11. The reduced two-dimensional nonzero clock–record density eigenvalues are (1±sqrt(57)/11)/2, giving an exact entanglement entropy of .6266612665 bits. This can distinguish a genuine shared quantum record from a supplied classical sequence.

Condition on the forward gear alone: coherent record probabilities are (4,1,1)/6, whereas if an environment measured each of the four orderings independently the distribution would be (2,1,1)/4. Exactly two of the histories end in the same s state; storing all four distinct orders without any interference would need at least four orthogonal record states. A single qutrit stores a residue of event order, and the coherent probabilities reveal the surviving interference. In particular it does not by itself encode two independent full quantum clocks or a complete classical chronology.

The lock-preserving record-only loops are an additional falsifier of equating every physical exchange or changed record with forward normalized time. Neither local counter has advanced in those loops, yet the quantum record and energy change. This does not contradict a relative clock defined operationally by winding, but it excludes identification of its winding with the unsigned number of arbitrary exchanges. Reversal symmetry and unitary recurrence still prevent interpreting this finite closed ground state as an irreversible record archive or continuously attracting synchronized oscillator. No microscopic origin of the sharp lock penalty or W33 geometry selection is claimed.

Replay in Node.js: exact integer path counts and an explicitly Hermitian 81-state scalar cover, Jacobi eigenspectrum through four J values, determinant and entropy of the effective outgoing record state. All assertions passed. No full CI or hardware claims.


