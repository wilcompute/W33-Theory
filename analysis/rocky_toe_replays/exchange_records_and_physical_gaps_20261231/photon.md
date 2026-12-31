# Fixed-coupling compact photon: a uniform gapped obstruction and constructive acoustic spectral witness

This continues Jan01h photon (local Whitney reciprocal action, fixed-coupling compact magnetic susceptibility positivity) and Jan01g field (finite-graph Coulomb twist). Earlier photon work distinguished static Wilson coherence from a sharp pole and provided a Fisher saturation criterion. Repo commit searches "Yarotsky", "helicity modulus", "twist curvature", "configuration space homogenization" returned no directly relevant titles other than unrelated torus curvature and arithmetic work; not an exhaustive originality claim.

## 1. Strong-coupling obstruction upgraded to fixed nonzero coupling and all volumes

For the actual compact cosine Hamiltonian on periodic spatial cubic L³,

    H= (U/2) Σ_l E_l² − K Σ_p cos B_p,

the earlier volume-uniform magnetic inverse moment lower bound did not imply an acoustic pole. Its strong coupling counterexample had only a fixed-volume series. We can now establish an entire nonzero-coupling regime of genuine uniform spectral gaps, using the general theorem of D. Yarotsky [Ground states in relatively bounded quantum perturbations of classical lattice systems](https://arxiv.org/abs/math-ph/0412040), Theorem 1. This theorem explicitly permits infinite-dimensional site Hilbert spaces and unbounded diagonal reference Hamiltonians, with periodic cubic volumes; the gap is independent of volume. The published theorem is established mathematics, not new here. The application directly to the present rotor/Fisher diagnostic is the contribution.

Use the full unreduced Hilbert space, grouping the three outgoing link rotors at each vertex into an on-site L²(T³). Its electric vacuum is the unique product state with E_l=0. To fit the theorem's precise local-block hypotheses, select fixed Λ0={0,e1,e2,e3} and write H0=Σ_x h_x where

    h_x= U/(2 |Λ0|) Σ_(y in x+Λ0) Σ_(j=1)^3 E_(y,j)².

Each h_x is diagonal in a product basis, with unique zero block vacuum and local gap U/(2|Λ0|). Rescale the Hamiltonian by this local gap. The three elementary plaquettes rooted at x have support in this block and perturbation norm ≤3K, hence rescaled norm ≤6|Λ0| K/U. Therefore some positive ε, depending only on fixed dimension and block size, suffices for all 0<K/U<ε to yield a unique ground and a gap Δ(K/U,U)>0 independent of L. We do not compute the theorem's quantitative ε. This is strong electric coupling, not a result about all K/U.

The full angle-space finite-volume Schrödinger operator is elliptic with real bounded potential. The positive ground is invariant under compact gauge transformations (commutation with H and uniqueness, with positivity fixing the possible phase). The vacuum is therefore in the neutral Gauss sector. This sector is invariant and inherits the full gap. No gauge fixing, rotor cutoff, discarded monopoles, finite-dimensional approximation, or perturbation expansion in an extensive operator norm is needed.

Let f be a real normalized transverse link test mode and λ=||Cf||². The prior exact Ward sum rule is m1(E_f)=K c λ/2, c=<cos B_p>. The uniform gap implies

    Var(E_f) ≤ K c λ/(2Δ),
    m_-1(E_f) ≤ K c λ/(2Δ²).

Combining with the prior uniform lower bound

    c≥c_*=(sqrt(U²+K²/2)−U)/(13K)
    Var(E_f) ≥ sqrt(K/U) c_*^(3/2) λ/(2||C||)

proves **Θ(λ) electric variance and quantum Fisher information** at every fixed positive K/U in that small-coupling interval, as infrared λ→0. The compact spectral gap means the interval around ω∼√λ is empty at sufficiently small λ, not merely a pole with small residue. Yet the normalized magnetic inverse moment remains positive, m_-1(S_(Cf)/√λ)≥c_*/(2K). Thus the earlier fixed-coupling static lower bound categorically cannot certify a photon. This strengthens the fixed-volume K² expansion into a thermodynamic-phase obstruction.

For weak coupling (K/U large), rigorous Euclidean Villain nonconfinement/massless phase literature [Guth](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.21.2291) and Fröhlich–Spencer provides important precedent, but is not automatically a theorem for this specified continuous-time Hamiltonian with cosine potential, nor a quantitative residue estimate for native Whitney geometry. We do not extrapolate the strong-coupling gap into that phase.

## 2. Whitney metric: the same obstruction survives a constructive finite-local positive compactification

The preceding packet had P_N=α Σ_(j=0)^N (I−αM)^j, positive local approximation to the dense Whitney inverse. To meet the blockwise product-vacuum theorem, one needs more than global positive P_N. Choose α smaller than the previous symmetric optimal parameter to guarantee a local positive square decomposition. On the actual Császár triangles, let M=Σ_T I_T^T M_T I_T, I_T selecting the edge coordinates, every edge in two triangles. Set

    α < 1/(2 max_T ||M_T||), A=I−αM,
    A=Σ_T I_T^T (I/2−α M_T) I_T, 0≤A<I.

Then for all j,

    A^(2j) = (A^j)^T A^j,
    A^(2j+1) = Σ_T (I_T A^j)^T (I/2−α M_T) (I_T A^j).

Every matrix square has finite support at fixed degree. In particular P_N is sum of local positive quadratic electric forms, including the onsite αI term, and P_N≈M^-1 with relative error bounded by ||A||^(N+1). The finite compactification H0=(U/2) E^T P_N E is diagonal in integer electric numbers. Its local positive forms have a fixed interaction range at fixed N; distributing its onsite αI term over a common translated support block gives each local block a nondegenerate product vacuum and uniform positive local gap. This fits the same theorem on periodic *translation-invariant refinements with fixed local metric shape and finite N* (group all outgoing edge types per cell). Add small bounded magnetic cosines and obtain a uniform spectral gap in that comparator. Do not claim the result for a fully arbitrary irregular dynamical geometry, infinite N, or exact inverse with unbounded range.

This exposes a precise distinction: a noncompact Gaussian Whitney model has acoustic waves from the positive Hodge symbol, but its compactification with the same local electric metric does not guarantee masslessness at all couplings. This is not a contradiction; the two electric spectra differ qualitatively. The reciprocal metric reconstruction by itself cannot select the photon phase. Shape regularity and phase selection are separate requirements.

The actual 7/21/14 torus square decomposition is verified for five shears and six degrees, all 30 tests pass. At b=0,N=16, relative inverse error .00110477 under the conservative local parameter; at b=.9 error .742407. Local positivity margin remains strictly positive but convergence slows. Previous optimal α was faster; this α trades speed for transparent local positive construction.

## 3. An exact twist-curvature criterion and classical configuration-space repair problem

For the untruncated finite neutral compact rotor and normalized transverse f, insert a continuous electric twist,

    H(η)= H + Uη E_f + Uη²/2.

The ground energy e(η) satisfies

    e''(0)= U−2U² m_-1(E_f).

This is standard nondegenerate energy perturbation. Diamagnetic inequality e(η)≥e(0) and m_-1≥0 imply the universal bound m_-1(E_f)≤1/(2U). In the strong coupling gapped region above, the twist stiffness approaches the bare U as λ→0. A sufficiently responsive vacuum needs the opposite behavior, e''(0)<U by an O(1) amount. Static twist response is necessary but not sufficient for acoustic weight.

There is also an illuminating exact variational representation. Let ψ>0 be the real normalized angle-space ground; with ρ=ψ², the second-order ground energy for twist is

    e''(0)/U = inf_(periodic real F) ∫ ρ(θ) ||f + ∇F(θ)||² dθ.

Proof: use the ground-state transformation u→ψu, whose zero-field quadratic form is (U/2)∫ρ|∇u|², and apply it to the covariantly twisted derivative. Expand normalized variational ground amplitude to order η, u=1+iη F+O(η²). The real amplitude first derivative is zero by time reversal and simple ground state. The first-order imaginary response solves exactly this weighted Dirichlet minimization. Functions can be gauge-averaged, since ρ and f are invariant under angle gauge translations and the norm is convex. The complex quantum energy response therefore equals a classical periodic weighted corrector problem on *configuration space*. It is not a real-space material stiffness calculation: the probability measure is determined by the many-body ground state.

For a trial space F=Σ_i a_i sin(w_i⋅θ), w_i any integer closed loop vectors, define

    b_i=(f⋅w_i)<cos W_i>,
    D_ij=(w_i⋅w_j)<cos W_i cos W_j>.

The optimal finite trial yields the rigorous susceptibility lower bound 2U m_-1(E_f)≥ b^T D^+ b. The required entries are ordinary static equal-time Wilson cosine expectations (cos sums reduce to two larger closed loops). This turns missing phase information into a measurable loop Gram optimization. For any fixed bounded local loop dictionary of translated loop shapes and momentum f, b_i has leading √λ from loop cancellation. If its normalized Gram is uniformly positive on the chosen independent dictionary, then this trial improvement is only O(λ). An O(1) correction requires long loops, growing dictionaries or singular collective Gram eigenvalues. This latter statement is conditional on the Gram lower bound, not proof that finite-loop dictionaries always fail at weak coupling.

Actual compact spatial cube (eight vertices, 12 links, 5 gauge cycles) has exactly 28 simple undirected cycles, 6 of length4, 16 of length6, 6 of length8. Test all simple-loop sine correctors on full Gauss physical electric states with open fundamental-cycle cutoffs M=2,3 (3125/16807 states), seven coupling controls. Exact finite-truncation twist curvature from resolvent and from finite differences agree within 2e-6. At K=.2,M=3 the exact curvature is .9752782246 (U=1), and 28 loops recover 99.3638% of static susceptibility. At K=2,M=3 the exact curvature is .0536199663, and 28 loops recover 84.0532%; short loops alone miss a substantial response. Numerical cutoffs are controlled comparators, not a proof that the untruncated finite-cube values coincide or that a growing lattice reaches the same response.

## 4. The precise acoustic-weight equivalence and a constructive dynamic lower witness

Let μ_f=Σ_n |<n|E_f|0>|² δ_(ω_n), and m_j its moments. Put κ=√λ. For fixed U,K we have uniform m_-1≤D=1/(2U), m1≤Cκ² with C=K/2; thus m0≤sqrt(CD)κ by Cauchy-Schwarz. For any a,b>0, spectral weight outside [aκ,bκ] is bounded above by

    μ_f((0,aκ)) ≤ aκ D,
    μ_f((bκ,∞)) ≤ Cκ/b.

So m0≥cκ (Fisher target) implies that at least (c−aD−C/b)κ resides in a finite scaled acoustic band: take a=c/(4D), b=4C/c for ≥cκ/2. Conversely positive O(κ) weight in such a band directly gives Fisher scaling. This is a strict equivalence for a *band*, not a delta-function pole.

Define imaginary-frequency dynamical response

    χ_f(iν)=2∫ ω/(ω²+ν²) dμ_f(ω).

At ν=sκ for any fixed s>0, kernel ≤1/(sκ), so a uniform lower χ_f(isκ)≥η>0 implies m0≥sηκ. Conversely if there is weight hκ in a band [aκ,bκ], then χ_f(isκ)≥2h min_(a≤x≤b) x/(x²+s²)>0. These give three equivalent quantitative targets for a weighted acoustic band: √λ Fisher, band projection, or positive susceptibility at scaled imaginary frequency. Static χ(0) is insufficient. Exact synthetic spectral checks show a two-line distribution (ω=λ², residue λ²/4; ω=2, residue λ/4) with constant static inverse weight and m1∼λ/2 but Var∼λ/4 and χ(i√λ)→0. The true acoustic control (ω=√λ, residue √λ/2) has each scaled diagnostic nonzero. Neither synthetic comparator claims to model the full compact field.

The practical lower witness uses only finite moment matrices, not diagonalizing all low-energy excitations. Let A=H−E0 on the ground-orthogonal subspace, x=E_f ψ, and z_i be any finite trial vectors orthogonal to ground, e.g. odd Wilson sine excitations. For ν>0,

    χ=2<x,(A+ν² A^-1)^-1 x>.

Restrict the variational inverse to trial subspace y=Σ_i a_i A z_i. Writing t_i=<x,A z_i>, Q_ij=<z_i,A³ z_j>+ν²<z_i,A z_j>, obtain rigorously

    χ(iν) ≥ 2 t† Q^+ t.

This is a computable **lower** witness on the spectral function, involving only Hamiltonian moments up to order three. It is valid with no prior spectral-pole ansatz (and requires only finite moment domain, e.g. smooth Wilson functions on compact torus). Unlike a fit to Euclidean decay or an upper-bound sum rule, finding a nonzero uniform lower at ν=s√λ using growing Wilson loop trial spaces would prove genuine acoustic spectral support. This gives a direct optimization programme for the native compact model.

The verifier compares exact resolvent response and lower Ritz bound using 6/22/28 cube Wilson sine vectors at four frequencies .25,.5,1,2 in all seven couplings/cutoffs, 84 dynamic inequalities. All pass. This computation tests the certificate mechanism, not its thermodynamic weak-coupling scaling. A sharp pole still requires further concentration (e.g. earlier Fisher saturation or vanishing relative width); finite band weight alone establishes only acoustic-scale support.

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python photon.py > replay.json. All artifact inputs are self-contained. The decisive remaining target is a volume-uniform positive scaled-frequency Ritz lower bound at fixed weak coupling on a native refinement, while preserving gauge consistency and controlled truncation. No complete photon derivation, continuum TOE or fundamental coupling selection is claimed.
