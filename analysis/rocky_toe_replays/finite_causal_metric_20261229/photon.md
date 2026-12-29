# Native compact photon: continuous-time excursion barrier and a volume-uniform quantum defect estimate (Dec29p)

Base: 14b83e96ae48f739f5f5cfb7f904c94ba0a0172e, previous photon.md at analysis/rocky_toe_replays/oriented_record_momentum_coupling_20261229/photon.md. Previous pass identified failure of independent point-charge factors and a sufficient square-aspect imaginary-time Wilson perimeter law. Earlier anisotropic Villain control lost its elementary spatial defect action as the time step shrank. This pass replaces a bare single-slice defect estimate by a coarse temporal excursion inequality and derives a genuine quantum ground-state density bound. It does not establish the Wilson perimeter law.

## 1. Sharp tetrahedron charge energy

For the native periodic Freudenthal triangulation, use all seven positive nonzero binary cube-corner directions, twelve oriented triangles and six tetrahedra per translation cell. The triangle is (x, x+a, x+a+b), with nonzero disjoint binary a,b. Let C map link angles to triangle curls and D3 map oriented triangle fluxes to tetrahedra. Then D3 C=0. Every triangle belongs to exactly two tetrahedra, and link incidence counts per direction are 6,6,4,6,4,4,6. Thus Lambda=18 bounds ||C||² by ||C||_1||C||_infinity=6*3.

For a lifted vector of angles theta, write B=C theta, principal b_p in [-pi,pi), and q_t=(D3 b)_t/(2pi), an integer. A unit charged tetrahedron has four signed principal fluxes summing to 2pi. Their cost sum_i(1-cos b_i) has infimum exactly 7/2. Negative components cannot help: reduce positive components to cancel their absolute mass, which preserves the sum and never raises the cost. For four nonnegative numbers in [0,pi] with sum 2pi, an interior stationary point has equal sine values, so components are x or pi-x. It gives cost 4 (either two of each or x=pi/2). At a pi boundary, remaining three sum pi; their minimum cost is 3/2, attained at pi/3 each by the same stationary-point test (boundary costs 2). At a zero boundary without pi, the remaining three sum 2pi; their only strictly interior stationary point is (2pi/3)^3 of cost 9/2; boundary minima are no smaller than 7/2. The infimum approaches (pi,pi/3,pi/3,pi/3) even if endpoints are half-open. Charge magnitude two requires all signed components pi and costs 8, no less than 7. Hence, on the full periodic triangulation,

V(theta) = sum_p (1-cos B_p) >= (7/4) sum_t |q_t|.

The factor two accounts for each triangular face appearing in two tetrahedra. The bound is exact pointwise, including every regular configuration, and independent of lattice size. It is a magnetic potential inequality, not a monopole mass in the quantum spectrum. Replay checks incidence closure and 2,000 configurations of the actual L=3 geometry (189 links,324 triangles,162 tetrahedra); no violation. Fourier symbols on L=4,8,16,32 all have largest sampled eigenvalue 12; the rigorous excursion estimate uses 18, not an inferred global spectral optimum.

## 2. Continuous-time action controls both persistent magnetic charges and full flux excursions

For absolutely continuous real lifts of link angles in temporal gauge consider
S=integral [||theta_dot||²/(2U)+K V(theta)] dt (positive constant-shifted Hamiltonian action).
For any 0<=f<=1, allocate f of V to the preceding tetrahedron bound, and bound the kinetic term below by ||B_dot||²/(2U Lambda). Arithmetic-geometric mean on each remaining scalar term gives

S >= (7fK/4) integral sum_t |q_t| dt
     + 2 sqrt((1-f)K/(U Lambda)) sum_p TV(F(B_p)),

