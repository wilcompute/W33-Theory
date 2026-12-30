# Self-timed reversible temporal engine: optimal clock-pulse reliability at fixed local exchange rule

Intake: master eec4bbbcfa7079ae206f69653f8267461826136e reserves parallel Pass 13147 after completed Passes 13140–13146. Read the seven reports and previous reciprocal_frames_20261229 processor/temporal packets. Pass 13142 compares commuting/noncommuting clocks and uses supplied equal step rates; Pass 13143 proves that local space creation is not free, and Pass 13146 reports short-lived graph memory and neutral gaps. None derives a clock schedule from a localized information head. The prior capped determinant Markov instrument is time-homogeneous but supplied ordered collision times. The previous temporal theorem gives exact minimum coherent memory for concatenated H27 encoding, but no autonomous time evolution. Here an actual autonomous reversible hopping construction implements the finite collision rule without external gate scheduling. It is a chosen local Hamiltonian, not a fundamental TOE law.

Established primary context: Childs, *Universal computation by quantum walk*, https://arxiv.org/abs/0806.1972; de Falco and Tamascelli, *Quantum Timing and Synchronization Problems*, https://arxiv.org/abs/quant-ph/0504024; Caha, Landau and Nagaj, *Clocks in Feynman's computer and Kitaev's local Hamiltonian*, https://arxiv.org/abs/1712.07395. Clock-gauged Hamiltonian paths and idling are established. New project-specific result: combine a finite repeated determinant instrument with a shaped boundary clock and prove its exact polynomial completion exponent is optimal for fixed initial spatial support under homogeneous path hopping. Include all tape records, not irreversible reset.

## 1. One fixed local gate, no gate-by-gate external schedule

Let M be the finite internal memory Hilbert space. It includes a direct sum over pending shapes, successful-halt and (optional) abort flags. For the width-capped determinant instrument, the finite pending space is one direct sum of Schur irreps, not a single irrep register of dimension equal to the maximum. For each site use a fresh input R in the unknown rank-d state and a sufficiently large blank local ancilla. A fixed Stinespring isometry W on M and the site maps each branch into M with its new shape, leaves the child label on the site, and keeps every discarded or residual leg. The first successful determinant is stored on that site in a distinct success slot; the head becomes halted and later sites are passed unchanged except for permitted flags. The instrument's finite direct sum plus local output/ancillary slots make it finite, independently of elapsed collisions. Extend the blank-ancilla isometry to a unitary on the full combined space. All mixed input states and flags can be purified; the global construction retains their environmental partners. No erasure or entropy disposal is assumed.

Use a one-head occupancy sector of a semi-infinite tape. At each site the head slot is vacuum plus M. A nearest-neighbor partial isometry K_j transfers head j to vacant head j+1 and applies W to the transported M and the right tape cell; K_j† returns the head and applies W†. This is a Hermitian local Hamiltonian

    H = J sum_{j>=0}(K_j+K_j†),    J>0.

A supplied local active/idle flag controls W or identity. The first P edges are idle (no data processed), subsequent edges are active with the *same* W. No times or position-dependent active gates are supplied. In the one-head sector, identify the moving memory with M, let W_j be the gate on the corresponding site and define cumulative unitaries U_n=W_{n-1}...W_0, U_0=I. The block-diagonal history unitary G=sum_n |n><n| tensor U_n gives

    G† H G = J A ⊗ I,    A=sum_{n>=0}(|n+1><n|+h.c.).

This identity holds for arbitrary input superpositions, including references and purifications. Thus the head moves independently of the payload, and its conditional position n is exactly the first max(0,n-P) collisions. Every push is reversible through its own tape record; backtracking genuinely uncomputes. The halt flag is absorbing only within increasing-position histories, not under the full Hamiltonian, consistent with finite unitary no-go from the previous packet. One final measurement of position/flags gives the desired output, with conditional determinant exact whenever heralded. Continuous lab time is still the generator parameter; position counts **net** completed exchanges, not cumulative microscopic events.

## 2. Exact clock probability and a Markov-resolvent completion formula

Put s=J t. The free half-line method of images is

    <n|exp(-i s A)|j> = (-i)^|n-j| J_|n-j|(2s) - (-i)^(n+j+2) J_(n+j+2)(2s),

with Bessel J. At initial site 0 the position probability is (n+1)^2 J_(n+1)(2s)^2/s² (at s=0 interpreted by continuity). Let Q be the substochastic pending-shape matrix for the previous width cap, a the one-step success probability vector, and A_succ=(I-Q)^(-1)a the eventual success vector. If there is no abort A_succ=1. If ideal independent *prefix* flag erasures are included in each collision channel, Q and a are multiplied rowwise by the head survival probability, and A_succ is the eventual correct herald probability. The gap to eventual success at fixed progress n, including idle padding P, is

    f(n)=A_succ[empty] (n<P), otherwise e_empty^T Q^(n-P) A_succ.

