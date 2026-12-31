# Odd-parity causal qutrit histories: a single coherent memory qubit restores reversibility

This develops the prior reciprocal_temporal_20261231/witting.md result that a deterministic qutrit channel supported only on the odd global Choi parity sector has unitary process fidelity at most 4/9. That sector is the parity-reduced Witting/W33 state space, but a causal temporal process must satisfy different constraints from a two-qutrit spatial state. Here two odd slots can restore an arbitrary unknown qutrit exactly with a retained **qubit** of coherent memory; no such restoration is possible in their memoryless product. This is a constructive comb, not a claim of physical self-entanglement or a memory-free one-photon universe. Standard causal comb normalization and link product: Chiribella, D'Ariano and Perinotti https://doi.org/10.1103/PhysRevA.80.022339; operational causal breaks: Pollock et al. https://doi.org/10.1103/PhysRevLett.120.040405.

## Exact two-step parity-exchanging comb

Use a qutrit parity basis 0,1 (even), 2 (odd). The first isometry V1 maps system input to system output and a retained two-dimensional memory:
    |0> -> |2,0>, |1> -> |2,1>, |2> -> |0,0>.
This flips system parity for each input, but preserves the full qutrit including an arbitrary reference, since the three images are orthogonal.

V2 maps fresh qutrit input and retained memory to a final qutrit plus a four-dimensional discarded environment:
    |2,0> -> |0,0>, |2,1> -> |1,0>, |0,0> -> |2,0>,
    |0,1> -> |2,1>, |1,0> -> |2,2>, |1,1> -> |2,3>.
Every image is orthogonal and every input parity is flipped, even if an arbitrary intervention supplies a different qutrit between slots. Hence the four-leg normalized comb J is positive, has rank four, obeys the exact causality normalization Tr_O2 J = J1⊗I_I2/3, and has support only in the odd Choi sector of each slot separately. The first prefix J1 has rank two. With an identity intervention linking the first system output to the second input, the overall map is exactly the identity on the original qutrit, and the final environment is |0> independent of the input. No postselection, measurement or external entanglement is needed, but the two-dimensional retained coherent memory and isometries are supplied.

Memory dimension two is optimal: the entire two-dimensional even input subspace maps to a one-dimensional odd system output; an isometry retaining its arbitrary superposition needs a memory of dimension at least two. Even an arbitrary subsequent coherent recovery cannot restore distinguishability lost by using a one-dimensional memory. A purely classical retained label cannot restore the full even-subspace entanglement, since the intermediate system is fixed and that memory would be an entanglement-breaking channel on the even subspace. The chosen V2's final environment dimension four is also minimal for an isometry flipping parity for *all* six fresh system-plus-retained-memory inputs: the even-input total subspace has dimension 4 and must be encoded into the one-dimensional odd output times the final environment.

## Sharp memoryless product obstruction

For any two memoryless odd qutrit channels Kraus operators have blocks K_i=[[0,b_i],[c_i^†,0]], b_i,c_i in C², with sum ||b_i||²=1 and sum c_i c_i^†=I2, and similarly L_j=[[0,d_j],[e_j^†,0]]. Each product L_j K_i is block diagonal with trace c_i^† d_j + e_j^† b_i. The squared norms in the joint (i,j) Kraus index of both trace contributions are exactly one by the TP identities. Hence the triangle inequality gives F_e(id,E2∘E1)≤4/9. The same odd channel used twice with the first isometry's two memory outcomes discarded attains it. Thus a perfect two-slot identity under the stated odd restriction strictly certifies coherent temporal memory (or some additional resource outside this model).

There is no paradox with the prior 4/9 one-step result: the reduced first channel still obeys that bound; the second uses a memory that was previously inaccessible. This reversible two-step process is not a product of two deterministic unitary qutrit channels and not a pure state on a pair of spatial qutrits.

## Causal intervention witness and exact spectral data

The two-step comb gives exact entanglement fidelities to the original input:
- identity link: 1;
- parity-dephasing measurement (outcome forgotten): 5/9, because the overall channel dephases the two parity blocks, retaining all within-even coherence;
- complete causal break, discard middle qutrit and prepare fixed odd |2>: 4/9; the input even qubit is recovered entirely from retained memory, while the input odd component resets;
- discard and prepare fixed even |0>: 1/9.

Any memoryless process after complete causal break has input-independent output, hence Bell fidelity exactly 1/9. Thus 4/9 after odd replacement directly detects the retained information. In fact this is the sharp overall causal-break identity fidelity for parity-flipping slots. Tracing the first system destroys coherence between input parities because their corresponding outputs are orthogonal parity sectors. A fixed break replacement with odd probability p forces the second output onto even parity with that probability, independently of the memory; overlap with the identity Choi in the even input block is at most 4p/9. The odd input block contribution is at most (1−p)/9. Their sum is at most 4/9. The construction saturates it at p=1. Without the second parity restriction one can instead preserve both diagonal parity blocks with enough memory and attain 5/9; that is a different model.

Exact finite tests assemble all four Kraus matrices of the comb as 9×9 maps from fresh inputs to outputs and verify the causal partial trace and parity support. The Gram of these Kraus vectors before division by 9 is diagonal (5,1,2,1). Partial transpose across the two temporal slots has characteristic polynomial for 9J^(T_slot1):
    x^74 (x−4)(x−2)(x−1)^2 (x^3−x²−4x+2).
Its only negative root is −1.8136065..., hence the normalized temporal Choi negativity is .20151183 and log negativity .48853935. This is a nonseparable temporal Choi operator; it does not equate that operator with ordinary spatial entanglement between times. The causal intervention results give its operational interpretation. The 160 randomly sampled memoryless odd channel pairs independently respect the analytic bound; no hardware test, autonomous memory creation, or physical TOE derived.

Replay: python oddcomb.py, numpy and sympy. Exact isometry and support conditions are integer tests; the eigenvalue readout and stochastic controls are double precision.

After the odd-state causal break the effective input/output Choi state still contains the two-dimensional even Bell component with probability 2/3, plus the input-odd reset. Its partial-transpose negativity is exactly 1/3. Therefore the surviving memory is demonstrably quantum, not just classical memory of an earlier input. A memoryless or exclusively classical memory under a complete causal break cannot transmit entanglement to the retained reference.