where F'=|sin(B/2)|, F(B+2pi)=F(B)+4, and TV is total variation. A complete passage between adjacent low-flux bands [2pi n-epsilon,2pi n+epsilon] costs at least
8 cos(epsilon/2) sqrt((1-f)K/(U Lambda)).
Any excursion from |b|<=epsilon to |b|>=delta and back likewise consumes at least the corresponding positive weighted variation, namely 4[cos(epsilon/2)-cos(delta/2)] in TV(F). Brief repeated branch recrossings within one high-flux episode are NOT independent full passages. A single-link full winding creates several correlated face excursions and can have no enduring monopole at all. For f=1/2 the persistent charge coefficient is 7K/8 and the phase-slip coefficient has the additional 1/sqrt(2). In photon natural time tau=sqrt(UK)t, both persistent length and spatial excursion costs are O(sqrt(K/U)) at fixed rescaled extent.

Uniform discretization: for the actual continuous-time cosine Hamiltonian with a heat-kernel Trotter step a, a lifted discrete trajectory has action S_a=sum ||Delta theta||²/(2Ua)+Ka sum_j V(theta_j). Compare to the polygon interpolant. Using
1-cos(b+d) <= (1+eta)(1-cos b)+(1+1/eta)d²/2
and the integral of linear d² over a segment yields
S_cont <= (1+eta) S_a
for c=UK Lambda a²/3 and eta=(c+sqrt(c²+4c))/2. This includes arbitrary lifted integer winding images in the heat kernel, not just principal endpoint differences. Since eta=O(a), the coarse-excursion lower action remains nonzero in the time-step limit. It directly repairs a deterministic-action weakness of the previously considered bare anisotropic single-slice cost.

Replay: 16 random lifted polygon histories with a=.5,.1,.02,.005, action evaluated exactly segment by segment (the cosine integral is analytic and monopole durations partitioned at branch crossings). Actual maximum continuous/discrete ratio at a=.005 is 1.00001583, below 1+eta=1.0214394. A one-link sine-Gordon kink b(t)=4 arctan exp(sqrt(UmK)t), with m touching faces, has analytic action 8sqrt(mK/U). Native degree-six and degree-four controls at U=1,K=2 gave interpolated actions 27.71666 and 22.63056, close to 27.71281 and 22.62742. Both have zero persistent tetrahedron charge, illustrating different costs.

Important limitation: Brownian heat-kernel paths are almost surely not absolutely continuous. Typical microscopic Trotter kinetic action diverges with 1/a. An action lower bound is NOT a contour-probability bound relative to the normalized Brownian measure. A valid weak-coupling contour expansion must estimate coarse passage probabilities or integrate Gaussian kinetic fluctuations, and their interactions, rather than count all microscopic branch crossings. These deterministic results are inputs to that task, not a proof of it.

## 3. Exact harmonic upper bound on the compact quantum vacuum, uniform in volume

Take H=(U/2) sum_e E_e²+K V in the full link torus. Its unique strictly positive ground state is gauge invariant (the Hamiltonian commutes with gauge transformations and positivity fixes their eigenphase), hence also the neutral vacuum. Let X be a centered real Gaussian on R^E with any positive covariance Sigma, and wrap componentwise modulo 2pi to obtain the smooth density rho on the link torus. Use sqrt(rho) as a normalized trial amplitude. Its score is the conditional mean of the original Gaussian score given the wrapped angles, so Fisher-information contraction yields
(U/2) integral |grad sqrt rho|² <= U Tr(Sigma^(-1))/8.
Also E cos(C_p X)=exp[-(C Sigma C^T)_pp/2], since C is integer and wrapping does not affect any such character. Thus
E_trial <= U Tr(Sigma^(-1))/8 + (K/2) Tr(C Sigma C^T).
Optimize covariance on positive curl modes: Sigma= sqrt(U/(4K)) (C^T C)^(-1/2). On the nullspace take variance to infinity. This proves the exact volume-uniform inequality
0 <= E_g <= (sqrt(UK)/2) Tr sqrt(C^T C).
It is the noncompact harmonic ground energy, but it bounds the interacting compact vacuum from above without using a weak-coupling approximation. It concerns the absolute positive-shifted vacuum, not the charged-minus-neutral energy. The crude independent Gaussian bound for seven links and twelve triangles per cell is sqrt(63 UK) L³; Cauchy using rank<=6L³ and trace=36L³ improves this to sqrt(54 UK) L³. Actual computed harmonic coefficients per cell at L=4,8,16,32 are 7.08637112,7.09011731,7.09035071,7.09036529. These Fourier coefficients are numerical controls; the analytic rank/trace estimate is uniform.

