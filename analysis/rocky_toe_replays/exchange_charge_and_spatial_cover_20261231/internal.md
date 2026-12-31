# Native spin/exchange separation: external 600-cell rotation, internal S(U(3)×U(2)), and screening

Parallel review: eabe97f750978eda81818d42c1fd4aecb90e8c86 (Life 0.124) finds the internal S(U(3)×U(2)) algebra on protected six-edge amplitudes, but its identification with the *same* five spin-two shear components fails: a spatial rotation mixes the charge sectors. It retains a separate ternary tensor factor. 8bcb7c74d982bf90916d3a5b8c920b9e7c78bc6b (Pass 13162/Life 0.125) explores repair free energies, confined SU(2) vs free U(1) model sectors and notes the missing origin of link groups. Here we build a different shared-physical-spin representation where spatial and internal generators commute exactly, without declaring the two tensor factors to be separate physical carriers. It also exposes what breaks this separation and what must be sacrificed for exact erasure protection.

## 1. Five physical spin halves encode a spatial spinor and a five-dimensional internal multiplicity

For spin-1/2 on five physical sites take the positive global exchange parent

    H0 = J_total² − 3I/4.

The minimum total spin is 1/2; its multiplicity is five (Schur-Weyl Young diagram (3,2)), so the ground dimension is exactly ten. The next total-spin sector is 3/2; the exact parent gap is three. H0 is a sum of positive Heisenberg pair exchanges plus a scalar constant (and is nonnegative).

Partition physical spins into a tetrahedral group A of four and one auxiliary spin B. The tetrahedron's decomposition is

    (1/2)^⊗4 = (j_A=0)⊗C² ⊕ (j_A=1)⊗C³ ⊕ (j_A=2)⊗C.

Both j_A=0 and j_A=1 can couple to B's spin half to produce the SAME total physical J=1/2; j_A=2 cannot. Thus the full ground factors abstractly as

    C²_external spin × (C³_internal ⊕ C²_internal).

These are not independently supplied tensor registers: both labels share the same five physical spins through angular momentum recoupling, and their physical isometry is constructed by selecting total magnetic +1/2 states and applying the actual total lowering operator. The site-indexed controls on the first four spins act on their recoupling multiplicities, whereas a physical uniform spin rotation on all five acts on the total magnetic spin. In explicit orthonormal physical basis,

    J_total^a = (σ_a/2)⊗I_5
    S_ij = I_2⊗R_ij   (all physical swaps on any of the five sites).

Thus nontrivial external spatial rotations commute exactly with all native exchange generators, rather than being identified with the same five tensor/shear components. External spinor transformation is real physical rotation on the constituent spins; identifying it with Lorentz spacetime spin in a continuum still requires additional physics.

## 2. Native intra-tetra exchange generates the internal group, not merely matching dimensions

The first four spins' permutations act on S4 irreps (3,1) (dimension three) and (2,2) (dimension two). The six native Hermitian swaps generate real compact algebra after subtracting the common trace 1/5. Both local spin labels are preserved and the generated algebra is exactly

    s(u(3)⊕u(2)), dimension 12,

with connected group S(U(3)×U(2)) (usual finite central quotient of SU(3)×SU(2)×U(1)). This conclusion follows from an exact rank certificate, not dimension matching alone. Construct the five-spin highest-weight space as the nullspace of the physical raising incidence from ten two-down configurations to five one-down configurations, yielding a rational 10×5 kernel. Every actual pair permutation preserves the kernel. Real and imaginary commutator matrices are tracked separately and exact elimination modulo prime 1009 yields 12 independent Lie directions, proving the lower bound; the block trace-preserving form proves the upper bound. Independent numerical orthonormal Lie closure agrees.

The intra-tetrahedron Casimir is actual physical exchange sum C_A=Σ_(i<j∈A) S_ij (four spin halves). On the encoded five-dimensional internal factor define

    Y = 3I−(5/2) C_A = diag(−2,−2,−2,3,3).

The central lift follows from the trace-zero convention, not an independently chosen charge operator. If a physical energy splitting proportional to C_A is supplied, its internal centralizer is exactly S(U(3)×U(2)); conversely setting that splitting to zero restores access to the larger internal algebra. The twelve off-block generators have squared adjoint charge difference 25, the twelve unbroken traceless generators have zero. This is a Lie algebra symmetry-breaking comparator, not yet a gauge boson mass or derivation of physical hypercharge normalization. The group is a native logical control/symmetry algebra. Promoting it to a physical gauge redundancy requires independent local constrained links and dynamics, absent here.

One additional physical exchange between an A site and the auxiliary B mixes j_A sectors while preserving J_total=1/2 exactly: the entire five-spin parent band is invariant under any swap. The resulting internal Lie closure is su(5), dimension24, with an exact modular rank certificate and trivial action on external spin. This yields a genuine common exchange origin of the internal five-sector algebra and its 3+2 splitting while spatial rotation remains independent. The full external-plus-internal algebra is su(2)⊕su(5), dimension27. It does not establish chiral matter, physical unified SU(5) field theory, or observed gauge couplings.

## 3. Doubled physical tetrahedra give another shared-spin representation

To test whether the rank-three external spin alternative can literally be assembled from two four-spin tetrahedra, take eight physical spin halves. In tetrahedron B choose pair B01 singlet and B23 triplet (these exact pair-sector projectors are supplied), so B has J_B=1 and fixed multiplicity. Allow tetrahedron A j_A=0 or1, and select combined spin J_total=1. Both A sectors again couple to the same total spin one with multiplicity 2+3. The actual positive parent is

    H8=(C_total−2I)^2 + P_triplet,B01 + P_singlet,B23
                         + C_A(C_A−2I)/24.

