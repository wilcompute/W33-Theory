# Projective capacities replace the binary motif lookup

Use a Singer presentation: the elements of the trace-zero hyperplane are classes [a] in F(q^4)* / F(q)*. For each unordered neighboring pair {a,b} of a candidate circular order, load two capacity-one channels:

- its ratio class { [a/b], [b/a] }, excluding the nonidentity order-two channel;
- its product class [ab].

Reject if either channel is used twice. Both comparisons can be performed without discrete logs or binary motif names: compare ab' with ba' up to an F(q)* scalar (and allow reversal), or compare ab with a'b' up to an F(q)* scalar. Multiplying all representatives by the same projective element leaves ratio channels unchanged, and uniformly relabels product channels. Frobenius relabels both. This uses the supplied **Singer multiplicative structure**, not bare projective incidence, and compares arbitrary pairs of side registers within a face rather than only consecutive triples. It can be represented by a penalty equal to the number of capacity collisions plus the number of order-two side uses.

This is not just a classifier discovered on a binary sample: in exponent coordinates the two channels are exactly the distinct undirected side differences and the distinct dual shifts. Those are precisely the criteria for primal and dual simplicity of the reciprocal Singer gluing. As in the previous construction, rank four has odd polygon length q²+q+1, and the double-step link cycles have one component. The [Singer difference-set construction](https://doi.org/10.1090/s0002-9947-1938-1501951-4) supplies the incidence input, not the choice of cyclic order.

## Census at q=3

All 239,500,800 circular half-orderings modulo reversal and rotation are covered by a depth-first search that prunes prefixes as soon as a capacity is exceeded. Exactly 280,076 orders pass (~0.117%). At q=2 the same rule selects the same four previously certified protected orders. At q=3 the Frobenius square acts by j→9j mod 40 and fixes five of the thirteen trace-hyperplane points. A nontrivial involution preserving a 13-cycle has just one fixed point. Thus the cyclic Frobenius subgroup acts freely on the accepted dihedral orders and partitions them into 70,019 orbits of size four.

There is a sharp obstruction to replacing this with a three-site rule on bare projective incidence. The hyperplane projectivity group acts transitively on ordered triples of distinct collinear points and on ordered triples of noncollinear points. Thus any fully projectivity-invariant additive term on consecutive triples only sees the number of collinear consecutive triples. At q=2 and q=3 explicit good and bad orders both have zero such triples. At q=3 good orders also occur with one through seven collinear triples. No arbitrary weighting of the two intrinsic triple types can separate the candidate orders. This leaves open rules using larger local motifs or symmetry-breaking fields.

## Extra verified code

For the q=3 order in the census's zero-collinear witness, the surface has 40 vertices, 520 edges and 80 faces (genus 201). The qutrit edge CSS code has vertex and face ranks 39 and 79, encodes 402 qutrits, and has exact distances dZ=3 and dX=4. The replay exhibits an actual logical triangle and dual square by reducing their vectors against stabilizer row spaces. Lower bounds follow from primal simplicity and dual bipartite simplicity. This is an explicit witness, not a claim of distance for every accepted order or of scalable protection.

Compile and run `c++ -O3 -std=c++17 census.cpp -o /tmp/singer-census; /tmp/singer-census | cmp - results.txt`. Then run `python -B code_witness.py | cmp - css.txt`.
