# Spin lift, quaternionic transport and a sector-selective optical test

Use prefix toe_20261218_ for script and JSON names. Everything here concerns a finite model and conditional optical implementations. No particle assignment, measured signal or hardware execution is assumed.

## From the 27-vacuum links to a double cover

spin_cover uses the five-dimensional image of the Petersen Gram matrix. A transposition acts there with eigenvalues (-1,-1,1,1,1). Its spin lift is the Clifford product of the two orthonormal negative directions and squares to -1. Disjoint transpositions have anticommuting lifts. In fact their product is a double transposition, also with a two-dimensional negative space, so its lift squares to -1. This forces anticommutation. The inverse image of S5 in Spin(5) has order 240 and is nonsplit.

Five Euclidean gamma matrices realize the action on four complex components. The antiunitary J times complex conjugation in spin_cover commutes with the lifts and squares to -1. The computed squared character norm is one. This is a pseudoreal spin representation. Exchange statistics or chiral matter require separate physical input.

### An obstruction with a short witness

The 216 undirected edges have 190 independent edge signs after 26 vertex gauge choices. spin_symmetry computes how the group acts on these choices using the ovoid and site permutations. A single element recorded in fixed_triangle fixes vertices 0,1,8 individually. In the local five-symbol labeling at vertex 0 it acts by (01). The triangular transport acts by (23). Their lifts anticommute. Equivariance would require the loop operator to equal its own negative. Edge signs multiply the loop by an overall sign and cannot fix that equation. Hence there is no choice of spin lifts preserving all these relabelings up to vertex signs. This concerns this prescribed symmetry action on individual fibers. Spin propagation on the graph is possible once signs are chosen.

For an endomorphism the central signs cancel. The transport on spinor times dual splits into the scalar, five gamma matrices and ten bivectors. paired checks this splitting and hopping_proof derives the following spectra by integer annihilating polynomials with distinct roots and trace moments. Hopping is negative unit-strength parallel transport on the Schlaefli edges only.

| sector | energy (multiplicity) |
|---|---|
| 1 | -16 (1), -4 (6), 2 (20) |
| 5 | -8 (15), -2 (60), 4 (60) |
| 10 | -4 (105), -1 (64), 4 (81), 8 (20) |

The unique paired ground state is a spatially uniform identity operator. The gap is 8 in hopping units. On individual spinors the antiunitary symmetry enforces even multiplicity for real edge amplitudes. Ten sign choices illustrate spectral dependence. There is no inferred spontaneous selection of a single site.

## Order three and the Hopf map

The parallel PASS12976_ROUND.md uses a color-center twist in an orbifold. Here the order-three permutations are intrinsic to the transport. They should not be identified with color triality without a representation map. triality checks all 20 three-cycles. Select the unique lift of order three. Multiplicities at 1, omega, omega squared are (2,1,1) on the spinor, (1,2,2) on the vector and (4,3,3) on the adjoint. The continuous centralizer in SO(5) is U(2) since the real moving four-space carries a complex structure. The discrete centralizer has order six. A chosen cyclic subgroup is not invariant under the entire S5.

Index the ten inverse pairs of cycles by the two symbols fixed by the cycle. The fixed spinor doublet is a quaternionic line. Its projector is (1+n.gamma)/2 for a unit five-vector. Equivariance fixes that vector up to overall sign. The vector fixed by each cycle lies on the corresponding Petersen site axis because the permutation fixes that site and the fixed dimension is one. Transitivity makes the sign common. Thus these Hopf points recover exactly the original Gram data. The complementary doublets give the antipodal configuration. For the continuous geometric context see [Yang monopole and Berry transport](https://arxiv.org/abs/0709.2136).

## Exact loop groups

quaternion constructs a quaternionic section over the ten points using an exact Cholesky chart. Write v_i for the dot product with point zero and y_i for the four transverse coordinates. The column (c_i,q_i) has c_i=sqrt((1+v_i)/2), q_i=y_i/(2c_i). Normalize the inner product of successive columns to get an SU(2) link. A spanning tree reduces all paths to finitely many based loop generators. Closure is computed using exact radicals. orientation reverses the transverse orientation by conjugating q. This differs from the antipodal map by a proper five-dimensional rotation and hence only changes the comparison by a common spin rotation.

| Allowed pair dot products | first doublet | complementary doublet |
|---|---|---|
| +1/3 only (Petersen edges) | quaternion group Q8 | dense in SU(2) |
| -1/3 only | dicyclic group of order 24 | dicyclic group of order 24 |
| both | dense in SU(2) | dense in SU(2) |

The finite cases verify orders and the inversion relation. For mixed triangles 0-4-2-0 and 0-4-3-0 each trace squared is 3/2 and the commutator trace is 1. A finite-order trace must be an algebraic integer, so the rational noninteger square proves infinite order. The two rotations do not commute. Powers of each generate a circle in the closure, and two distinct circle axes generate su(2). On the opposite orientation the two Petersen pentagons 0-7-3-4-9-0 and 0-7-3-5-8-0 already suffice. Their traces squared are 3/32 and the exact products differ in opposite orders. All twelve oriented pentagons based at zero were checked.

There is a further consequence for simultaneous control. On positive edges alone the kernel of the finite first projection has finite index. Its second projection must be dense since connected SU(2) has no proper closed finite-index subgroup. The closed joint group thus contains identity times SU(2). Adding both link types makes the first projection dense too, giving the entire product SU(2) times SU(2). These are independent rotations of two direct-sum sectors, not an entangling two-qubit gate.

## Optical readout

triality compiles lossless direct rotation on four complex modes via the polar map [P_j P_i + (I-P_j)(I-P_i)] / sqrt((1+n_i.n_j)/2). Each program stores phases followed by adjacent two-port matrices in execution order. Interfere AB and BA from the two mixed triangles. The difference-port probability is 1/4 for every normalized input in the selected doublet. orientation compares a pentagon to a reference arm. The bright probability is 1/2 + Re tr(U)/4 for an SU(2) rotation, giving 1/2 and 1/2 + sqrt(6)/32 on the two sectors.

loop_mesh separately compiles 15-mode extensions of the earlier five-band transports. A path search uses 29 percent admixtures to avoid a spectral closure encountered at 35 percent. Step refinement from 8 to 512 subdivisions changes the selected continuous trace from 4.9932612 to 4.9932937. Twenty-five coherent repetitions give 1.49051 versus integral discrete traces. In 600 static calibration trials of 0.0002 radians per coupler the central 95 percent interval was [1.4640,1.5125]. This is a programmed transfer test. Measuring the emergent connection independently would require physically realizing and varying the spectral Hamiltonian.