The final term excludes j_A=2, and all terms commute. The unique ground band has dimension15 = spatial spin1×internal5, numerical full 256D spectrum gap one (all penalties commute and have nonnegative integer eigenvalues, with first excitation at one). Constructing the actual code by magnetic lowering independently verifies that all tetrahedron A swaps again act solely on the internal factor and physical uniform rotations act as spin1 solely on the external factor. Unlike the five-spin case, arbitrary cross exchanges need not preserve all B selectors. This is a genuine doubled tetrahedral recoupling model, not a second separately postulated spin tensor.

## 4. Physical 600-cell rotation is strictly external

Construct all 120 unit quaternions of the binary icosahedral group (the 600-cell vertices: eight coordinate axes, sixteen half-sign vertices and 96 even permutations of (0,±1,±φ,±1/φ)/2). Verify all 14,400 group products against the finite set. Interpret each as an actual spin-half unitary u=aI−i b·σ and apply u⊗5 to the five physical spin halves.

    W† u^⊗5 W = u⊗ I_5.

All 120 physical tensor actions satisfy this identity and preserve the parent, maximum full isometry residual 2.11e−15. Thus the 600-cell's binary icosahedral rotations have a concrete external spatial-spin action that does not rotate internal color/weak charge labels. This is materially different from the previous shear pullback whose charge did not commute with a physical spatial rotation. The 600-cell finite symmetry is not used to derive Lorentz symmetry or actual particle spin-statistics.

## 5. A local spatial field produces a calculable mixed response and closure syndrome

The separation holds for collective physical rotations and SU(2)-scalar exchanges, but does not generically apply to every local spatial field. Within the five-spin ground band each site generator compresses to

    P s_i^a P = σ_a/2 ⊗ M_i,
    Σ_i M_i=I.

The fifth spin B specifically obeys the exact angular momentum recoupling relation M_B=diag(−1/3 on the triplet internal block,+1 on the doublet block). This is the Landé coefficient for coupling j_A=1 with B spin half to total spin half versus the j_A=0 route. It commutes with the block central Y but differs between internal charges. Other site fields can mix even the internal block labels. Native external rotations plus independent SU(5) controls alone generate dimension27, while adjoining the projected local fifth-spin z field generates the full su(10), dimension99, in numerical Lie closure. This is a concrete coupling that can correlate spatial and internal sectors. The projected local field is not exactly band-preserving, so these dimension results about its compressed control must not be interpreted as exact leakage-free physical controllability.

The physical leakage and energy response are also exactly calculable. For F=s_B^z, since F²=I/4,

    P F Q F P = I_external⊗diag(2/9 on the three, 0 on the two).

Here Q projects outside the J_total=1/2 band. All such excitations cost precisely three: physical F has rank-one spin tensor, and because B spin changes only total spin while leaving A spin fixed, it reaches only J_total=3/2. Consequently the actual physical field Hamiltonian H0+hF has first-order logical spin-dependent shift h σ_z⊗M_B/2, and second-order internal-only energy shift

    H_eff^(2)=−(2h²/27) I_external⊗P_3.

The doublet receives no virtual syndrome shift. This ties the response of a supplied nonuniform physical spin field to a native internal charge grouping through a definite syndrome amplitude; a uniform external field instead acts as σ_z/2⊗I and has no such internal splitting. Full 32D physical Hamiltonian diagonalization verifies the compressed field and second-order shift, including canonical low-band isometries. For h=.05, band-to-rest gap2.95, worst bare overlap .99993759, and residual beyond the second-order Hamiltonian divided by h²=.00041375, consistent with the higher-order expansion. These are spin-response forces in a supplied energy comparator, not a derivation of the measured gravitational or electromagnetic coupling.

## 6. Exact screening repairs erasure protection, but removes absolute external spin

The parent gap protects against leaving the total-spin band, not against arbitrary correctable one-site erasure on the ten-dimensional spatial-internal code. Indeed the above nontrivial local field matrices provide local information about the internal/spatial state. More generally any code exactly correcting every single-site erasure must satisfy P s_i^a P=c_i^a P for every constituent generator. Summing gives P J_total^a P scalar, so no nontrivial continuous physical uniform spin representation could survive on such an exactly protected whole code. This is the simple applicable covariant QEC obstruction, not a rejection of approximate codes or protection of a subsystem with a separate reference.

Add one more physical spin half and couple the external spinor of the five-spin band with that reference spin into an exact singlet. The resulting six-spin total singlet has dimension five (all its possible singlets), and parent C_total has gap two. The entire internal five-dimensional factor is retained, and all original physical exchanges preserve its native control action. Exact single-constituent erasure is corrected because any singlet satisfies P O_i P=tr(O_i)P/2. All 18 single-site Pauli compressions vanish to residual near machine precision. In this screened version the absolute external spin is no longer an independently readable logical degree of freedom; an external relational frame would have to be supplied separately and protected with its own resource constraints. It is therefore possible to protect the internal reference exactly, but not to hide a nontrivial collective physical spatial spin on the same fully erasure-protected code without extra structure.

The result is a common microscopic spin/exchange architecture that separates spatial rotation from internal group representation, supplies a specific mixed-field response and an exact screening option. The group labels alone do not derive Yang-Mills dynamics, observed chiral matter or gravity. The required next physical ingredient is reciprocal links between the internal multiplicities, with locally gauge-invariant matter exchange and a surviving external frame.

Primary context: covariant approximate QEC https://arxiv.org/abs/1902.07714; physical quantum reference frames https://arxiv.org/abs/2007.09154; 600-cell binary icosahedral geometry https://arxiv.org/abs/quant-ph/0608117 and https://math.ucr.edu/home/baez/icosahedron.pdf. Standalone internal.py passes with NumPy/SciPy/SymPy.
