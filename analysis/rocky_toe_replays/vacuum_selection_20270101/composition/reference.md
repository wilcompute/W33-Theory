# Invariant interactions select a common complex orientation, and finite evidence cannot certify its scalability

Two new approaches to the previous composition obstruction. An O(2)-invariant **two-body exchange parent** can select the shared real phase code on bounded-degree triangle networks, without choosing any absolute sign. A separate **exchangeability theorem** classifies all infinitely extendible real reference models that are operationally independent to every local real measurement, explains why pair correlations alone cannot certify scalable alignment, and provides exact finite indistinguishability counterexamples.

Prior source-fusion result (Life v0.200) says independent unknown complex data cannot be exactly realigned after preparation with probability greater than 2^(1-k), even allowing joint maps. Life v0.199's `composition_foundations_20270101/outside/composition.md` gives hidden orientation-correlation cost and tree-gate preparation. The December `coherent_growth_20261231/alignment.md` gives a supplied dissipative voter process on decoded flag variables. Here we ask how **the reference itself** might be selected by invariant energetic interactions before unknown data are created, and how to distinguish genuine scalable orientation from near-perfect finite agreement.

## 1. A local orientation-selecting exchange with no supplied imaginary axis

On two real d-dimensional factors use the two real operators

    F = SWAP,
    Q = |Omega><Omega|, |Omega> = sum_a |aa> (unnormalized).
    h(lambda) = [(1-lambda) F +(1+lambda) Q]/2.

They commute with O tensor O for every real orthogonal O. They are an exchange and the contraction defined by the real Euclidean inner product, with no complex plane or orientation specified. Lambda is a supplied positive dimensionless control. Q is not just SWAP, and the pair Hamiltonian h is an ansatz, not uniquely determined by invariance.

For independent identical complex densities sigma=R+iA, R real symmetric and A real skew,

    Tr(F sigma tensor sigma)=Tr(sigma^2)=||R||_F^2+||A||_F^2,
    Tr(Q sigma tensor sigma)=Tr(sigma sigma^T)=||R||_F^2-||A||_F^2.

Both Tr(sigma sigma^T)>=0 (product of two PSD matrices) and Tr sigma^2<=1. Write x=||R||_F², y=||A||_F²; then x>=1/d, y<=min(x,1-x), and h's mean energy is x-lambda y.

For **even d=2m**, 0<lambda<1, the exact lower bound is (1-lambda)/d, attained precisely by R=I/d and y=x=1/d. Positivity of sigma=(I+iB)/d, B=d A, implies real skew B has singular values <=1. The saturated Frobenius norm d forces all singular values one and therefore B²=-I. Thus **the Hartree minima are exactly orthogonal complex structures**, not supplied frame choices. Their manifold is O(2m)/U(m), with conjugate points B and -B. At lambda>1 the lower bound becomes (1-lambda)/2, attained by pure state of form (u+i v)/sqrt(2) with u,v real orthonormal. Such a minimizer selects only a real two-plane, not a full d-dimensional complex structure when d>2. At lambda=1 the two bounds coincide and further minima occur. Lambda=0 does not force imaginary norm saturation.

This is not yet a bounded-degree d>2 ground-state theorem. For normalized complete graph energy one can invoke infinite complex quantum de Finetti on permutation-symmetrized real ground state sequences: product/conjugate-mixture trials give the upper bound; subsequential marginals have de Finetti mixtures and their two-body energy gives the same lower bound. Any minimizing large-N limit is supported on the corresponding Hartree minimizers. Finite-N entangled states can beat the product bound; e.g. N<=d fully antisymmetric multipartite state has F=-1,Q=0 on each pair. The symmetry and all-to-all hypothesis of this mean-field statement must not be replaced by local spacetime geometry.

## 2. Exactly local d=2 selection on triangular networks, not bipartite networks

For d=2, expand the invariant pair operator:

    h = (I+X_i X_j+Z_i Z_j-lambda Y_i Y_j)/2.

