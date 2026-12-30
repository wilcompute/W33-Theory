# Finite-coupling Higgs falsifier: exactly unwrapped Villain matter and a uniform visible transfer gap

Intake: master cd7c9645e50dfe5f476d8c7e41a2dc4230aca8db (Pass 13147), with its free-length/clock relation and supplied Einstein and continuum matter comparator. The preceding constrained_geometry_20261230/photon.md proved a uniform sub-Gaussian field-strength bound for extensive positive-character charged matter, an occupied-monopole path threshold beta > 7 log(14)/pi^2, and a Wilson perimeter lower bound. However, the explicit no-photon example was only the infinite charge-one hopping limit. This packet proves that the same failure of the Coulomb diagnostics holds at **finite, fixed couplings**, with all compact curvature sectors present, using charge-one Villain matter instead of a cosine hopping weight. This is not a claim that the Higgs mechanism is novel. It is a quantitative elementary certificate usable in the project's reciprocal gauge tests.

Primary context: [Fradkin–Shenker, Phys. Rev. D 19, 3682 (1979)](https://doi.org/10.1103/PhysRevD.19.3682); [Osterwalder–Seiler, Gauge field theories on a lattice (1978)](https://doi.org/10.1016/0003-4916(78)90039-8) on positivity and Higgs; [Chandra–Chevyrev, Gauge field marginal of an Abelian Higgs model (2024)](https://doi.org/10.1007/s00220-024-05008-4) on positive Villain matter expansion; [Rebeschini–van Handel, Comparison Theorems for Gibbs Measures](https://arxiv.org/abs/1308.4117) for Dobrushin comparison methods. The recent primary [Correlation decay for U(1) lattice Higgs theory: the case of small mass](https://arxiv.org/abs/2509.19176) proves stronger small-mass results in a lattice Higgs regime by cluster expansions; our elementary discrete-Gaussian estimate is deliberately conservative and restricted to the specified double-Villain formulation.

## 1. Exact Gaussian/defect decomposition before any thermodynamic approximation

Consider an oriented finite four-dimensional cubical lattice with D the plaquette-edge curl. Use compact link A, compact phase phi of charge one, plaquette integers n and link integers m. Both the plaquette and matter action are Villain:

    S = beta/2 ||D A + 2 pi n||^2
      + kappa/2 ||A + d phi + 2 pi m||^2.

All integers and phases are summed/integrated. Gauge fix phi to zero by a compact gauge transformation, relabeling n,m appropriately. Since charge one gives a complete angular gauge fixing, no residual finite gauge group remains. Now unwrap X=A+2 pi m in R^E, replacing n by n-Dm. The result, including all global sectors from the original integral, is exactly

    S = kappa/2 ||X||^2 + beta/2 ||D X + 2 pi n||^2.

Write M=kappa I+beta D^T D, x=beta/kappa, L=D D^T, B=(I+x L)^-1. Complete the square:

    S = 1/2 (X+2 pi beta M^-1 D^T n)^T M
                (X+2 pi beta M^-1 D^T n)
        + 2 pi^2 beta n^T B n.

Thus eta=X+2 pi beta M^-1 D^T n is a centered Gaussian with covariance M^-1, independent of the integer field n. The latter is a correlated, unrestricted discrete Gaussian exp(-2 pi^2 beta n^T B n). In particular

    F = D X + 2 pi n = D eta + 2 pi B n,
    Cov(F) = (I-B)/beta + 4 pi^2 B Cov(n) B.

The first term is the exact massive Gaussian comparator, the second contains the genuine compact defects. If d2 is the cube-plaquette incidence, d2 D=0 implies d2 B=d2: monopoles d2 F/(2 pi)=d2 n are exactly carried by the integer component. Neither monopoles nor nonzero magnetic flux sectors are deleted. The n variables are not constrained to be closed. The conditional local gauge-invariant magnetic observable at a spatial plaquette is f_p(A)=E[F_p|A], a bounded smooth periodic function obtained from its heat kernel. For different plaquettes its covariance is exactly the F covariance, since the original plaquette integers are conditionally independent given A. Same-plaquette variance adds only a contact term.

## 2. Uniform discrete-Gaussian conditional variance and transport

The conditional law of n_p with the other integers fixed is

    Pr(n_p=s | n_{not p}) propto exp[-a_p(s-theta_p)^2/2],
    a_p=4 pi^2 beta B_pp,
    theta_p= -sum_{q!=p} B_pq n_q/B_pp.

For any a>0 and arbitrary center theta, by translation and reflection reduce to theta in [0,1/2]. Compare all probabilities to the unnormalized weight at the integer zero. The nearest pair {0,1} has squared distance 1/4 to midpoint 1/2; the remaining pairs {-r,r+1}, r>=1, have squared distance (r+1/2)^2. Each of their probabilities is at most exp(-a r^2/2) using the zero weight denominator. Consequently

    Var(n_p) <= 1/4 + 2 sum_{r>=1} r(r+1) exp(-a r^2/2)
             <= V(a) = 1/4 + 4 z/(1-z)^3,    z=exp(-a/2).

This bound is uniform even for half-integer centers, where the strong-confinement variance approaches 1/4 rather than zero. The family is stochastically ordered in theta by its increasing likelihood ratio, so its 1-Wasserstein distance for absolute difference equals the difference of its means. Exact differentiation gives d mean/d theta=a Var. Thus altering neighbor q by one unit changes the conditional law of p by at most

    C_pq = 4 pi^2 beta |B_pq| V(a_min),     C_pp=0.

Here a_min=4 pi^2 beta/(1+24 x) is a volume-independent lower bound, since a 4D plaquette has four edges, each incident upon six plaquettes, and ||L|| <=24. The same variance bound holds with an arbitrary added external linear field. An additive h n_j changes only the j-th conditional law, by Wasserstein distance <= V(a_min)|h|.

For clarity, the covariance comparison follows directly from stationary heat-bath coupling, without assuming bounded integer spins. Keep the two marginals stationary at fields zero and h n_j, update a random site in both copies with monotone common-quantile coupling. A stationary joint coupling exists by averaging the joint laws; tightness and uniform integrability follow from fixed finite-volume Gaussian-tailed marginals. At stationarity, mean coordinate differences e_p obey e<=Ce + V(a_min)|h| delta_j. If the row norm of C is below one this gives e<=V(a_min)|h|(I-C)^-1 delta_j. Divide by |h| and differentiate the finite-volume means, which are analytic near h=0. Entrywise,

    |Cov(n_p,n_q)| <= V(a_min) [(I-C)^-1]_pq.

## 3. A quantitative exponential clustering certificate at finite beta and kappa

Use distance d(p,q) in the graph of plaquettes sharing an edge, weighted row norm ||R||_mu=max_p sum_q exp(mu d(p,q))|R_pq|. It is submultiplicative by triangle inequality. The diagonal of L is four; absolute off-diagonal row sum is at most twenty (periodic extents >=3 or usual open boxes). Every such off-diagonal has distance one, giving ||L||_mu <= 4+20 exp(mu). For

    r = (beta/kappa)(4+20 exp(mu)) < 1

the Neumann series yields ||B||_mu <= 1/(1-r), ||B-I||_mu <= r/(1-r). Therefore

    c = 4 pi^2 beta V(a_min) r/(1-r) < 1

is sufficient for the preceding comparison, and the exact curvature covariance satisfies

    ||Cov(F)||_mu <= r/[beta(1-r)]
                    + 4 pi^2 V(a_min)/[(1-r)^2 (1-c)].

For a simple explicit region choose mu=log 2, beta>=2, kappa>=1000 beta^2. Then r<=0.022, a_min>=78, V<0.251, and c<0.45 (analytic substitution using beta r<=0.044). In this region the right side is below 19. In particular, uniformly in lattice size,

    |Cov(F_p,F_q)| <= 19 * 2^{-d(p,q)}.

The bounded weighted row sum also controls a spatial Fourier transform between time-separated spatial plaquettes: their graph distance is at least their temporal separation, so every normalized spatial momentum covariance is bounded by a volume-independent constant times 2^{-t}. Taking a thermodynamic/zero-temperature limit preserves the bound wherever correlations have limits. Both original Villain heat kernels have nonnegative character expansions, giving reflection positivity and a positive transfer matrix for the gauge-invariant observables (see Osterwalder–Seiler). The time-displaced correlation of f_p (or its spatial Fourier transform) is a positive spectral mixture of exp(-epsilon t). Since all weights are nonnegative, the uniform exponential bound forces its visible spectral support to satisfy epsilon>=log 2. A massless photon with nonzero magnetic spectral weight is therefore excluded, including at small nonzero momentum. This is a **field-strength visible transfer gap**, not a proof that every sector of the full Hamiltonian has the same gap. The energy is per Euclidean lattice step; no continuous-time limit is asserted.

## 4. Exact simultaneous perimeter, rare defects, and no photon

The prior nonnegative-character real-source argument applies unchanged to the matter Villain heat kernel, whose Fourier coefficients are exp[-j^2/(2 kappa)]. It therefore retains

    Pr(nonzero cube monopole) <= 2 exp(-pi^2 beta/3),
    Pr(rooted occupied simple length-N monopole path)
      <= (8/7)[14 exp(-pi^2 beta/7)]^N.

At beta=0 after unwrapping, links X are independent real Gaussians, so a conserved integer Wilson current J has expectation exp(-||J||^2/(2 kappa)). Positive-cosine Ginibre monotonicity and heat-kernel approximation from the preceding packet imply the same lower bound for every beta>0. For unit simple loops it is a strict perimeter lower bound. In the finite example beta=3, kappa=9000, the path factor is 0.203768, the cube bound is 0.0001034464, and the per-link Wilson factor is at least 0.99994444599, yet magnetic spectral support begins at least log 2. At beta=6, kappa=36000, the path factor is 0.0029658145 and the cube bound 5.35057598e-9, yet the same visible gap holds. Increasing beta with these finite kappa values can make both monopole indicators arbitrarily small while retaining the magnetic gap.

This closes the earlier loophole that the Higgs falsifier had been merely an infinite-hopping idealization. Rare defects and deconfinement-style Wilson perimeter bounds do not determine the photon dispersion *even at fixed nonzero compact gauge and matter couplings*. The mathematical mechanism is that the Gaussian component becomes massive when matter introduces the complete positive link stiffness, and the residual integer component has a contracting conditional specification, making it exponentially clustered as well.

## 5. Executable verification and limits

The script photon.py computes exact Schur complement identities on a 24-plaquette, 32-edge 4D unit hypercube (80 integer/random real configurations, maximum relative residual 4.7424e-16). It checks 909 discrete-Gaussian conditional centers/curvatures versus the variance bound, including the sharp half-integer regime (numerical derivative residual 1.1443e-8), and evaluates 10 actual coupled five-plaquette strip sums, n truncated at +/-3 then +/-4 (maximum covariance difference 3.5548e-9). All have Wilson expectation above the independent-link perimeter lower bound and covariance PSD below beta^-1. In the certified region beta=3, kappa=9000, the strip's first-to-last plaquette covariance is -4.0879e-15 while its diagonal covariance is 0.00044381575; the Wilson expectation is 0.9993341102 versus bound 0.9993335555. Three such weighted covariance comparisons pass and seven coupling values verify the analytic sufficient constants up to beta=20. These numerical sums are finite cutoffs, not a proof of the infinite-volume result; the preceding argument is exact and volume-independent.

The user project's earlier compact Wilson/rotor results and Freudenthal native spatial geometry are separate from the cubic isotropic double-Villain model here. This is not a fixed-coupling interacting Coulomb photon construction, nor a result for chiral fermions, charge-q residual gauge groups, or the anisotropic Hamiltonian time refinement. That refinement would need new estimates for the direction-dependent temporal/spatial couplings, because the uniform isotropic large-matter condition cannot simply be carried over. Next, use the explicit Gaussian/defect decomposition to search for a screened-versus-unscreened spectral discriminator at small *nonzero* matter stiffness, including genuinely dynamical matter that does not supply a Higgs condensate by assumption.
