# A common-speed concentration test from three positive Euclidean moments

The prior Euclidean filter certifies rank-two weight in a broad finite-speed window, but a broad continuum could pass it. Here is a way to test actual concentration with the same sign-free correlators, without reconstructing a spectral density.

Let dS be the positive matrix spectral measure of the centered transverse electric probe, q>0 the magnitude of lattice momentum, x=ω/q, and K_s(x)=(exp(−sx)−exp(−2sx))² for a fixed positive s. Define dM=K_s(x)dS/q, z=exp(−h x) for h>0, and G_j=∫z^j dM for j=0,1,2. These are measured by the same Euclidean three-term combination at times (2s+jh,3s+jh,4s+jh)/q. Matrix positivity requires

    [[G_0,G_1],[G_1,G_2]] ⪰ 0,
    G_0 ⪰ G_1 ⪰ G_2 ⪰ 0.

For a common candidate z*∈(0,1), D=G_2−2 z* G_1+z*² G_0 is the matrix mean-square residual. Let V be the largest generalized eigenvalue of (D,G_0) on the measured transverse subspace (compute on a positive G_0). Then the fraction of **filtered** weight outside |z−z*|<r in *any* linear combination of probes is at most V/r². In operator form this is ∫outside dM ⪯ D/r² ⪯ (V/r²)G_0. For the symmetric speed window |x−x*|<ε take r=z*(1−exp(−hε)), the smaller of the differences at the two sides. Since K_s≤1/16, the lower bound on the corresponding unfiltered absolute spectral matrix is 16q times the filtered lower bound. A lower bound on λ_min(G0)>0 and V→0 as q→0 with x* tending to a common nonzero speed therefore prove positive rank-two weight concentrating on that speed scale. This says nothing about isolated analytic poles versus a continuum whose width is o(q), nor does it eliminate invisible branches.

A useful trap: G_2−G_1 G_0^(−1)G_1 can vanish for two distinct speeds in two orthogonal polarizations. A single scalar z* and the worst-direction D/G_0 avoid that false positive. In the code choose z* = tr(G_1)/tr(G_0); optimization of the worst-direction error is not assumed. Monte Carlo needs joint covariance of all matricial moments, positivity checks, projection and size control. The algebraic certificate does not make a noisy estimator positive.

## Controls and exact finite cube

* A synthetic common line and an equal mixture of separated lines have identical G_0,G_1. The latter has worst z variance .0144. A polarization-split mock signal gives the same .0144 despite vanishing matrix Schur variance.
* With sparse numerical exact diagonalization of the same 146,327-state zero-flux component at L=2, μ=.02, q=2, s=.3, h=.5, the conventional Hamiltonian has filtered mean speed 1.5125883 and worst z variance .0011898901. The positive-moment inequality puts at least **83.56% of filtered weight** inside the common [1.11259,1.91259] speed window in either channel. The near-RK variant gives mean .7659445, variance .01435176, and only a 6.05% lower bound for its own centered half-width .4. These are finite spectral controls, not dispersion evidence or interval-arithmetic certificates.
* Reproduce with `g++ -std=c++17 -O3 ../spin1_spectra_live_regge_native_winding/spin1_exact.cpp -o /tmp/concentration-exact` and `OPENBLAS_NUM_THREADS=2 python moment_concentration.py --ed /tmp/concentration-exact`. The exact-matrix benchmark uses semigroup-vector products and Gram matrices, no sampling. For a nonbranching sampling method see [Baroni and Moroni's imaginary-time reptation](https://arxiv.org/abs/cond-mat/9808213).

This measures something the first moment, raw covariance, and even a static pinch point cannot answer: how much of the positive two-polarization response is forced into the same band as the wavelength increases.
