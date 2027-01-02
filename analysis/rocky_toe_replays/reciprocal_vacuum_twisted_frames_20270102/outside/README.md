# Optimal temporal memory really can be compressed at every cut (stabilizer combs)

The previous `reciprocal_dimer_memory_20270102/outside` packet proved minimal coherent dimension at every cut and minimal classical cardinality at a fixed cut, but did not prove that old classical flags could be discarded at every later stage. This distinction matters: [Bisio, D'Ariano, Perinotti and Sedlák, Memory cost of quantum protocols, PRA 85,032333](https://arxiv.org/abs/1112.3853) explicitly show that for general strategies memory optimization is global and per-step optima need not be compatible. Here we establish an exceptional positive result for **stabilizer** deterministic combs, and sharpen the resource lower bound to the entire achievable hybrid region.

## Exact hybrid Pareto frontier

At a temporal cut A|B let L be the isotropic stabilizer label space, L_A and L_B its two local subspaces. Define 2e to be the rank of the alternating form restricted to A and pulled back to L, and c=dim L−dim L_A−dim L_B−2e. For field size q (prime), the Choi state has local normal form

    Φ_D ⊗ (1/C) Σ_α ρ_A^α ⊗ ρ_B^α,
    D=q^e, C=q^c,

where Φ_D is maximally entangled, each side's labels α are mutually orthogonal, and fixed local pure or mixed stabilizer factors are included in the conditional ρ. (This is the earlier stabilizer normal form, not an assumption for arbitrary processes.)

Suppose a physical hybrid memory has at most f classical values and a d-dimensional quantum memory at each classical value. The **exact** feasible region at this cut is

    f floor(d/D) ≥ C.

In particular d≥D and f d≥DC. This strengthens the previous operator-Schmidt bound f d²≥C D², which may be far too weak.

Necessity: apply the two local Choi decoders for the canonical correlated classical labels and Bell factor. Before the temporal cut, conditioning on α and the classical memory's value s gives a positive state on the past's Bell factor and the d-dimensional memory. For every (α,s) branch of nonzero probability, the future must decode α with certainty, because the final label correlation is perfect. Also the final Bell factor is pure and maximally entangled, hence it must be the same Bell state in every nonzero branch. A local future channel cannot increase Schmidt number; the support of the memory density in each such branch therefore has dimension at least D. For fixed s, distinct α must have mutually orthogonal memory supports (perfect distinguishability by the same future channel plus measurement). Hence for any s at most floor(d/D) different α can occur. All C labels occur at least once, proving the inequality. Any preshared cross-cut coherent ancillas must be included in d. Fresh local ancilla/reference preparations do not change the argument.

Sufficiency: put at most floor(d/D) labels into each classical value. Encode the Bell register in disjoint D-dimensional sectors of the d-dimensional quantum memory. Orthogonal sector readout recovers α and leaves the Bell register intact. This recoding is a channel; destructive readout of the classical sector never measures the Bell data. At prime-power register costs the allowed points obey (for D'=q^(e+j)) f≥q^(max(c−j,0)), but the floor theorem covers arbitrary integer sizes, not just powers.

For example, c=2,e=0 over q=3 requires nine distinguishable memories. A single coherent qutrit without classical storage cannot replicate it, even though the old operator-Schmidt inequality permitted that point. At e=1,c=2, the minimal all-quantum memory is 27-dimensional, or three coherent levels plus nine classical values.

## Simultaneous construction at every cut: no accumulated classical flags

For cut k, let D_k be the CPTP channel that applies the future-side Clifford of the normal form, discards extraneous factors, and reads the c center coordinates in their computational basis without retaining coherences. Keep precisely the e Bell coordinates and c classical labels. The receiver E_k is CPTP: measure the center flag, prepare the corresponding conditional future state, inject the Bell factor into its Clifford coordinates. By the normal form,

    (id_A ⊗ E_k D_k)(J)=J.

Let P_k=(id_A⊗D_k)J be the extracted past instrument Choi with canonical outgoing hybrid memory M_k, and F_k be the deterministic future comb Choi with M_k as an additional input. The latter is positive and causal by the linear-independent past block proof in the previous packet. E_k acts on future *Choi registers*, not a physical time reversal operation. Rather, F_k's recursive trace condition makes this normalized Choi operator a physical causal channel, as in [Chiribella et al., quantum networks](https://arxiv.org/abs/0904.4483).

Construct the next transition by

    T_(k+1)=(id_(slot k+1) ⊗ D_(k+1)) F_k

where D_(k+1) acts only on later slots after k+1. This is a positive Choi operator for an ordinary channel from M_k plus the new input to the new output plus M_(k+1). Tracing the new memory is the same as tracing all those later registers since D_(k+1) is trace-preserving, and the causal condition of F_k then gives the normalized identity on the old memory and present input. In particular this is not postselection on future user inputs.

The link product is bilinear and the decoder on later registers commutes with the memory-only contraction. Hence

    P_k * T_(k+1) = (id⊗D_(k+1))(P_k * F_k) = P_(k+1).

Starting with the trivial P_0 and ending with D_n discarding no remaining registers reconstructs all of J. The old classical flags are compressed into the new ones at each step, not carried along invisibly. All cut dimensions (q^e,q^c) are jointly attainable. For any other allowable schedule (d_k,f_k), insert the cut-wise block packing encoder and its inverse on the used subspace between two transitions; hence the entire Pareto region is simultaneously attainable across all cuts. This does **not** extend to arbitrary nonstabilizer combs, imperfect operations or autonomous implementation of the controller.

## Exact replay

`hybrid_schedule.py` constructs random deterministic stabilizer combs through eight slots. For each cut explicitly find the Bell-pair generators Z, residual R, and the c quotient directions of the future R label projection modulo future-only L_B. These accessible future Weyl operators have the exact form of e quantum axes and c commuting classical Z axes, and therefore extend to a Clifford decoder with discard and dephasing. For a stabilizer Choi, decoder restriction is exact finite-field linear algebra: retain only label vectors on the selected future subspace, identify their memory coordinates. The future encoder Choi labels are obtained by replacing the past projected vector with the corresponding conjugate memory label (flip the Z sign). Test isotropy, full causal trace conditions, exact ordinary TP transition constraints, absence of classical X components, and Choi link products using the Weyl label match between the output and input memories. The 3,290 transitions reproduce the exact original stabilizer subspaces at *every* cut. In this replay all input stabilizer characters are trivial; the proof above works with arbitrary characters because Clifford decoders and conditional preparations absorb those phases. Maximum sampled coherent exponent four and classical exponent three; no dense 3^(16)-dimensional Choi matrix was needed.

`hybrid_capacity.py` checks the packing maps and full Pareto frontier for e≤3,c≤4 in q=2,3,5,7; this is finite integer arithmetic including explicit small label bijections. These results count all persistent memory resources; temporary gate ancillas may be fresh and discarded. The theorem speaks about physical information needed to reproduce a process, not the ontology of a photon or the physical origin of time.

## A closed world must retain more than its live operational memory

The minimum process memory counts only information that can affect the future. If instead the entire implementation is unitary from a pure initial state, permanent released records and all live canonical memory cannot be mixed without an additional archive.

At prefix k let a_k=2k−dim L_A be the rank exponent of its Choi state (there are 2k qutrit legs). The canonical extracted state P_k has 2k+e+c qutrit legs and stabilizer dimension dim L−dim L_B. Consequently its rank is exactly

    rank P_k = q^(2k+e+c−dim L+dim L_B) = q^(a_k−e).

Its eigenvalues are uniform on its support. A pure global realization of this specified extracted hybrid state must carry a purifying archive of dimension at least q^(a_k−e), and entropy exactly (a_k−e) log q across the archive cut. The bound is sharp for purification of P_k taken at that cut. The archive includes the record that dephases any live classical flag. It is not a claim that all archives can be optimally reused across cuts without acting on them; or that arbitrary quantum-only memory realizations with hidden coherent flag superpositions must have the same archive rank.

For a memoryless completely depolarizing n-slot qutrit process, live operational memory is identically one-dimensional, yet the closed purification archive must have q^(2k) levels after k outputs. For a product of unitary channels, that archive is trivial. Thus the hypothesis that a world never forgets is not equivalent to minimal active temporal memory, even in these exactly solvable causal histories. Replay `archive.py` checks the rank formula, the classical-flag contribution, and these extremes. No thermodynamic heat cost or universal cosmic entropy law is asserted.
