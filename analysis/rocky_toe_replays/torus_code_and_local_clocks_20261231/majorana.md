# Optical three-path contexts, Majorana parity, and a physical triality comparator

## Earlier work and scope

The preceding Life v0.127 toroidal phase experiment realized each Heawood point/nonincident-block pair as a three-shortest-path interference experiment, with three hexagonal Wilson comparisons. Life v0.128 (L1615–L1631, especially L1620) identified the 28 unordered pairs of toroidal face systems with those 28 tests and the 35 complementary partitions with PG(3,2) lines. The 28 pairs were realized as Majorana bilinear directions on a fixed parity sector. Its 21 edge-type partitions have rank-seven winding spans; the remaining 14 vertex-type partitions have index-seven spans. This calculation reconstructs all those geometric labels independently; it does not assume a physical equivalence between photons and Majoranas. Earlier Life L289 in sections/08_volume_pointer.tex already verified the octonionic triality intertwiner for all 28 generators. Here the new physical comparator is a parity-preserving optical sink/source transfer through ancillary Majorana modes, not a new general theorem on triality.

For background, the finite-geometry/Pauli correspondence is established in [Lévay et al., arXiv:0808.3849](https://arxiv.org/abs/0808.3849). Majorana fermion parity measurement and contextuality have known precedents in [Irfan et al., Phys. Rev. A 101, 032106](https://doi.org/10.1103/PhysRevA.101.032106) and [arXiv:1904.12207](https://arxiv.org/abs/1904.12207); experimentally, a *quantum-dot* interferometric parity readout was reported in [Nature 638 (2025), doi:10.1038/s41586-024-08445-2](https://doi.org/10.1038/s41586-024-08445-2). These are precedents, not implementations of the supplied optical Hamiltonian. The usual three eight-dimensional Spin(8) representations and their outer permutation are established mathematics; see [Vistoli's Clifford algebras, spin groups and triality notes](https://homepage.sns.it/vistoli/clifford.pdf) and [Baez, The Octonions](https://math.ucr.edu/home/baez/octonions/node7.html).

## 1. Every three-path test canonically organizes all eight tori into four disjoint pairs

Rebuild the 16,384 Heawood rotation systems and eight orientation-independent seven-hexagon face systems, and the 336 graph automorphisms. Let e0 be the unordered torus pair equivariantly associated with an antiflag (point p not in block a). Every pair of shortest arms defines a six-cycle. Each of the 28 six-cycles belongs to precisely two tori, and the resulting six-cycle-to-unordered-torus-pair map is bijective.

Write e1,e2,e3 for the three such pairs in the optical experiment. For all 28 probes the four pairs e0,e1,e2,e3 are disjoint, partitioning the eight tori. Thus the experiment canonically selects a perfect matching of the complete eight-label graph. The 28 matchings are distinct; each of its 28 pair edges occurs in precisely four contexts.

On the eight-dimensional even parity sector of four complex fermions define Hermitian B_ab=i gamma_a gamma_b for a<b. In a perfect matching the four B operators commute and their product equals the identity times the crossing sign s_m, with s_m=(-1)^inversion_count(a1,b1,...,a4,b4) (the ordered product of all eight Majoranas is total parity in this convention). In particular:

B_e1 B_e2 B_e3 = s_m B_e0.

The three optical comparison labels therefore determine the fourth pair parity, not a separate independent observable. All 105 perfect-matching identities verified in explicit Jordan–Wigner matrices. Every one of the eight joint eigenspaces of the three relative-pair operators in each native context is rank one (224 tests).

This also establishes an impossibility theorem: any three common-frame relative path unitaries, U_0^† U_1, U_1^† U_2, U_2^† U_0, multiply exactly to I. The intended three comparison operators B_e1, B_e2, B_e3 multiply to s_m B_e0, not a scalar on the full spinor sector. Even arbitrary scalar phase conventions cannot repair this. The entire three-arm assignment cannot be realized as bare pairwise relative path propagators without either sector-conditioning or an additional coherent parity register. On a fixed B_e0 eigensector one can absorb s_m B_e0 as a scalar sign and use U0=I,U1=B_e1,U2=B_e1 B_e2 with the third comparison B_e1 B_e2. This sector-limited repair does not transport arbitrary superpositions of the central parity without preserving that information elsewhere.

## 2. Exactly where contextuality begins

Encode a candidate deterministic noncontextual parity value for every B_e by a binary sign bit. The 28 geometric matching constraints are linear over F2. The row matrix has rank 21, and the augmented matrix also rank 21. It admits exactly 2^7=128 sign assignments. Twelve of the 28 native operator products are negative in the ordered-pair convention. Thus these native contexts ALONE are not a state-independent parity proof.

There are 105 perfect matchings of eight labels. Every one of the remaining 77 matching constraints is inconsistent with *every* one of the 128 native valuations. Their rows belong to the same rank-21 row span but their prescribed sign is opposite to the sign forced by that span. Adding any one of the 77 to all native contexts increases the augmented rank to 22 and gives a state-independent contradiction.

For each additional matching the F2 linear system expressing its row as a sum of native rows has an affine solution space with 128 coefficient vectors. Exhaustively enumerate each space, verifying that all expressions give the opposite sign and minimizing the number of native contexts. This gives minimal parity witnesses using only native contexts plus the chosen additional matching:

| Context type | Count | Minimum total contexts |
|---|---:|---:|
| native antiflag | 28 | no contradiction alone |
| vertex | 14 | 8 |
| undirected edge | 21 | 10 |
| directed edge | 42 | 10 |

The 14 eight-context witnesses contain seven native contexts plus the new one; the other 63 contain nine plus one. Sum the signed product observables over a witness of n contexts. Exact ideal quantum prediction is n for every state in the sector, while any global sign assignment gives at most n-2. The normalized noncontextual bound is 3/4 for the 8-context witnesses and 4/5 for the 10-context witnesses. This concerns compatible joint product measurement, a consistent operator identification across contexts, and the ideal fixed-parity model. It is not a measured experimental violation or evidence for nonlocality.

Importantly the orbit classification 28+14+21+42 is not just cardinalities. For each matching orbit use an exact group stabilizer equality to construct an equivariant map to the Heawood antiflag/vertex/edge/directed-edge action. A matching has three independent quartic classes (unions of pairs, modulo complementary four-subset). The actual classification is:

* A native antiflag matching yields the three rank-seven partition labels of the **middle edges of its three optical paths**. Across the whole native atlas these are exactly all 21 edge partitions, not any of the 14 index-seven vertex partitions.
* A vertex matching yields the three vertex labels of its neighbors (all three nonnative quartic classes).
* An undirected-edge matching yields the edge and both endpoint vertex labels.
* A directed-edge (u,v) matching yields vertex u and the two other edges incident to v.

All of those incidence identities hold exactly. The rank-seven identification is independently checked by finding the ternary flat winding spaces in the eight-dimensional tree gauge and calculating rank for all 35 four-versus-four partitions. This identifies a sharp operational boundary associated with the same rank/index division discovered over the integer winding lattice. Access to one nonnative matching produces a state-independent contextuality witness with native measurements; a full native joint-measurement atlas does not itself do so.

## 3. A supplied coherent optical interface that actually implements the bilinear and quartic operations

Use a three-arm optical marker qutrit with number difference D=diag(0,1,-1). Supply a parity-conditioned phase interaction H_int=g D ⊗ B_e (optical path number coupled to a fermion bilinear) and use time 2pi/(3g). The gate is

U_e=exp(2pi i D ⊗ B_e /3).

For every eigenvalue b=±1, a balanced optical source (|0>+|1>+|2>)/sqrt(3) is sent to the Fourier marker |f_b>; the inverse qutrit Fourier operation decodes b=+1 to port 1 and b=-1 to port 2, with zero in port 0. This is an exact projective nondemolition instrument: its Kraus operators are 0, (I+B_e)/2, (I-B_e)/2. It does not require claiming that three independent relative path unitaries have the impossible product above. The path phase interactions can be supplied for any of the 28 geometrically assigned fermion pairs. All 28 coherent isometries checked in actual 24-dimensional matrices.

Read, phase the optical record by a controlled angle, then uncompute the marker. This implements exp(i theta B_e) on the fermions with the optical record returned to its initial state. Two markers reading commuting pair parities b,c and a phase dependent on bc implement exp(i theta B_e B_f), coherently restoring both markers. All 168 pair products in the native matching contexts were tested using the exact readout isometries, with maximum matrix residual below 1e-12. They reach exactly the 21 edge-type quartic directions; the 14 vertex-type directions require more than a pair of co-measurable native bilinears in these contexts. They are not forever inaccessible: the earlier Lie-algebra closure with all 28 bilinear directions plus one quartic already gives su(8). This is a constructive dynamical route from the optical marker to that algebra, conditional on the supplied interaction and controls; no hardware transduction, no intrinsic pairing term, and no autonomous derivation of the optical phase resource are claimed.

## 4. Four complex fermions plus one ancillary fermion implement a reciprocal triality vertex

The same eight torus labels suggest a different optical comparator: one optical excitation in an eight-mode source transforms as the Spin(8) vector V. Four fermion modes transform as two eight-dimensional parity sectors S+ and S-. The standard Clifford multiplication map T from V tensor S+ to S- is

T=[gamma_0|S+ ... gamma_7|S+],   T T^dagger=8 I.

The gamma matrices change physical fermion parity. In an ordinary parity-superselected register that operation cannot simply be supplied as a standalone boson-fermion transfer. Add one ancillary fermion, with Majorana eta, and flip it whenever changing the four-mode parity through the *even*, Hermitian bilinear i eta gamma_j. Couple optical source j to a common singlet sink mode using this bilinear. The invariant 72-dimensional subspace is 8 optical source modes × 8 even fermion states × ancilla empty, plus one optical sink × 8 odd fermion states × ancilla occupied. Total fermion parity and optical excitation number are conserved.

For every generator A_ab=gamma_a gamma_b/2 of spin(8), let R_ab be the vector antisymmetric matrix with entry +1 at (a,b), -1 at (b,a), and let A± be the restricted spin matrices. The exact relation is

A_- T = T (R_ab tensor I + I tensor A_+).

All 28 matrix identities verified exactly. Note the distinct representations: a single vector generator has rank two, whereas the same-labelled spinor generator has rank eight. Hence one cannot implement the triality identification by a mere unitary conjugation that leaves all coordinate generators fixed. A Hadamard rotation of the D4 Cartan weight coordinates and one coordinate reflection produce an actual order-three outer transformation on the 24 roots, exchanging the vector and the two spinor weight sets, verified exactly. This is the established triality, not a claim the source and spinor modes have the same physical statistics.

The physical transfer Hamiltonian restricted to the invariant sector is

H = g [[0,T_phys^dagger],[T_phys,0]],   T_phys=-i T.

Its exact spectrum is +/-sqrt(8)g each multiplicity eight, and zero multiplicity 56. At time pi/(2 sqrt(8) g) it transfers the eight-dimensional bright subspace isometrically to the sink and back. For an uncorrelated real normalized optical source v and any normalized even spinor psi, the transfer probability is precisely 1/8 because gamma(v)^dagger gamma(v)=I. A complex v may change the probability, but ||gamma(v)||^2<=2 (write v=x+iy and bound by (||x||+||y||)^2<=2). Thus probability never exceeds 1/4 for an uncorrelated source and spinor. This maximum is attained, e.g. v=(e0+i e1)/sqrt(2) and a maximal-eigenvalue spinor. Numerical controls include 40 real and 40 complex source-spinor inputs and an exact extremal singular spectrum. Therefore an optical-to-spinor conversion of arbitrary two inputs cannot be deterministic with a single sink (64D->8D); the lost information is in the 56 dark channels. A genuine reversible reciprocal process uses the bright-sector encoding, preserves dark channels, and needs the extra parity-carrying fermion.

The inverse operation from the sink encodes the odd spinor coherently as T_phys^dagger psi/sqrt(8). The optical reduced density is the Gram matrix of the eight Majorana-transformed spinor vectors divided by eight. For the coordinate Fock spinor it has eigenvalues (1/4)^4 and 0^4, whereas the even-to-odd parity convention gives a complementary basis for the sink. Specifically the sink test uses the first and last coordinate vectors of S-, and their balanced superposition. The balanced superposition has optical eigenvalues (1/8)^8, a maximally entangled eight-dimensional optical/fermionic bright encoding, checked directly. This does not produce arbitrary spinor states for free, and the off-diagonal data are supplied through the chosen state. The quantum circuit is not a derivation of physical chiral fermion propagation.

## Replay and limits

Run OPENBLAS_NUM_THREADS=1 python majorana.py > replay.json, requiring NumPy and SciPy. It reads no prior certificate. It reconstructs geometry, performs finite-field elimination and exhaustive 77×128 affine-expression checks for exact contextual witnesses; then executes the explicit coherent gates and 72-dimensional transfer comparator. Matrix residuals rounded to 14 decimal places in JSON are zero here, with asserted upper bounds 1e-12. Exact integer identities do not rely on numerical tolerances. No physical hardware, relativistic continuum, real Majorana/optical engineering, or empirical TOE conclusion follows. The key advance is joint geometric incidence and an explicit conditional spinor transduction; the impossibility of a shared-frame bare path assignment plus the 56 dark dimensions identify necessary future resources.
