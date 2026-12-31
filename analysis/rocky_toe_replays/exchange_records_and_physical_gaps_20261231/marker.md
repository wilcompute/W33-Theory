# Cross-prime processor without a protected hybrid Bell encoder

## 1. Single-interaction offline magic production

The Life optical/context-min and previous `control`, `marker` certificates used a binary/septit controlled shift, with a protected 49-coordinate septit marker and a supplied hybrid interface. Rather than try to protect that interface during online computation, move it off the data path and use it only on isolated disposable raw magic resources. This is an alternative *approximate* universal architecture, not a completed native optical encoder or a derivation of the hybrid coupling.

Let omega=exp(2pi i/7), X the septit cyclic shift, and

    |chi_m> = (1/sqrt(7)) sum_j omega^(-m j)|j>.

This is an ordinary septit stabilizer state with X eigenvalue omega^m. One supplied elementary two-system gate S=|0><0| tensor X + |1><1| tensor X^-1 gives

    S(|+> tensor |chi_m>) = (omega^m|0>+omega^-m|1>)/sqrt(2) tensor |chi_m>.

The septit returns **without an uncompute pulse**, with no residual species entanglement at the endpoint. The 14-dimensional matrix is explicitly evaluated, residual 4.59e-16. The hybrid gate itself is non-Clifford for the heterogeneous product Pauli group; no magic is created by species-separated stabilizer operations alone. A bare transducer fault can corrupt one raw binary resource; it never touches an existing data block. A variant uses |0> instead of |chi_m>, measures the septit Fourier basis after S, and postselects m=±3 with total ideal probability 2/7. The eigenstate route is deterministic and preferable if it is preparable.

The three nontrivial exponents up to conjugation give equatorial binary Bloch vectors. A Clifford aligns the signs and the Clifford (X+Y)/sqrt(2) twirls onto the standard T-state axis. This deliberately trades coherent angular offset for stochastic phase error. Exponent m=3 is unexpectedly close to the standard T angle: its relative angle is +2pi/7 instead of pi/4, offset pi/28. Thus the *ideal* twirled error is

    p_3 = (1-cos(pi/28))/2 = 0.00314389505337875,

compared with p_1=.0766379004 and p_2=.0280583348. This is a large improvement over blindly transducing the first seventh root. Exponents 3 and 4 give equivalent raw resources after a Clifford sign adjustment.

