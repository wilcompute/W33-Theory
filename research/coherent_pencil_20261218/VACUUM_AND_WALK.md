# Vacuum orbits, a walk filter and the limits of the triplet

December 20, 2026. Extends [the anonymous graph reconstruction](GRAPH_RECONSTRUCTION.md) at f12c514e2. These are finite models with explicit assumptions. The vacuum and kinetic energies below are proposed dynamics. No measured parameter was used to select their minima.

## 1. Two different vacuum problems

Use the graph-derived sparse axes in the 16-dimensional band, its four Clifford matrices C and the two connected components of the **axis support** graph (each K4,4). The latter graph is distinct from the 128-vertex input graph. Let z be a complex vector, n=z†z, and D the diagonal ±1 label of the two components. vacuum_landscape.py minimizes a positive linear combination of

    (n−1)², |zᵀz|², sum_a |zᵀ C_a z|², n²−(z†Dz)²,
    sum_{i≠j} Re(conj(z_i) z_j)².

This potential is invariant under the signed permutations induced by graph automorphisms. Each term can vanish simultaneously. In a zero, the real two-vectors formed by each complex component must be pairwise orthogonal. At most two can be nonzero. The second and first terms then require equal magnitudes 1/√2 and a relative phase of ±i. The D term puts both axes in one component. The C term excludes adjacent axes because exactly one C entry is nonzero on such a pair. Thus both axes lie on the same side of one K4,4. Exactly 4 × 6 × 2 = 48 projective minima result. This holds for every strictly positive choice of the five coefficients. The common phase remains free.

Each unit-weight minimum has one zero Hessian mode and a smallest positive eigenvalue of two. L-BFGS-B found a target in 128 of 128 unit-weight starts and 124 of 128 varied-weight starts. These are basin checks. Replacing D by the Clifford volume leaves 56 unordered pairs instead of 24. Deleting the last term permits continuous degeneracy. The graph does not favor a particular orientation.

### Preserving the continuous symmetry

The axis penalty changes under continuous gauge transformations. A distinct invariant_phase.py model takes just

    V = (n−1)² + 2n² − sum_{a<b}|z† C_a C_b z|².

All 21 derived generators rotate the six moment operators by real skew transformations, checked directly. In the two chiral 2 × 4 blocks let n± be their squared norms. The six moments are self-dual and anti-self-dual triples on the respective blocks. Their squared sum is twice the sum of squared Bloch-vector lengths of the two unnormalized reduced 2 × 2 matrices. Each length is at most n±, with equality at rank one for a nonzero block. Thus V≥0. Its zeros have unit norm, one occupied chirality and rank one in that block. Each component is (S³ × S⁷)/U(1) before removing the overall phase. The connected Pati–Salam action is transitive on each. Each vector orbit has real dimension nine and a 12-dimensional stabilizer. The real Hessian at a representative has nine zeros, seventeen eigenvalues 8 and six eigenvalues 16. These numbers depend on the chosen normalization. The flat directions are group directions, not nine predicted massless particles.

Both models contain the 48 sparse orientations. Only the first isolates them. Explicit pinning cannot be treated as spontaneous breaking of the full continuous group.

### An interface between the two components

Fix unit representatives l,r in opposite chiralities and restrict to z = l cos θ + r sin θ. With fixed norm and energy density |z′|²+V the reduced potential is sin²(2θ). Completing the square gives θ′=sin(2θ), tan θ=exp(2x), dimensionless tension 2, and chirality −tanh(2x). A separate one-dimensional Dirac probe with mass tanh(2x) has a localized component proportional to 1/√cosh(2x). wall_index.py checks the profile. A probe coupled to the entire chirality matrix has equal numbers of opposite signs. The localized example supplies no net family count. The fixed-norm wall is only a benchmark.

### Exact unrestricted minimum

For the same invariant potential with ordinary gradient energy, allow arbitrary paths in all 16 complex coordinates. Write a,b for the nonnegative norms of the two chiral projections, u=a+b and v=a−b. The Bloch bound above and the norm derivative inequality give, almost everywhere,

    |z′|² + V ≥ a′² + b′² + (a²+b²−1)² + 4a²b²
              = [u′² + (1−u²)² + v′² + (1−v²)²]/2.

