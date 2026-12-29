# Recursive flagged protection for the complete encoded radix split

Context: latest master 4488d8d (Life v0.25 parallel second-witness records) and 13f6960 (Life v0.24 odd-group protected tensors, bound magic). This extends dec29m adaptive full-syndrome checking and dec29l encoded bus-free carry, rather than using their ideal-syndrome controls as a physical fault threshold.

## 1. Exact mixed error/erasure hard decoder

Use [[9,1,4]]_3 from two concatenations of the ternary three-share code. A flagged child is an actual located erasure: replace that share by maximally mixed (equivalently uniformly random Pauli on that site for the channel census), while retaining its location. This need not preserve the individual share; the outer code reconstructs the logical information. This channel interpretation is valid even on a reference-entangled state. Arbitrary erasure Kraus operators are supported on flagged locations, so the distance argument applies to coherent errors too. Do not simply discard the unknown overall logical state when a child flags.

For each of 256 erasure masks of weight at most four, construct a syndrome dictionary from all arbitrary erased-site Pauli values and all unknown Pauli patterns satisfying 2t+s≤3, where s=erasures and t=unlocated errors. Store syndrome→logical Pauli, not a unique physical representative. Distance four ensures dictionary consistency; verified exactly at every entry. A syndrome absent from dictionary flags the entire parent block as a located erasure to the next level. For s≥4 choose conservative flag regardless of recoverable shapes. This is not maximum-likelihood decoding.

Exhaustive enumeration of every erased Pauli value and unknown nonidentity Pauli configuration for all s+t≤4 yields the following selected conditional outcomes:
- s=0,t=2: correct 3.125%, flag 96.875%, undetected 0.
- s=0,t=3: correct 1.22768%, flag 96.76339%, undetected 2.00893%.
- s=1,t=1: correct 100%.
- s=1,t=2: correct 6.25%, flag 80.35714%, undetected 13.39286%.
- s=2,t=1: correct 3.57143%, flag 96.42857%, undetected 0.
- s=3,t=0: correct 100%.
- s=3,t=1: correct 10.71429%, flag 67.85714%, undetected 21.42857%.
All results, exact integer test counts and decoder checks in JSON. The s=2,t=1 zero undetected result follows from distance: a syndrome compatible with erasure-only noise differs by at most three-site support. Weight-two unknown faults thus almost always become located errors rather than wrong logical states, provided the final syndrome really was read correctly.

## 2. Conservative concatenation envelope, not a physical threshold

Assume each child has independent erasure probability e, unlocated nonidentity logical Pauli probability u, and no fault otherwise. Use a separately randomized logical Clifford frame to symmetrize unflagged Pauli types between blocks; this does not remove correlations, so actual independence is an additional assumption. For each row (s,t), multinomial probability is binom(9,s)binom(9−s,t)e^s u^t (1−e−u)^(9−s−t). Multiply by the actual flag and undetected fractions above. Bound unknown paths s+t≥5 by binom(9,5)(e+u)^5. To recursively bound rather than simply plug upper probabilities into a possibly nonmonotone exact probability polynomial, drop every clean-factor term (≤1), then add the positive tail bound to each component separately. The resulting monotone positive envelope overcounts simultaneous flag and unknown error, intentionally. Leading behavior from e=0 is flag O(u²), wrong accept O(u³). Both flags and errors continue into the next level.

At 1% independent elementary Pauli input per modeled block opportunity, e=0 initially:
| V9 concatenation level | Sites | Erasure upper | Undetected logical upper |
|1|9|.0035700252|1.72594e−6|
|2|81|2.60186e−8|8.20858e−11|
|3|729|2.35004e−19|5.91797e−27|
These are ideal hard-decoder envelopes only, conditional on independent effective input noise per recovery opportunity; no threshold estimate for a physical circuit, no claim that cat rejection, repeated readout, or leakage create such independent channels. The previously demonstrated adaptive repeated extraction guarantees ≤1 residual for a single local fault, and may flag or leave ≤2 for two faults. It does not imply that a final flag occurs for every two-fault event before a nontrivial gate; residual errors need additional clean verification or must be carried as faults. In particular the above lower-layer probabilities cannot be inferred from the previous circuit counts alone.

## 3. Correlated erasure spread and actual protected readout

Exhausted 70,956 mixed readout modifications on the actual V9 computational support: up to three erased coordinates, or one erasure and one unknown shift, always decode the original logical label. This handles destructive measurements inside encoded magic injection with located erased lanes, using the same condition 2t+s<4. Fourier readout follows ideal transversal Fourier.

A transversal two-block gate can propagate arbitrary damage only inside matching lane(s), but a flagged lane in either input should mark the corresponding lane of both outputs if the gate proceeds. Verified mask unions for all 16,900 pairs of individually ≤3 erased-lane masks: A={0}, B={1,2,3} are each recoverable, yet union after the gate is four erased locations and may exceed correction. Therefore the processor must recover/re-encode each block before further coupling (or explicitly track spread and postpone only if all unions remain correctable). An arbitrary correlated fault across one lane in several blocks is jointly correctable under tensor-product local-code Knill–Laflamme; independence is unnecessary for this limited adversarial condition. But a common fault that applies the fixed four-site logical X pattern v⊗v has zero syndrome and nonzero logical label, verified in arithmetic. Occurring with probability p, it remains order p; independent stochastic recursion does not apply. Likewise unverified logical magic faults are not suppressed by the data code.

