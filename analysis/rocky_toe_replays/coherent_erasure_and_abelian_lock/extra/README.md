# Cyclic Steiner packings of nontrivial strings, and an exact Császár subdivision law

This extends the binary-power torus winding law and the [series-subdivision comparison](../../autonomous_carriers_and_refined_code/encoding/README.md). Works with one ternary qutrit per edge, vertex X checks and triangle Z checks. The graph alone does not distinguish native faces from triangles carrying nonzero winding; the test uses both.

## Larger binary-power tori

For each of d=3,4,5,6,7,8, the replay builds a cyclic Steiner triple system on the same vertices as the binary-power torus with n=2^(d+1)−1, **with every block a nonzero mod-three winding cycle**. Cyclic Steiner systems and cyclic difference families are standard (see [this design-theory reference](https://arxiv.org/abs/2001.06995)); the additional condition here is avoidance of all homologically trivial triangle blocks.

The finite search chooses translated orbit representatives {0,a,b} with three distinct unsigned distances. Their difference triples must partition 1 through (n−1)/2. When n is divisible by three, the short orbit {0,n/3,2n/3} already covers distance n/3 and is inserted first. Each candidate is filtered by its integral winding using the signed binary step lifts, and the final certificate independently expands **all** translated triples, checking each edge occurs once and the winding is nonzero mod three. This is an exact construction for the enumerated dimensions, not an all-d theorem.

| Dimension | Vertices | Nontrivial triangles partitioning all edges |
|---:|---:|---:|
|3|15|35|
|4|31|155|
|5|63|651|
|6|127|2667|
|7|255|10795|
|8|511|43435|

Give each old edge positive integer length equal to the number of links in its subdivided chain. If the Z distance is at least D, every packed triangle must have length at least D. Summing the disjoint constraints gives total data qutrits at least n(n−1)D/6. For D divisible by 3, uniform edge length D/3 attains it: the old shortest nontrivial string is three edges, and all weighted lengths scale. For other D this is only a lower bound.

## The smaller Császár case has a genuine integer obstruction

For d=2, there is **no** packing of all edges by nonzero-winding triples, even noncyclic: exhaustive disjoint-support search gives at most six of the required seven. Nevertheless each edge in K7 belongs to exactly three of the 21 nontrivial triangles, so averaging their length constraints gives n_subdivided ≥ 7D. The exact optimum for every D≥3 is

    7D     if D = 0 mod 3,
    7D+2   if D = 1 mod 3,
    7D+1   if D = 2 mod 3.

Proof: let A be the square incidence matrix of 21 nontrivial triangles versus 21 edges. In sorted order det A=−576. Hence A l=D·1+s implies l=(D/3)·1+A^-1 s. The nonnegative integer slack s sums to three times the excess above 7D. At zero excess, only divisible-by-three D can give integer lengths. At excess one, enumerate every slack of sum 3 exactly using the denominator 18 of A^-1: no integer vector for D=1 mod 3; seven for D=2 mod 3. At D=4, nine edge-length increments of one hit all 21 nontrivial triangles, and longer simple circuits have length at least four automatically. At D=5 the first of the seven integer vectors uses 15 increments of one; the verifier checks every nontrivial simple four-cycle has length at least six. Translation by an additional integer q on **all** edge lengths now raises every cycle by q times its old length, at least 3q. The uniform D=3 base and these two designs attain all bounds.

For completeness, the weighted nontrivial-simple-cycle minimum equals the CSS Z distance: a closed mod-three flow supported on any subgraph is a linear combination of simple circuits of that subgraph, so if the flow is nontrivial at least one supported circuit is too. The X distance is unchanged by series subdivision: a fine cochain projects by summing along every old chain, and every old coefficient can be carried by one chosen link of its chain, preserving the Z face equations and the cohomology class. Thus the d=2 optimizers still encode two qutrits and have dX=6; this is a fixed architecture optimum, not a global stabilizer-code bound.

Replay: `python cyclic_packing.py` (Python 3 and SymPy, exact arithmetic). The archived output includes the explicit orbit representatives, Császár packing and target-4/5 length witnesses.
