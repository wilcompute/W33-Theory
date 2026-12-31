# Exact spatially coupled exceptional quartic, from an E6 atom to a 3D cube

## Scope and sources

The preceding causal_exchange_and_quantum_records_20261231/arithmetic.md derives the exact 32-mode E6-cubic atom. The next packet's mirror.py shows that merely inserting its atomic self-energy into a canonically Haar-filtered Wilson slab moves the seven doublers to folded momenta. The latest interacting BDI mirrorint.md constructs actual spatial quartics and counts Green zeros rather than poles in a smaller 8-Majorana symmetry class. The present result returns to the **full Spin10 spinor16**, with 32 physical fermionic modes per cell and actual spatial couplings in the same exceptional matter algebra, not an auxiliary self-energy. Repository searches for "Spin11 Casimir mirror quartic" identify analysis/TOE_FIRST_AGENDA.md (original atom), analysis/2026-12-12_contact_boundary_flavor.md (small two-cell quartic transfer) and the preceding arithmetic report. We do not claim originality of general Casimir, branching, or reflection-positivity methods.

Primary context: [Wen SO(10) chiral gauge construction](https://arxiv.org/abs/1305.1045), [Lieb and Schupp on singlets and reflection positivity](https://arxiv.org/abs/math-ph/9910037), [Golterman and Shamir, SMG and Nielsen-Ninomiya theorem](https://arxiv.org/abs/2603.15985), and [Gurarie, interacting Green functions](https://arxiv.org/abs/1011.2273). In particular, a Green zero is not by itself proof of successful chiral regularization.

## 1. Actual spatial quartic with an exact all-Fock-space spectrum

The previous exact exceptional cubic,

    D(X,Y,Z)=det X+det Y+det Z-tr(XYZ),

on the 27 supplies the ten symmetric pairing matrices B_a on the spinor16 after selecting the X00 singlet. The present standalone verifier reconstructs all 45 cubic monomials and all 100 Clifford relations and 1485 Spin11 commutators independently. In the Nambu number-conserving representation d=(a,b^dagger) of 32 modes,

    G_a = [[0,B_a],[B_a^dagger,0]],   J_a = d^dagger G_a d/2.

These are physical spin-singlet pair operators in the original variables. The J_a are the ten Spin11/Spin10 generators, transforming as a real vector of Spin10. On n cells define the actual interacting Hamiltonian

    H_n = -J sum_a (sum_x J_a(x))^2.

It contains the original onsite quartic, and cross terms -2J J_a(x)J_a(y) for every pair in the cluster. These are genuine quartic interactions that couple independently fluctuating cells. They preserve each cell's Nambu occupation number; they are not single-particle hopping. The sum generates diagonal Spin11, so the Hamiltonian is -J(C_11,total-C_10,total).

Let s=8n. Each of the 32 spinor weights has first coordinate +1/2 or -1/2, sixteen of each. Summing exterior powers across n local cells, the largest possible first coordinate of any total highest weight is s, uniquely obtained by taking every positive-first-coordinate weight on every cell. All transverse coordinates cancel. The highest irrep s e1 therefore occurs exactly once in the complete 2^(32n)-dimensional Fock space, with local Nambu occupation 16 in every component. Its restriction to Spin10 contains the harmonic ranks l=0,...,s once each. The corresponding energies are

    E_l/J = -s(s+9)+l(l+8).

Any other Spin11 highest weight has first coordinate <=s-1/2; the interlacing Spin11->Spin10 branching gives C_11-C_10 <= lambda1(lambda1+9). At s>=8 that bound is strictly below s(s+9)-9. Hence the exact many-body ground is a unique Spin10 singlet and the first excited level is a tenfold vector:

    E_ground = -J s(s+9),    gap_many_body = 9J.

This is an all-Fock-space representation proof, not exact diagonalization of a truncated Gaussian or low-energy ansatz. With odd total Nambu number the largest first coordinate is s-1/2; saturation requires adding or removing exactly one mode from the maximal pattern, with remaining highest-weight coordinates 1/2. Thus

    lambda_odd=(s-1/2,1/2,1/2,1/2,1/2);
    C_11-C_10 = s(s+9)-s-13/2,
    Delta_fermion = J(s+13/2).

The upper bound for lambda1<=s-3/2 lies below this odd maximum. Multiplication of the unique highest harmonic rank s by the minuscule Spin11 spinor gives precisely the sum of irreps (s+1/2,1/2^4) and (s-1/2,1/2^4). The former cannot occur in this Fock space by the coordinate bound. Acting on the Spin10 singlet with one creation or annihilation operator produces a half-spinor, hence lies exclusively in the exact lowest odd branches. The verifier checks the Weyl dimension identities independently for all five cluster sizes.

Spin10 covariance forces local Nambu density scalar on each half. The simultaneous diagonal Spin11 pi rotation in an (a,11) plane preserves H_n and exchanges the two halves; uniqueness of the ground and local occupation16 then fix the density I32/2. The normal addition and removal pole weights are each 1/2. No intercell Green matrix elements survive separate Nambu number conservation. Thus the exact physical local Green function (including normal particle and hole responses) is

    G_x(z) = z/(z^2-Delta_fermion^2) I32.

There is a genuine zero despite the full many-body gap. Its slope is -1/Delta_fermion^2, not a vanishingly small regulator pole.

| cells n | active Fock dimension | ground E/J | many-body gap/J | single-fermion gap/J |
|---:|---:|---:|---:|---:|
|1|2^32|-136|9|14.5|
|2|2^64|-400|9|22.5|
|3|2^96|-792|9|30.5|
|4|2^128|-1312|9|38.5|
|8|2^256|-4672|9|70.5|

The n=8 cluster fits into a 2-by-2-by-2 cube, so all couplings have finite support, including diagonals. For n increasing without bound the complete-graph Hamiltonian is not an extensive local theory; the useful spatial primitive here is a **fixed-size block**. Increasing n does not lower the neutral gap and this is not a derivation of observed matter masses.

## 2. Exact entangled two-cell interpolation rather than a single fine-tuned point

Let the two neighboring cells have onsite coupling J=1 and cross coupling g:

    H(g) = -sum_a(J_a(A)^2+J_a(B)^2) -g sum_a J_a(A)J_a(B),
    0 <= g <= 2.

This preserves each local Spin11 Casimir and every cell's local Nambu number. It interpolates from the product of two atoms to the exact coupled n=2 model. Within the product of two local top Spin11 irreps (each harmonic rank eight, dimension 35750), the Spin10 singlet occurs precisely once for each matched rank l=0,...,8, normalized as a real maximally entangled state of two rank-l irreps. This gives a nine-dimensional *exact invariant subspace*, even though the complete model has 2^64 states.

The rank-l dimension is d_l=binom(l+9,9)-binom(l+7,9), with the second term zero for l<2. The vector operator J_a connects only l to l+-1 (vector-times-harmonic selection and parity; the mixed Young shape is not in the branch). Let c_l^+ and c_l^- denote total squared matrix elements out of a normalized rank-l state into ranks l+1 and l-1 respectively. Rotational invariance makes them state-independent. The Casimir and trace reciprocity give

    c_l^+ + c_l^- = 136-l(l+8);
    d_l c_l^+ = d_(l+1)c_(l+1)^-;
    c_0^-=0, c_8^+=0.

The singlet tridiagonal H matrix has diagonal -2[136-l(l+8)] and off-diagonal magnitudes g sqrt(c_l^+ c_(l+1)^-). Phases of the nine vectors may be chosen so all subdiagonals are negative. The verifier constructs every squared matrix element by rational arithmetic and the normalized ground entanglement exactly follows from the nine wavefunction weights p_l: entropy is -sum p_l log(p_l/d_l). Some results:

|g|ground energy|ground bipartite entropy (nats)|
|---:|---:|---:|
|0|-272|0|
|.1|-273.004209|.331456|
|.2|-275.785988|.895567|
|.5|-290.542115|2.241855|
|1|-323.890539|3.358803|
|1.5|-361.126563|3.934910|
|2|-400|4.292341|

These are true many-body ground energies, not variational estimates, for the reasons that follow.

### Exact exclusion of all other local representations over the full interval

Let the outside sector be the orthogonal complement of the product of local maximal harmonic irreps. This is invariant under H(g). At g=0, the local highest-coordinate bound gives energy >= -136-123.75=-259.75. At g=2 the total highest coordinate in this complement is <=15.5; hence the energy >= -15.5(24.5)=-379.75. By operator linear interpolation, throughout the interval the outside sector stays above the affine bound B(g)=-259.75-60g.

Use the rational tridiagonal LDL inertia test on the nine-dimensional singlet matrix relative to B(g)-1/2 at 1001 grid points g=i/500, i=0,...,1000. All have at least one strictly negative pivot (with nonzero pivots throughout), proving its lowest eigenvalue lies below B(g)-1/2 at each grid point. The cross generator norm is <=136, by factorization/Cauchy-Schwarz of the concatenated J_a vectors and sum J_a^2<=136 I. Therefore the signed margin B-E is Lipschitz with constant at most 196. The nearest grid point is within 1/1000, giving a rigorous all-continuous-g separation of at least 1/2-196/1000=38/125. The actual ground cannot be in an outsider sector.

### Uniqueness in the top product, including non-singlet competitors

This follows from reflection positivity rather than assuming the ground remains singlet. In the real harmonic representation, the Hermitian generators J_a are purely imaginary. Apply a local Spin10 centre transformation on the second cell that reverses the ten-vector J_a, but not its squared onsite operator. After that unitary, the cross generator is -g sum J_a tensor J_a^*. Vectorizing matrices, the negative Hamiltonian is the map

    X -> A X + X A + g sum_a J_a X J_a^dagger,
    A=sum_a J_a^2.

For g>0 its exponential is positive-improving on the cone of positive semidefinite matrices, by the Dyson expansion: each term is a sum/integral of maps X->K X K^dagger. The J_a generate the full matrix algebra on the irreducible local top harmonic space (their commutators generate the Spin11 Lie algebra, then Burnside). For any nonzero vectors u,v there exists a word in these generators with u^dagger exp(t A) word v nonzero, since exp(t A) is invertible. Choosing the jump times near the beginning in the Dyson expansion gives a positive-measure set of such nonzero transition amplitudes. It follows that the exponential sends every nonzero positive semidefinite matrix to a positive definite matrix. The finite-dimensional Perron-Frobenius argument gives a unique maximal eigenvector (ground of H) in this top product. Equivalently, a second Hermitian eigenmatrix at the same eigenvalue would give a nonzero singular positive semidefinite linear combination with the strictly positive eigenmatrix, contradicting positive improvement.

Uniqueness also enforces diagonal Spin10 invariance since the connected compact semisimple group has no nontrivial one-dimensional characters. Consequently the ground belongs to the nine-dimensional singlet reduction, as required. The g=0 endpoint is separately unique, and g=2 is the exact Casimir case. A finite positive many-body gap exists at every g in the compact interval and by continuity is uniformly positive in g for these two cells. The numerical gap to the next singlet is not asserted to be the full gap; the explicit bound 38/125 is only to *outside the local top product*. We do not estimate the smallest interior non-singlet gap numerically.

## 3. Robust interacting Green-zero mechanism and gauge transport in three dimensions

There is an exact further protection beyond the dimer solution. Let an antiunitary particle-hole transformation P send every Nambu annihilator d_xi to its creation operator d_xi^dagger. For each Hermitian traceless matrix G_a, this transformation sends its bilinear J_a to -J_a (normal ordering plus complex conjugation). Every vector-pair quartic, with arbitrary real transport matrices, is invariant under P. With a unique ground and local Nambu conservation, opposite-cell normal Green functions vanish exactly. For one cell, let M_E be the positive matrix of addition spectral residues at excited energy E>0. Antiunitarity and uniqueness give equal matrices for addition and transposed removal Lehmann terms, and CAR fixes sum M_E=I/2. Therefore in the full interacting model

    G_x(z)=sum_E [1/(z-E)+1/(z+E)] M_E,
    G_x(0)=0,
    G_x'(0)=-2 sum_E M_E/E^2

is strictly negative definite whenever the model has a unique gapped ground. This is a robust linear zero theorem, not an atomic Dyson ansatz. It holds throughout the exact two-cell interpolation and for finite gapped additional real-vector couplings. Unlike the equal-time mean-field mass it requires genuine symmetric many-body spectral weight. The conserved local Nambu numbers also explain its limitation: the physical normal Green function has no spatial transport.

To couple in a static background Spin10 gauge field, transport J_a(x) in its vector representation along a chosen path to the common cube anchor before summing. A local gauge transformation rotates the anchored sum by the common orthogonal matrix, making its contracted square invariant. The standalone test reconstructs the actual E6 spinor matrices and tests 32 independently generated Spin10 unitaries against their induced vector action, orthogonality and determinant one. For one whole cube the supplied paths define sitewise unitary conjugations of the spinor variables, so the spectrum above is unchanged for *any* static links; this does not produce magnetic curvature sensitivity within that isolated block. Quantizing the link degrees of freedom introduces electric kinetic terms that do not commute with those path-dependent conjugations; those are not included in this exact result.

Tile a three-dimensional lattice with disjoint 2^3 cubes and add real gauge-transported vector cross couplings between neighboring cubes. The unperturbed product of unique cube singlets has gap 9J. For a finite lattice with E weak inter-cube bonds of strength epsilon J, where a bond couples one local pair of cells, each perturbation norm is <=136|epsilon|J, so the exact finite many-body gap obeys

    gap >= J(9-272|epsilon| E).

This is a true connected spatially extended finite model in the small-positive-gap regime with the robust Green-zero theorem above. It is not volume-uniform at fixed epsilon; applying general gapped-product stability results with a local gauge-invariant interaction norm remains separate. Nothing about this construction ensures that an actual 3D Wilson interface retains only its physical Weyl poles once coupled to these finite clusters. To reach that target, one must include normal-direction and tangential charged hopping, which destroys separate local Nambu conservation, and calculate the resulting nonlocal Green zeros and reciprocal gauge responses. In particular the previous seven-doubler relocation is not solved by these gapped mirror blocks alone.

All these proofs concern the actual Spin10 matter sector, not the full E6 chiral 27 with separately imposed global U1/Z4 charges. No gauge anomaly inflow, experimentally established mass, fundamental constant or TOE claim.

Replay: OPENBLAS_NUM_THREADS=1 python exceptionmirror.py > replay.json. NumPy, SciPy required; rational certificates are exact strings and numerical diagonalizations/gauge checks can be compared with tolerances. The included E6 cubic verification is repeated from the preceding arithmetic construction to make the experiment standalone.