With a clock wavefunction h supported on the idle sites, exact correct herald probability at lab time t is

    P_success(t)= A_succ[empty] - sum_n |<n|e^(-i s A)|h>|² f(n).

All f(n) are positive and exponentially decreasing for large n, because Q has spectral radius <1. (Here ideal erasures are supplied local channels with fresh environments included in W. This gives statistics of the net-prefix history; it is *not* a noise claim for real elapsed hopping time, repeated reverse traversal faults, or physical error correction under the multi-body Hamiltonian.)

## 3. Shape a finite idle wave packet to suppress slow clock modes

For r>=0 choose the normalized initial head

    |h_r> = (I-A²/4)^r |0> / N_r,
    N_r² = 2 binom(4r+2,2r+1) / 4^(2r+1).

Its support is sites 0..2r; P=2r idle edges ensure no input record has yet been touched in the initial superposition. The Hamiltonian remains identical for every r (aside from supplied site idle flags). The free half-line sine transform has spectrum 2 cos k, k∈(0,π). The chosen head has transform sqrt(2/π) sin^(2r+1) k/N_r. The exact amplitudes at site n are

    a_n(s) = 2/(π N_r) ∫_0^π sin((n+1)k) sin^(2r+1)k exp(-i 2s cos k) dk.

At k=0 and π the integrand vanishes as (n+1) k^(2r+2) up to the parity sign. Stationary phase at the two quadratic band edges yields

    a_n(s) = (n+1) Γ(r+3/2)/(π N_r) s^(-r-3/2)
             [exp(-i θ)+(-1)^n exp(i θ)] + o(s^(-r-3/2)),
    θ=2s-π(r+3/2)/2.

For fixed n this follows directly by local Gaussian expansion at the two endpoints, and integration by parts off these endpoints. To sum over n with f(n), truncate at K log s, where K is chosen so the exponential tail of f is o(s^(-2r-3)); the finite endpoint expansion remainder is polynomial in n by bounded derivatives of sin((n+1)k), uniformly o(s^(-r-3/2)) over that logarithmic cutoff relative to its polynomial prefactor. This proves the precise asymptotic

    A_succ[empty]-P_success(t)
     = C_r / s^(2r+3) [E cos² θ + O sin² θ] + o(s^(-2r-3)),
    C_r = 4 Γ(r+3/2)²/(π² N_r²),
    E = sum_even n (n+1)^2 f(n),   O = sum_odd n (n+1)^2 f(n).

Both parity sums are strictly positive. Therefore completion delay is Θ(t^(-2r-3)), not merely an averaged effect. The tail is eventually polynomial despite the underlying Markov exponential in number of completed input collisions, because arbitrarily slow clock components exist. For any fixed cap and rank, coefficients E,O are calculated exactly by rational Markov resolvents at z=±1: set F0=(I-zQ)^(-1)A_succ, F1=(I-zQ)^(-1) zQ F0, F2=(I-zQ)^(-1) zQ(F0+2F1). Then

    sum_n (n+1)^2 z^n f(n)
       = A_succ[empty] sum_(n<P)(n+1)^2 z^n
         + z^P e_empty^T [F2 + 2(P+1)F1 + (P+1)^2 F0].

Half the sum/difference at ±1 respectively yields E,O. Thus both the completion exponent and its full leading time-dependent coefficient are calculable without simulation or a selected measurement phase.

### Optimal exponent at fixed support

Any normalized pure initial head supported on sites 0..P has sine transform sqrt(2/π) sin k p(cos k), where p is a polynomial of degree ≤P (from Chebyshev U_j). Its endpoint zero multiplicities r_+,r_- at x=1,-1 obey r_++r_-≤P. The same stationary phase argument has leading contribution from whichever endpoint has smaller zero order; if both orders equal, both contribute with oscillatory relative phase. For any fixed n the leading coefficient from an unsuppressed endpoint is nonzero because the first Taylor coefficient of sin((n+1)k) is nonzero. If both orders equal, the time-averaged squared coefficient is strictly positive (cross term oscillates); for a positive f(n), even and odd n ensure sum cannot vanish identically. Hence no such state can give an asymptotic completion error that is uniformly little-o(s^(-2 floor(P/2)-3)), nor a faster averaged leading power. The symmetric choice of p=(1-x²)^floor(P/2) attains that optimal exponent. This is a sharp restriction for pure finite-support starts and the fixed uniform nearest-neighbor half-line exchange, not an optimality theorem for all possible quantum clocks or preparation architectures. A mixed finite-support clock cannot surpass it because its decomposition is a positive combination.

The ballistic weak-limit position velocity v=n/(2s) has density proportional to v^(4r+2)/sqrt(1-v²) on (0,1), from the two sine-momentum stationary points with measure (2/π)sin^(4r+2)k/N_r². In particular, writing m=2r+1,

    limit E[n]/s = 2 Γ(m+1)^2/[Γ(m+1/2)Γ(m+3/2)].

