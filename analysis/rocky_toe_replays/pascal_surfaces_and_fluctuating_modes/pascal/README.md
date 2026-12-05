# A q-Pascal construction that actually glues surfaces

The question is why ordinary Pascal rows 4 and 7 contain the tetrahedron and Császár–Szilassi counts, and whether an incidence map rather than coincident counts can be generalized. The construction below uses Gaussian Pascal at rank three, paired finite planes and an extra cyclic-order choice. Its connection to the repository's [actual Császár oppositions and Fano flags](https://github.com/wilcompute/W33-Theory/commit/5494515621a927e2074d1cd6ae64fab9cd4aab4c) is exact at q=2. No priority claim for related cyclic maps or Singer systems: compare [Singer's finite-projective-geometry theorem](https://doi.org/10.1090/S0002-9947-1938-1501951-4) and [Ceballos–Doolittle's distinct higher-dimensional torus family](https://arxiv.org/abs/2307.11859).

## What the ordinary Pascal rows contain

Use row n to mean the coefficients of (1+t)^n. Row 4 picks out 4,6,4 because a tetrahedron boundary contains every nonempty proper subset of its four vertices. Row 7 gives 7 vertices and 21 possible edges, but its triangle entry is 35, not 14. Exactly 14 of those 35 triples are the two oriented, reciprocal Fano line systems; the remaining 21 are the missing arithmetic-progression triangles. The dual reverses vertices and faces. An arbitrary row does not select the topology: for any closed triangular surface with complete graph on n vertices the triangle count is 2 binom(n,2)/3 by edge incidence. The equality "missing triangles = edges" in this class occurs at n=7 only. Row 4 is the zero-missing case.

## First lift: two reciprocal planes refine ordinary Pascal

Gaussian Pascal row 3 is (1,n,n,1), where n=[3 choose 1]_q=q²+q+1, the number of points and also of lines in PG(2,q). Write its points as Z_n via a Singer cycle. The zero-trace projective points of F_(q^3) give a Singer set D of size k=q+1: every nonzero group element appears exactly once as d−e, d,e∈D. This follows because two distinct translated zero-trace planes intersect in one projective point. Take two line systems, D+a and −D+b.

Two distinct lines in a fixed family meet in one point. A cross-family intersection solves d+e=b−a. Perfect differences imply distinct unordered pair sums (including doubled entries): d+e=f+g rearranges to equal directed differences, hence only the same unordered pair. Consequently a specified positive block meets exactly k reciprocal blocks in one point, binom(k,2) in two points, and all others in none. Every pair of points lies in exactly one block of each color. For any cardinality j>=3, every subset lies in *at most* one of the two families' blocks, so the ordinary Pascal count splits exactly as

```
binom(n,j) = 2 n binom(k,j) + (# j-subsets lying in neither family).
```

Thus for q=2 the outer Gaussian construction supplies the points 7 and sends the ordinary 35 into 14+21 using actual faces. For q>2, membership in a block does not yet say which pairs are polygon sides.

## Second lift: choose a cyclic order, glue an orientable map

Order D as (d_0,...,d_(k-1)); set s_i=d_(i+1)−d_i. Use the cyclic polygons (a+d_i) and (b−d_i), with both displayed in that index order. Selected sides are ±s_i. The perfect difference property makes them distinct up to sign for k>=3, and every side meets one polygon of each color, with opposite orientations. The dual graph is bipartite, with plus label a adjacent to minus labels a+d_i+d_(i+1). At q=2 it is the actual Heawood/Szilassi dual.

At a vertex the plus corner connects (−,i−1) to (+,i), and the minus corner connects (+,i−1) to (−,i). Following the link advances the index and flips sign. Therefore:

- If k is odd (q even), there is one link of length 2k. The connected oriented surface has (V,E,F)=(n,nk,2n), genus 1+n(q−2)/2.
- If k is even (q odd), the unsplit link has two cycles; that object is **not a surface**. Split each point according to its two link components. Equivalently give a plus corner at index i sheet i mod 2 and a minus corner sheet i+1 mod 2. The connected oriented surface then has (V,E,F)=(2n,nk,2n), genus 1+n(q−3)/2.

Connectivity in the first case follows because the side differences generate all differences of D. In the split case each edge changes sheets, giving the connected bipartite double cover of the unsplit Cayley graph: repeatedly taking any one nonzero step eventually forms an odd closed walk (the group order is odd). Thus the parity distinction is not a face-count artifact. This is a cellular polygon map, not a claimed Euclidean polyhedral embedding. For even q>2, some reciprocal blocks share two nonadjacent vertices, so the face intersections do not meet the stricter polyhedral common-cell condition. The Gaussian row alone does not select the cyclic order.

## A second flat member, with a balanced code

With q=3 and D=(0,1,3,9) the split construction is exactly a 26-square torus. In coordinates, map square-grid vertex (i,j) to ((i+4j+10b) mod 13,b), b=(i+j) mod 2. The replay matches all 26 unit-square faces exactly. Its period lattice is

```
i+4j = 0 mod 13,  i+j = 0 mod 2.
```

The shortest nonzero Manhattan period is (1,3) of length 4 (same lower bound in the translated dual grid). It is nonzero modulo three in the period lattice, so the edge-qutrit CSS code is [[52,2,4]]_3 with dZ=dX=4. The q=2 member instead gives the prior triangular/hexagonal asymmetric distances. The q=4 example gives an actual 21-vertex, 105-edge, 42-pentagon genus-22 map; q=5 gives a 62-vertex, 186-edge, 62-hexagon genus-32 map. Neither is a physical oscillator or a dimensional continuation of space.

## Relation to the broader Pascal program

The prior repository has ordinary/Lucas digit-pattern operators, phinary/Frobenius CSS, and q-Pascal symplectic scale tests. Those encode different structure. For example, Lucas mod 2 makes every entry in row 2^a−1 odd, including row 7, but it does not select any faces. A fractional continuation of binomial coefficients likewise needs a separate incidence definition. The present result instead supplies a rank-three Gaussian count, a two-family refinement of ordinary Pascal, and a cyclic gluing rule. Ordinary Pascal has rigorous appearances of e via (1+1/n)^n, pi via the central-binomial asymptotic, and phi via the ratio of shallow-diagonal Fibonacci sums. These are different operations/limits, not physical constants deduced from the surface or evidence of a unique q-continuation.

Replay: `python singer_pascal.py` (SymPy for finite-field polynomial irreducibility). It checks the Singer parameters, cross intersections, opposite oriented gluing, link circles, connectivity, actual q=2 and q=3 face lists, and explicit q=2,3,4,5,7,8,9,16 examples. The parity and counting proofs are general for prime-power q.
