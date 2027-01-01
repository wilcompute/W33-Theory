# A relational null relay layer, and why literal null lattice records destroy the arithmetic vacuum's infrared gap

This follows the actual positive invariant point process in `realvac.py`: anisotropic arithmetic Lorentz lattices with Gram diag(1,1,1,-7), Haar probability on their compact orbit, and uniform affine translation. They have nonzero invariant pair distances, a strict dual spectral hole and hyperuniform sharp/smooth counts, but no exactly null neighbors and no intrinsic finite valency. The present result separates **bulk count records** from **conditional null exchange histories**, and computes exactly what goes wrong if both are forced into one arithmetic lattice.

Primary mathematics:
- [Benoist–Quint, Stationary measures and invariant subsets of homogeneous spaces (II), Corollary 1.4](https://www.imo.universite-paris-saclay.fr/~yves.benoist/prepubli/11stationaryII.pdf) (JAMS 26): under their semisimple connected irreducibility hypotheses, the only atom-free stationary torus probability is Haar.
- [Kelmer–Yu, Second moment of the light-cone Siegel transform and applications, Theorem 1.1 and eq. 2.10](https://arxiv.org/abs/2212.11035): arithmetic light-cone primitive-point mean.
- [Kelmer–Yu, Fourier expansion of light-cone Eisenstein series, eq. 1.7 and Hurwitz identity for R3](https://arxiv.org/abs/2209.06696): residue of the standard light-cone series.
- [Bombelli, Henson, Sorkin, Discreteness without symmetry breaking](https://arxiv.org/abs/gr-qc/0605006): context for invariant finite-valency obstructions.

## 1. Even arbitrary random finite periodic motifs cannot add null records

Let A=diag(1,1,1,sqrt(7)), Q=A^TηA with spatial-plus, time-minus η, T=R⁴/Z⁴, and Γ its integral proper orthochronous Lorentz group. A finite periodic motif consists of finitely many cosets `u_i+Z^4` in the same lattice, their affine positions being transformed by the common A and common Lorentz frame. Treat every motif point as a real raw record.

First suppose a deterministic finite motif is attached to the common-lattice compact orbit. In order for the decorated orbit to carry invariant Haar probability, its stabilizer subgroup of Γ must have finite index (the covolume scales with the index). Therefore the motif has finite Γ-orbit, hence every individual coset has finite Γ-orbit. Each integer Pell boost B_i acts on (x_i,t) by

    [[8,21],[3,8]],   det=1,   eigenvalues 8±3 sqrt(7).

For a finite-orbit coset u, there is n_i>0 with (B_i^{n_i}−I)u integral. The active 2×2 block of B_i^{n_i}−I is invertible over Q. Hence u_i,u_t are rational modulo integers; repeat for all axes. Every motif difference is rational relative to Z⁴. Since Q is anisotropic over Q by mod-8 and mod-4 descent, no nonzero rational difference can be null.

Random finite motifs do not fix this if the motif law conditional on the common unshifted reference lattice is Γ-invariant. In fact, choose uniformly an ordered pair of distinct cosets conditional on at least two cosets existing; its difference law on T is Γ-invariant. (If a reference coset is included, this also covers differences to the base.) The three Pell generators B_i alone have Zariski closure the connected Lorentz group: each infinite cyclic pair generates the associated algebraic boost one-parameter torus, their three Lie algebra boosts and commutators span the six generators of so(3,1). The standard representation is Q-irreducible; the exact associative span of products of the three boost infinitesimal matrices is all 16-dimensional M4(Q), verified in the script. Thus all the hypotheses of Benoist–Quint Cor.1.4 apply to any finitely supported symmetric probability generating this Pell subgroup. The invariant difference law is stationary, and its nonatomic part (if nonzero, normalized) must be Haar. Any atom has a finite orbit, since an infinite orbit would replicate its positive fixed mass infinitely many times; the previous Pell argument forces rationality.

For Haar-distributed difference u mod Z⁴, the event that a representative u+n is a nonzero null vector is a countable union of codimension-one algebraic zero-measure sets. For rational differences the same event is impossible by anisotropy. Therefore an invariant random finite common-lattice motif has **no exact null pair almost surely**. For a random finite motif cardinality there is no problem: condition on size ≥2, sample uniformly, and a positive probability of at least one null pair would imply positive probability that this uniform pair is null. This is a theorem restricted to the common-lattice periodic motif assumptions; it does not classify every Lorentz-invariant point process, independent overlapping lattices, nonperiodic marks or all possible quantum records.

The verifier independently checks the exact six-dimensional Lorentz Lie span, 16-dimensional associative span, 36 Pell-block nonsingularity identities and 96 rational finite-orbit recoveries. It does not numerically sample a singular stationary torus measure or prove the cited rigidity theorem anew.

## 2. Adding literal null pairs by an isotropic lattice has the opposite IR law

A second actual all-order positive stationary Lorentz-invariant process uses standard L0=Z⁴, Q0=diag(1,1,1,-1). Its arithmetic Lorentz quotient has finite Haar volume (noncompact, because Q0 is isotropic over Q); normalize Haar and then translate uniformly modulo the selected lattice as before. Its intensity is one. It contains nonzero exactly null differences. Each realization remains locally finite, although a bounded region no longer has the previous uniform count bound over all lattices because of cusps.

The dual angular reciprocal lattice is 2πg^{-T}Z⁴; g↦g^{-T} preserves the arithmetic group and Haar measure. In the conditional Fourier variance of a normalized Gaussian window f_R, each reciprocal null vector contributes exp(-R²|k|_E²); the conditional mean is constant one (so averaging the conditional variance is the entire unconditional variance, possibly plus other nonnegative shells). We calculate the null contribution exactly.

In Kelmer–Yu's light-cone mean normalization with future null coordinate v=(r n,r), r>0, n on S², the primitive ensemble measure is ω r dr dσ(n), with σ probability surface measure. Their residue ω for the standard form is

    ω = 3/G,    G = L(2,χ_{−4}) = Catalan constant.

For an independent arithmetic verification of the underlying normalized residue, the Hurwitz series for **all** integer future null points at height t is
    Σ_{t≥1} r3(t²)t^(−s) = 6 (1−2^(1−s)) ζ(s)ζ(s−1)/L(s,χ_{−4}).
Dividing out the nonprimitive scalar multiples removes ζ(s), so the primitive residue at s=2 is 6·(1/2)/G=3/G. At s=2 it is finite positive as a residue; primitive counts at even heights can be zero, agreeing with mod-4 descent.

On such v, |2πv|_E²=8π²r². For each nonprimitive multiplier j the radial integral is

    ∫₀∞ e^(−8π²R²j² r²) r dr = 1/(16π² R² j²).

By positivity/Tonelli, sum all j≥1 via ζ(2), both future and past sheets (factor 2), extending compact functions by monotone approximation. Therefore the positive null part alone gives the sharp analytic lower contribution

    Var(N_fR) ≥ Var_null = 2 ω ζ(2)/(16π² R²)
                       = 1/(16 G R²).

In our supplied unit-covolume coordinates, Poisson variance is 1/(16π²R⁴), so

    Var_null/Var_Poisson = π²R²/G ≈ 10.775082 R².

At R=1 the null part is .0682340 vs .00633257 Poisson; at R=32 the ratio lower bound exceeds 11033. This is the opposite of the anisotropic vacuum's exponentially suppressed Gaussian count variance. It is a positive additive lower bound, not an estimate of other shells. Even if those other shells give divergent variance, the lower bound still holds, but no finiteness statement about their total average is needed. The proof uses the first moment of the primitive light-cone Siegel transform rather than a simulation over a noncompact quotient. Numerically we exactly census all primitive integer null points through height 160 (independent arithmetic Möbius/Dirichlet coefficient check); cumulative count 41910 gives residue estimator 2N/T²=3.27421875 versus exact 3.27523219. Seven Gaussian radial-integral checks agree with the coefficient; Catalan's alternating series gives an explicit 2.5e−11 error bound on its numerical value.

The broader dimensional reason is that in d dimensions the Lorentz-invariant light-cone measure has dilation degree d−2, so its positive Gaussian contribution scales R^{−(d−2)}, always two powers slower than white Poisson R^−d (the specific arithmetic normalization was evaluated here only in d=4). No physical photon identification or cosmological conversion of this variance is assumed.

## 3. Controlled Pell near-isotropic limit: compact suppression is not uniform

There is an exact sequence of anisotropic lattices approaching the standard isotropic lattice in ordinary coordinate shape, without any rational null point at finite index:

    q_m+p_m√7 = (8+3√7)^m,   q_m²−7p_m²=1,
    A_m = diag(1,1,1,√7 p_m/q_m) → I.

Every A_m has the same rational anisotropy as the original (coordinate change rational in the Q Gram), so its Lorentz orbit remains compact and gives an actual invariant positive affine process. Density ρ_m=q_m/(sqrt(7)p_m)→1. Its primal invariant gap is exactly 1/q_m² and reciprocal invariant gap exactly 4π²/(7p_m²): integrality gives those lower bounds, and the vector e1+e4 attains both in absolute value (primal spacelike, dual timelike). Thus the stable invariant gap closes at rate p_m^−2. The uniform Euclidean reciprocal spacing is δ_m=2π/(sqrt(7)p_m). In fact a Lorentz boost can put that timelike reciprocal vector into its rest frame, where Euclidean magnitude attains δ_m; rapidity arcosh(q_m) is sufficient, because time component before boost is 2πq_m/(sqrt(7)p_m). Both ± of the vector then contribute to conditional Gaussian variance, giving

    sup_Λ Var(N_fR | Λ) ≥ 2ρ_m² exp[−4π²R²/(7p_m²)].

For fixed microscopic R or even R=sqrt(p_m)→∞, the lower bound tends to 2, though for each fixed m the previously derived packing bound vanishes exponentially as R→∞. Uniform suppression across the family therefore needs R≫p_m, and the order of the coordinate-isotropic and uniform coarse-graining limits matters. The script tests eight exact Pell rational pairs. Example m=3: (q,p)=(2024,765), dual angular gap 9.63693e−6, rest rapidity 8.30598; lower bound at R=2 is 1.99992339.

This is a **uniform conditional** variance penalty. We do not assert that these large-rapidity configurations have a fixed Haar probability, or that the varying compact-orbit Haar measures converge weakly to the standard isotropic quotient Haar measure. The latter is related to homogeneous dynamics and is not established here. The exact standard null-shell mean of Section 2 is a separate result.

## 4. A two-layer repair: null exchanges as relational marks, selected by volume

The anisotropic positive count process can nevertheless support **observer-conditioned null histories**, without making every relay vertex a new counted lattice point. For each ordered pair of lattice points x,y with future timelike separation v=y−x, let τ=sqrt(−η(v,v)). There are countably many such pairs. Given v, define the normalized rest direction u=v/τ, choose a measurable standard boost B(u) carrying the unit time vector to u, and define the following conditional mark consisting of four ordered null increments:

    k_i = (τ/4) B(u) (R n_i,1),   i=1,...,4

where n_i are the four regular tetrahedron unit directions, R is Haar in SO(3) and an independent fair orientation reflection can be applied (equivalently Haar O(3)). This is an actual finite conditional distribution, only on the compact little group of the supplied pair, not a frame selected from the unmarked vacuum. All k_i are future null and Σ_i k_i=v.

Unlike a freely supplied tetrahedral choice, this specific four-step mark maximizes the oriented four-volume magnitude among **all** four future-null decompositions of v. In its rest frame any decomposition is k_i=(t_i n_i,t_i), t_i≥0, Σ t_i=τ and Σ t_i n_i=0. Then

    |det(k_i)| = (∏ t_i) |det[(n_i,1)]|
               ≤ (τ/4)^4 · 16/(3√3)
               = τ⁴/(48√3).

The product bound is AM-GM, and the determinant bound follows by centering the four unit direction rows X: squared determinant=4 det[X^T(I−11^T/4)X], centered Gram trace ≤4, and determinant bounded by (4/3)^3. Equality requires t_i=τ/4 and X^T X=(4/3)I, Σ n_i=0. Those conditions force distinct regular tetrahedron directions (XX^T=(4/3)(I−11^T/4)). They satisfy exact closure. Thus the regular tetrahedral relay is forced **conditionally on choosing four null steps and maximal volume magnitude**, not a derivation of why that selection or four-step primitive is physical. The sign is fair in this parity-symmetric supplied model. Both orientations are available.

The Lorentz law is exact in distribution. For h∈SO⁺(3,1) and u'=h u,

    W = B(u')^{-1} h B(u) ∈ SO(3) little group,

since W fixes unit time. It rotates the random R by W and therefore preserves its Haar probability. Translations just shift both endpoints. Assign independently conditional marks for each ordered timelike pair of the arithmetic process: the index is countable, product measures exist, and finite-dimensional joint distributions are equivariant under the induced permutation of pairs, giving a positive Lorentz-invariant stationary **marked pair process**. No assumption of independent coordinate observer frames is used; any chosen pair supplies its own relative frame. The construction preserves the original point law exactly, since marked intermediate positions are *not* counted as new bulk records.

All intermediate vertices of the broken-null route lie within the causal diamond from x to y, since both the prefix and suffix displacements are sums of future-null vectors. An observer with declared endpoints a,b can restrict to the finite observed bulk records in that bounded diamond, and then only finitely many pairs/marks are used. For endpoints at integer-coordinate time span T along the original anisotropic lattice, the script finds at T=2,3,4,5 respectively 83,164,783,1402 records and 163,3488,21246,131027 strict timelike ordered pairs. This is finite *conditional to the observation window*, not a fixed global coordination number. Broken light paths each have zero path proper time; τ denotes their endpoint timelike interval (as in the clock comparison), not elapsed proper time along the individual null legs.

Numerical controls: 128 independent arithmetic pair relays with explicit boosts, 768 causal prefix/suffix checks, 128 Wigner comparison matrices and paths, exact determinant bound with residual <6e−15, covariance residual <3e−14 on the recorded run. 160 independently constructed nonregular relays (positive solutions of four directional weights summing to unit timelike vector) satisfy volume bound; highest ratio .898549 of optimum. These are checks of the construction and upper bound, not simulation of the Haar arithmetic ensemble.

## 5. What cannot be relaxed away: no stationary finite global degree without relational input

The earlier special arithmetic lattice Pell-stabilizer obstruction extends directly to **any** stationary Lorentz-invariant simple point process with finite positive intensity whose graph is intrinsic and equivariant in law. The Palm probability conditioned on a point at origin is Lorentz invariant (Campbell disintegration and volume-preserving group action). If there's positive probability of a nonempty finite outgoing-neighbor set, sample a uniform member conditional on that event. Its displacement law is then an invariant probability measure on R⁴ excluding zero. No such probability exists: invariance under any fixed nontrivial boost yields recurrence almost surely for that finite-measure dynamical system, but a nonzero component along one of its expanding/contracting eigenvectors is not recurrent under positive iterates. Thus the law must be supported on the boost's fixed subspace. Three boosts on distinct spatial-time coordinate planes have common fixed subspace {0}. Contradiction. This proof allows arbitrary finite random degrees, even if their mean would be infinite. It does not assume Poisson or the arithmetic lattice.

Our marked pair process deliberately does not claim all marks form a locally finite raw point process or a finite degree adjacency graph; in fact the complete timelike pair graph has infinite valency. Observer-conditioned finite diamonds avoid the contradiction because the chosen observation endpoints transform jointly. A Lorentz-equivariant choice of finite usable local edges **without such input** would violate the above result. This is the precise structural tradeoff: retaining suppressed bulk counts and exact Lorentz ensemble invariance while allowing null propagation requires relational conditioning or other departures from unmarked finite intrinsic valency, not merely an additional randomly placed atom at each lattice site.

This construction has not supplied exchange dynamics, gravity or a physical clock. It gives a genuine all-order positive count process and a conditional causal tetrahedral record geometry with independent compact mark randomness, selected by a clear extremum. Its physical origin, selection of observer pairs, consistency under quantum interventions, backreaction and total conserved stress remain open. Combining its virtual relay events with the gravitating count density would require a new law and risks undoing the spectral suppression in Section 2. No measured photon or dark-energy parameters are inferred.

## Replay

Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python markedvac.py` (NumPy, scipy, SymPy). The frozen JSON contains exact Pell and arithmetic counts, residue and Gaussian integrals, eight anisotropic limits, tetrahedral relay covariance, and finite conditioned diamond enumerations. Conditional finite controls do not substitute for the analytical use of Haar probability or the cited mean-value and rigidity theorems.