Combining positivity of the kinetic term with the exact tetrahedral potential bound proves that the mean absolute quantum magnetic charge per tetrahedron in the neutral vacuum satisfies
<sum |q_t|>/(6 L³) <= 2 E_g/(21 K L³) <= (2 sqrt(54)/21) sqrt(U/K).
No thermodynamic interchange, truncation or semiclassical path approximation is needed. A sharper volume-specific coefficient uses the exact spectral trace in place of sqrt(54). Thus at fixed sufficiently large K/U the density of magnetic defects is uniformly small. Small density alone is not a Coulomb phase theorem: rare spanning defects could still confine.

One more exact consequence: let the stationary ground-transformed process of H have path law P_mu and M(t)=sum |q_t(theta(t))|. Feynman-Kac for bounded tilt sM gives
E_mu exp(s integral_0^T M dt)
= <Omega, exp[-T(H-E_g-sM)] Omega>
<= exp[T(E_g(U,K)-E_g(U,K-4s/7))]
for 0<=s<=7K/4, because H-sM >= H(U,K-4s/7). In particular at s=7K/4 the comparison is the free rotor of ground energy zero. For d>=0,
P_mu[(6L³T)^(-1) integral_0^T M dt >= d]
<= min(1, exp[-L³T((21/2)K d - E_harm/L³)]).
This is a genuine probability estimate for the quantum imaginary-time process, uniform in temporal discretization and volume. It suppresses high *bulk* defect density, not the probability of connected monopole walks. It cannot simply be converted into a Wilson perimeter lower bound.

Finite compact spectral control: isolated tetrahedral sphere (not the native many-cell torus), exact Gauss-law cycle coordinates n in Z³ and electric kinetic matrix C0 C0^T. Three independent triangle cycles c0,c1,c2 and the fourth c0-c1+c2. Cutoff |n_i|<=9, 48³ angle-grid estimate. For U=1 and K=.3,1,3,10,30, the positive vacuum energies were 1.07649,2.65493,4.89799,9.19717,16.14575, below harmonic bounds 1.64317,3,5.19615,9.48683,16.43168. The estimated absolute monopole charge at K=.3,1,3,10 was .218125,.0232133,.000168223,3.28e-8. At K=30 the tiny numerical estimate is cutoff/grid-sensitive and is not a certified probability. These are finite numerical diagnostics, not interval spectral proofs or finite-size scaling evidence.

## 4. What still needs to be proved

Previous pass's target remains a lower bound on the Wilson rectangle Z_L(T) at one growing square aspect ratio, which implies a uniformly bounded energy for the imaginary-time dressed charged state. The newly controlled quantities suggest a coarse time block of duration O(1/sqrt(UK)), where both actions remain finite in units sqrt(K/U). A proof needs a normalized conditional excursion estimate within this blocking, then connected contour entropy control, and finally bounding the resulting defect contribution to the Wilson expectation. Joint small density and local passage action do not yet supply any of these relative-probability steps; fixed-K compact deconfinement remains open for the native model.

Primary literature: Guth, "Existence proof of a nonconfining phase in four-dimensional U(1) lattice gauge theory", https://doi.org/10.1103/PhysRevD.21.2291, is a rigorous Villain Wilson-loop estimate at weak coupling; no automatic Hamiltonian time-anisotropy transfer is claimed. Akerlund and de Forcrand, "U(1) lattice gauge theory with a topological action", https://doi.org/10.1007/JHEP06(2015)183, numerically relates monopole suppression and Coulomb behavior in a different Euclidean action; these observations do not identify defect density alone with a perimeter law. The current new results concern the native continuous-time cosine model and do not import either conclusion.

Replay: OPENBLAS_NUM_THREADS=1 python dec29p_photon.py (NumPy/SciPy); dec29p_photon.json contains the executed output.
