# Rotor dynamics, graph response, normalized flavor and quantum memory

Follow-up to [continuous phases](TOE_20261217_CONTINUOUS_PHASES.md). All quantities are dimensionless. Use Python, NumPy, SciPy and SymPy. The three scripts linked here run independently against committed inputs.

## Quantized phases

The 24 transverse phases have the induced Euclidean metric. Choose potential V=Σ(1−cos Φ_g), the [third spectral excess](TOE_20261217_THERMAL_CUBIC.md) divided by 72. Its quadratic Hessian is 30 times the transverse identity and the quartic term is −Σ Φ_g⁴/24. A continuum scalar action with kinetic coefficient F² and potential scale Λ⁴ would have mass squared 30 Λ⁴/F². The kinetic normalization and space on which fields propagate are assumptions. The thermal free energy itself is a different function.

For the actual three-boson partition function there is a related local result. Shift energies by 60. In each magnetic six-block at small flux, the formerly zero eigenvalue is Σ_triangle Φ²/36 to second order. Indeed minimizing the edge mismatch over vertex phases projects onto cycle space, and the complete-graph triangle boundary frame has eigenvalue six there. Normalizing the constant eigenvector contributes a further factor of six. Summed over blocks the small eigenvalues total s=Σ_grid Φ²/3 at quadratic order. The fixed first two moments require shifts around six to sum to −s with squared shifts summing to 12s at that order. Thus the shifted partition deficit is

    β [1−(1+6β) exp(−6β)] s + O(||θ||³).

The local free-energy Hessian on all 24 transverse directions is 20[1−(1+6β)exp(−6β)]/(3003+650 exp(−6β)+exp(−60β)). It is positive at every finite β>0.

On any of the 720 three-phase tori the chosen third-moment potential becomes

    V = 12 Σ_i (1−cos x_i) + 6 Σ_{i<j} (1−cos(x_i−x_j))
      = 75 − 3 |2 + Σ_i exp(i x_i)|².

Its unique minimum is the enhanced point. If the complex sum including the constant two is nonzero, stationarity forces every phasor parallel or antiparallel to that sum, hence each angle is zero or π. If the sum vanishes one has a global maximum. Thus no isolated stable minimum has exactly the desired non-Abelian symmetry.

[Oscillator and graph script](toe_20261217_rotor_graph.py) and [cutoff data](toe_20261217_rotor_graph.json). Quantize the restricted torus with kinetic energy pᵀ(I+J/2)p/2 and potential V, in units with ℏ=1. Fourier modes are integer triples. The single-axis hopping matrix element is −6 and the pair differences give −3. At cutoffs 10 and 12 the lowest gaps agree to 1e−8, approximately 5.244433 twice and 5.283359 once. The ground-state mean sin²((x₁−x₂)/2) is 0.04544343. This measures fluctuations of the squared coupling factor, not a coherent decay amplitude. This calculation freezes the other 21 directions. It is a finite-cutoff convergence check.

## Propagation and metric response

Use the 40 defect classes and the [verified mapping](toe_20261217_thermal_roots.json). The combinatorial Laplacian has spectrum 0,10,16 with multiplicities 1,24,15. The local wave recurrence

    u(n+1) = (2I−a²L)u(n) − u(n−1)

has support growth at most one edge per update, and all nonconstant modes oscillate for 0<a<1/2 by 4 sin²(ω/2)=a²λ. The mean mode is affine. Graph diameter two gives a very short causal regime. Continuous-time hopping instead gives nonzero distance-two amplitude at quadratic order because nonneighbors have four common neighbors.

