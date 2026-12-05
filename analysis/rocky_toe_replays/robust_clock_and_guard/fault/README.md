# Fault-injecting the 12-hop Heawood guard

This tests the **actual** mobile-carrier verifier proposed in the [one-guard census](../../autonomous_carriers_and_refined_code/fault/README.md), not an ideal old-face syndrome oracle. Begin with the known old stabilizer ground subspace, so the two lost Wilson values are initially zero; the other old logical variables can be in any superposition. Known-zero output tests, remaining face/Gauss stabilizers and Bell-reset tests at the end are ideal. Inject every nonidentity Pauli product on one hop's link and carrier, or on one root write's carrier/reference/output, including the 12-hop guard and, where stated, the rail comparisons. Geometry, positions and preparations are fixed. This is a single faulty gate location, not a physical noise distribution.

## The guard cannot check its own last interaction

Each of the 224 births has three edge columns which vanish in **all** new face rows. Let e be one. At the last hop touching e, insert the gauge-preserving shift X_e **after** the primitive. That hop records the pre-fault angle. Every subsequent hop, readout and reset commutes with X_e because it no longer touches e. New face tests cannot see it and vertex Gauss shifts commute with it. It nevertheless shifts a new logical variable: at least one old lost face row is nonzero on e. This applies to any finite sequence of passive charged-carrier loop rereads with these angle-diagonal hops, not just one ordering. It does not exclude a separate data-protection resource.

A correlated witness when the guard comes last is also instructive. In mask 0, root 0, after the first guard traversal of shared edge 0, apply link X and carrier X² on that hop. The second traversal picks up the link shift, cancelling the carrier's shift. The only final error is X_edge0. All outputs and resets are clean.

## Exact census across all 224 births

Keep the original seven parallel hopping layers for the main pair and two separate root writes. Each guard is a real 12-hop closed word plus one write. Bracket means forward guard before and reverse guard after the main readout; reversed repeat means both guards after the main readout in opposite directions.

| Circuit | Nonidentity gate-position Paulis | Unflagged harmful | Unflagged correctable rail shifts |
|---|---:|---:|---:|
| Guard before main | 919,296 | 1,344 | 0 |
| Guard after main | 919,296 | 1,792 | 0 |
| Guard before and reverse guard after main | 1,297,408 | 1,792 | 0 |
| Both guards after main, opposite directions | 1,297,408 | 1,792 | 0 |
| Three rails on vulnerable edges; guard after | 919,296 | 0 | 1,792 |
| Same rails, plus six fault-injected two-hop comparisons | 2,112,768 | 0 | 4,032 |

Every unencoded harmful branch is gauge-preserving. The first four architectures have exact last-touch witnesses. The replay separates gauge-preserving branches, flagged events, accepted stabilizer actions, and accepted shifts that remain physical until decoding. Counts do not give a stochastic rate.

## A concrete encoded alternative

Replace each of the **three** vulnerable edges by three parallel, same-orientation link rails, requiring six extra data qutrits. The ideal encoded basis is |a,a,a>, with the same endpoint gauge shift on all rails. This coherently encodes one qutrit; it does not make independent copies of its full quantum state. The main and guard circuits read a primary rail. Optional diagnostics use actual charged carriers: go forward on the primary rail and backward on a companion rail, and apply the standard reference/output transfer. These six two-hop closed walks measure gauge-neutral relative angles. The replay fault-injects their hops and writes, as well as the primary reads. A serial comparison schedule takes 18 additional layers, for 40 total including the original main hopping/write stages and the guard. No parallel-depth optimum is claimed.

One fault cannot shift more than one rail. Hops add a link angle to a carrier, never a carrier angle to another link. Apply an ideal coherent majority decoder on each protected triple:
    
    (a,b,c) -> (majority(a,b,c), b-a, c-a).

Choose a in a three-distinct tie. The two differences are gauge-neutral syndromes and determine how to invert the map. Under the endpoint gauge shift, only the first output shifts. The replay checks all 27 basis states and all 18 nonzero one-rail shifts. A Pauli phase on the three rails maps to the sum of its exponents on the decoded logical link, and this sum is explicitly included in the terminal face/Gauss/stabilizer classification.

The last-touch fault still survives **physically** on rails: a final comparison can leave an unseen rail shift. Every such accepted shift in this census is correctable, so it no longer corrupts the decoded logical state. The single-location guarantee is **conditional on ideal rail preparation, terminal checks and coherent decode**. A fault on a gate jointly touching all rails could insert a logical error in the decoder and is not included. This does not close the verifier fault model recursively or protect arbitrary released logical values in the known-zero verification model.

Replay from this directory:

    OPENBLAS_NUM_THREADS=1 python noisy_guard.py ../../gauge_carriers_and_3d_membranes/heawood_carriers.py ../../autonomous_carriers_and_refined_code/fault/fault_census.py