The first value 16/(3π)=1.69765 grows toward maximal group speed 2. The price is the initial coherent pulse and idle padding. This is a computable preparation/reliability tradeoff, not time generation from a featureless initial state.

## 4. Numbers and coherent protection accounting

For d=3,D=9,M=3, dimension 4950 maximum pending irrep (8 logical qutrits *excluding* shape flag). The full direct sum of ten pending irreps is 9946-dimensional, with success and abort flags 9948-dimensional, so a single fixed coherent head needs nine logical qutrits, excluding work and site records. For this cap, the correctly heralded exact determinant has following gap to eventual success at s=100 and 1600. No faults; N_r normalized shaped clock with P=2r.

| r | idle edges | completion exponent | gap s=100 | gap s=1600 |
|---:|---:|---:|---:|---:|
| 0 | 0 | 3 | 1.05096e-4 | 2.55716e-8 |
| 1 | 2 | 5 | 8.20029e-8 | 5.21444e-14 |
| 2 | 4 | 7 | 2.25365e-10 | 2.28876e-19 |
| 3 | 6 | 9 | 2.06717e-12 | 1.78018e-24 |

The numerical Bessel values involve cancellation at very small amplitudes; these are floating tests of the derived asymptotics, not interval-certified decimal guarantees. For r=3 and s=1600, scaled gap versus exact leading coefficient differs by 1.29%, decreasing towards zero as expected. At s=300, r=0,1,2,3,4 mean n/s values 1.69432,1.85923,1.90791,1.93115,1.94475 versus exact velocity limits 1.69765,1.86257,1.91124,1.93448,1.94808.

With ideal flagged per-prefix memory erasure p=.1, concatenation r_H27=3 and previous per-shape memory accounting, A_succ[empty]=.9991672581282169. The same pulse shapes and completion formulas hold for the *remaining gap to that value*, not gap to probability one. At s=100 and pulse r=3, remaining gap is 2.05501e-12. If instead all nine logical qutrits of the fixed head are encoded at level three, it carries 243 physical qutrits and fixed survival (1-e_3)^9 per collision. The exact eventual correct probability becomes .9986349911730223 (the cheaper variable-shape comparator omitted coherent shape storage), and at s=100 for pulse r=3 the remaining completion gap is 2.05253e-12. Physical recursive temporal code distance 8 still requires at least 4 persistent coherent qutrits per serial encoded logical carrier by the prior theorem. This is not an inexpensive single moving physical qutrit: finite head, position superposition, all tape slots, working registers, and the complete H27 block must be budgeted; neither local charge constraints on C nor elementary fault-tolerant compilation are claimed.

A finite tape can approximate the half-line at a desired finite observation time by taking its length L beyond the initial support P. The power series on finite and infinite tapes agrees through degree L-P; norm distance is at most 2 sum_{m>=L-P+1}(2s)^m/m!, since both free hopping operators have norm at most 2. This tail is explicitly small for a long enough tape. However the finite unitary recurs; tape must remain physically accessible for backward motion, so it does not supply permanently extracted records or absorbing halts at infinite time. In the infinite limit completion at an observation approaches A_succ by propagation, not by erasing a schedule. This clarifies which assumptions still need deriving if the TOE intends exchange count itself to be time.

## 5. Executed independent tests

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python engine.py. Actual verifier passed:
- Full finite quantum head/tape Hamiltonian with the same random local unitary at each of four steps, 160-dimensional complete one-head data Hilbert. Gauge history identity and inverse-time recovery directly checked at four times, max residual 2.945e-16.
- Explicit local rank-two cap-one determinant Stinespring isometry (15 input blank columns, 50 output dimensions), orthogonality residual 1.111e-16, exact determinant output verified from 15 random unknown complex planes for all prefixes through 6 collisions, max density residual 9.396e-16. The same fixed instrument has success 1-(3/4)^(n-1) after n≥1 records.
- Exact rational pulse norms for r=0..4; direct 150-site sparse exponentials against image kernel at four times for each pulse, max amplitude residual 4.670e-14. Velocity tests at s=300 have error ≤.00334 relative to the stated asymptotic values in absolute speed units.
- Five finite-shape Markov cases, 4 pulse types each, seven times, 140 calculated time-dependent completion gaps compared against explicit asymptotic; all 20 final-time relative errors <1.3%, none were inferred by fitting an exponent. Exact rational positive even/odd weighted coefficients calculated internally and converted to floats in frozen JSON. For large caps tail fine because f(n) is exponential; cutoff n=599 in numerical sum only.
- Independent no-fault, variable-shape and fixed-head ideal prefix flag erasure, rank-two M=1 and rank-three M=3,12 cases. No full repository CI/hardware. Feynman gauge, local unitary, finite memory, repeated tape, and initial head preparation are supplied; autonomous local timing is obtained conditionally on them, not endogenous microscopic law.