## 4. Complete radix split resource envelope and magic bottleneck

The previous constructive compile uses 40 T equivalents for the carry and ≤31 per local W (three W), at most 133 T equivalents for the whole n9 factorization, plus Clifford linear-form computation and local arithmetic. Budget ≤6 SUM per linear-form T, plus ≤128 other Clifford slots (carry CZ and CCX Fourier, each W's product/square Fourier, indicator increments/uncompute, correction phases, and local Fourier), plus ≤5 online Clifford/measurement slots per injected T. This gives <2048 online logical slots (a conservative padded count), at most two block opportunities per slot =4096. Peak ≤11 concurrently live logical blocks for six data, three reusable product/indicator scratch, one linear-form scratch and one accepted magic block; three W executed sequentially. Thus 891 data/scratch physical qutrit sites with 81-site blocks, 8019 at 729-site blocks, excluding cat verification, syndrome ancillas, factory space, rejected preparations, and offline teleportation resources.

For the prior phase-only RM8 magic filter, use exact 9×3 enumerator and independent unlocated phase error p/2 for each nonzero label; repeat accepted-resource preparation offline until successful. After each round p'=P(nontrivial accepted)/P(accepted). Expected raw cost multiplies by 8/P(accepted) per round. At raw magic p=.01:
| RM rounds | output phase error | expected raw resources for 133 | magic-only union bound |
|1|2.10239e−4|1152.84|.0279618|
|2|8.84941e−8|9238.22|1.17697e−5|
|3|1.56624e−14|73905.81|2.08310e−12|
Magic must remain verified/encoded during transfer; counts exclude noisy factory transfer failures, resource preparation circuit faults, correlated errors and actual scheduling latency.

As a complete-operation *conditional effective-channel budget* (not actual executed circuit threshold), union bound 4096*(e_final+u_final)+133*p_magic. At 1% elementary effective data and raw phase error, 81-site blocks with two RM rounds give ≤.00011868 for any unhandled top flag or wrong logical result on the **entire padded split opportunity count**, and 729-site blocks with two RM rounds give ≤.0000117697. At three RM rounds the same budgets are .00010691 and 2.08406e−12 respectively. These are arithmetic design targets assuming ideal corrections and independent effective channels at every opportunity, with failures counted pessimistically. Offline magic may be discarded and retried; unknown logical input with a top-level flag must instead be rescued by another encoding or reported failed, not restarted as though it were disposable.

This answers the resource tradeoff: at 81 sites, more magic distillation alone barely improves the full-operation bound; at 729 sites the magic bottleneck dominates. It does not show an actual physical p=1% achieves those effective rates.

## 5. Replay and limitations

Actual standalone dec29n_control.mjs code executed directly in V8. Exhaustive pattern counts for s+t≤4, decoder consistency, 70,956 mixed-readout tests, 16,900 aligned-mask union checks, positive monotone recursion, RM enumerator recursion and full-operation resource arithmetic frozen in JSON. Primary precedents: Knill/Laflamme error correction https://arxiv.org/abs/quant-ph/9604034; concatenated reliability with explicit architectural assumptions https://arxiv.org/abs/quant-ph/9610011; erasure-conversion concatenation https://quantum-journal.org/papers/q-2023-08-22-1089/; qutrit RM magic distillation https://arxiv.org/abs/1205.3104. This is exact decoder/conditional channel analysis plus an architecture-level upper bound, not a noisy hardware threshold, complete circuit Monte Carlo, or derivation of a TOE.

## 6. Shape-aware pure-erasure refinement and explicit failing spread union
Rank-test all 512 masks, with known erasure set E recoverable iff rank(S_E)=rank([S_E;L_E]) (X/Z CSS symmetry). Exact agreement with recursive criterion: at least two inner triples each retain ≥2 sites. Among weight-four erasures 99/126 recoverable; among weight-five 27/126. Pure-erasure logical fail probability at e=.01 is 2.66359073e−7 with shape-aware decoder versus 1.21043283e−6 for the conservative weight≥4 flag, factor 4.544 improvement. At e=.03 improvement 4.312, at .1 improvement 3.610. This is independent of the earlier conservative mixed-noise budget (which remains valid and unchanged); use shape-aware pure-erasure checks when no unlocated error is possible. The mask union test is now strengthened to find an actually uncorrectable shape, not merely a weight beyond guaranteed distance: masks with two damaged lanes in two separate inner triples individually recoverable but their union fails. The earlier illustrative union of three lanes in one triple and one in another is actually shape-correctable, although beyond guaranteed minimum distance. Updated JSON includes the explicit failing shape and all rank counts.