The individual Y is imaginary Hermitian in the original real basis; its sign can be reversed by a reflection. The Hamiltonian is real and no term selecting either Y eigenstate is inserted. This is a rotated XXZ spin Hamiltonian with positive transverse exchange and negative longitudinal coupling, a known condensed-matter class. See e.g. the [triangular XXZ phase diagram study](https://www2.riken.jp/lab-www/cond-mat-theory/momoi/articles/jpsj.61.3732-1.pdf) and [frustration background](https://doi.org/10.1063/1.2186278); the novelty here is its exact real-reference interpretation and size-uniform local parent argument.

For complete K_N, collective spin S=(1/2) sum_a sigma_a gives exactly

    H = binom(N,2)/2 - N(2-lambda)/4 + S² - (1+lambda) S_Y².

In spin j the lowest eigenvalue apart from the constant is j-lambda j², at m_Y=±j. This concave function of j minimizes at jmin=(N mod 2)/2 or jmax=N/2. Hence fully aligned Y-polarized ground iff lambda>1/(jmax+jmin): 2/N for even N, 2/(N+1) for odd N, with coexistence at equality. In the aligned phase the complexified ground is span(|+Y>^N,|-Y>^N), exactly the previous two-dimensional real common-J code. Both signs stay degenerate. Its maximally mixed real ground state is the perfectly aligned reference used in the previous source-fusion theorem; every real product effect still factors.

For N=3 and 1/2<lambda<1 the local triangle ground is exactly this two-dimensional subspace. Its excitation gap is delta=2 lambda-1; maximal shifted eigenvalue M=2(1+lambda). Let G be a connected hypergraph of triangles with bounded number incident at each vertex, counting each edge as many times as it occurs in triangles. Add the three invariant pair terms per triangle. If P_T is its aligned projector and E_T the ground energy, then

    delta (I-P_T) <= H_T-E_T <= M (I-P_T).

The P_T all commute (diagonal in joint Y eigenbasis, independent of orientation labeling), and intersection of their + spaces on a connected network is exactly global alignment. Summation proves exact two-dimensional real ground and **uniform gap >= delta** at any volume, with finite local coupling strengths and no supplied global alignment projector. It is frustration-free after local triangle-ground shifts, though not bondwise frustration-free. This proof includes corner-sharing triangle chains and any triangle-edge cover of a periodic graph with bounded multiplicity; a triangular/FCC network is a natural example. We do not derive the graph or lambda.

The identical microscopic interaction has a structure-sensitive failure. In one Y-spin-flip sector on any graph, subtract energy of all-aligned state. A broken bond costs lambda, transverse part moves flip with amplitude one, so exact one-magnon operator is

    H_1 - E_aligned = lambda D_degree + A_adjacency.

For d_regular regular bipartite graphs, min A=-d_regular, so energy d_regular(lambda-1) is negative for every lambda<1. Hence all-aligned state is NOT ground on any such graph in the interval where triangle networks rigorously select alignment. This applies to an even cubic ring and periodic simple cubic graph with bipartite parity, as well as Heawood.

In the project's toroidal dual pair, the Császár primal adjacency K_7 selects aligned reference for lambda>1/4; tetrahedral K_4 for lambda>1/2. The Szilassi's Heawood graph is 3-regular bipartite, and rejects it for lambda<1. Same real invariant swap/contraction rule, opposite energetic order on the two dual graphs. This is an actual operator-spectrum distinction rather than a count of vertices/faces. It doesn't explain which geometry is selected by nature.

## 3. A uniform gap is insufficient at nonzero temperature

For a corner-sharing triangle chain of T triangles adding two new vertices at each step, let C=sum_T (I-P_T). Its exact classical spectrum multiplicities are 2 binom(T,j) 3^j: after choosing spin at the root there is one alignment-preserving assignment to a new triangle's two vertices, and three defective assignments. Thus Tr exp(-b C)=2(1+3 exp(-b))^T.

The quantum shifted Hamiltonian obeys delta C <= H-E0 <= M C, so eigenvalue min-max and thermal trace give

    (1+3 exp(-beta delta))^(-T) <= p_ground(beta)
       <= (1+3 exp(-beta M))^(-T),

where p_ground is probability of the exact two-dimensional reference code in the finite Gibbs state. For any fixed finite beta, even the upper bound tends to zero exponentially with T despite the uniform gap. To keep global reference acceptance fixed nonzero requires beta at least (log T+O(1))/M; beta=(log T+O(1))/delta suffices. At zero temperature a real mixed aligned ground can then be used *before* unknown data preparation, but a time-independent isolated unitary cannot cool arbitrary mixed initial references for free. A bath, dissipation/resource state, and a preparation rate remain missing. This is a finite-temperature falsifier of an unrestricted gap-implies-perfect-clock argument.

## 4. Classify anonymous infinitely extendible references (no supplied pair Hamiltonian)

Use a different hypothesis: there is a projectively consistent family rho_n of real density matrices, invariant under all coordinate permutations, whose real local product effect probabilities factor. This is infinite exchangeability, not a consequence of local graph dynamics. Complexify the real density matrices to ordinary complex PSD operators. The complex quantum de Finetti theorem provides the unique measure mu on complex single-site density matrices sigma such that rho_n=integral sigma^tensor n dmu for all n. Reality implies mu invariant under entrywise conjugation by uniqueness. This does NOT claim the real quantum de Finetti theorem with measure on real states (which is false; [Caves, Fuchs & Schack](https://arxiv.org/abs/quant-ph/0104088) explicitly discuss the obstruction).

For any real symmetric observable M, local factorization on just two sites gives zero mu-variance of Tr(sigma M). Using a finite basis of such M yields Re sigma=R_0 fixed mu-a.s. Conversely this condition suffices for all real product-effect factorization. Every allowed sigma=R_0+iA with A real skew and Hermitian PSD. If R_0 invertible, equivalently B=R_0^(-1/2) A R_0^(-1/2) is a real skew contraction in operator norm; for singular R_0 restrict to its support (PSD forces no A matrix elements on its kernel). Thus an arbitrary globally correlated, locally undetectable orientation continuum can live under perfectly factorized real measurements.

For a real two-plane with locally maximally mixed state, sigma=(I+alpha Y)/2, alpha in [-1,1], with symmetric measure. A general real part (I+xX+zZ)/2 restricts |alpha|<=sqrt(1-x²-z²). Hence any nonmaximally mixed real marginal excludes |alpha|=1; globally perfect phase orientation cannot coexist with a permanently polarized local real reference marginal in this exchangeable model.

Let r=Tr(rho_2 Y tensor Y)=E alpha², and t=alpha². Projection onto all signs equal has probability

    p_n=E f_n(t), f_n(t)=2^(1-n) sum_j binom(n,2j) t^j.

Since f_n is convex on [0,1], sharp fixed-pair-quality bounds are

    f_n(r) <= p_n <= r+(1-r) 2^(1-n).

Both attained: put all mass at t=r; or put mass r at t=1 and remainder at t=0. For r=.99 and n=1000 the lower bound is about .0815, upper .99. Dominated convergence gives p_infty=mu(|alpha|=1); any |alpha|<1 branch has exponentially vanishing exact-alignment weight. Perfect pair alignment r=1 uniquely determines the shared maximally mixed real code family. But any r<1, however close to one, permits zero limiting alignment. A gap or almost-perfect pair check is not enough to certify exact shared-reference scalability.

### Finite audit indistinguishability of the thermodynamic conclusion

Stronger, for any finite audit horizon 2m+1, construct two distinct reference families whose ENTIRE rho_n agree for n<=2m+1, even for unrestricted joint effects, but one has p_infty>0 and other p_infty=0. Choose rational 0<epsilon<1, let t_j=1-epsilon+epsilon j/(m+1), j=0..m+1. Split the alternating finite difference weights (-1)^j binom(m+1,j) into positive and negative measures, each of mass 2^m before normalization. Both measures share exactly every moment through degree m, since the difference annihilates degree <=m polynomials. Lift to symmetric alpha=±sqrt(t_j). All rho_n Pauli coefficients through n=2m+1 depend only on those moments, so all their state matrices are identical. The measure containing t=1 has endpoint mass 2^-m; the other has none. Their common r=1-epsilon/2 for m>=1, arbitrarily near 1. First differing state at n=2m+2 has trace distance

    [(m+1)!/(2^(m+1))] * [epsilon/(m+1)]^(m+1),

because the only new differing Pauli coefficient is the all-Y string and its trace norm after normalization is one. This is an exact finite operational ambiguity, not merely an approximate fit or finite sample noise. Additional physical assumptions on dynamics/tail structure are required to infer the infinite conclusion.

## 5. No predefined larger-dimensional J: invariant witness and tomography

For R_0=I/d, let Y_ab=i(E_ab-E_ba) (Hermitian, imaginary) for a<b. The sum of their pair products is real and O(d)-invariant:

    sum_ab Y_ab tensor Y_ab = F-Q.

For latent orthogonal skew contraction B, expectation of this pair witness is

    W = 4/d^2 sum_(a<b) B_ab² = 2/d² ||B||_F² <= 4 floor(d/2)/d².

For even d, maximal witness forces B²=-I a.s., selecting some genuine full complex structure without a preferred sign or axes. For odd d, at most d-1 singular directions can saturate; one neutral real direction is unavoidable. Requiring O(d)-invariant distribution yields unique Haar orbit of saturated maximal B (O(d)/U(d/2) for even d; odd partial complex structure plus neutral line); still no fixed global J value. Haar second moments have diagonal E B_ab²=1/(d-1) (even d), 1/d (odd d), off-diagonal zero by coordinate sign reflections. A finite signed-permutation orbit of block J matrices reproduces the same pair law exactly, though not the full Haar distribution.

The resulting pair density is

    rho_2 = [I + (F-Q)/c]/d², c=d-1 (even), d (odd).

It has three eigen-subspaces: |Omega> with numerator c+1-d; symmetric traceless c+1; antisymmetric c-1, over denominator c d². A prescribed fixed J_0 test has correlation only 2/[d(d-1)] for even d even though W is maximal. Thus maximally developed hidden orientation does not imply that an externally chosen complex frame is already shared.

For a single realized latent orbit {B,-B}, pair correlation coordinates are E(Y_ab tensor Y_cd)=4 B_ab B_cd/d², rank-one in the skew-vector coordinates. This determines the actual J up to global sign. Local real measurements cannot infer it, but joint pair measurements can. The observables have squared expectation 4/d² and eigenvalues 0,±1; conditional on either latent sign their outcome law is identical. Thus repeated disjoint pair trials under that same latent B allow standard finite statistical estimation, not exact orientation retrieval from a finite number of samples. Do not confuse single-latent tomography with the O(d)-averaged population's isotropic full-rank moment. Autonomous Hamiltonian tomography/communication costs remain.

## Replay and references

- `OPENBLAS_NUM_THREADS=1 python exchangeable.py` yields exchangeable.json: 16 exact rational shadow constructions through 33-site audits, explicit identical full density checks for m<=3, 660 exact convex-bound tests, complete signed-permutation orbit pair moments/eigenspace/local effect tests for d=2..8, 9 shot-noise orientation-tomography examples d=4,6,8. No web dependencies.
- `OPENBLAS_NUM_THREADS=1 python parent.py` yields parent.json: 35 complete graph spin-spectrum checks n2..8, 16 triangle-cactus full quantum spectra and 80 Gibbs comparisons, 21 one-magnon graph controls including Heawood and K7, 24 even-dimensional Hartree minima and random controls, exact analytical proofs above and floating replay within explicit tolerances.

Established primary literature: complex de Finetti with real counterexample [Caves–Fuchs–Schack](https://doi.org/10.1063/1.1494475), [finite symmetric quantum states](https://doi.org/10.1063/1.2146188), and the XXZ citations above. Repo search identified prior real local tomography/alignment, previous source-fusion theorem, general de Finetti in replica-vacuum work, and decoded-flag voter consensus; no claim to discover those known results. The new contribution is the scalar hidden-mixture classification and finite-shadow/scale bounds in this reference application, plus the concrete swap/contraction Hamiltonian and geometry discriminator with an exact local parent and finite-temperature caution. No TOE, physical cosmological temperature or metric, real-versus-complex experimental verdict, selected microscopic coupling, or actual autonomous state preparation rate follows automatically.
