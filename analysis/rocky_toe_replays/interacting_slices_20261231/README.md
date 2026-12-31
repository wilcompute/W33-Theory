# Three families, interacting slices and a constraint test

Run `python verify.py` from here with NumPy, SciPy and SymPy. This writes [results.json](results.json). Also run `python audit13173.py` in the repository. It reuses the construction prefix of [Pass 13173](../../toe_pass13173_matter.py) at 511982ccc without running its file writes. The source delimiter is version dependent. These are separate mathematical tests. No microscopic evolution generating all of them is assumed.

## What the maximum-count search missed

[Pass 13173](../../PASS13173_FAMILIES.md) takes the best total over relative phases and then classifies the winning triples in [mix](../../toe_pass13173_mix.py). Maximizing the number involving all three kinds gives a different answer. In the actual arrays M[4], M[5], M[6], solve x + exp(a pi i/3)y + exp(b pi i/3)z = 0. Identify kind by the missing plane. At tolerance 1e-7 the full table compresses to

| (a,b) | total per choice | all three kinds per choice |
|---|---:|---:|
| (0,0), (2,4), (4,2) |45|0|
| (0,2), (0,4), (2,0), (2,2), (4,0), (4,4) |27|27|
| any odd entry |0|0|

Each of the six choices realizes a different permutation of the three kinds. Each copy retains 27 within-family XYZ meetings under every common rephasing of that copy. Thus the original zero holds for the maximizing convention. The stronger phase-independent exclusion fails.

Here is a transparent model independently reproducing the pattern up to labels. Write t_a for the three unit-coordinate vectors with their mean subtracted in a plane. With w a primitive cube root, kind p in family k has components w^(pk)t_a in plane p and -w^((p+1)k)t_b in plane p+1, indices cyclic. The three kinds are X,Y,Z. Give each family phase w^f, fixing f_0=0. In an XYZ meeting of families i,j,k, matching the trines in the three planes gives 27 index choices and requires modulo three

    f_i = f_k
    f_i + i = f_j + j
    f_j + 2j = f_k + 2k

Consequently i+j+k=0. Equal labels always work. For distinct labels there is exactly one relative phase assignment per permutation. A fixed assignment allows at most one extra matrix entry besides the diagonal. If shared by two species, a common spectator family remains and three-family CP violation is excluded.

### An explicit dynamical choice with a falsifiable difference

Suppose a relative phase is sampled locally at each vertex and the effective *amplitude* is proportional to the uniform average of the meeting indicator. This is an additional interaction postulate. Across nine assignments the diagonal has weight 9, every distinct-family permutation weight 1. Simply allowing any meeting once gives 1 to both. For a third-kind source h the resulting matrix up to scale is

    Y(h) = [[r h0, h2, h1], [h2, r h1, h0], [h1, h0, r h2]].

