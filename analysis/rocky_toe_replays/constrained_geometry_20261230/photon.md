# Ordinary Villain with reciprocal mobile rotor matter: uniform monopole bound and exact screening falsifier

Intake: master eec4bbbcfa7079ae206f69653f8267461826136e (Pass 13147 reservation) and the preceding Pass 13140–13146 reports. In particular Pass 13142 shows a reciprocal phase-number/electron lump experiment; Pass 13143–44 calculates a filled-sea response and its normalization drift; Pass 13145–46 studies native compass, Wilson chiral boundary and exact neutrality of gaps. None of those is a proof of a fixed-coupling dynamical compact photon. Our previous ordinary pure Villain result (reciprocal_frames_20261229/photon.md at 37ecda5) used the decoupled Gaussian exact sector and integer monopole gas. Its matter extension was only bounded nonextensive reweighting. This packet removes that limitation for **extensive positive-character compact rotor matter**, not chiral fermions, and gives a rigorous obstruction to identifying the rare-monopole and Wilson-perimeter certificates with a photon pole.

Primary references: [Guth, Phys. Rev. D 21, 2291 (1980), Theorem II](https://doi.org/10.1103/PhysRevD.21.2291) gives the pure weak-coupling Wilson lower bound; [Fröhlich–Spencer, CMP 83, 411–454 (1982)](https://doi.org/10.1007/BF01213610) proves the deconfining massless phase; [Garban–Sepúlveda, Improved spin-wave estimate for Wilson loops in U(1) lattice gauge theory](https://arxiv.org/abs/2107.04021) quantifies weak-coupling corrections; [Villain Action in Lattice Gauge Theory, JStatPhys (2025)](https://doi.org/10.1007/s10955-025-03420-1), Corollary 1.6, proves plaquette monotonicity via Wilson heat-kernel approximation, consistent with the elementary duplicated-torus proof below. [Gauge Field Marginal of an Abelian Higgs Model](https://doi.org/10.1007/s00220-024-05008-4) treats positive-weight matter loop expansions more generally. The known pure Coulomb-phase theorem is not a novelty claim.

## 1. Real-source partition positivity through reciprocal electric worldlines

Let A in T^E, n in Z^F, F=d_1 A+2πn. For positive plaquette couplings beta_p, an ordinary Villain action is (1/2) ∑_p beta_p (F_p+b_p)^2. Add any finite number of compact matter phase fields phi_a in T^V with integer signed charges q_a, hopping weights h_{a,e}(vartheta)=exp(kappa_{a,e} cos vartheta), kappa>=0, and argument vartheta=d_0 phi_a+q_a A+a_a. More generally each h can be any even, nonnegative integrable periodic weight with nonnegative absolutely summable Fourier coefficients. The shifts b and a are real background plaquette and matter twists. All compact gauge and matter variables are integrated; link phases are not prescribed. Gauge invariance follows for A→A+d_0 chi, phi_a→phi_a-q_a chi. Real-source partition Z(b,a)>0.

Expand the heat kernel and matter weights in Fourier series and integrate A and phi_a. With ℓ∈Z^F the dual electric sheet, j_a∈Z^E the matter worldline currents, and c_{a,e}(j) their nonnegative Fourier coefficients (I_j(kappa) in the rotor case), the exact finite-volume representation, omitting shift-independent factors, is

    Z(b,a)= ∑_{ℓ,{j_a}} exp[−(1/2)∑_p ℓ_p²/beta_p] ∏_{a,e} c_{a,e}(j_{a,e})
                 exp[i〈ℓ,b〉+i∑_a〈j_a,a_a〉],
    d_0^T j_a=0,   d_1^T ℓ + ∑_a q_a j_a=0.

In particular each matter history closes and is the charged boundary of an electric sheet jointly with all other histories: the gauge and matter contributions are reciprocal, not independent external probes. The sheet sum and current sum are fully extensive. Triangle inequality and positivity of the direct integral give 0<Z(b,a)≤Z(0,0) for real sources. This works at arbitrary charges, hopping strengths, volume and temperature lattice step. Fermion determinants, finite-density sign problems, complex Berry weights and arbitrary interactions without nonnegative character expansion are not covered.

## 2. Uniform interacting sub-Gaussian curvature and improved path threshold

Let B=diag(beta_p). Complete the square in the *original* F integral, keeping the matter action intact:

    E exp[t〈v,F〉]= exp(t² v^T B^{-1}v/2) Z(−t B^{-1}v,0)/Z(0,0)
                  ≤ exp(t² v^T B^{-1}v/2).

This directly proves the full curvature MGF bound in the coupled theory, including all harmonic sectors and monopole configurations; no need to condition on zero curvature or drop an extensive Radon–Nikodym factor. For m=*d_2 n=*d_2 F/(2π), put v=d_2^T *^{-1} f/(2π). At uniform beta,

    E exp[t〈f,m〉] ≤ exp[t² ||d_2^T *^{-1}f||²/(8π² beta)].

Same occupancy proof as earlier, ||d_2||²≤16: for any N distinct dual edges and their assigned signs, event f_e m_e≥1 on all N has probability at most exp(−π² beta N/8), and arbitrary occupation adds 2^N. A single cube has squared incidence norm six, so probability of a nonzero monopole on it is bounded by min(1,2 exp(−π² beta/3)).

**Sharper simple-path bound.** On the 4D dual cubic graph (periodic extents ≥2), let f be supported on a simple path of length N, f_e=±1. The number of cofaces incident to each edge is six. Expand squared discrete curl: ||d_1 f||² equals 6N plus twice the signed sum over cofacial edge pairs. There are at most N−1 adjacent pairs, since a simple path cannot revisit a vertex, and any consecutive perpendicular pair shares one face. Opposite pairs number at most 3N, since an edge has one opposite edge in each of its six incident faces and each pair is counted twice. Thus norm²≤14N−2≤14N. The dual Hodge identification gives the same norm for d_2^T *^{-1} f. Chernoff with the sharper denominator and summing signs, then at most 8·7^{N−1} rooted simple paths, gives

    Pr(some occupied simple length-N path from vertex) ≤ min(1,(8/7)[14 exp(−π² beta/7)]^N).

Sufficient threshold beta>7 log14/π² = 1.87174688636, an improvement over 2.13913929869 from the worst-case 16N norm. For directed current-consistent paths use one sign choice and threshold 7 log7/π² = 1.38013343695. This controls large connected occupied support and noncontractible paths in finite tori; the union bound over roots contributes only volume. It is not a measurement of critical beta or proof of photon spectral convergence. Anisotropic beta_p formula holds exactly, but the crude bound degenerates for beta_spatial→0 in a continuous-time Hamiltonian limit.

## 3. Exact sheet/field covariance duality and screened charge-current Ward bound

The symmetry under simultaneous sign reversal means all three centered quantities F, ℓ, j have zero means at zero source. Differentiate log Z(b,0) twice in b. In original variables the result is −B+B Cov(F)B; in positive-character variables it is −Cov(ℓ). Therefore

    Cov(ℓ) = B − B Cov(F) B,     0≤Cov(ℓ)≤B,   0≤Cov(F)≤B⁻¹.

Define total charged worldline J_mat=∑_a q_a j_a. Since J_mat=−d_1^T ℓ in every configuration, not just on average,

    Cov(J_mat)=d_1^T Cov(ℓ)d_1
              =d_1^T B d_1−d_1^T B Cov(F) B d_1,
    0 ≤ Cov(J_mat) ≤ d_1^T B d_1.

For uniform beta and momentum k this bounds the *screened total-current susceptibility* by beta |k_hat|² on transverse modes, exactly zero on gauge longitudinal modes, including arbitrary extensive matter densities in the positive-character model. Mixed response is similarly fixed: Cov(ℓ,J_mat)=−Cov(ℓ)d_1. In original variables the same identity follows from shifting integration variable A by an external h, sending b→b−d_1 h and a_a→a_a−q_a h. This is a nonperturbative reciprocal consistency bound, not the irreducible current polarization (which can be nonzero in a Higgs phase); no Maxwell pole or light speed follows merely from this screened susceptibility.

## 4. Complementary Wilson lower bound at fixed coupling, and why it does not certify a photon

For pure weak-coupling ordinary Villain on Z⁴, Guth Theorem II uses our normalization beta=1/g² and establishes, for g²<0.168 (beta>5.95238), W_pure(J)≥exp[−(g²+delta g²) 〈J,Δ_1^{-1}J〉/2] for a conserved finite Wilson current, with stated dual-box boundary conditions and thermodynamic limit. Here delta g² is finite and positive in the theorem's sufficient region. In that same boundary/limit setting, dividing by the Gaussian part from the preceding exact Hodge factorization yields the complementary theta-correction bound

    exp[−delta g² 〈J,Δ_1^{-1}J〉/2] ≤ theta correction ≤ 1.

The known theorem closes the pure fixed-step large-loop **lower bound**, not the full transfer spectral problem. It does not supply a new arbitrary finite torus bound or a continuous-time Hamiltonian limit. The Garban–Sepúlveda upper bound gives additional weak-coupling correction control and established pure-phase context.

For compact rotor (cosine) matter, the lower bound survives all nonnegative hopping. The finite-dimensional Ginibre argument: on a product torus with density proportional to exp(∑ K_r cos(w_r·x)), K_r≥0 and integer characters w_r, covariance of any two cos characters is nonnegative. Duplicate x,y, set x=u+v,y=u−v (covering preserves normalized Haar); the product of cosine differences factorizes as 4 sin(a·u)sin(b·u)sin(a·v)sin(b·v). Expand exp(2∑ K_r cos(w_r·u)cos(w_r·v)): each term is a positive multiple of a square of a real u integral. Thus each cosine coupling monotonically increases any cosine character expectation. Villain factors are limits of n-fold XY convolution with K=n beta (heat-kernel limit with Fourier multiplier [I_m(n beta)/I_0(n beta)]^n→exp[−m²/(2beta)]; uniform finite-torus density limit, cf. the cited 2025 construction). Auxiliary angular variables introduce only positive cosine interactions, so monotonicity passes to the Villain limit. Taking a given matter coupling from zero to kappa yields W_matter(J)≥W_pure(J), and hence the Guth lower bound persists in the corresponding infinite-volume coupled model when limits exist. This does not establish a Coulomb **potential** at nonzero matter hopping; screening can make the potential shorter-ranged.

There is an explicit all-beta screening comparator: for unit-charge rotor at beta→0, gauge fixing the matter phase makes links independent with weight exp(kappa_e cos A_e). Any closed current J has expectation ∏_e I_{|J_e|}(kappa_e)/I_0(kappa_e). Monotonicity in beta gives this as a lower bound at every beta>0. For uniform kappa>0 and unit simple loop it is exactly exp(−|J|_1 log[I_0(kappa)/I_1(kappa)]). For charge q alone the same bound only applies to currents divisible by q (replace J_e→J_e/q); it need not bound unscreenable charge sectors. This rigorous perimeter bound from hopping is not evidence of a gapless photon.

**Exact falsifier:** take unit-charge rotor kappa→∞ at fixed finite lattice, with beta finite but in the weak-coupling region. Gauge fixing phi fixes A→0 modulo 2π; shifting n consistently gives F=2πn. All n_p become independent centered integers with distribution ∝ exp(−2π² beta n_p²). Every contractible Wilson loop is one, and curvature covariance is ultralocal, Var(F_p)=4π² ∑_n n² exp(−2π² beta n²)/∑_n exp(−2π² beta n²). There is no long-range local field-strength two-point function or propagating photon in this infinite-Higgs-coupling comparator. The monopole MGF/path bounds still hold. Therefore rare monopole loops, reciprocal current conservation, and a perimeter law together cannot imply a Maxwell pole. The construction is a limiting model, not a proof of a finite-kappa mass gap. It identifies which extra transverse spectral test must be performed.

## 5. Executable checks and limitations

Ran OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python photon.py. The finite numerical check is an actual open cube with 8 vertices, 12 edges, 6 outward faces, one 3-cell. It uses exact signed incidence and integer dual sheets ℓ. The face integers are restricted to |ℓ_p|≤5 with 32 (beta,kappa,q) settings, charges 1 and 2, and four representative larger cutoff |ℓ_p|≤6 replays. With one species, j_a is uniquely determined by sheet Gauss and has exact integer divergence zero. The computation uses Bessel weights, sheet moments, real and imaginary twists, and Fourier inversion of the integer magnetic-charge characteristic; tests the MGF maximum and covariance PSD order, total-current Ward identity, Wilson monotonicity, pure Gaussian upper bound and explicit beta→0 perimeter comparator. The frozen outputs report the finite-cutoff convergence, not a false claim of exact infinite sums. Largest observed cutoff discrepancy 7.5034e−6; maximum characteristic periodicity mismatch 9.9224e−5 (shift changes truncation domain); maximum Ward residual 6.28e−15. All assertions passed. In 14 of the 24 nonzero-hopping cases some tested Wilson expectation exceeds the *pure* Gaussian comparator, demonstrating that the pure upper bound cannot be transferred by ignoring screening. For beta=2.5, q=1, kappa=0 vs 2, monopole probability drops from .000535634 to .000041890, and elementary-face Wilson expectation rises from .846255 to .863758 (pure Gaussian .846482). The Higgs-limit variance at beta=2.5 is 2.9229e−20 with zero offsite covariance. 5760 signed paths on actual L=4 4D dual cubic torus, lengths through 150, tested the new norm bound; observed maximum norm per edge 8.75, analytical bound 14.

All the preceding MGF, covariance, simple-path and monotonicity proofs are exact for the specified unrestricted finite-volume rotor theory; finite-cutoff computations illustrate them. The complementary pure Wilson estimate explicitly invokes an existing primary theorem and is not an independent new proof. No chiral-fermion sign problem, finite-h continuous-time compact Hamiltonian photon, or fixed-kappa spectral pole has been solved. Next: derive the massless phase stability or a genuine transfer-matrix spectral test for small but nonzero charged matter hopping; separate screening from deconfinement and prove controlled time refinement; extend positivity tools only if the fermionic measure is proved nonnegative.
