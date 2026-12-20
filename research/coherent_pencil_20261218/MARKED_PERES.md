# From marked tetracode extensions to Peres measurements

20 December 2026. Reproduce with Python and NumPy, without -O.
Run python marked_peres.py > marked_peres.json in a UTF-8 shell, then python reye_intersections.py.
The JSON supplies all 80 row-reduced generators, the correspondence with projective coordinates, ray order, bases and a nine-basis witness. All geometric tests and the conversion certificate use integers.

## Inputs and limits

Take T={(a,a+b,a-b,b)} from [the eta construction](ETA_AND_THE_TWELVE.md).
Use four marked triples and put (t_i,-t_i,0) on triple i. Adjoin the all-ones vector to obtain a ternary isotropic space S of dimension three. These are choices. In particular the tensor product of twelve qutrits used below differs from the original twelve-dimensional single-particle space. The antisymmetric slots are motivated by the odd qutrit factor and are not forced by it. The all-ones choice makes the vector of ones divided by sqrt(3) characteristic in the Construction A lattice: sum x_i and sum x_i^2 agree modulo two and both are divisible by three for integral lifts x.

Compare [the earlier Niemeier calculation](../../analysis/w33_rank24_glue_bifurcation_core.py) and [the tomotope calculation](../../analysis/w33_reye_tomotope_24cell_common_spine.py). The first compares rank-24 glues. Here it is the geometry of the entire family of extensions that matters.

## A symmetry test with two outcomes

Enumerate all self-dual ternary codes containing S by adjoining isotropic lines in successive orthogonal quotients. Zeroing the pivot slots gives unique coset representatives, and reducing rows removes duplicates. The split six-dimensional quotient has 2(3+1)(9+1)=80 maximal isotropic subspaces. Exactly 56 completions have eight words of weight three and 24 have minimum weight six (extended ternary Golay type). The signed sum of full-support words, multiplying entries as ±1, is respectively 0 and 24. For the known Golay CFT and its elliptic genus see [Kawabata and Yahagi, section 4](https://arxiv.org/abs/2308.12592). The signed count alone does not construct a field theory.

Lift each signed permutation preserving T by permuting triples and swapping the first two slots on minus signs. This order-48 group has exactly two fixed completions. Both take the form

    (x_i+t_i, x_i-t_i, y_i) for x in F3^4 and t in T.

* y=x gives the weight-three branch.
* y=-x-(sum x_i)1 gives the unique fixed Golay branch.

The second map fixes the constant direction and negates its orthogonal complement. Its square is identity. This is also a four-qutrit Clifford permutation on the third slots, since invertible linear relabeling conjugates shifts and phases to shifts and phases. It exchanges the two fixed states. They intersect in S, giving overlap 1/27. In fact the central swap splits any invariant completion into the minus space T and a maximal null space for -x.x+y.y on the plus side. The constants split off and the sum-zero module is simple under S4 (subtract a transposed vector to get a difference, then permute). Its commuting endomorphisms are scalars by the transposition minus lines. Thus the remaining invariant null space must be the graph of either sign on this module.

Golay orbit sizes are 1,3,6,6,8. Testing all 81 block rotations on each Golay completion gives 24 identity pairs and 24 nonidentity pairs, all the latter moving exactly three blocks. No choice of orientations allows a simultaneous nontrivial three-cycle on every block within one such code.

## Recovering orthogonality from intersections

For completions C,D put d=6-dim(C intersect D). Connect d=1 pairs. Splitting by parity of d from a base code yields 40 points and 40 planes. The certificate matches all 1600 cross pairs to dot-product incidence in PG(3,3). Golay points have norm 2 and Golay plane normals norm 1 modulo three in this marking. Each set of 12 opposite Golay tests separates all 40 objects. No identification with symplectic point-line incidence is needed.

Inside the induced 24-vertex graph, declare two different vertices orthogonal if adjacent or if they have exactly two common neighbors. The verifier finds a bijection with the real directions

    e_i ± e_j,   e_i,   (1,±1,±1,±1)

and checks the whole zero pattern. On either side, triples with three common opposite neighbors are exactly the 16 coplanar triples of rays. Each ray occurs four times. This recovers the two Reye configurations, including the incidence structure previously used for the tomotope medial layer. No identification of the full flag action follows.

There are 24 orthogonal bases. Binary elimination on their ray indicators gives 16,240,240,16 odd dependencies of sizes 9,11,13,15. An assignment with one selected ray per basis would count an odd total in any such dependency, but each ray occurs evenly. These are known properties of the target [Peres system](https://arxiv.org/abs/1103.6058) and [Reye pair](https://users.wpi.edu/~paravind/Publications/REYE.pdf). The construction here starts with code intersections.

## Operational result: optimal heralded conversion

Given one unknown uniform superposition over a Golay completion, with the 24 labels equally likely, require the corresponding normalized real Peres ray r_i exactly on success. Allow arbitrary quantum operations and discarded systems. The maximum average success probability is **8/27**, also achieved equally on every input. The input Gram matrix G_ij=3^(-d) has no orthogonal pairs. The graph alone cannot be interpreted as direct measurement of these states.

For a successful dilation write the subnormalized output as r_i tensor e_i, allowing e_i to carry arbitrary label information. Its Gram matrix H satisfies 0 <= H <= G, and vanishes on orthogonal pairs. Conversely this inequality suffices: the map on the input span is well-defined and contractive by the Gram inequality, and can be completed by a failure branch.

Let A be the induced adjacency, J_cross the indicator of opposite sides, and F the indicator of the six disjoint four-ray frames (diagonal included, same side with two common neighbors off diagonal). Set

    P=(4I-F+J_cross-2A)/8.

Direct integer checks give a rank-nine orthogonal projector with GP=(8/27)P. The difference of side indicators is null for G by the equal row sums on either side. Hence it is null for H too. The two side sums of success vectors coincide, so the total cross sum of H is twice their common squared norm. On the allowed off-diagonal entries P is zero within sides and 1/8 across. Therefore

    (3/8) tr H <= tr(PH) <= tr(PG) = 9(8/27).

Dividing the resulting trace bound by 24 gives 8/27. This argument allows unequal probabilities.

For attainment choose orthogonal environments for the two sides. On each side let the unit environment Gram be (3I-R)/2 where R is that side's normalized ray Gram. The three orthonormal frames imply R^2=3R, hence this is positive. Taking products with the ray Gram gives diagonal one and -1/8 between different frames on the same side. Scale by 8/27. Then 27H=8I-(J_same-F). The integer matrix M=27(G-H) satisfies M(M-12I)(M-32I)(M-120I)=0 and is symmetric, proving positivity. The script uses scaled variables G, P and H for 27G, 8P and 27H respectively.

This gives a finite-dimensional transformation theorem. It assumes access to the code states and an unrestricted instrument. It supplies neither a local preparation Hamiltonian nor evidence that the universe realizes this selection rule.