For the [heat return dimension](https://arxiv.org/abs/1310.8109) use −2t times the logarithmic derivative of Z=1+24 exp(−10t)+15 exp(−16t). The numerical peak is 3.71848244 around t=0.25879945. The dimension is rigorously below four since each (x−2)exp(−x) is at most exp(−3), and 39 exp(−3)<2. It tends to zero at both ends. This rules out a four-dimensional heat plateau in this specific unweighted model.

As a scalar-induced metric probe take the log spanning-tree count in log conductances. This is log det' L up to a constant. With oriented incidence B, K=Bᵀ(14I+A)B=160 BᵀL⁺B. The Hessian multiplied by 25600 is 160 diag(K_ee)−K∘K by differentiating the reduced determinant. The program checks an exact integer annihilator and recovers multiplicities from traces. The scaled roots are 0,2656,3648,3776,3816,3840 with multiplicities 1,15,15,81,60,20 and both roots of x²−5416x+6305280 with multiplicity 24 each. Only uniform rescaling is null. This response alone supplies no additional exact gauge null directions or Einstein dynamics.

## A metric-independent flavor constraint

This is a separate test of the [filtered Tian–Yau family cubic](TOE_20261217_EXTENSION_AND_FULL_PAIRS.md), distinct from the 27-site symmetry calculation. See [physical Yukawa normalization](https://arxiv.org/abs/2401.15078) for context. [Verifier](toe_20261217_harmonic_flag.py) and [data](toe_20261217_harmonic_flag.json).

Given positive Hermitian family metric K, use upper triangular S with S†KS=I and positive diagonal. Under T→T(S,S,S) divide by the transformed mixed entry det S. The normalized coefficient in the flag convention transforms by

    Γ_can = Γ_hol det(K[:2,:2])^(3/2) / det K.

Indeed triangular unit shears leave Γ unchanged and diagonal scalings multiply it by S₃₃²/(S₁₁ S₂₂). The shear that gives a holomorphic normal form need not be unitary. Keep all five entries for physical tests.

For the canonical tensor T with T123=1 and entries d,e,f,g at 133,223,233,333 define H_ij=Σ_kl T_ikl conjugate(T_jkl). Then

    δ = H₃₃−H₁₁ = |d|²+|e|²+2|f|²+|g|².

Exact universality H proportional to identity forces the pure mixed tensor in this frame. Even an arbitrary off-diagonal positive kinetic matrix cannot evade that implication. For ordered singular masses from T contracted with one unit Higgs vector let D=|m₃−m₂−m₁|/||m||. The corresponding pure mixed contraction has Frobenius norm √2 and its singular vector lies on the mass plane. Distance from this sphere in the plane to the target ray is at least √(2/3)D by orthogonal projection. The squared tensor perturbation norm is at most 3δ. Singular-value contraction and tr H≤6+3δ give

    δ ≥ 2 D²/9,     (λ_max(H)−λ_min(H))/tr H ≥ D²/(27+3D²).

For the illustrative ratio 1,10,100 the fractional spread must be at least 0.0267159. The code also tests 512 seeded complex metrics and tensors. These constraints do not evaluate Γ_hol or K. The [prior homotopy recipe](TOE_20261215_NATIVE_CUT_AMPLITUDE_RECURSIVE_FAULTS.md) still requires actual matter products, a chosen extension and harmonic representatives. Singlet obstruction pencils do not determine them.

## A CSS Hamiltonian and its exact finite barrier

[Generator and decoder](toe_20261217_grid_memory.py) and [checks and syndrome table](toe_20261217_grid_memory.json). Let C be the binary [120,24,16] grid code. The 540 weight-four words span C⊥ of rank 96 by binary elimination. Use all of them as Z checks. The hull C∩C⊥ has rank ten and is spanned by its 40 weight-36 words. Use all 40 as X checks. Their columns are nonzero but identical on each of the 40 triples recovered in the triad test, giving weight-two logical errors.

To separate the 120 colliding pairs, evaluate C modulo the hull. Among 16384 patterns the maximum coverage is 80, achieved 216 times. No two suffice. For two rows that distinguish every triple, all three nonzero linear combinations must distinguish exactly two pairs in every triple, so checking only weight-80 patterns is exhaustive. Three additional rows suffice, with quotient masks 390,156,11374 in the program basis. Their minimum-weight hull lifts weigh 50,48,48.

The resulting CSS code has k=120−96−13=11. Logical X words lie in C and all 45 minimum words survive. Logical Z words have weight at least four since the hull excludes odd weights and the extra checks remove all pairs. There are 3558 weight-four logical Z supports. Thus d_X=16 and d_Z=4. All 360 single-site nonidentity Pauli errors have distinct nonzero syndromes. The JSON table keys are the two check masks as decimal integers separated by a comma, values are zero-based site and X,Z bits.

Choose the Hamiltonian Σ_checks (I−S)/2 with these redundant checks. Each first single-site Pauli costs at least 12. For each weight-four logical Z, dynamic programming over support subsets minimizes maximum syndrome weight among monotone single-site paths. 166 supports attain 12, proving a global Pauli barrier of exactly 12. One logical X has a monotone path with barrier 66. Under uniform single-Pauli proposals with Metropolis acceptance, mean proposals to the first move from the ground space at β=1 are about 1.18 million. This waiting time is not a logical lifetime. At equilibrium the logical sectors have equal Gibbs weight by commuting logical translations. The large nonlocal checks and fixed size give no scalable self-correction conclusion. Compare [size-dependent quantum memory analysis](https://arxiv.org/abs/1112.3252).
