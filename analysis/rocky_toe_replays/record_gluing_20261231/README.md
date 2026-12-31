# What one exchange can force

Research replay following [exchange volume](../exchange_volume_20261231/README.md) and the parallel [Klein arithmetic and exchange](../klein_arithmetic_and_exchange_20261231/README.md) commit 3e109cf80. Run **python verify.py** here with Python 3.11+, NumPy, SciPy and SymPy. Nine checks write [results.json](results.json). The scripts import Mesh and c from the preceding exchange-volume packet.

**Main result.** A three-qubit label on a completed five-vertex graph fixes the labels of a neighboring completion through their common tetrahedron. Under a specified local growth policy this gives an eleven-state process with exactly half a bit of branching capacity per forward exchange. The capacity-maximizing ensemble has nonzero curvature drift. It cannot explain the prior curvature feedback on its own. The tensor calculation below gives a local constraint on a separate periodic lattice, not a derivation of that constraint by this growth process.

## 1. From W(3,3) to the local quantum labels

[incidence.py](incidence.py) enumerates the 40 projective points of the standard alternating form on F3^4, their 40 isotropic lines and all pairs of disjoint-line pentads covering the same 20 points. The five lines of each family miss exactly one line of the other family. Index by this missing matching. Their twenty intersections x_ij, i different from j, are directed edges of K5. Each x_ij and x_ji are collinear. Their joining lines make a ten-line spread. There are 432 ordered pairs and 36 such spreads, each with six unordered pairs. This is consistent with earlier BT843 through BT846, including BT845's corrected chiral count.

For two different folded edges count collinear pairs across their two orientations. All 432 cases give two if incident and zero if disjoint. Use disjointness as the binary commutator. The ten observables can be named

    01 XII    02 IXI    03 IIX    04 XXX
    12 IIZ    13 IZI    14 XZZ
    23 ZII    24 ZXZ    34 ZZX

Every vertex star commutes, four products are +I and one is -I. Hence no simultaneous assignment of classical signs can reproduce the five products. This is the familiar Mermin pentagram. We use unsigned Pauli labels for growth, not an assumption of simultaneous measurement. A shared K4 has three disjoint opposite pairs, its six labels form a symplectic basis, and each edge to the missing vertex is the binary sum of the other three labels at its old endpoint. Thus the extension is unique modulo phase. Even subsets of the four K4 vertices are F2^3. The six edges plus the full subset are its seven nonzero points. Fano lines are the four triangles and three opposite pairs with the full subset.

### Independent exceptional-root reconstruction

[lift.py](lift.py) constructs a symplectic basis in even subsets of eight coordinates modulo complements. A two-subset gives a coordinate difference and a four-subset a balanced half-sign root in the sum-zero E7 system. For this frame the ten chosen signs have Gram matrix 2I plus Petersen adjacency. The explicit doubled integer roots and all 36 spread labels appear in results.json. The half-sum of the four roots in any star is the SAME root h. Reflection closure gives 72 roots. They span rank six by the Petersen spectrum, are irreducible by connectedness, and simply laced, hence E6.

Independently match the graph of spreads meeting in one line to the graph of root pairs with absolute inner product one by exact backtracking. At each spread, group the 20 neighbors by their one common line. Orient the neighboring roots to have positive product with the central root H. Each group is a complementary pair r,H-r. Choose one per pair modulo simultaneous reversal, giving 512 choices. Keep precisely the Gram matrices with row sum five (diagonal two and three unit neighbors). At all 36 centers these reproduce exactly the same six labeled Petersen edge sets as folding the two pentads, across 18,432 tests. The coordinate identification is not unique. No exceptional gauge dynamics follows.

[flags.py](flags.py) uses the twelve-point generators in [Pass 1376](../../w33_pass1376_tomotope_published_generators.g). Each permutation acts on three blocks by permuting blocks and translating each two-bit offset, with translations summing to zero. Each of three nonzero binary functionals gives an action on four even triples. All three maps are onto S4 with distinct four-element kernels and induce the same S3 action on opposite pairs. This is a local match to the K4, not an action transitively exchanging all five vertices (five does not divide 96), nor an identification with the 192-flag monodromy.

## 2. A scheduler from records, with its remaining choices explicit

[auto.py](auto.py) starts on the previous Csaszar torus times circle. Only the active patch is labeled. Its seed graph contains K7 so a global five-coloring is impossible there. Give a marked tetrahedron four distinct colors, and initially give each opposite outside vertex the color of the vertex it faces. The initial condition colors eight vertices. The active faces have consistent labels. Untouched seed edges outside the patch remain uncommitted.

Insert a vertex X of the missing fifth color (one A exchange). Across face j a B exchange also makes a K5. It shares X and that face with A. The outside vertex must have the same color as the old j by unique extension on this K4. Otherwise some previously labeled face-to-outside edges disagree. A retained child replaces one slot i by X. Execute all compatible flips except i, requiring at least two. This last quorum preserves the prior four-distinct-opposites invariant for indefinite growth. It is a policy choice. No curvature counter, global tick or prewritten word selects the flips. No data qubit has to be measured. The labels themselves and the choice to extend a marked cell are inputs.