At the ends u=1 while v goes from 1 to −1. Dropping the u contribution and completing the v square gives a lower bound [−v+v³/3] evaluated across the wall, hence 4/3. Every inequality saturates for u=1 and v=−tanh(x−x₀) with constant rank-one directions l,r in the opposite chiral blocks. Thus the global minimum for these boundary conditions is

    z = [(1−tanh x)l + (1+tanh x)r]/2,    tension = 4/3

up to translation. Its core squared norm is 1/2. The unnormalized chirality is −tanh x, giving a normalized probe mode sech(x)/√2 for the same mass prescription. The mirrored index still cancels. radial_wall.py checks the full real gradient equation ∇V=2z″ for 144 endpoint pairs and independently samples the potential bound. This result concerns the stated classical scalar functional without gauge fields, additional interactions or fermion backreaction.

## 2. Why a topological three appears and can disappear

relative_triplet.py takes the boundary of the 16-cell as the join of four signed pairs. Mark the four projective axes, impose relative cochains on the first factor of its Cartesian product with a second copy, and use real coefficients. Invariance under all independent sign flips makes the first factor a tetrahedron relative to its four vertices. The exact sequence gives H¹ ≅ R⁴/R. Its three harmonic edge patterns are differences of the tetrahedral coordinates. The other factor is contractible in that quotient. The resulting odd-minus-even index is three. The S4 action on that triplet has scalar commutant, so symmetric dynamics cannot split its masses.

The boundary and quotient are crucial. With only the antipodal action or the full even-sign action the relative Betti numbers are (0,3,0,1) and the closed ones (1,0,0,1). Their product has index zero. sign_compatibility.py exhausts 65,536 diagonal spinor sign assignments. Only 32 lift on the seed coordinates and each flips an even number of axes in every quartet. Correlations between factors do not change this index calculation because the second sphere's two cohomology classes are invariant under those even signs. The extra orientation-reversing quotient giving index three is **not** justified by the diagonal sign lifts. Marking k vertices of the contractible quotient gives k−1 relative one-modes for k>0. Marking both factors gives nine even modes. This is a cochain test, not a derivation of chiral Standard Model families. See [Kähler–Dirac topology](https://arxiv.org/abs/1806.07845) for background on the distinction between topology and a physical particle interpretation.

## 3. Direct filtering by walk delays

For the 26-regular graph let U(t)=exp(it(A−14I)). Equal-weight coherent delays 0, π/16, π/4, 5π/16 implement the selected port

    F = (I+U(π/16))(I+U(π/4))/4.

The two-spinor source has support only at −2, 2, 10, 14, 26. The first factor kills −2 and the second kills 2, 10 and 26. The surviving 14 band has unit amplitude. The 6 band, absent from this source, would have amplitude (1−i)/2. For unrestricted inputs six equal delays jπ/12, j=0,...,5, project exactly onto 14 by Fourier orthogonality.

Both counts are minimal for positive normalized sums of phase-referenced delays. Put ξ=exp(4it). The source requires vanishing moments m₁,m₃,m₄. With at most three nodes, pad to three unit roots and write their elementary symmetric functions e₁,e₂,e₃. The root polynomial gives m₂=−e₂ and m₄=e₂². Thus e₂=0, implying m₃=e₃≠0. For arbitrary inputs moments one through five must vanish, requiring six orthogonal monomials in the delay measure. These arguments allow no negative path weights or general controls.

walk_echo.py injects a multiplicative clock error while leaving the phase reference fixed. At 1% error the aggregate unwanted fraction among selected outputs falls from 0.002748 to 0.00000357 after a second pass. Light throughput relative to the ideal light component falls from 0.99679 to 0.99359. Random 1% edge deletion gives much larger mean leakage, about 0.0290 and 0.00715. These are ideal coherent port calculations. Passive loss and discarded branches must be accounted for. Source filtering alone does not forbid virtual processes at other vertices.