This construction uses physical binary/septit products, never identifies F2 and F7. It replaces the need for an initially protected hybrid Bell resource by a bare isolated hybrid gate, a binary encoder and standard distillation. The underlying universality/distillation context is [Bravyi & Kitaev](https://arxiv.org/abs/quant-ph/0403025) and [Campbell & Howard](https://arxiv.org/abs/1606.01904). The specific optimized septit eigenphase, comparator and resource certificates are the project contributions.

## 2. Distillation and independent raw-resource faults

Use independent raw preparations and independent binary code blocks, rather than the previously vulnerable 15 logical resources sharing a single incidence block. In the standard ideal 15-to-1 Reed–Muller phase-error model, label the 15 inputs by the nonzero F2^4 vectors. For a phase error mask, accept iff the XOR of its labels is zero; an accepted odd-weight mask corrupts the output. The verifier enumerates all 32,768 masks: zero malignant weights one and two, 35 malignant weight-three masks (the projective lines of PG(3,2)), explicit witness (1,2,3). Full accepted and malignant weight enumerators are frozen. A common-mode phase error on an entire triple can still cause linear-in-burst-probability failure: independent twirling diagonalizes correlations, it does not erase them. Independence of the factories is an architectural assumption to be tested on hardware.

For independent raw errors p, sum exact integer weight enumerators with weights p^w(1-p)^(15-w). The nontrivial threshold is .141480292656. At the ideal optimized m=3 input:

| rounds | output phase-error probability | mean raw inputs |
|---:|---:|---:|
| 1 | 1.09798144284e-6 | 15.72547 |
| 2 | 4.63291652434e-17 | 235.88596 |

The first-round acceptance is .953866452967. These are ideal logical distillation numbers only, not hardware error rates; actual encoded Clifford and syndrome errors will dominate far above the second value. A binary Clifford+T processor can approximate the required original rotations and native Pauli products, but exact seventh-root gates are not implied.

A finite physical comparator checks the 195 possible nonidentity Weyl-product faults after the joint gate: 48 have identity qubit marginal and 49 for each nonidentity qubit Pauli. If the initial binary prep, septit prep and hybrid gate have independent uniform-nonidentity-Pauli fault rates e_b,e_s,e_h respectively, the final T-axis contrast before distillation is exactly

    cos(pi/28) (1-4e_b/3)(1-49e_s/48)(1-196e_h/195).

Therefore the abstract distillation threshold for equal rates in those three locations is .09194510128. An additional pure output depolarization rho -> (1-e)rho+eI/2 alone can be as high as .2784234635 before reaching the same threshold. Those are calibrated *ideal subsequent processing* raw-channel bounds, not circuit thresholds. The septit eigenstate preparation, hybrid unitary and lack of correlations remain supplied assumptions.

## 3. Actual verified binary encoder Bell resources

To avoid leaving binary resource encoding as a purely supplied black box, construct and verify two CSS Bell resources using the Steane [[7,1,3]]_2 comparator. Its X and Z stabilizer row space G consists of the three simplex generator rows; v=(1,...,1) is logical X and Z. The bare-to-encoded Bell (one physical plus seven encoded qubits) is the uniform superposition of the 4-dimensional binary subspace C generated by (0,G) and (1,v). The encoded-to-encoded Bell on 14 qubits uses the two separate G spaces plus (v,v), rank 7. Both C are self-dual and have minimum nonzero weight four. This is a standard CSS state formalism; [Steane resource preparation literature](https://pmc.ncbi.nlm.nih.gov/articles/PMC4728394/) gives related verified-ancilla procedures. Here the explicit four-copy comparison schedule and its exact weighted census are reconstructed.

Prepare each of four identical candidate CSS states R,V,W,T using |0>, H on systematic pivots, CNOT from pivots to their nonpivot row support. These preparation circuits may propagate a single fault to high weight. Verify as follows, all CNOTs site matched:

1. R→V transversal CNOT; destructively measure V in Z, reject if the outcome is not in C.
2. W→T transversal CNOT; destructively measure T in Z, same acceptance (preverify W's X component).
3. W→R transversal CNOT; destructively measure W in X, reject if outcome not in C-perp.
4. Retain R only if all three checks pass.

Noiselessly each comparator CNOT permutes independent uniform codewords and leaves the two-copy state unchanged, so ideal acceptance is one. The preverification in step 2 matters: a final Z verifier prepared by an unverified fanout could propagate a high-weight X error to R after its X check has already concluded. With the precheck, a single preparation fault in W either has its X component in C (harmless), or is rejected. A fault on prechecker T may propagate Z to W but cannot induce its high-weight X. Prep errors on R are checked by both X and Z comparisons; V prep errors may propagate Z to R but the final Z check catches them. A fault in a transversal comparison itself affects at most one site on R (possibly propagated from W). Measurement faults only alter readout when no other fault occurs. Thus any accepted single fault is stabilizer-equivalent to at most one physical-site error on the output resource. This proof extends to general CSS pure states when the actual C/C-perp memberships are tested, not just self-dual Bell resources.

For the **8-qubit** raw-to-Steane resource the bare half is intentionally unprotected; accepted errors on that half become one raw logical error when teleporting the bare resource. The seven-qubit half's single errors can be corrected by ideal recovery. This is the reason raw resources are independently distilled, rather than claiming raw injection is already protected. The 14-qubit fully encoded Bell has both halves protected; a single physical resource error is local on one half. Subsequent logical Bell measurement and recovery require their own fault model. All physical resource preparation and verification gates are at most 2-body.

## 4. Complete circuit fault censuses

Each initial qubit preparation or H location permits any nonidentity one-qubit Pauli; each CNOT location permits any nonidentity two-qubit Pauli immediately after the gate; each destructive measurement permits a bit flip. No idle errors, leakage, correlated cross-location physical faults or faulty classical processing included. Output faults are assessed modulo the *full pure CSS Bell state stabilizer*, so weight is not merely the raw propagated Pauli weight. Because ideal comparison copies stay independent, the three acceptances are linear verifier syndromes; the residual Bell state error is a separate syndrome. The verifier propagates every physical single fault through the actual gate list. Then it convolves integer-multiplicity syndrome signatures and removes repeated physical locations by inclusion-exclusion. This is exact enumeration of distinct-location unordered fault tuples, not sampling or a hardware probability.

| Quantity | raw-to-encoded Bell | encoded-to-encoded Bell |
|---|---:|---:|
| physical qubits incl. all copies | 32 | 56 |
| CNOT / H / preparation / measurement locations | 72 / 16 / 32 / 24 | 150 / 28 / 56 / 42 |
| single-fault assignments | 1,248 | 2,544 |
| single-fault accepted | 188 | 330 |
| accepted single faults outside one-site cosets | **0** | **0** |
| accepted single faults on bare half | 10 | not applicable |
| double-fault assignments | 770,424 | 3,218,694 |
| double-fault accepted | 28,880 | 76,821 |
| accepted double faults outside one-site cosets | 3,244 | 10,372 |
| triple-fault assignments | 313,648,928 | 2,700,325,328 |
| triple-fault accepted | 3,976,812 | 15,052,108 |
| accepted triple faults outside one-site cosets | 1,155,038 | 4,798,011 |

Outside-one-site residual cosets are not an assertion that every such case causes a logical failure under a particular decoder: they simply exceed the sufficient single-error resource guarantee. They expose a hard higher-order verification problem. The exact triple formula uses A^3−3 A Σ_i L_i²+2 Σ_i L_i³ for aggregate signature multiset A and per-location signature multiset L_i, evaluated only on zero verifier syndrome, with XOR convolution. Dividing by six converts ordered distinct-location triples to unordered tuples. None of these counts certify repeated recovery, a full native optical processor, or a fault-tolerant 15-to-1 logical circuit. This is an independent-block binary resource path, not a code-switching gateway into the 52-mode incidence memory, which would need additional verified Bell states.

## 5. Why exact seventh-root transversal binary control is obstructed

A useful structural distinction comes from binary CSS codes of distance ≥2. Consider any product of onsite diagonal phases diag(1,omega^c_i), omega of odd order 7. Write computational supports of logical words as affine binary cosets with stabilizer coordinates s and logical coordinates l. Each physical bit is an affine binary linear function x_i(s,l). Preservation of the code requires f(s,l)=Σ_i c_i x_i(s,l) mod7 to be independent of s. Since 2 is invertible modulo 7, Walsh expansion is invertible: x_i=(1−(-1)^{x_i})/2. Independence of s forces each coefficient with nonzero stabilizer character to vanish, including cancellations among repeated columns. The only possible logical dependence comes from physical coordinates whose stabilizer character is zero. But their weight-one Z commutes with the entire CSS stabilizer, hence is itself a stabilizer (or scalar) for distance ≥2. Such columns have no logical character. Therefore every exactly code-preserving transversal product of onsite seventh-root phases acts as a scalar on the binary CSS code. The same argument works for any odd denominator. The tiny aggregate-column test separately enumerates 343 F7 coefficient choices. This is a direct special-case proof of the established stronger classification ([Anderson & Jochym-O'Connor](https://arxiv.org/abs/1409.8320)).

There is also a field obstruction: every computational-basis matrix entry of a finite Clifford+T circuit including stabilizer ancillas and postselected Pauli measurements lies in Q(zeta_8) before branch normalization. A branch proportional to an exact seventh-root binary rotation would have a diagonal ratio of primitive seventh order, not in Q(zeta_8) since phi(56)=24=phi(8)phi(7). Thus the distill-and-synthesize alternative is **approximate** for exact native seventh-root phases. This caveat does not limit conventional BQP computation at finite precision. The unresolved path to exact native R7 with protected optical data remains a genuinely hybrid non-Clifford logical coupling, rather than a code-preserving onsite binary transversal phase.

## Replay and limitations

`OPENBLAS_NUM_THREADS=1 python marker.py > marker.json` uses Python and NumPy. Matrix residuals, trigonometry, and distillation fixed point calculations are floating point; all finite binary fault counts, resource rank properties and accepted-mask enumerations are exact. The hybrid coupling and a standard binary Clifford computer are supplied, not derived from geometry; the binary encoder resource prep is verified only under the listed location model. No assertions about experimentally available optical interactions, hardware thresholds, a complete native code switch or a solved TOE are made.
