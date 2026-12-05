# Charged-carrier compilation exposes a silent logical phase path

This extends the scratch-register audit at `bc0764bd6d575886d0cc6b405a3ad1603a0927d1`. Its neutral-scratch primitives were not individually gauge compatible, and its X-only census did not test carrier phase faults. Here all **24** steps of the guarded Heawood SUM, including both handle steps, are compiled into **635** local primitives. The script checks their intertwining of all fourteen local gauge shifts exactly over F3. It compares each compiled step with the original linear map on all data and reservoir input directions and the joint Bell direction, and checks that the published active basis visits the prescribed protected subspaces. The transport, Hilbert-space tensor factors and the clock for hopping remain supplied controls, not an autonomous exchange Hamiltonian.

## Gauge-compatible primitives

Orient every link from the point to the line. With the mobile frame `m` at vertex `u`, a hop `u -> v` along oriented edge `e` applies `m <- m ± a_e`. Under `a_uv -> a_uv + lambda_v - lambda_u` and `m -> m+lambda_u`, the output transforms as `m' -> m'+lambda_v`. The stationary reference `r` transforms under the reversal vertex only. The pair starts in the co-located Bell state with `m=r`; its simultaneous shift is a stabilizer.

At a same-genus step the selected physical transformation has form `a -> a + u ell(a)` with `ell(u)=0`. The carrier first walks a closed route implementing the circulation `ell`, so the relative frame is now `m-r=ell(a)`. It writes `a_e <- a_e + u_e (m-r)` on the one or two affected links incident to the root. This is a local three-qutrit primitive, not two individually gauge-invariant two-qutrit gates. The inverse walk erases the relative frame since the shift does not change `ell(a)`. The shortest closed walk realizing `ell` modulo 3 is found by BFS on (vertex, eight ternary chord coefficients); a closed circulation with zero chord coefficients vanishes because the remaining support is a tree. The handle circuit similarly implements each reservoir read as a walk, local neutral write, and reverse walk; reversing and inverting those same localized primitives compiles handle release in the opposite direction.

## Single-fault census

Faults are nonidentity generalized Paulis inserted **after one primitive** on its active registers, with arbitrary within-support correlation. The stricter model retains only faults commuting with all local gauge shifts at the output positions. The verifier propagates each Pauli by the exact Clifford linear/inverse-transpose maps. It then uses an *ideal* syndrome at the next stage: native vertex checks, current face and guard checks, two neutral reservoir resets and both Bell checks. Same-syndrome faults classed as different have distinct Pauli cosets modulo these stabilizers. Counts are instances (location/operator pairs), not independent logical channels or fault probabilities.

| Fault model | Fault instances | Silent harmful instances | Ambiguous stage/syndrome bins |
|---|---:|---:|---:|
| Arbitrary supported Pauli | 74,776 | 180 | 6,421 |
| Gauge-preserving supported Pauli | 8,500 | 180 | 289 |

All 180 silent harmful instances occur in 19 of the 22 same-genus steps. The two handle steps have no silent harmful fault or ambiguous syndrome within this specified ideal-checkpoint model. This is already enough to reject ideal stage-distance as a certificate for this implementation. We did not inject faults in the orientational classical controller, neutral-carrier preparation, idles or the syndrome-extraction circuits, and we do not claim a circuit-level threshold.

### Why this cannot be fixed by routing the same carrier differently

At a write, the relative phase `Z_m Z_r^-1` is a gauge-invariant fault on the two co-located carrier degrees. It commutes with every subsequent root write; reversing the walk conjugates it into the relative Bell stabilizer times the data phase for `ell` (or its inverse, depending on sign). Thus Bell verification cannot detect it. Because `ell` is a cycle it also commutes with the data vertex checks. Whenever `ell` evaluates nontrivially on an active output basis vector it is a logical phase, not a data Z stabilizer. This exact criterion predicts **six** silent fault instances per such controlled write: the two nonzero relative-phase powers times the three equivalent joint Bell-shift powers. It predicts zero otherwise and is checked against the full silent census at all 22 transvections. The conclusion depends only on `ell` and exposure of both carrier qutrits at a single faulty write, not on the chosen route or ordering of the writes.

