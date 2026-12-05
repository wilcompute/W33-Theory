# Rank-eight Pascal conjugate-support certificate

Qutrits label the 200,787 four-dimensional binary subspaces of V = F2^8.
The two CSS maps sum over incident three- and five-dimensional subspaces,
respectively, over F3. Their checks commute because the interval from a
3-space to an incident 5-space contains exactly three 4-spaces.

## Inclusion-minimal conjugate access: 512 sites

Write V as two four-dimensional coordinate registers and take
Q(a,b) = a dot b over F2. Enumerate all 270 maximal totally singular
subspaces U. Assign each coefficient (-1)^dim(U ∩ E) where E is the
first coordinate register. This is the signed hyperbolic-quadric cycle
construction; see [Tessler–Tzalik](https://arxiv.org/html/2608.07683v1),
Conjecture 1.3 and its attribution to James. A singular 3-space meets
two maximal generators of opposite sign, so the lower checks vanish.
Each generator is its own polar for Q's alternating form, giving the
upper condition by polarity. The replay checks both maps directly.

Transport this cycle by the two ordered involutions
T(94,6), T(144,7), with T(a,b)x = x + a bitdot(b,x), and integers
encoding binary coordinates in least-significant-bit order. Incidence
equivariance preserves both cycle conditions. The two supports have
14 common subspaces, whose coefficients all agree. Subtraction gives
a signed chain w on exactly 512 nonzero coordinates. Set the X exponent
vector to w and the Z exponent vector to 2w. Their F3 dot product is
2·512 = 1 mod 3. Nonzero pairing rules out either being a stabilizer
and witnesses a conjugate logical pair.

Exact independent ranks of the two incidence matrices restricted to this
512-site region are both 511, so each kernel is one dimensional. Every
proper subset is correctable: a kernel vector there would extend to a
nonzero kernel vector on the full region missing a coordinate, contrary
to both kernels being spanned by the full-support w. The contact graph
on the 512 sites is connected. Replay: `python polar_pair.py`; the
optional integer argument runs the exploratory transvection search.

Absolute cardinality optimality is open. A rigorous lower bound is 41:
Theorem 1.1 of the cited paper gives minimum nonzero 4-cycle weight 31.
If support size is 31+δ, Lemma 2.8 of the same paper bounds the
number of nonneighbors of each support coordinate by floor(7δ/4):
every nonneighbor costs at least 7−3=4 units of defect. Two nonneighbors
U,V would thus share at least 31+δ−2 floor(7δ/4) neighbors in the support
(by inclusion-exclusion on their neighbor sets inside the remaining sites).
In the ambient Grassmann graph they have at most nine common neighbors:
if their intersection dimension is below two there are none, and if it
is two then a common neighbor must be the span of a hyperplane of each
through their intersection, giving 3·3 choices. For δ=0,…,9 the lower
bound is at least ten. The support must therefore be a clique.
A Grassmann clique lies in a
single 5-space or shares a common 3-space. To see this, fix A,B in the
clique, put I=A∩B and M=A+B; each common neighbor either contains I or
lies in M (sum its two distinct intersections with A and B). A member
containing I outside M cannot be adjacent to one inside M not containing
I, so one type must hold universally. The star type cannot support a
cycle: a hyperplane in one member distinct from I is in no other
member. For the top type, a cycle in its 5-space must use all 31 hyperplanes
by minimum cycle girth; every relevant lower check then forces the
three weights on its incident hyperplanes to agree over F3, and any
two hyperplanes share such a check. This chain is a boundary. Duality gives the same lower
bound for Z. Thus the certified interval for the global smallest
conjugate region is [41, 512], not an exact minimum.

### Stronger lower bound using the two-ball erasure theorem

The packet's two-ball erasure theorem sharpens the lower endpoint to
45. For a cycle of size s = 31+δ with δ ≤ 13, choose two distinct
uniform centers from its support. The preceding defect bound gives at
most D = floor(7δ/4) missed centers at each site. The expected number
outside both balls is at most D(D−1)/(s−1) < 11 (checked for each
δ=0,…,13). Some pair has e ≤ 10 exterior support coordinates.

For an exterior 4-space W, a lower hyperplane H of W can see the ball
of a center U only if dim(H ∩ U) ≥ 2: any member of that ball has at
most one dimension outside H when it contains H, so its intersection
of dimension ≥3 with U requires at least two in H. Since W is exterior,
it meets U in dimension ≤2. Thus at most three of its 15 hyperplanes
see this ball (the three that can contain its two-dimensional
intersection with U). Each other exterior site covers at most one
hyperplane. If e ≤ 9, W has an uncovered check; a nonzero coefficient
cannot satisfy it.

If e = 10, all the bounds must be saturated at every exterior W:
six checks from the two centers and a distinct check shared with each
of the other nine exteriors, with no overlaps. Thus the ten exterior
sites are a clique, and cannot be a star since their nine exterior
neighbors give different intersections. They lie in a common 5-space
M. For either center U, every exterior W has dim(W ∩ U)=2. Hence
dim(M ∩ U) is two or three (less is insufficient, more forces a
3-dimensional intersection with all W). In the first case all ten
W share the same 2-space, but M has only seven hyperplanes through
it. In the second, the 3-space M ∩ U has only seven hyperplanes, so
two of the ten W yield the same 2-space. Their shared check would
then be counted both as exterior and center-contaminated, violating
saturation. In fact it does see the ball: any hyperplane H with
dim(H ∩ U)=2 extends to H+<u> for any u in U∖H, giving a 4-space
meeting U in dimension three.

Therefore there are no exterior sites. A logical cycle supported in
these two balls is excluded by the packet's erasure theorem. Polarity
gives the other sector. This gives [45, 512] using that theorem before the refinement below,
or [41, 512] independently of that theorem.

### Rank-eight refinement: lower endpoint 46

For δ≤14, the same expectation is at most 24·23/44 < 13, so e≤12.
The previous argument handles e≤10. If e is 11 or 12, each exterior W
must meet both centers in dimension two: if one center contributes no
contaminated row, at most 3+11<15 rows are covered. Each exterior needs
at least nine distinct neighboring exterior sites because the centers
cover at most six checks.

Suppose some exterior A,B were not neighbors. Their exterior common
neighbor count t would satisfy t≥20−e by inclusion-exclusion. Nonzero t
forces dim(A∩B)=2. The nine ambient common neighbors form a 3×3 rook
graph: they are specified by one hyperplane from each A and B through
A∩B, and adjacency means the choices agree in one coordinate. Thus
any of the t common sites has at most four neighbors among the other
common sites, two more at A and B, and e−2−t elsewhere. Its degree
would be at most e+4−t≤8, contradicting the minimum of nine.

The exteriors therefore form a clique in a 5-space M (a star shares
only one exterior row per site). The two centers must each intersect
M in dimension three, since dimension two allows only seven exterior
sites. Up to GL(5,2), the two resulting 3-spaces A and B meet in
dimension d=1,2,3. Exterior hyperplanes of M are exactly the candidates
whose normals restrict nontrivially to each of A and B. A lower check
in M is uncontaminated iff its two-dimensional annihilator restricts
injectively to each. In those rows the outside support alone must
cancel, since no check sees either ball. The finite certificate
`python exterior_search.py` gives candidate count and exact rank
(25,24), (26,25), (28,27) for d=1,2,3. Each uncontaminated row meets
three candidate hyperplanes, so the all-ones vector spans the sole
kernel. A nonzero exterior support would have to use all candidates,
contrary to e≤12. This sharpens the global bracket to [46,512] using
the packet's two-ball theorem. No claim of exact global optimum.

## Suspension control: 480 sites with no internal conjugate pair

Take a bidegree cycle c on 3-spaces of U=F2^6. Add two new binary
directions p and q. Each 3-space A lifts to eight 4-spaces in each
side U+<p> and U+<q>, namely A+<p+x> for x in U/A, and likewise for q.
Put +c(A) on one side and -c(A) on the other. For lower checks inside
U the two sides cancel. Outside U, the lift over each 3-space containing
the check's two-dimensional intersection with U is unique, so the
original lower check cancels. For upper checks with one-dimensional
projection onto the two new coordinates, the side, if active, contributes
twice the original upper check on its 4-dimensional intersection with U.
For two-dimensional projection the two contributions cancel individually
over the same 3-space in U. Thus this map preserves both kernels and
multiplies the ambient dot product by 16 ≡ 1 mod 3.

Suspending the 30-generator signed rank-six quadric gives a 480-site
support with rank 479 in both restrictions. A distinct lifted rank-six
cycle pairs nontrivially with it, certifying logical X and Z directions.
But the weight 480 is zero modulo three: those two supported directions
commute and no conjugate pair fits in this region. This gives a concrete
warning that detecting logical operators in both sectors is not the same
as locating a controllable qutrit. Replay: `python suspend.py`.
