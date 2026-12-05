# Heawood route selection by a local rotor

This revisits the reported genus-two move `mask 2 → 130`, root 7, pivot 0, and its eight-hop Wilson read. The improvement is to remove the prescribed sequence of ports from the Hamiltonian's input. The result is a conditional construction for this one move: it assumes an inlet/pivot, an anchored carrier reference, and a tunable bundled shift/flip coupling. It does not prove spontaneous selection among moves.

## Two different notions of passive transport

On the one-position-state-per-vertex graph, give every undirected edge a real hopping coefficient, with a Wilson factor on its traversal and the inverse factor on its reverse. Permit arbitrary real diagonal vertex energies. For any fixed position-sector link register x, H(-x) = H(x)^T. Consequently the diagonal rooted response [f(H(x))]_{rr} is identical for x and -x, for every polynomial, resolvent, and time evolution. The signed shift required in this example is *not* invariant under x → -x on the source code. Therefore one scalar reciprocal return amplitude at the root cannot choose it. This is not a no-go for multichannel/chiral probes, reference interference, or general gauge-matter Hamiltonians.

Even discarding direction, the target characters do not dominate bare uniform hopping. Count all rooted walks by their mod-3 Wilson character, quotient characters by the source face-check span. At length six the target is absent but 16 other nonzero classes occur (six if pivot hopping is forbidden). At length eight each signed target has coefficient one, alongside 26 other nonzero characters (20 without pivot). The quotient uses source flatness, so these are genuine competitors rather than distinctions between gauge representatives. The zero character is not counted among the competitors.

## Constructive alternative: passive transport with directional memory

At each nonroot vertex a carrier's local state records *only its incoming edge*. From that state, its forward hopping term leaves through the successor prescribed by the local cubic rotation. Its adjoint reverses that hop. An undirected edge thus still has both physical propagation directions; each transition is labelled by two local dart states and carries the gauge-covariant Wilson factor in the traversal direction. No sequential control or explicit itinerary is supplied.

At root 7 separate inbound and outbound channels so that an incoming carrier terminates its open-rail motion rather than turning again at this vertex. Specify only the inlet associated with incoming pivot 0; the same rotor rule determines its first outgoing link. Since the uncut successor on directed darts is bijective, every connected component meeting a cut is a path, not a branching graph. Components that never meet the root can be left uncoupled from initialization. The selected path's first return is through edge 4; its length is eight, and its signed Wilson character is exactly the published read functional. The itinerary emerges from the rotation and the inlet; the other two root inlets also produce paths, rather than being deleted by programmed stops.

Use two copies of the open rail. An arrival at the root is coupled locally to its duplicate by the shift of the pivot by carrier charge minus reference charge and by the geometry-bit flip. Only the occupied arrival port contributes, so the local shift coupling may be supplied identically at each possible arrival port; no identification of edge 4 is needed in advance. The second copy represents the reverse read, packed on the same undirected dart links and with identical rotations outside the root. At the split root terminal, the launch rule defining rail two is keyed to the source root bit, retained locally or reconstructed from the flip flag. It cannot be replaced by the postflip rotation. The two intentionally distinct external rails provide the endpoint degrees of freedom that were absent in the scalar-return obstruction.

In the chosen component, the combined Hermitian network is an open length-17 chain (eight hops, bundled shift/flip, eight hops). If desired, all internal states can be detuned with a common onsite penalty and chosen endpoint energies aligned; the leading endpoint hopping is the product of the 17 link amplitudes divided by the 16 intermediate energy denominators. After the pivot shift there is no pivot traversed on this route, so the inverse rail resets the carrier exactly at the endpoint. The replay checks every source code word in an eight-chord gauge and every charge component of the neutral reference pair: all 81 source words map into the target code, 54 have nonzero conditional pivot shift, and the inverse update and reference reset are exact. The path result is about the effective endpoint transition, not exact finite-time population transfer of the unprojected chain.

Limitations: inlet/root/pivot and the type of matter couplings are supplied. The carrier directional labels and source-bit access are native to this rotor model, not derived from the exceptional matter proposal. A transition from an arbitrary mask need not preserve a guard, gauge code, or avoid its own pivot. The single-move certificate is not a full topology gate, continuum model, or circuit fault-tolerance claim.

Run: `python replay.py > /tmp/rotor-results.json`; compare with the checked-in `results.json`.

## All genus-preserving reversals

`python census.py` enumerates all 16,384 masks and every root. It restricts to reversals that preserve the number of faces but change the source/target boundary row spaces. For each, it tests every actual root pivot and either sign of the conditional shift against the entire source code at once: pull every target face row back under the pivot shift and test its membership in the source face span. Only pivot-free first-return walks with nonzero character on the source code are admitted. Gauge fixing to eight chord coordinates preserves this linear test.

| Genus | Directed face-space-changing reversals | A pivot and either shift sign work | A pivot and positive shift sign work |
| --- | ---: | ---: | ---: |
| 2 | 2,688 | 2,688 | 1,344 |
| 3 | 99,456 | 99,456 | 49,728 |

This supplies a route *family* for all 51,072 undirected genus-preserving face-space changes, not merely the single example above. It still does not supply a native pivot/sign chooser, genus-changing transport, or guarded logical distances across the network.

**Scoped locality obstruction to choosing a pivot in advance.** At root 7, source masks 5 and 21 have identical orientations at every vertex within graph distance two. Both moves preserve genus three and change the face space. Yet the only successful first-return pivot/sign of the former is `(11,+1)`, while the latter requires `(4,+1)`. A single deterministic chooser looking only at radius-two orientation bits cannot implement the constructive family on all masks. This does not rule out a collector that probes the route at run time, multiple carrier channels, or retaining a nonlocal syndrome flag.