First explicit witness, indices 0-based on data and frames: geometry step 3, primitive 17, support `[12,23,24]`, apply `Z_23^2 Z_24` with no X fault. It is gauge invariant at root 4, passes every checkpoint check, and has nonzero encoded action; the replay records its complete final support and the action of `ell` on the guarded basis.

A useful next design criterion: the write interface must spread the relative phase across independently checked degrees of freedom or avoid exposing both legs in the same fault domain, not merely check that the pair is back in its Bell state. [Dennis et al.](https://arxiv.org/abs/quant-ph/0110143) give the topological-memory context for using syndrome history; [Chamberland and Beverland](https://doi.org/10.22331/q-2018-02-08-53) give flag-circuit methods for distinguishing dangerous faults. Neither is a proof that a flag gadget solves this qutrit gauge-covariant transport.

## Replay

From the repository root, use Node (no third-party dependencies) and the pinned exact SUM witness:

```sh
git show d0eb252478ecc79d588fd8f7771b8927eb35e405:data/toe_20261204_heawood_guarded_SUM_exact.json > /tmp/heawood-sum-cert.json
node <this-directory>/carrier_audit.js /tmp/heawood-sum-cert.json > /tmp/carrier-census.json
```

The verifier asserts the full census totals, local gauge equivariance, the ideal map, active-basis path, and the analytic silent-phase criterion above. It emits one first collision and one first silent witness per relevant stage and model, rather than storing the complete fault ledger. Neither constrained geometry dynamics nor a native physical gate decomposition into a chosen hardware gate set is derived.

## Three-rail repair: silence eliminated, ambiguities remain

The optional `--phase3` circuit encodes each of the mobile and stationary frames in three qutrit rails. The logical frame digit is the ternary sum of its three rails; its two phase-repetition checks are X shifts with opposite signs on a secondary rail and the primary rail. The gauge transformation and the hop act on the primary rail only. The uncharged secondary mobile rails are treated as parts of the co-moving carrier (their separate physical motion is not modeled). Each root-controlled link/reservoir displacement is now three successive writes, one for each same-index mobile/reference pair, so each three-qutrit fault domain sees only one of the three rail pairs. The Bell checks are the joint primary shift and the Z of the difference of the two frame sums. The clean encoded map still resets the carrier and implements the identical 24-stage guarded SUM. The verifier checks gauge equivariance primitive by primitive and equality on the data/reservoir directions plus all five frame directions satisfying Bell equality.

| Phase-three fault model | Fault instances | Silent harmful instances | Ambiguous stage/syndrome bins |
|---|---:|---:|---:|
| Arbitrary supported Pauli | 128,648 | **0** | 5,338 |
| Gauge-preserving supported Pauli | 30,296 | **0** | 52 |

This is exact detection with ideal post-stage checks, not correction: nine stages still have ambiguous gauge-preserving syndromes. The three-rail gadget adds 74 primitive writes (709 primitives total). A one-pair relative Z now anticommutes with a phase-repetition check; the undetectable logical relative Z is the corresponding product across all three pairs. The verifier handles the nontrivial additional possibilities, including spread from a link phase, by exact propagation rather than by assuming this explanation covers every fault. An additional `--optphase3` comparison tried all six common rail orders and both orders of the target link blocks at the nine gauge-ambiguous stages. None reduced the scoped 52 gauge-ambiguous bins. Different rail orders on different targets, interleaved flags, alternate routes, rail motion faults and noisy syndrome circuits are not covered.

Replay: rerun the command above with `--phase3` appended after the input filename. The basic and three-rail runs assert their exact expected counts.

The checked-in replay JSON files are the same emitted data with whitespace removed.
