# Reduce the 30-edge face checks of the balanced qutrit torus without losing distance

Input is the balanced 994-edge ternary torus CSS code from the previous series-subdivision result: three logical qutrits, (dZ,dX)=(28,28), and maximum X/Z check weights 14/30. Each long original face is replaced by a topological disk with shorter checks. Exact distance and cost certificates:

| Disk construction | Physical qutrits | Independent X/Z checks | Maximum X/Z weights | Primal distances |
|---|---:|---:|---:|---|
| balanced parent | 994 | 903 / 88 | 14 / 30 | (28,28) |
| cocycle-preserving chord plus wheels | 4,246 | 3,725 / 518 | 14 / 22 | **(28,28)** |
| geodesic recursive wheels | 8,668 | 7,137 / 1,528 | 14 / 14 | dZ=28, 28≤dX≤140 |
| geodesic recursive wheels, lower target | 18,900 | 14,129 / 4,768 | 14 / 10 | dZ=28, 28≤dX≤276 |
| geodesic collars, capped | 75,580 | 37,855 / 37,722 | 14 / 6 | dZ=28, 28≤dX≤563 |

All rows therefore encode exactly three logical qutrits and have full CSS distance exactly 28. Switching to the dual CSS presentation swaps the X/Z columns. The overhead is substantial (4.27× to 76.0×); this is not an efficient asymptotic LDPC theorem or a decoder.

## The distance criterion

A replacement disk is required to have its outer graph cycle isometric: every two boundary vertices have the same shortest graph distance before and after adding the disk interior. The replay verifies this directly, with integer BFS for **every** boundary pair of all 180 disks in every construction; it separately verifies their oriented disk topology via integral boundary cancellation, vertex links, connected links (the boundary links are paths and interior links circles) and Euler characteristic one. The result is a cellulation refinement of the old 2-skeleton, with those same old 3-cell attachments if desired, not a tetrahedral re-triangulation of the entire torus.

Any walk through a disk interior can be replaced by a shortest boundary path at no increase in length, without changing its homology. This preserves the old homological systole and hence dZ=28 (the old logical triangle witness remains). For arbitrary F3 closed chains one may reduce to a nontrivial simple cycle supported in the chain's graph (fundamental cycles generate the supported kernel). This is a distance criterion, not merely an unchanged logical count.

For X, restrict a closed 1-cochain to the original links. The sum of new face checks inside each disk equals the old face boundary, so the restriction is a cocycle. Restriction is an isomorphism on H1 cohomology, by disk replacement: each closed boundary cochain is a discrete derivative of boundary potentials, and extends by arbitrarily extending those potentials inside. If its old restriction is a gradient, subtract an extension of that vertex potential; the remainder vanishes on the outer graph and is a gradient of interior potentials with constant zero boundary. Thus a nontrivial X cocycle still has at least 28 nonzero old edges, **regardless of how many new edges carry it**. All displayed upper bounds are individually verified by actual extensions of old weight-28 logical cocycles. Apart from the first construction the individual X distances are bounded, not claimed exact.

## A construction retaining exactly dX=28

Use the old integral wraparound cocycle (a period coordinate) with 28 nonzero old edge values. On each active old subdivided edge, place its value at one specified interior segment; the replay records the positions. Each old face contains either zero or two active segments, with opposite oriented values. For every nonzero face those two edges fit on an outer arc of at most eleven steps. Span that arc by a new chain of exactly the same length, making a face of at most 22 edges and leaving a residual disk to fill by the wheel rule. Such a chord cannot shorten any outer-cycle distances, since every traversal can be replaced by the arc. The new smaller face contains both active coefficients, and the residue and all other new faces contain no old active coefficient. All new edge cochain values may therefore be set to zero, giving a certified weight-28 X logical operator. The used placements are explicit; the optional SciPy placement search is not needed to verify the result.

## Smaller checks if dX may increase

A wheel adds a center and three long spokes to three chosen boundary anchors. For each pair of anchors, the sum of its two spoke lengths is at least their old cyclic distance. Any walk through the center can therefore be pushed to the boundary at no increase in length. Its three smaller polygonal sectors inherit the same requirement recursively. The anchor search excludes original degree-14 vertices and refuses to exceed its degree budget on any other vertex. This achieves exact `14/14` and `14/10` check limits in the explicit finite cellulations.

For the most aggressive face weight reduction, the collar preserves a copy of all boundary arc lengths at every concentric layer, with radial spokes attached only at non-original vertices. A walk staying in the collar projects length-nonincreasingly onto the outer cycle. The cap lies at depth at least half the largest boundary distance between spoke anchors: a walk reaching the cap and returning to the exterior has already paid the cost of moving between those anchors around the old cycle. The cap is a zigzag triangulation; collar plaquettes have at most six edges, and every edge remains on only a bounded number of local checks in this finite example. Maximal X weight remains 14 because original junctions acquire no new edges.

Run `python lower_checks.py` using only the Python standard library. `python lower_checks.py exact22 --export` writes actual sparse primal ternary check matrices as [column,coefficient] lists. The other named designs likewise export, with the larger constructions requiring proportionate memory and disk space. These algebraic checks are not physical claims about preparation schedules, circuit fault tolerance, or gate locality in an embedding outside the abstract complex.
