# Reconstructing the light interaction from 1,664 unlabeled edges

December 20, 2026. Builds on [the two-slot construction](TWO_SLOTS.md), the programs published in a057c5e13 and the parallel [Pass 13009](../../analysis/PASS13009_ROUND.md) and [Pass 13010](../../analysis/PASS13010_ROUND.md) fits.

## What survives deletion of the Albert coordinates?

Starting from shell_edges.json, graph_flavor.py uses NumPy alone. It receives no octonion table, group matrices, Standard Model weights, fit parameters or labels identifying the original projectors. It recovers a four-dimensional and a sixteen-dimensional space, their cubic interaction, a 23-dimensional compact symmetry algebra, its 21-dimensional derived algebra and a 12-dimensional vector stabilizer. The last step requires selecting a vacuum. The resulting charge spectrum agrees with the previously constructed one-family representation. The construction gives an algebraic origin for two possible flavor operators. It does not explain why a physical interaction uses them.

The test is conditional on the graph and the spectral and vacuum prescriptions below. Its input graph was constructed using the Albert algebra. Relabeling and deleting coordinates test how much information that graph retains. They do not constitute independent evidence that nature uses this graph.

## From projectors to the graph

In transition_net.py the G orbits of the 64 mixed binary seeds give 256 points when signs are retained. The normalized trace overlaps are t/9 for t in {1,3,5,7,9}. The strongest distinct overlap t=7 joins two 64-point components and leaves 128 isolated vertices. Each nontrivial component is the Cartesian square of the 16-cell graph. Each of the two signed unit coordinates can move to any of its six orthogonal neighbors. Lowering the threshold to t≥5 connects all points with diameter two. The discrete Grover walk has a one-edge-per-step support bound. This finite graph supplies no continuum limit.

export_shell.py takes the 128 vertices isolated at t=7, retains only t=5 edges and permutes the vertices. The resulting graph is 26-regular, diameter three. Its adjacency A has the following spectrum, verified by integer annihilators in band_filter.py.

| Eigenvalue | −6 | −2 | 2 | 6 | 10 | 14 | 26 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Multiplicity | 15 | 76 | 12 | 16 | 4 | 4 | 1 |

Select positive eigenvalues with exp(iπλ/4)=−i. This selects H at 14 and S at 6. The positivity choice drops −2. The two selected bands are also the kernel of (A−6I)(A−14I), with gap 256 for the square of that polynomial. On this graph exp(iπA/4) is i times the Grover reflection about the mean in each of 32 four-element central orbits. sign_walk.py verifies the identity and tests Fourier routing with clock error. A continuous-time walk has no strict one-edge support bound.

## Sparse axes and the automorphism count

Recover the eigenspace projectors as polynomials in A. Signed sums and differences of two projector rows expose axes of support 32 for H and 16 for S. Normalize each nonzero entry to ±1 with a common sign convention. The H columns have disjoint supports. For S the rows are all four sign choices on each edge of two disjoint complete bipartite graphs K4,4. In the original coordinates their sides are (0–3,12–15) and (4–7,8–11). This cross pairing matters.

These are intrinsic minimal supports. In one bipartite component, suppose a linear combination uses r and s nonzero coefficients on the two sides. Edges with exactly one active coefficient contribute four nonzero entries. Edges with two contribute at least two. Thus the support is at least 16(r+s)−6rs, which achieves 16 only for a single axis. Supports add across components. For H disjointness gives the result directly.

Every graph automorphism must therefore permute the two sets of axes up to signs. Restricted to the HSS cubic, each component has a Latin table giving one H index per edge. For a fixed permutation of the four H axes and a permutation of the four sides preserving their pairing, one image on each component forces its remaining indices. graph_aut.py tests all 24 × 8 × 4² = 3,072 possibilities. It solves the sign equations over F2 and checks a representative of each consistent permutation against the actual vertex set. The five free signs preserve that set because each edge has all four endpoint sign choices and their product determines the H sign. Conversely the row inner products determine adjacency, and the rows are distinct. The action is faithful.

