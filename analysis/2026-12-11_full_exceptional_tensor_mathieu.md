# 2026-12-11 — Full exceptional intertwiners, directional information, quartic Spin(10), Mathieu erasures and gauge automata

## Scope and provenance

Baseline 16116a672c8652935220d4b1e17c2edc334a80d8. Reviewed 40 latest commit subjects and 60 earlier subjects (offset 480, since Dec 4), the latest parallel pass 12886 patch, and targeted repository files/search results concerning the existing Casimir codes, Witt/Golay and gauge/geometry work. Not an exhaustive weekly patch or whole-repository regression audit. Independent server-side calculations were followed by five successful workstation replays. The results are mathematical models, not evidence of a completed physical TOE.

## 1. Exceptional one-erasure optimum

For identical irreducible physical and logical representation R of dimension d, the complementary reference–erased marginal is invariant under conjugate-R tensor R. Define c_lambda=1-C_lambda/(2C_R) and r_lambda=dim(lambda)/d^2. Charge conservation fixes the average single-site charge correlation at 1/N. Cauchy–Schwarz gives the bound from the previous pass:
F <= min_(0<=theta<1) (1-theta/N) sum_lambda r_lambda/(1-theta*c_lambda).
The extremizing distribution is proportional to r_lambda/(1-theta*c_lambda)^2. Covariant recovery makes the maximally mixed reference fidelity the minimax entanglement fidelity by convexity and group twirling. All carriers are equivalent in a cyclic eigenstate.