For r=1 all Y Y† are circulant and commute for arbitrary h. For r=9, take h=(1,2,3) and g=(1,i,2). The exact determinant of [Y(h)Y(h)†, Y(g)Y(g)†] is -1788672061440 i. This is a CP-capable texture under the usual three-family Dirac assumptions. The phase in g is supplied. Neither the alignment, the relative amplitudes, the gauge-invariant interaction nor observed masses are derived. In particular averaging probabilities or adding complex amplitudes with phases can give different laws. A phase that is purely gauge cannot simply be counted as a new physical state. See [Jarlskog](https://doi.org/10.1103/PhysRevLett.55.1039).

### How much space do the 81 rays occupy?

The actual Gram matrices raised entrywise to powers 1 through 6 have ranks 6,21,44,66,78,81, also found in the trine model. A single family of normalized rays has frame operator 4.5 I in that model. Uniform family ensembles look identical to a single-copy linear measurement.

There is an exact sixth-power threshold in the trine model. Fix a pair of planes. After removing overall phases the rays are (t_a,-w^k t_b). At degree six project onto bidegrees (4,2), (3,3), (2,4). Each isolates that pair and a different Fourier component in k. Powers of the three distinct projective trines are independent from degree two on by quadratic interpolation. Thus all 27 coefficients per pair are recoverable. At degree five isolate the Fourier component with second degree 1 or 4. A uniform sum over a,b vanishes in both blocks since one factor has degree one. This gives a dependence per pair. Independence at lower degree would imply independence at five by contraction with a generic linear form. Linear independence permits unambiguous discrimination with failures, not perfect orthogonality. A separate abstract space with a basis indexed by rays need not use tensor powers.

## Time and volume from a connected schedule

[Earlier entropy model](../entropy_constraint_20261231/README.md) and [parallel response](../physical_exchange_and_response_20261231/README.md) motivate testing a different schedule on a fixed seed. Insert x in one tetrahedron of the Csaszar product. For each round do A (1 to 4) in every tetrahedron incident to x, then B (2 to 3) across every old face containing x. Each B consumes its own two children. Reversing either stage preserves the mesh. A missing fifth color labels each center. Neighboring missing colors initially differ. A new link triangle has one old vertex and two adjacent centers. Across a center pair the opposite old endpoints have different colors. Across a vertex-center edge the opposite centers have the two other vertex colors of the parent triangle. This proves the local invariant inductively. The K7 seed has no global five-coloring. The round marker and schedule are supplied, and B/A=3/2 differs from the prior excursion rule.

With g complete rounds the link has 4 times 3^g triangles. Vertices V=22+2(3^g-1), tetrahedra T=129+9(3^g-1), total ticks N=1+5(3^g-1) including insertion. More generally N=change in T minus twice the change in V from the original seed for any all-forward history, by the move increments. Thus here T=129+9(N-1)/5 at round boundaries. Parallel depth is different. These are cell counts. Inferring physical volume requires an additional metric or volume per cell.

The link follows [Kobbelt's sqrt(3) connectivity](https://graphics.stanford.edu/courses/cs468-01-winter/papers/k-sr3s-00.pdf). Two rounds trisect edges and replace each triangle by nine, checked combinatorially. At generation 2j choose an n by n rhombus grid inside one original triangle with 3^j >= 2n. At round 2j+2h+1 group the fresh centers over each rhombus, h=0,...,n-1. Each bag contains 2 times 9^h vertices, connected by dual adjacency via B. Neighboring tiles touch. A center persists as a vertex in its tile after two rounds and hence touches a fresh center of the next bag. Bags are disjoint by birth and tile. Old graph edges persist. Contract and delete extras for an arbitrary cubic grid minor, excluding bounded treewidth. The explicit n=3 test checks all 54 contacts.

### Why the waves still fail

Extend even tetrahedral permutations to new centers. The difference of the Klein-four and alternating-group averages annihilates the boundary, hub and exterior. Exterior coupling passes only through the boundary, so the projector commutes with adjacency and the combinatorial Laplacian. For g>=1 its rank is 3^(g-1)-1. On the link there are 2 times 3^g+2 sites, a half turn fixes no vertex (edge midpoints absent), a third turn fixes two (corner and opposite center). Subtract the two Burnside counts.

Every interior site touches x. On the projected sector each spoke contributes its site norm squared. With unit edge stiffness and unit site mass the full Laplacian is at least I plus the contemporary link Laplacian there. The lowest eigenvalues at g=7 are 1.174042 full and 0.036049 link alone. The link value times 3^g reaches 78.84. The numerical trend is compatible with surface propagation. The full protected sector cannot have gapless waves under these couplings. Graph minors alone cannot supply a physical light cone.

## A nonlinear gravity discriminator

On a closed slice consider scalar constraint density sqrt(g) times

    Q(p) + 2 alpha p:C + beta C:C - R
    Q(p) = p:p - tr(p)^2/2,  p = pi/sqrt(g).

Here C is spatial Cotton-York, symmetric, traceless and divergence free. Its densitized form is the metric derivative of gravitational Chern-Simons up to normalization. Thus locally in field space the shift p'=p+alpha C is canonical and preserves the momentum constraint. Completing the square leaves ADM plus delta C:C with delta=beta-alpha^2. The canonical statement concerns classical bulk equations, with no boundary or global quantum claim.

**A necessary and sufficient condition for ordinary vacuum closure in this ansatz is delta=0.** Sufficiency follows from the shift. For necessity take a torus with x period 2 pi and transverse unit periods. Use metric diag(1,exp(2u),exp(-2u)), u=e cos x. Then R=-2u'^2 and the only independent nonzero orthonormal Cotton entry up to orientation is C_yz=-(u'''-2u'^3). Set mixed p' equal to diag(a,b+s/2,b-s/2) with

    a=1+s u
    b=(a^2/2+s^2/2-R+delta C:C)/(2a).

For small e both constraints vanish exactly by substitution and a'=s u'. The ADM bracket vanishes there and potentials commute. Under kinetic lapse M the change in u is s M/2. To first order in e, varying the Cotton energy requires only the flat linearized Cotton on this change, since the background Cotton is O(e) and transverse conformal and longitudinal variations have zero linearized Cotton at flat space. Thus the residual bracket for lapses 1 and cos x is

    delta integral 4 u''' (s cos x / 2)''' dx + O(e^2)
    = 2 pi delta s e + O(e^2)

up to overall bracket sign. This is nonzero on the constraint surface for small nonzero e, s and delta. The numerical check differentiates the nonlinear energy independently along the kinetic flow. For delta=.6, s=.7, e=.001 it gives about .002639. The same residual coefficient controls the normalized helicity k^6 correction. Closure eliminates that correction here. Extra fields, momentum derivatives, other potentials and a preferred foliation require separate tests. This does not derive ADM dynamics from exchanges.

### Keeping a physical clock instead

For a fixed unit lapse with kinetic term Kij Kij - lambda K^2 and potential R - mu C:C, eliminating scalar shift gives kinetic coefficient 2(3 lambda-1)/(lambda-1) and speed squared (1-lambda)/(3 lambda-1). The ordinary propagating scalar is a ghost or gradient unstable. At lambda=1 shift enforces zero scalar velocity for nonzero wave number, and 1/3 is degenerate. Cotton does not fix this scalar. A free lapse with +eta |grad log N|^2 in the Lagrangian gives speed squared (lambda-1)(2/eta-1)/(3 lambda-1). For lambda>1 and 0<eta<2 the quadratic scalar is healthy and matches unit speed at eta=(lambda-1)/(2 lambda-1). A positive spatial cost subtracted in the action has the wrong sign, including a naive symmetrized Poisson divergence of neighboring rates. See [Horava](https://arxiv.org/abs/0901.3775) and [Blas, Pujolas and Sibiryakov](https://arxiv.org/abs/0909.3525) for context. No nonlinear stability inference follows.

## Internal symmetry and normalization checks

Using the ten clock reflections and the [cubic construction](../../PASS12655_E6_SIGNS_UNIQUE_TITS_GROUP_KCOPY_GRASSL.md), solve the 45 triad signs (binary rank 24), then lift each permutation to preserve that cubic with positive fixed spectators (rank 26 per gate). The tested lifts commute on incident edges. Their squares distinguish all 27 weights by diagonal signatures of minimum distance three. Any commuting matrix is diagonal and transitivity forces a scalar. Unsigned permutations have three pair orbits and admit I + all-ones/27 with squared speeds 1 and 4. The lazy channel in matter.py contracts traceless Hilbert-Schmidt norm by at most 0.000534 after 100 steps. This is conditional on that averaging law and one multiplet. Identical copies can retain an arbitrary family matrix.

For H=A^i p_i with constant matrices and symmetrized lapse H_N, the first-order coefficient in i[H_N,H_M] is (N d_i M - M d_i N){A^i,A^j}/2. For traceless two-spin matrices commuting with the signed internal action it is the Gram cometric of the Pauli coefficients times identity. A spin rotation term survives. The plane-wave check includes that term. Disjoint swaps alone impose no common speed. This still needs a microscopic overlap law and a dynamical metric.

Finally the [older excursion ensemble](../entropy_constraint_20261231/README.md) has a normalization ambiguity. After flat subtraction a tick price mu adds mu times curvature coordinate d to the entropy density. The second zero reaches the endpoint at mu=0.14015442 and is absent at log(2)/2. The inferred G/(a tau) changes from .05421 to .04713. Normalizing with a prior whose equilibrium is flat instead gives minus relative entropy per cell with zero linear term there. A measured or derived ensemble is essential before interpreting the slope as Newton's constant.
