# Coherent local compilation of the Heawood two-star correction

This extends the [minimum correction-footprint census](../../robust_clock_and_guard/diamond/README.md). Fix the same two old lost face checks for both branches. Their star-supported right inverses are B at vertex u and C at vertex v. Correcting branch C to branch B means applying X^((B-C)j) to the data, coherently controlled by two neutral qutrits holding j and up to the fixed vertex X stabilizers. The compilation below assumes those qutrits start at u, other ancillas are blank, and local processors assign data edges to their endpoint star. The common edge, if any, is assigned to u. It corrects the relative branch operation, not arbitrary Pauli faults or globally flat choices of sections.

## Exact local gate construction

1. Add each required linear form of j into its own blank neutral messenger qutrit using root-local ternary SUMs (with inverse powers for coefficient 2). Coherently shuttle the message registers to v via neutral nearest-neighbor SWAPs on a shortest Heawood path.
2. At each endpoint apply local controlled X shifts to its assigned data edges, with the coefficients below. An edge shift is a translation of its link angle, so it commutes with the fixed vertex gauge shifts. Its neutral control makes the combined gate gauge-preserving. Neutral SUMs and SWAPs also commute with the gauge action. Intermediate shifts need not individually preserve the old face checks; the product preserves them.
3. Shuttle the messages back and reverse the root SUMs. No record is measured or discarded. The resulting action on arbitrary coherent j, including j entangled with the data or another system, is exactly the requested controlled logical correction. To apply it only on branch C, control the endpoint writes using a coherently routed branch bit or a fixed external choice of C; a separately distributed control bit is an additional resource, not included in the syndrome-message count.

If the stars are disjoint, retain an incident two-edge section at v: each of its two assigned edges receives a different linear form of j. If they share edge e, add a multiple of the star gradient at v to each correction column to set one exclusively remote edge coefficient to zero. The other exclusive edge needs only one linear form, and u handles e using the syndrome already at u.

This establishes a clean implementation with a shuttle of distance d each way. The one-way causal lower bound is d when the remote write controller must sit at v and messages travel at most one graph edge per layer. The protocol does not claim the overall optimal depth among architectures with other controller placements, teleportation, or distributed side information.

## Why the message-size lower bound is exact in this architecture

Any two equivalent correction maps with support inside the union of the two stars differ, column by column, by a vertex gradient supported in that union. Removing u and v leaves a connected graph (all 91 choices checked). A potential with vanishing differences outside the union is therefore constant on those other twelve vertices, and its gradient is a linear combination of precisely the u and v star gradients.

Consequently, at v the dependence on the syndrome is invariant after quotienting its exclusive edge coordinates by the restricted v star gradient. The full three-edge star at v modulo its own gradient is two-dimensional and C maps the syndrome isomorphically onto it. If there is a common edge, projecting out that one coordinate leaves a one-dimensional quotient; otherwise the quotient stays two-dimensional. Distinct values of this remote action must be distinguished by the message in a protocol whose remote controlled shifts depend only on that message. A rank-r conditional action thus needs 3^r labels, or r neutral qutrits for a linear message. The construction attains this lower bound. This is a lower bound for endpoint-controlled X translations without preshared control resources, not for all quantum communication protocols on an encoded state.

## Complete census and a third-star improvement

| Graph distance u-v | Pairs | Rank of old logical discrepancy | Minimum neutral syndrome qutrits sent to v |
|---:|---:|---:|---:|
| 1 | 24,528 | 1 | 1 |
| 2 | 20,832 | 2 | 2 |
| 3 | 14,672 | 2 | 2 |

All nine syndrome values for every equal-relaxation pair are checked against the exact vertex-stabilizer quotient, and both branch sections are checked to use the same old syndrome coordinates. There are 540,288 checked correction actions; equality on each coherent basis sector implies equality on superpositions with no sector-dependent phase.

For every distance-two pair there is also a direct construction explaining the prior 3-edge global minimum. Let w be its unique common neighbor. Choose one exclusive edge at each endpoint to eliminate with its own star gradient. The replay verifies a choice makes the two coefficients on the path u-w-v equal as linear forms on j; subtracting the corresponding w star gradient cancels both and puts their weight onto w's third edge. This produces exactly three addressed edges, one at each of u,w,v, rather than four in the two-star footprint. It is a weight-saving alternative requiring a third controller, not a proof of a faster or fault-tolerant circuit. The 14,672 distance-three cases lack such a midpoint and their prior exact weight-four minimum stands.

Replay: `node two_star.js > obtained.json && diff -u results.json obtained.json`.