## 4. Mediator protection and a threshold test

Use the matrices D,W,N from affine_partner.py and Y=−iDND/c². The null relation YDY=0 keeps the tree inverse affine. There is an obstruction to enforcing this texture by an ordinary constant unitary symmetry. If left and right unitaries preserve both D and Y, they also preserve DY†D by composition. The latter is an allowed opposite-block perturbation and violates the required null relation when added to Y. This statement assumes invariant spurions and does not cover additional charges on dynamical fields or holomorphy.

null_threshold.py tests a specific toy perturbation. Add one neutral scalar with Yukawa gY and use the finite zero-momentum chirality-changing self-energy in a common mass unit,

    δM = g² Y M F(M²,m_s²) Y / (16π²)
    F(a,b) = 1 − [a log(a/μ²) − b log(b/μ²)]/(a−b).

The equal-mass limit is −log(a/μ²). This is a specified finite scalar contribution. Counterterms, external mixing, wave functions, additional fields and RG evolution are not included. For this alignment the correction lies along Y, so the block texture survives. For g=m_s=μ=1 the fractional shifts of α are approximately −13.08% at c=1 and −0.03595% at c=3. Equality of coefficients across species is not protected in this benchmark. The larger shift warrants higher-order checks. A 0.001 admixture of DY†D changes the c=1 inverse subblock by about 88% in norm. This perturbation differs from the earlier single-entry test.

lepton_response.py injects only the charged-lepton threshold into the [Pass 13010](../../analysis/PASS13010_ROUND.md) rate calculation, keeping the baseline neutrino rotation fixed. For x=1, m₁=6.1 meV, positive signs, zero initial abundance and reheating at 5×10¹⁵ GeV, the 191-degree branch moves from 0.26365 to 0.26356 times the observed asymmetry before sphaleron reshuffling. The 208-degree branch moves from 0.25108 to 0.25099. Neither benchmark repairs the deficit. This is not a joint refit or a strong-CP calculation.

## 5. A common cone and the extra-zero test

The three relative modes define four tetrahedral rows V with VᵀV=4I. Using them as spatial bond directions is an extra hypothesis. In collective_cone.py let q = F Vᵀ sin(Vk)/4. The transverse resolvent of the vector generator i[q]× determines |q|², and six small-momentum probes reconstruct the inverse spatial metric FᵀF. The symmetrized tensor generator has eigenvalues ±|q|, ±|q|/2, 0, 0. Transverse and traceless constraints retain only the first pair. These constraints and the common kinetic normalization are imposed. A separate 1% change in one tensor velocity survives at long wavelength.

There is a lattice defect. q_x at F=I is sin k_x cos k_y cos k_z, with cyclic partners. The zeros include lines. Samples with n divisible by four give 12n−8 zeros on the cubic grid. simplex_wave.py changes to a second-order model on the connected lattice generated by the three corner differences, of index 16 in the original integer lattice. With primitive phases u=(1,exp(iθ₁),exp(iθ₂),exp(iθ₃)), take q=Vᵀu/4. Then

    |q|² = 1 − |mean(u)|².

The only zero is the origin on this connected Brillouin torus. The constrained symmetric tensor has two complex amplitudes at every nonzero sampled momentum. This removes the lines in the second-order model, without claiming a single chiral first-order discretization. No nonlinear diffeomorphism algebra, dynamical metric or universal coupling has been derived. See [constraints on emergent gravity](https://arxiv.org/abs/0904.0453).

## Reproduction

Work from this directory with Python, NumPy and SciPy. Keep assertions enabled and redirect each script's stdout to the same stem with .json in UTF-8. Run vacuum_landscape, invariant_phase, relative_triplet, sign_compatibility, wall_index, radial_wall, walk_echo, null_threshold, lepton_response, collective_cone and simplex_wave. The rate test requires the full repository analysis and data folders. Other inputs include the graph, signed matrices, affine partner fixtures and previous local modules. Floating results may vary slightly by platform. No external communication or hardware is required for replay.