Racah–Speiser exact weight arithmetic (27 minuscule weights; E8's 240 roots plus zero with multiplicity 8) gives dim Hom_E6(27,27^4)=6 and dim Hom_E8(248,248^4)=16.

E6: four insertion tensors and three triple-cubic contractions have rank six. In the cyclic + sector use A=sum of insertions and B=pairing 01|23 +03|12 -2(02|13). Their orthogonal, normalized sector probabilities are (5/18,0,13/18) and (0,5/6,1/6) on 1,78,650; mixed Gram entries vanish. Every convex mixture is attained by a pure superposition. Both endpoints have charge 1/4, so the entire physical probability line is covered. The Casimir optimum p1=0.2256093541 lies on this segment (weight on A=18*p1/5). Attained F=0.79074845281. All four site certificates evaluated by sparse integer contractions.

E8: ten delta-f pairings and six fff half ladders give a positive definite rational 16x16 Gram matrix using the normalized antisymmetric bracket (f_acd f_bcd=delta_ab). Bubble, triangle and split-Casimir trace diagrams evaluate contractions without materializing a 248^5 tensor. Cyclic eigenvalue dimensions are 3,3,5,5 for +1,-1,+i,-i. The + sector has a real three-vector basis. Sector Gram matrices and explicit coefficient vectors are in the frozen data. Solve the affine sector-probability equations for a real PSD matrix X. Fix X02=-457/1000 and X12=-1/500; enclose the scalar theta root between 0.992886084810 and 0.992886084811. Rational intervals give X00 in [1.002,1.003], X11 in [.022,.024], X22 in [.236,.237], X01 in [.005,.006]. Sylvester positivity with determinant lower bound 46651/250000000 proves exact feasibility. A nonzero kernel direction of the affine equations has zero trace against the positive Gram matrix and is indefinite. Follow it to the PSD boundary, producing rank at most two. Write X=uu^T+vv^T, then u+iv is a pure complex encoding attaining the same sector probabilities. Numerical rank-two eigenvalues ~0,.40218136,1.03676813. Attained F=0.7576364267349. This is an exact existence proof with numerical representative, not an efficient circuit. More generally a compact real PSD affine feasible set with at most five independent constraints has an extreme point of rank <=2 by the support-perturbation argument r(r+1)/2<=5, allowing a pure complex realization for real quadratic observables. E8 contraction proof relies on known split-Casimir spectra, not a dense native-root tensor replay.

## 2. Directional information geometry and constrained spin two

For a centered pure real Gaussian wavefunction proportional to exp(-x^T Omega x/2), displacement QFI=2 Omega. Six directions e_i and e_i+e_j reconstruct all six entries of a positive definite spatial tensor. Shape QFI for symmetric deltaOmega is (1/2)tr[(Omega^-1 deltaOmega)^2], independently confirmed by finite differences. 20 random Gaussian controls, tomography residual 2.66e-15, shape QFI residual 3.24e-7.

For h=2Omega-I, separately supply the linearized spin-two Hamiltonian H=1/2[pi:pi-(tr pi)^2/2+h:K(h)], where
K(h)=k^2 h-kk^T h-hkk^T+kk^T tr h+I(k^T h k-k^2 tr h).
Scalar constraint C=k^T h k-k^2 tr h; momentum constraint P=pi k; symmetrized derivative gauge direction D. Exact polynomial identities certify first-class linear constraints, propagation and gauge kernel. Spectrum of K: 0 (3), +k^2 (2), -k^2 (1); TT reduction leaves two modes with omega^2=k^2. Verified symbolically and at all 124 nonzero integer momenta in [-2,2]^3. On odd cubic tori use centered difference k_i=sin(2pi n_i/L); nonzero-momentum TT count 2(L^3-1); axial low-k speeds .75683,.92073,.97739,.99397 at L=5,9,17,33. Near-zone-edge low modes remain, so no single-branch continuum assertion. Double-curl example provides a nonzero conserved TT source. Fisher shape metric is positive definite and does not itself yield the indefinite DeWitt kinetic term. No nonlinear ADM closure or derived Newton constant; the gravitational action is supplied rather than derived.

## 3. Quartic Spin(10) singlet and atomic Green zero

32 modes in 16 tensor 2, where 2 is an on-site spin-SU2 doublet (not a full Lorentz representation). Symmetric Spin(10) vector mass matrices M_a from the Clifford construction define ten pair annihilators B_a=sum M_aij c_j,down c_i,up. K=sum B_a^dag B_a is invariant under Spin(10) and spin SU2. Exact reduced 4960-dimensional Gram polynomial has roots 0,12,20,24,28,48 and multiplicities 45,3885,630,210,189,1. Full four-particle dimension 35960, zero multiplicity 31045, other multiplicities unchanged. Sparse Gaussian-integer operations have an explicit bound below 2^53; canonicalization by sum_duplicates and sort_indices is necessary before exact comparisons (corrected an initial server sparse-format issue).

H=U(n-4)^2+mu(n-4)-K has a unique symmetric four-particle ground state proportional to sum_a (B_a^dag)^2 vacuum, norm squared 7680, support 240 configurations, energy -48 and gap 20 when U=12000, mu=36083/4. The crude global K norm bound 2560 excludes all other occupations below -28. No anomalous quadratic condensate; one-body density I/8. Addition and removal are eigenstates with K=46 and 24 and weights 7/8 and 1/8 (12 direct checks on six representative modes, with symmetry giving all modes). Atomic Green function G(z)=(7/8)/(z-Delta_plus)+(1/8)/(z+Delta_minus); Delta_plus=84091/4=7 Delta_minus, Delta_minus=12013/4; hence exact zero at z=0. This is a number-conserving interaction of degree at most four, with a tuned chemical potential for the zero.

Boundary control: free SSH chain with Q=.4 I-shift. Removing the final layer moves edge weight from L-1 to L-2; does not eliminate the edge. L=16 splitting 3.60777e-7 becomes 9.01943e-7. An atomic singlet or strong-coupling projection is not enough to establish a selectively gapped chiral mirror boundary; interacting interface response, anomaly, and thermodynamic limits still needed.

## 4. Optimal higher-erasure codes via projective and Mathieu groups

For physical spin-1/2, logical spin ell and t erased sites, write m_n(j) for multiplicity of spin j in n spins, Z=m_N(ell). Permutation-averaged complementary state gives
F <= sum_j [sum_(J=|ell-j| to ell+j) sqrt((2J+1)m_t(j)m_(N-t)(J)/((2ell+1)(2j+1)Z))]^2.
This follows by coupling the reference spin ell with erased spin j, maximizing root fidelity over invariant erased marginals by Cauchy-Schwarz. A t-transitive invariant highest-weight vector has all t-site marginals equal to the twirled one, hence saturates the bound. Weight-space invariant dimensions are the differences of subset-orbit counts at adjacent weights; exact raising matrices construct the vectors.

PGL(2,2^r) on 2^r+1 projective points is sharply 3-transitive. For N=5,9,17,33 the weight-(N-1)/2 minus preceding weight orbit counts are 0,0,1,3991. N17 has an explicit integer highest-weight vector on 11 subset orbits, norm squared 30600, three exact representative triple checks and all 680 by transitivity. F3=.9916169055604929. N33 gives .9978621496355204 by existence. All r>=4 have a nonzero invariant spin-1/2 sector: for q>=64 the identity contribution f>=4*2^(q+1)/((q+2)(q+4)), involution contributions nonnegative, and each other element fixes at most 4*2^((q+1)/3) subsets. The identity dominates since 2^(2(q+1)/3)>q(q^2-1)(q+2)(q+4), checked at q=64 and preserved by doubling. Thus an infinite tower; q=16,32 handled by exact enumeration.

M11 sharply 4-transitive, 5-subset orbits 396 nonblocks and 66 Witt blocks, raising row [6,1]. Amplitudes +1 on nonblocks, -6 on blocks, squared norm 2772. All 330 four-site erasure Choi states checked exactly. F4=.9680148293538191. Abstract state-prep circuit of 791 prefix-controlled RY rotations and 66 pattern phases, plus logical extension via controlled bit flips, phase and weight-based logical uncomputation. Verified statevector; not compiled to native two-qubit gates.

M23 4-transitive, seven weight-11 orbits and five weight-10 orbits; invariant dimension two, exact integer raising kernel, F4=.9937254114641294. M24 5-transitive: spin-4 logical dimension 9, weight-8 orbit coefficients [2,-15,240], F5=.8123339758068991; spin-6 logical dimension 13, weight-6 coefficients [-3,16], F5=.6364759513999935. These are higher-spin codes, not qubit codes. Exact orbit certificates; all subsets covered by transitivity, not direct numerical marginal enumeration for M23/M24.

Additional monogamy ceiling: k=floor(N/(N-t)) disjoint survivors permit k simultaneous decoders. For logical dimension d, sum of reference-output singlet projectors has norm <=1+(k-1)/d by pairwise overlap norm 1/d. Therefore worst-location F<=(1+(k-1)/d)/k. Combine with angular-momentum ceiling when t>N/2. This is the usual singlet-monogamy/cloning restriction, not a priority claim.

## 5. Common non-Abelian invariant network

On a trivalent bipartite oriented graph take each link as vacuum plus R tensor conjugate R, with a consistent active flag at both endpoints. Site matter 1+R+conjugate R, with species labels even for self-dual R. Select one normalized invariant for each of the 8 incident active subsets: zero vacuum; one paired singlet; two cubic with matter; three cubic singlet. Conjugate at sinks. SU2 adjoint epsilon, SU3 fundamental epsilon, E6 cubic, E8 alternating bracket. E6 compact subgroup check residual 1.22e-15; E8 uses analytic normalized bracket identity. Rank-one transitions between compatible local singlets commute with gauge actions, so link toggle and adjacent-link swap are exactly invariant and local. Selected 2^E-dimensional physical subspace is not the full truncated gauge Hilbert space. These are invariant-network gates, not a derivation of the Wilson Hamiltonian.

K3,3 has 6 vertices, 9 links, 18 adjacent link pairs and 512 selected states. H=C_R n_flux+m n_matter+eta sum X+J sum swap with m=.4,J=.2,eta=.05 supplied. Matter and swap noncommute (maximum commutator entry 2). Full interacting gaps: SU2 adjoint 2.400983309712, SU3 fundamental 1.734373453823, E6 fundamental 9.067112442523, E8 adjoint 30.400154117001. In eta=0 fixed-flux sectors the one-flux bandwidth is 1.2 in each model; two-flux diagnostic 2E1min-E2min=.112310562562 in all four. The Casimir offset cancels in this diagnostic because the normalized collision amplitudes are imposed to be identical. Not a continuum binding-energy prediction. Symmetric macrostep error for E8 at dt=.04,.02,.01: 4.0481e-4,5.0722e-5,6.3007e-6, consistent with cubic local error. Strictly local invariant gates and exact finite-dimensional unitarity, not universal physical velocity on a spatial continuum.

## Reproduction

Run each new script from the repository with Python, NumPy, SciPy, SymPy, NetworkX as needed:
- analysis/toe_20261211_e8_full_intertwiner_optimal.py
- analysis/toe_20261211_e6_projective_optimal_codes.py
- analysis/toe_20261211_spin10_quartic_singlet_green.py
- analysis/toe_20261211_directional_tensor_gauge_automaton.py
- analysis/toe_20261211_mathieu_projective_erasure_codes.py

All five exited 0 on TheHeavyCrown. Frozen output: data/toe_20261211_full_exceptional_tensor_results.json and data/toe_20261211_mathieu_projective_results.json. The latter includes all 791 rotation records. No full regression. Existing dirty workstation files intentionally preserved.

Relevant established methods: Racah–Speiser tensor decomposition; ATLAS of Finite Groups (https://brauer.maths.qmul.ac.uk/Atlas/); Schur–Weyl decomposition and covariant quantum recovery; symmetric mass generation; quantum link models; singlet monogamy; Gaussian quantum Fisher metrics. No claim of publication novelty without a fuller literature audit.

## Next independent research targets

1. Synthesize the exceptional optimal complex intertwiners as local invariant gate networks and count resources.
2. Derive, rather than impose, the constrained tensor kinetic term from a recoverability action; test nonlinear closure and centered-difference doubling.
3. Couple the quartic Spin(10) cluster to an actual regulated mirror boundary; compute interacting boundary spectral functions and anomaly inflow.
4. Optimize projective/Mathieu encoding circuits using subset orbit arithmetic, and investigate optimality beyond transitivity.
5. Extend the invariant gauge network to multiple intertwiner channels and spatial covers, test recoupling-dependent dynamics and continuum scaling.
