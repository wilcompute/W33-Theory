# Repairing intermediate clock scattering with a mediator and a shared work register

## Context and scope

Master 415247b2bff7b4b33e39500f52735e7b71eadc3b (Life v0.34, finite_causal_metric_20261229/temporal.md, temporal_energy.mjs, control_extension.md) shows that a bare payload can interact coherently with an encoded clock through a minimal-support sequence of native reflections. However at intermediate stages a clock erasure normally correctable by its storage code may reveal the entire Fourier label of the payload, and bare primitive exchange does not conserve arbitrary nonconstant additive energies. Here we repair this intermediate erasure defect with one clean mediator, compare a fully encoded transversal architecture, and construct an exact local work-register completion whose energy range does not grow with code distance.

Standard context: [Cleve, Gottesman, Lo, quantum secret sharing](https://arxiv.org/abs/quant-ph/9901025); [Knill and Laflamme, quantum error-correction theory](https://arxiv.org/abs/quant-ph/9604034); [Åberg, catalytic coherence](https://arxiv.org/abs/1304.1060). The new constructions and finite tests below are particular to this supplied native clock code, not universal autonomous dynamics or a fault threshold.

## 1. One clean mediator removes every intermediate correctable-clock-erasure leak

Use the recursive three-share qutrit code C_l with computational basis state

    C_l |e> = |L|^(-1/2) Σ_(v∈eu+L) |v>,

where e is the logical ternary label, L is the linear gauge subspace and u the logical direction. A minimal-support functional f recovers e from v, of weight d=2^l. The native reflection P_c(x)=2c-x over F3 is its own inverse. Alternating the signed support of f gives an even-length sequence of d physical reflections which transforms a target x into x+e.

The previous direct implementation used that sequence on the unknown payload, exposing a perfect Fourier-label leak in some normally correctable erasures at intermediate stages. Instead give the processor a single extra mediator M initialized in |0>. Do:

1. Use d native reflections with clock share controls and mediator as target. This computes |e> into M coherently, with random gauge coordinate canceled at the checkpoint.
2. Apply one native conditional reflection from M to the payload.
3. Apply step 1 in reverse order, returning M to |0> exactly.

This uses 2d+1 reflections, one extra clean qutrit, no measurement, and no decoding of protected clock before the intended gate. Final state is the desired R|x,e>=|2e-x,e>, clock untouched and mediator blank, also for arbitrary reference-entangled input.

**Exact intermediate erasure theorem.** At every completed primitive operation, every erasure E of clock coordinates that was correctable in the original clock code remains jointly correctable for both logical payload and clock. No distance reduction in this specified clock-erasure model.

Proof: at any prefix, the mediator coordinate is a known linear functional f_k(v), the payload is x before central commit or 2e-x after it, and clock v is unchanged. In the reduced erased-coordinate matrix between two logical inputs x,e and x',e', tracing the surviving clock coordinates enforces v_S=v'_S. Original correctability implies e=e'; tracing the payload then imposes x=x'. The remaining pairs v-v' are gauge differences supported on E and satisfy f_k(v-v')=0 after tracing mediator. This latter restriction does not depend on x or e. Original privacy of E implies (eu+L)_E=L_E, so for any e there is a gauge translation identifying the erased coordinate support and the multiplicities of such restricted pairs with the e=0 sector. All logical erased cross-marginals therefore obey Knill–Laflamme. Unlike the earlier direct sequence, no partial gauge value is injected into the unknown payload before completion.

Constructive recovery if erasure occurs mid-sequence: on the surviving shares undo their known partial mediator control functional f_k(v_S). The mediator then depends only on erased gauge coordinates. Usual clock erasure decoding on S factors logical e from E and survivor junk, so the residual mediator is independent of logical e and payload; discard it with the gauge junk. Before central commit, the desired gate still needs doing; after it, the desired gate is already complete. This is a recover-at-checkpoint protocol, not blindly continuing a circuit after loss.

For l≥2, the earlier direct minimal native schedule with no mediator necessarily leaks on the first touched share (a proper lowest-level triple gauge shift). Thus one clean auxiliary qutrit is sufficient and minimal in number of additional registers within this direct-reflection/mediator architecture. This is not a lower bound against arbitrary differently engineered elementary gates or encoded payloads.

Replay enumerated every originally correctable clock mask at levels one and two (4 and 256), tested 4,648 exact erased matrix equality checks and 780 cross-label disjointness checks at every compute/uncompute stage, 560,052 surviving-control cancellation identities, and 756 full-gate basis paths. No incorrect branch.

## 2. Fault boundary and fully encoded transversal alternative

The clean mediator assumption is necessary. One Z fault when M contains the complete e, before the central R, introduces ω^e. Uncomputing returns M to |0> while the entire clock retains undetected logical Z. Its support in the native code is d=2^l; an error at one mediator location can therefore become a logical phase error. Merely checking the mediator is blank is not fault tolerance. An X fault near the central gate can also shift the unprotected payload. The preceding erasure theorem protects arbitrary quantum states against losses of clock shares, not arbitrary mediator errors.

There is a robust comparator using a second protected payload block at the same concatenation level. Apply R transversally to corresponding coordinates of both blocks; linearity of the encoded CSS supports implements the logical R. At any partial transversal prefix, a Pauli supported on erased physical locations pulls back to the union of erased lane indices in each code block. If fewer than d individual qutrits are erased, fewer than d lanes are involved, so the original joint code corrects that erasure. Logical clock Z and logical payload X remain supported on d coordinates throughout (up to local signs) because the corresponding polarization is unchanged by the controlled reflection. Thus the exact joint distance is d at *every prefix*, not only endpoints. Each pair gate can spread a Pauli only within its lane, so ideal per-block recovery after any single gate fault works at levels l≥2 under the standard location-Pauli model.

Replay verifies all joint erasure masks through weight d at l=1,2, across four and ten stages. At each V9 stage all 988 masks of weights zero through three are correctable; exactly 54 of 3,060 weight-four masks are not correctable. Distance remains four. Aligned erasure of both registers on the same correctable lane set is also safe throughout. Separate arbitrary masks that individually are correctable need not be safe together; their union criterion is sufficient, not necessary.

We obtained a precise stronger mixed-mask result for V9. For intermediate partial transversals touching one or two sites of an inner triple, the smallest joint erasure which fails although each block's mask is individually correctable has size SIX. Explicit witness after first transversal pair, with X polarization:

    payload logical vector before = (2,0,1,2,1,0,0,0,0)
    clock gauge vector          = (1,1,1,0,0,0,0,0,0)
    payload support after       = (0,0,1,2,1,0,0,0,0).

Erase payload positions {2,3,4} and clock positions {0,1,2}; each is a correctable three-loss shape but together supports a transformed logical Pauli. Exhaustively enumerate both nonzero logical cosets (162 support vectors) and gauge subspace (81 vectors), restrict erased supports to correctable masks. The other polarization is equivalent with blocks interchanged. A mixed Pauli cannot give a smaller witness since each polarization has support contained in its full support. This gives an exact minimum of six after k=1,2,4,5,7,8 visited lanes, and no such mixed failure after any completed inner triple k=0,3,6,9. The l=1 model has none at any stage. These are exact finite masked-code results, not noisy syndrome-extraction standards.

## 3. One shared finite work register enforces exact energy conservation without accumulated gauge which-path information

Let each qutrit bare Hamiltonian be Δ diag(0,1,2). The native controlled reflection on a target x and control c sends y=[2c-x]_3. A finite N-level work ladder W with energy nΔ completes this gate into an exactly energy-conserving finite permutation:

    |x,c,n> -> |y,c,n+x-y>

when the shifted level exists; otherwise fix that basis state. The pairing is involutive; an allowed swap preserves x+c+n exactly, and impossible swaps are paired with no valid reverse partner. Direct complete permutation and energy checks over ladder lengths 1 through 32 pass.

**Use the SAME work register for all mediator gates.** Initially payload label x_0 and mediator 0. At any prefix with payload y and mediator a, the cumulative battery shift telescopes to

    δn=x_0-y-a.

Every clock share is only a control, so its energy is unchanged. Since 0≤x_0,y,a≤2, the work shift always lies in [-4,2], uniformly in concatenation level l. An initial coherent work state supported in levels 4 through N-3 therefore remains inside the finite ladder through *all* gates, regardless of how many native exchanges are necessary. At the end mediator is blank and battery shift is exactly x_0-[2e-x_0]_3. This is independent of the gauge coordinate and virtual scattering history. Exact full-path verification at levels one and two reaches both extremes [-4,2] and checks over 6,000 energy identities.

The preceding clock-erasure proof is still valid with the finite work register included among the surviving systems. In erased reduced cross-marginals, surviving clock equality implies e=e', payload equality implies x_0=x'_0, and mediator equality implies a=a'; hence work shifts are identical and traced work-state overlap is one. Thus the clock-erasure theorem extends to this specific energy-completed encoding. This does not imply erasures of the work register itself are harmless or that recovering the original R without its work account is exactly possible.

### Work-state fidelity: shared versus fresh energy registers

A uniform coherent work state of safe-support width W has overlap <η|S^jη>=max(1-|j|/W,0). For encoded logical data and clock maximally entangled with reference, trace the work register after the sequence. The encoded-target entanglement fidelity relative to ideal R is

    F_shared=||Σ_w p_w S^w η||²,   p_w=(3-|w|)/9, w=-2,...,2.

This distribution follows because for fixed logical input x_0 and output y there is a unique e. For W≥4,

    F_shared = 1 - (104/81)/W,

independent of l. In contrast fresh independent work registers per primitive gate preserve each physical work record. Their overlap product depends on gauge variables, which can degrade the coherent encoded target. Exact path pair sum at both levels gives:

W | shared (both levels) | fresh l=1 | fresh l=2
---|---|---|---
8 | .83950617 | .49234155 | .26263461
16 | .91975309 | .70204361 | .51017639
32 | .95987654 | .83821123 | .71410287
64 | .97993827 | .91565767 | .84508429

This is fidelity to the full ideal encoded output, before optional error recovery; it is not automatically an optimal logical error probability. Explicit simulator evaluates 27 and 729 full computational/gauge paths and the exact finite overlap products. Reuse of a shared work system *coherently* removes intermediate gauge which-path records; unrelated fresh reference cells do not. Since final shift is content-dependent, the shared battery is not returned exactly. A finite coherent battery cannot have unit translation overlap; reference consumption and repeated-use common-control noise remain unresolved.

## Replay

Run node control.mjs. It checks exact marginal dictionaries, GF3 rank conditions, mixed-mask witnesses, native reflection energy permutations, and numerical path-pair overlap products. No hardware, noisy mediator verification, fault-tolerant physical battery, or complete autonomous TOE is claimed.