Write a blocked slot when its opposite has the missing color instead of the slot's color. Taking i exchanges that slot's color with the missing color. Flipped slots stay enabled. A skipped blocked face now sees the removed vertex, which has the new missing color. Slot i toggles. All reachable states are subsets of size zero, one or two of four slots. The move enumeration and actual meshes check the same rule.

| Blocked before | Choices | Blocked after | Elementary exchanges per step |
|---|---:|---:|---:|
| 0 | 4 | 1 | 4 |
| 1 | 1 | 0 | 4 |
| 1 | 3 | 2 | 3 |
| 2 | 2 | 1 | 3 |

When more than one slot is eligible, the dynamics is still branching. At the symmetric seed a deterministic equivariant marked choice is impossible since the symmetry permutes all four slots transitively. The simulator compares age and uniform policies. The quantum comparison keeps all choices.

### An exact entropy bound and a price for flatness

After the initial step each two-step excursion starts and ends with one blocked slot. There are four distinct eight-exchange paths and six distinct six-exchange paths, independent of the starting slot. Thus

    4 * 2^(-8/2) + 6 * 2^(-6/2) = 1.

The history generating function per complete excursion sequence is 1/(1-6z^6-4z^8). Equivalently the ten paths form a complete prefix code with six three-bit words and four four-bit words. Uniform local choice gives probability 1/8 to each short path and 1/16 to each long one. For any marked history from the seed, self-information in bits equals (N + indicator of ending with two blocked slots)/2. This is capacity for ordered paths with the flip ordering within each block fixed. Distinct paths can share endpoint geometry. It does not equal stored thermodynamic entropy or the previous edge-mask capacity.

For any distribution on the next ten paths, relative entropy to those probabilities equals half the expected tick cost minus Shannon entropy. This proves optimality even conditionally on the past. For long-path fraction r, maximum bits per tick equal

    [H2(r) + 2r + (1-r) log2(6)] / (6+2r).

[pressure.py](pressure.py) gives optimum r=1/4. Each pair creates 10 or 12 tetrahedra. Hence the asymptotic volume in tetrahedra per tick is (5+r)/(3+r), or 21/13 at optimum. With the preceding angular deficit convention c=3-6 acos(1/3)/pi, signed deficit per tick tends to 21c/13-1 = 0.04845034. Zero drift instead requires r=2c/(1-c)-3 = 0.69866629, allowing at most 0.41355232 bits per tick. This is an asymptotic condition. Bounded cumulative deficit requires additional correlations. Independent fluctuations at the balancing fraction need not stay bounded.

### Reversal and the arrow

[arrow.py](arrow.py) works on the rooted tree of marked paths. The operator S sends a path to its equally weighted children with amplitude one over square root of branching. Different parents have disjoint children. Thus S is an isometry and H=S+S* is a bounded Hermitian forward and inverse update on the infinite tree. In the span of S^d applied to the seed this is the unit-hopping half-line. At odd depth 2b+1 the expected ticks are 4+6.5b. At even positive depth 2b they are 6.5b+0.75. The state with two blocked slots occurs with probability 3/4 at even positive depths. The script cross-checks the depth-32 mean by exact multiplicity counting over 16 quadrillion marked paths. This is not a simulation storing those paths separately.

At the dimensionless walk parameter 64 the 384-level calculation gives mean depth 107.65, mean 350.62 net ticks and 175.50 bits of conditional path entropy given depth. Inverse evolution returns to the seed within 6e-13 in the workspace run. The global state remains pure. A low-depth boundary condition and the orthogonal history register are essential. The walk parameter is external and no irreversible law follows. The reverse move requires the retained history. Unnormalized equal hopping on each branch would be a different Hamiltonian.

## 3. Geometry and actual propagation

[transport.py](transport.py) finds the first nonzero support of a nearest-neighbor positive transfer between diameter endpoints, then solves the unit-conductance graph Laplacian for effective resistance and the corresponding simple-walk commute time. These are operationally different distances. The results at 800 insertions are

| Policy | Earliest hop | Resistance | Commute steps |
|---|---:|---:|---:|
| Oldest eligible | 82 | 5.561 | 55,032 |
| Youngest eligible | 2 | 0.0841 | 967 |
| Uniform, seed 0 | 29 | 1.768 | 18,122 |

**Single-front obstruction.** Every future exchange only touches the four active vertices, their four outside opposites and the one fresh vertex. The next eight come from those nine. Once a vertex leaves this set it can never return. There is a path decomposition with a first bag of the 21 seed vertices, then bags of at most nine vertices. All old edges persist. Thus a separator of bounded size exists regardless of the history. In particular an arbitrarily large cubic lattice minor is impossible, since even the square grids it contains have unbounded treewidth. This rules out a robust extended cubic mesh from this single-front scheme, without assigning a universal spectral dimension to bounded-width graphs.

