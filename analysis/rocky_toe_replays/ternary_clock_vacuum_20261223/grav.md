# Optimized catalytic binary collision compiler, radius-27 exact extension, autonomous history clock

Continuation of the preceding direct geometric BGK and catalytic compilation reports in the Rocky replay archive. Repository context includes the exact angular-design shell ladder, previous proportional-rate gate speed obstruction, radius-9 249810 primitive cofactor circuits, and frozen 44-particle witness. Previous work proved a scheduled binary route with universal 560-particle catalyst but expensive 1.32677 odd binary events per normalized kinetic time. Here optimize the integer compiler, extend the lattice theorem, and quantify physical-time scheduling rather than treating every collective macro as instantaneous. Literature: [Diaconis and Sturmfels, integer-lattice versus nonnegative fibre connectivity](https://doi.org/10.1214/aos/1030563990); [Christandl et al., time-independent perfect state transfer](https://doi.org/10.1103/PhysRevLett.92.187902). History-chain scheduling itself was already used elsewhere in this repository; the new result concerns concrete collision compiler latency and activity bounds.

## 1. Covariance-guided exact unimodular basis optimization

Use all 3435 native binary reaction columns X of radius9, dimension102. Prior integral basis B of rank98 consists of original native reactions, and X=B R for integer coefficient matrix R. For an odd circuit vector h on 51 antipodal representatives, stoichiometry T h is the corresponding 102-component signed delta. Prior compiler z=J h/d with denominator d=20 (integer z for all native circuits). The exact cofactor reaction equilibrium fluxes obey

 Σ_S r_S h_S h_S^T = H/4,
 H=diag(a)−3 diag(a) [p_i·p_j]/R_shell² diag(a).

Therefore K=J H J^T/(4d²) is the flux-weighted coefficient covariance. Its trace is a smooth proxy for event length; by Cauchy–Schwarz, 2 Σ_S r_S ||z_S||_1 <=2 sqrt(Σr) Σ_i sqrt(K_ii).

Replacing basis column k by an original move j with r=R[:,j], r_k=±1 is exactly unimodular. In new coordinates z'_k=z_k/r_k and z'_i=z_i−r_i z_k/r_k for i≠k, preserving integrality and all targets. The change in Trace K is

 Δ = K_kk(||r||²+1)−2 r_k (K r)_k.

For each step evaluate this formula for every valid slot and all 3435 native reactions; take most negative. Stop at a local minimum. This is not a proof of global optimality. Every update to J and R is integer; numerical K only selects which valid unimodular swap to take. Final exhaustive target replay proves results independently.

### Native R9 results

127 accepted exchanges. Flux-weighted covariance trace 84.54567577→.978537835. Exact integer coefficient checks and target reconstruction passed for all 249810 primitive circuits.

|quantity|old|optimized|
|---|---:|---:|
|bidirectional odd binary event activity|1.32677151|.128774402|
|mean binary steps per odd event|850.628|82.5607|
|worst steps|395603|19742|
|zero-momentum catalyst universal upper|560|582|
|frozen44 example route length|900|267|
|frozen44 example symmetric catalyst|110|72|

249771 routes improve and 34 worsen (using whichever compiler is shorter improves aggregate slightly further to .128699736, with potentially larger shared catalyst). The optimized basis uses 98 original columns, the unsigned buffer sum392. Its symmetric version has 582 particles and proves universal nonnegative reachability with exact catalyst return by the prior round-robin fractional-time ordering. The smaller 72-particle catalyst is specific to the explicitly replayed 267-step path.

Including unchanged even collisions, total particle-counted nominal activity =2(.128774402+.244302268)=.74615334 <1, versus ~3.14 previously. This is a finite native binary cost for compiling the ideal direct BGK generator at fixed R9, not an assertion that the scheduled composite events happen instantaneously or spontaneously. The exact 94-step dual lower bound on the frozen44 example still holds, so its known interval is 94..267.

## 2. Exact radius-27 catalytic lattice and resource certificate

For the complete rational radius27, degree10 design (318 velocity directions, 159 antipodal pairs), direct HNF on the whole rectangular stoichiometry matrix was previously too expensive. Now perform integer column elimination at unit pivots, eliminating each pivot row in remaining columns and selecting sparse original moves. These are unimodular operations, so the remaining tiny residual captures all nonsaturated factors.

* Full original anchor matrix 318×11794. 311 unit pivots, residual shape7×9273, rank3, Smith factors (1,1,2); total rank314, saturation index2.
* Odd signed projection 159×11636. 152 unit pivots, residual7×7718, rank4, factors (1,1,1,2); rank156, index2.
* Exact GF2 full kernel restricted to pure-odd signed deltas has row supports 0,0,159,159,0. Thus only total coefficient parity matters. Every integer zero-momentum cofactor vector h has even coefficient sum since radius27 odd implies each integer coordinate sum odd modulo2. Since the full lattice saturation index is exactly2, EVERY such pure odd target belongs to the native binary integer lattice. No need to enumerate the roughly 25 million quartets.
* Select original residual vectors until their HNF equals complete residual HNF. Three original columns suffice in full residual, four in odd residual. Hence the 311+3=314 selected ORIGINAL binary moves span the full integer lattice; each touches four velocities. Their direct unsigned buffer sum1256, symmetrized by antipodal maximum gives a 1870-particle zero-momentum catalyst, returned unchanged. The round-robin ordering theorem is uniform in cofactor arity and coefficients, and applies to all targets explicitly by integer-lattice membership and selected generating set.

This proves catalytic bounded-arity feasibility on the second refined angular shell, not its optimized mean event cost. The odd mirrored-pair-only lattice still contains an extra index-two obstruction; full compiler may leave the pure odd intermediary space. No assertion of analogous Smith structure beyond radius27.

## 3. Autonomous execution of an individual supplied route, and a latency obstruction

For a route with L binary operations U_1...U_L, define a static history Hamiltonian H=Σ_j g_j |j+1><j|⊗U_{j+1}+h.c. Each supplied binary gate exactly conserves number, momentum and shell energy on its occupation pair; history evolution preserves them. Controlled-history unitary conjugation reduces H to a path matrix with g_j=g sqrt((j+1)(L-j)). Set M=max sqrt((j+1)(L-j)), g=J/(2M) so row-sum coupling strength <=J. This path represents 2g S_x and transfers clock0 to L exactly at time T=π M/J. Along the path each endpoint-supported occupation obeys the catalytic availability proof. Coherent transfer of an arbitrary superposition of different macrostates, physically local control/wiring of program registers, and automatic selection of route program are not proven. The static chain reverses at the next half cycle and returns the original endpoint/clock after 2T; one completed macro leaves clock=L, not a reset idle program. Additional reset/reuse controls may be needed in a full stochastic factory.

For optimized frozen44 L267,M134, J=1 gives T=420.97341558. Tridiagonal eigen replay verifies binomial position probabilities through six times (max error 2.22e-14), endpoint probability one at T and return at 2T. This is the same established perfect-transfer construction, now tied to a specific exact catalyst route.

General speed lower bound uses prior exact LP dual certificate y with |d_j^T y|<=1 and y^T target=94 for all native moves giving frozen44. Define diagonal observable F clipped between 0 and94 from y·(occupation−initial). On every native binary edge its change <=1 in magnitude, including control labels and any unchanged catalyst. For any Hermitian Hamiltonian whose only off-diagonal edges are these native moves (or data-preserving internal moves), and row sum of absolute off-diagonal couplings <=J, the commutator [H,F] has operator norm <=J by row/column Schur test. Initial expected F=0 and F>=0, target node F=94; hence

 P_target(T) <= JT/94.

A one-binary-edge-per-tick quantum update cannot have any target amplitude in fewer than94 ticks even with superposition and returned catalyst. This bound scopes the strength constraint precisely; multiple simultaneous edges or arbitrarily increasing J can evade it.

### Exclusive local macro engine latency

For illustration only, assume each cell has one exclusive engine, idle route arrivals of supplied Poisson rates r_i (both directions included), followed by deterministic processing times T_i; assume reset/handoff overhead zero and no simultaneous streaming for the exclusive particles. Renewal stationary throughput of type i is r_i/(1+Σ_j r_j T_j), idle fraction inverse same denominator. This is optimistic (reset may cost extra) and still does not derive arrivals from native exchange eligibility.

For one-step even routes T=π/J; general πL/(2J)<=T<=π(L+1)/(2J). Optimized odd binary activity .128774402, odd macro activity .001559755, even macro activity .244302268 give total offered utilization bounds at J=1:

 .969776568 <= Σr_i T_i <= .972226626.

Idle streaming fraction at nominal rates is between .507041 and .507672. Rescaling the attempt rates to restore the nominal instantaneous collision generator, if S=Σr_iT_i<1, requires rate multiplier 1/(1−S) and leaves idle fraction 1−S, just .02777.. .03022 at J=1. If S>=1 no finite attempt acceleration attains the target. This is a model-scoped latency penalty showing why finite binary activity is not yet enough to recover the physical streaming cone. Parallel engines, simultaneous independent streaming, alternative clocks, or deriving rate/velocity normalization may change the result. No fundamental physical speed or Einstein dynamics is claimed.

## Replay

Standalone Python combines three independently executed bodies: full R9 covariance-greedy compiler and 249810 exact reconstruction tests, exact R27 small-residual HNF/SNF and mod2 plus generator-set tests, and static clock/latency numerical controls. OPENBLAS_NUM_THREADS=1 recommended. Every constituent run passed. The results are mathematical/kinetic comparators with supplied rates and route controls, not measured hardware or full repository CI.