There are 1,536 admissible permutations, each with 32 sign lifts, giving **49,152 automorphisms**. Two S axes with identical support-overlap neighborhoods form a candidate pair. There are 4 × 6 = 24 pairs. The group acts transitively on the 24 pairs and on their 48 oriented projective choices e_i ± i e_j. No equivariant rule on this unmarked graph can select one such line uniquely.

## Cubic, stabilizer and charges

Let X concatenate H and S. The tensor sum over vertices of X⊗X⊗X equals twice the full polarized Albert norm restricted to these 20 coordinates. onsite_cubic.py checks all 8,000 entries, including the 192 nonzero entries. In the anonymous basis contract HSS over vertices and divide by the common coefficient magnitude. The resulting four symmetric matrices obey the Euclidean Clifford relations. Their product gives chirality up to sign.

Solve for block-unitary infinitesimal symmetries of this cubic. The real skew dimension is 16 and the imaginary symmetric dimension is seven. The derived algebra has dimension 21. Its generators are traceless separately on H and on the two chiral halves of S. This is the compact Pati–Salam action from the previous Spin(10) construction. Fix a candidate vector **exactly**, including its phase, in the derived action. For all 120 coordinate pairs the stabilizer dimensions are 12 for 24, nine for 32 and six for 64. The largest stabilizer occurs precisely on the equal-neighborhood pairs. cubic_symmetry.py compares the embedded algebra and its central generator with the earlier Standard Model matrices in the original basis. graph_flavor.py separately reconstructs the table on anonymous edges and repeats with two more vertex permutations.

## Two flavor directions from the same vacuum

Let R denote the eight-dimensional chirality containing v=e_i+i e_j, and let C be the even Clifford algebra acting on S. partner_orbits.py computes the spans of vC and vC′, where C′ denotes the matrix commutant. Their orthogonal projectors E and U have ranks two and four. They commute and EU is the projector onto v. The two orbits vary the weak and four-component indices separately. The following operators live on R, extended by zero elsewhere.

    B = 4E − R
    P = R − U
    T = 2P − R

B is the traceless part of E on R in units that give its complement charge −1. P is the complementary direction to the orbit of the chosen vacuum under the commutant. T has eigenvalues ±1 on R. The central generator of the 12-dimensional stabilizer restricts, up to overall normalization, to B+3T. The independent stabilizer calculation checks that equality. In conventional units B=3(B−L), T=2T3R, Q=6Y. Here B on the right of B−L denotes baryon number.

| Left-handed field convention | Count | Q | B | T | P |
|---|---:|---:|---:|---:|---:|
| up conjugate | 3 | −4 | −1 | −1 | 0 |
| down conjugate | 3 | 2 | −1 | 1 | 1 |
| neutral conjugate | 1 | 0 | 3 | −1 | 0 |
| charged lepton conjugate | 1 | 6 | 3 | 1 | 1 |

The other chirality has Q=1 six times and Q=−3 twice. The equal singlet and adjoint weights in P=(R+T)/2 follow from taking an orthogonal complement. The choice to use precisely this projector as a coupling remains an ansatz. Taking |B| for the symmetric term gives positive factors 1 and 3. A linear B coupling has opposite signs. Replacing it by its absolute value is a separate model choice.

## A five-mediator realization and lower bound

For one sector let c=|B|, p=P. The target in the three-family mediator basis is cI + i αp J, where J is the real antisymmetric unit 12 block extended by zero. Put D=diag(1,1,1,−1,−1). Stack I₂, one zero row and I₂ into a five by two matrix W. Let N=WJ₂Wᵀ. Then WᵀDW=0, hence NDN=0. The exact Hermitian pencil and inverse are

    K = D/c − i αp DND/c²
    K⁻¹ = cD + i αp N.

Coupling the first three entries through V reproduces cVVᵀ + i αp VJVᵀ. Add the sector identity shift separately. This pencil is affine in α, has determinant c⁻⁵ and has two negative signed eigenvalues. A physical mediator model would have to account for those signs and the origin of the specified coefficients.