[cover.py](cover.py) gives an alternative seed. On a Freudenthal three-torus of period divisible by five, color a vertex by its coordinate sum modulo five. Each edge changes one to three coordinates in a common sign, so the coloring is global. On the 012 staircase, the two interior swaps have the same opposite colors, the endpoints see the missing color. The two legal options follow. Use one disjoint star per five-site cube. Periods 5, 10 and 15 give 1, 8 and 27 simultaneous local fronts. Reversing the order at 5 and 10 gives the identical mesh. This demonstrates compatibility of simultaneous updates. The extended seed is supplied. It does not explain creation of three-dimensional connectivity from a small seed.

## 4. A finite-support way to isolate two tensor modes

This is a separate homogeneous calculation. It uses the seven positive binary edge directions of the previous [Freudenthal lapse replay](../lapse_records_capacity_20261231/gravity.md), not the moving-mesh connectivity. The nonlinear Einstein closure in the parallel work is symmetry reduced. Here the claim is linear kinematics in three spatial dimensions.

Use G=I-J/4 with J all ones. For z_e=exp(i k dot e) and l_e=e^T G e form the seven by four displacement and scale matrix

    D_e = [(z_e-1)e^T, l_e(1+z_e)].

The stress quotient in the Euclidean edge inner product is ker D*. Its dimension is THREE for every nonzero real lattice momentum modulo reciprocal periods. Proof: the displacement columns have rank three. Use active axes and a sum with an active axis for each inactive one. If a phase equals one on any edge, the scale column is independent immediately. Otherwise put a=cot(k_i/2), b=cot(k_j/2). Absorbing scale into displacements would require (3/4)(a+b)=(ab-1)/(a+b) on the face diagonal, impossible since 3a²+2ab+3b²+4>0. Thus two modes cannot come just from removing scale and displacement.

Define the tensor of a stress u by Q=sum_e u_e e e^T. Its one redundant combination is w0_e=(-1)^(weight(e)+1). Seek a finite real stencil W with W D=0 identically and W(1)=w0^T. [lattice.py](lattice.py) solves the exact rational vertex balance and scale equations for edges wholly inside boxes [0,L]^3 with the prescribed totals. L=1 and 2 fail. L=3 succeeds with 82 nonzero coefficients in this particular solution. They are stored as rational numbers in results.json. No uniqueness or rotational symmetry of the stencil is assumed.

To rule out an unseen wavelength where W vanishes, take the seven polynomials W_e(x,y,z), their reversed polynomials (xyz)^3 W_e(1/x,1/y,1/z) and txyz-1. Their rational Groebner basis is [1]. On the unit torus each reversed polynomial would vanish at any common zero by complex conjugation. Hence W never vanishes anywhere on the real Brillouin torus. Since W D=0, W* is in the stress space. Its orthogonal removal leaves exactly two independent complex components at EVERY nonzero momentum. For real fields opposite momenta are conjugate. At zero momentum D has rank one and five homogeneous shape components remain.

For any limiting direction k/|k|, D* u=0 implies Q k/|k| goes to zero and tr(G Q) goes to zero. W(1) removes the kernel of u to Q, so the limiting map is injective and spans the two transverse traceless tensors. In a metric-orthonormal transverse plane the usual difference and off-diagonal tensors rotate through twice the physical angle. This identifies the long-wave representation. At finite k the tensor is generally not exactly continuum transverse traceless.

One optional positive oscillator dynamics on the constrained sector uses unit kinetic energy and stiffness

    omega0² I + mu² W* W,
    omega0² = sum over three axes and 111 of |z_e-1|².

Indeed omega0² = k^T G^-1 k + O(|k|^4). The two low branches have exactly omega0² and the third has omega0²+mu² ||W||², uniformly separated for fixed nonzero mu by compactness. This is an explicit possible dynamics. The stiffness and choice of W are supplied. No derivation of Newton's constant, interactions, emergent covariance, locality of a gauge projection, or nonlinear spin-two gravity is claimed.

## Sources and checks against earlier work

- [BT844](../../BT844_double_five_and_six_petersens.md), [BT845](../../BT845_pentad_exchange_and_chart_double_cover.md), [BT846](../../BT846_pentad_core_anatomy.md), [36-spread analysis](../../w33_pass1485_1489_the_36_are_the_spreads.md). The spread counts and Petersen families predate this packet. The root-sign reconstruction is a separate check.
- [True tomotope flag transport](../../2026-12-10_toe_tomotope_transport_quotient/README.md), [The Tomotope](https://bmonson.ext.unb.ca/fields/tom.pdf). The symmetry representation here is distinct from the full flag action.
- [Three-qubit pentagrams](https://arxiv.org/abs/1212.2729), and the project sources on two-qubit ovoids and multi-qubit contextuality. This work reuses the known contextual configuration.
- [Causal growth comparator](../../toe_20261105_causal_growth_without_background.py), [local mesh comparator](../../toe_20261203_local_mesh_pachner_cap.py), [Network geometry with flavor](https://arxiv.org/abs/1511.04539), [Canonical simplicial gravity](https://arxiv.org/abs/1108.1974). Distinguish growth ensembles from the actual Regge equations.
- [Quantum walks on trees](https://arxiv.org/abs/quant-ph/0602213) and [Discrete Wheeler-DeWitt equation](https://arxiv.org/abs/1109.2530) for broader context. No priority or observational claim.