Five is minimal under the following hypotheses. Assume a fixed full-column-rank coupling F, invertible Hermitian K₀, Hermitian K₁, and an identity F†(K₀+tK₁)⁻¹F=cI₃+tL near zero with c positive and rank L=2. The constant term requires at least three positive directions of K₀⁻¹. The first derivative gives rank X≥2 for X=K₁K₀⁻¹F. The vanishing quadratic term gives X†K₀⁻¹X=0. A totally isotropic subspace of dimension two requires at least two negative directions as well. Thus at least five mediators are needed. This does not constrain nonlinear masses, variable couplings, agreement at only one t, or the p=0 sector on its own.

affine_partner.py replays the positive singular-value construction on three stored Pass 13009 vectors. The second archived fit carries a signed mass branch, so this exercise checks its magnitude construction only. The first row at α≈10.80835 has condition number about 469 for the down-sector pencil. Perturbing one negative diagonal entry by one part per thousand changes the effective down matrix by 2.32% in Frobenius norm. This is a sensitivity test, not a new fit or a naturalness proof. It supplies no leptogenesis rate or strong-CP loop result.

## Checks on the broader construction

* **Projection and leakage.** spectral_boundary.py retains all four doublet channels and removes the five triplet channels on the projected modes. The unprojected spinor product regenerates six triplet directions. In heavy_test.py the Ward defects for virtual exchange on the four other sourced bands are mutually orthogonal and nonzero. Bandwise scalar coefficients cannot cancel them. Acting on two-spinor products with (A+2I)(A−2I)(A−10I)(A−26I)/(−9216) projects to H exactly. This additional four-hop operation is needed in that exchange model. It does not establish proton stability.
* **Families.** graded_248.py uses the complex E8 grading 78+8+81+81 with the cubic and family epsilon tensor. singlet_bridge.py checks all 24 stabilizers. The gauge centralizer has graded dimensions 13+6+6. An epsilon contraction with a single nonzero family vector gives an antisymmetric rank-two matrix. The three family labels by themselves do not yield realistic masses. commuting_248.py realizes two commuting complex sl2 triples using family and singlet directions. Their left and right doublet charge tables are identical and mirror paired. No physical chiral Lorentz embedding follows. Compare [Distler and Garibaldi](https://arxiv.org/abs/0905.2658).
* **Transport.** tangent_transport.py constructs the polar connection. holonomy_rank.py reduces its projector calculation over Q(√5) at √5=45 modulo 101. Sixteen triangle loops give rank 255 on 256 unknowns, leaving only the scalar commutant. The light interaction symmetry is a symmetry of collective modes, not a parallel symmetry of that tangent connection.
* **Optics.** exchange_device.py realizes the order-four operation as exp(iπH/2) with H=2L_y−2I for the height-three point y in orthonormal trace coordinates. It still assumes this Hamiltonian and pulse duration. The two mesh classes use 22 or 36 couplers in five or nine layers under the chosen compiler. Of 729 qutrit Pauli corrections only identity remains a Pauli for either example under the chosen ternary encoding. The prior four-SUM resource alone cannot implement ordinary Pauli-only gate teleportation. mode_sorter.py gives all 204 signed balanced couplers in five layers for 128 optical paths. A two-port layer can at most double support, so a 32-input H mode requires at least five layers in this model. The simulated mean correct-port probabilities around 99.47% and 99.58% assume 0.999 survival per active coupler and independent 0.01-radian phase noise. No hardware performance is claimed.

## Reproduction

Use this directory as working directory, Python 3.11 or newer with NumPy and assertions enabled. Set OPENBLAS_NUM_THREADS=1 for stable timing. Redirect stdout to JSON in UTF-8. All programs run without web access. To reproduce the anonymous graph run export_shell.py into shell_edges.json. Run graph_flavor.py, graph_aut.py and partner_orbits.py directly on that file. Run cubic_symmetry.py for the original-basis cross-check. Run affine_partner.py after saving partner_orbits.json. The 13 earlier programs and corresponding numerical outputs are in commit a057c5e13. Computational checks include finite-field bounds, exact small-integer identities and floating-point eigensolvers and rank tests. The latter should be independently verified before treating this as a formal proof.
