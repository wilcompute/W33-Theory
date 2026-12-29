# Finite work condensate, autonomous recharge and a coherence/energy separation

Baseline a07202120621dfad9011dc99e2489bbb93ac9e15, reviewed preceding [shared cylinder](https://github.com/wilcompute/W33-Theory/blob/1f7ebb7651a3912ad4ca0f5d3a39bcba7b9640e5/analysis/rocky_toe_replays/relational_resources_20261229/prep.md), [spectral memory](https://github.com/wilcompute/W33-Theory/blob/1f7ebb7651a3912ad4ca0f5d3a39bcba7b9640e5/analysis/rocky_toe_replays/relational_resources_20261229/prep_random.md). Standard background: [energy-preserving collision charging](https://arxiv.org/abs/2105.01863), [autonomous clock-driven work](https://doi.org/10.1088/1367-2630/17/4/045027), [spin-chain transfer](https://arxiv.org/abs/quant-ph/0309131). Project-specific construction uses a finite, number-conserving spatial work condensate to replenish a shared port while keeping arbitrary anchor/reference coherence. No external switching, no perpetual work, no measurement-conditioned acceptance required.

## 1. One finite work reservoir implements coherent recharge at any anchor

Let n anchor sites hold distinct bosonic work modes a_i. Each boson carries assigned bare energy N (exactly the N units consumed by the previous determinant geometry). Define A=(Σ_i a_i)/sqrt(n) and fixed-number condensate |M_W>=(A†)^M|vac>/sqrt(M!). For all i,

a_i |M_W> = sqrt(M/n) |(M−1)_W>.

This equality is an actual operator identity on the prepared battery, not a semiclassical replacement by a complex amplitude. The battery is a fixed-total-number pure state, so no absolute phase reference is required. The local conversion at i exchanges one battery boson for a charged mobile marker (head's assigned energy increased from 0 to N), transitioning head stage 0 to 1. The static Hamiltonian is g Σ_i [|i,1><i,0|⊗a_i+h.c.]. Head anchor may be arbitrary, coherent, entangled with a reference or the previous geometry. A successful condensate forward branch leaves exactly the same depleted condensate for every anchor. No copy of anchor made by the charger. Reverse a_i† is NOT annihilation's inverse on the condensate; calculate

a_i† |(M−1)_W> = sqrt(M/n)|M_W> + |χ_i>,
||χ_i||²=1−1/n, <M_W|χ_i>=0.

Thus QHP from the intended branch is strictly confined to the first charged-to-spent edge. Its operator norm is g sqrt(1−1/n), valid for arbitrary anchor/reference vectors because anchor head sectors are mutually orthogonal. A ring Laplacian H_b=κ Σ_i (a_i−a_{i+1})†(a_i−a_{i+1}) preserves both exact condensates, with zero energy; an arbitrarily fixed κ≥0 is permitted, even κ=0. It does not add any leakage from projected states. All battery/charge operations commute with assigned bare energy N(Battery particle number + Head charged indicator); no battery phase or work disappears. Couplings are onsite or bounded-degree nearest-neighbour. The Fock space is finite in reached total-number sectors.

## 2. Autonomous charged plateau with microscopic uniform error independent of tail size

Append D charged history stages in parallel anchor rails. Stage 0 is spent, all l≥1 charged. Subsequent local head hops preserve battery number and do not access it. Choose projected edges t_k=Ω sqrt[(k+1)(D−k)] (k=0,...,D−1), with g=t_0/sqrt(M/n) at charge edge and physical t_k at later edges. For example Ω=g_max/max{D+1,sqrt(nD)} ensures EVERY local transition operator norm ≤g_max even before projection: g sqrt(M)=Ω sqrt(nD), t_k≤Ω(D+1)/2. All static couplings supplied. Head hopping can be represented as a single marker across a bounded-degree graph. The battery retains its prepared resource; local Fock dimension ≤M+1 (grows with number of quanta).

Exact projected history amplitudes from blank |0>:

ψ_k(t)=sqrt[binom(D,k)] (−i sin Ωt)^k cos^(D−k)(Ωt).

This supplies long charged occupancy F=1−cos^(2D)(Ωt). The actual finite H and projected embedding W satisfy HW−W H_P=QHP supported at source stage 1, with norm g sqrt(1−1/n). Duhamel directly, without large penalty or energy denominator, yields

||e^(−iHt)W|0>−W e^(−iH_Pt)|0>|| ≤ g sqrt(1−1/n) ∫_0^t |ψ_1(s)| ds.
For 0≤θ=Ωt≤π, |ψ_1|=sqrt D sin θ |cos θ|^(D−1), hence the uniform bound
E(θ)=sqrt[(n−1)/M] [1−sign(cos θ)|cos θ|^D].
In particular E(π/2)=sqrt[(n−1)/M], E≤2sqrt[(n−1)/M] through the entire first period. Because the stronger error is a norm difference on full battery+marker+reference state, it controls arbitrary input anchor superpositions, preserves the previous geometry's entanglement if the marker enters independently of it, and bounds reduced charge infidelity by (|cos θ|^D+E)^2. At midpoint joint target infidelity is ≤ (n−1)/M (normalized pure-state norm implies infidelity ≤ squared norm error). At every central fixed fraction, incomplete ideal probability exponentially tends zero with D, while the microscopic error is bounded INDEPENDENTLY of D at fixed M,n and fixed battery hopping κ, even zero. Lifetime grows linearly in D/g_max. This is an autonomous static bounded-coupling recharge-and-hold mechanism, not an externally timed Rabi pulse. It is not an infinite-time finite-memory guarantee: recurrence remains, and there is no theorem for exponentially long random-spectrum parked histories at finite M.

## 3. Why work amount alone does not ensure a quantum record

Take an arbitrary pure fixed-M reservoir |B> and uniform anchor head n^(-1/2) Σ_i|i>. Infinitesimal charge conditioned on charge having occurred gives normalized joint state M^(-1/2)Σ_i|i,charged>a_i|B>. Since Σ_i ||a_i B||²=M, the reduced charged head density is γ_ij/M with γ_ij=<B|a_j† a_i|B>. Thus its fidelity to the uniform head is precisely

F_W = (1/(nM)) Σ_ij γ_ij = <B|A† A|B>/M.

Same formula by linearity for a mixed fixed-M state. Perfect no-which-anchor local annihilation means all relative annihilators a_i−a_j kill the battery. Fourier transform implies every nonuniform mode has exactly zero occupation; fixed-M sector has one such state, |M_W>. For local number product with M divisible by n and m=M/n at each site, full charging matches the ideal history dynamics exactly per anchor (g sqrt m=t_0), but final batteries a_i|B> are mutually orthogonal. Tracing battery yields complete anchor dephasing, fidelity exactly 1/n for uniform head even at charged endpoint occupancy one. This is a genuine negative control: useful work and relational coherence are distinct resources, and condensate fraction is an operational single-event metric of the latter. Does not assert condensate formation is free.

## 4. Reusing reservoir for several recharge stations

A fixed number R of recharge stations can appear at finite prefix edges k_j of one static guarded clock, where M_j=M−j stored quanta remain. Ideal path at each station is embedded in corresponding condensate; interposed ideal energy-preserving operations and charge-consuming births must be exact block-history maps or have separately bounded errors (previous shared port determinant growth uses a finite-penalty projection, so do not pretend its birth maps are leakage-free). For each recharge edge k_j, QHP norm = t_k sqrt((n−1)/M_j) supported at source k+1 only. Triangle+Duhamel gives uniform first-period recharge contribution
Σ_j sqrt[(n−1)/M_j] F(D,k_j),
F(D,k)=sqrt[(k+1)(D−k) binom(D,k+1)] B((k+2)/2,(D−k)/2),
where B is Euler beta. Exact integral of |ψ_(k+1)| over first period gives this formula. For each fixed k, gamma-ratio asymptotics show F(D,k) converges to finite sqrt[(k+1)/(k+1)!] 2^((k+2)/2) Γ((k+2)/2), thus increasing distant tail D does not increase this contribution for fixed prefix. R fresh completed records plus a replenished marker consume R separate N-unit quanta; after exhaustion no free restoration. Numerical factors through D4096 and k=15 confirm this. This is an assembly principle and error bound, not an executed multi-module full determinant simulation. A full autonomous repeated memory ecology must prepare the battery condensate, replenish its work and control birth errors as well.

## 5. Executed checks

Python standalone exact invariant Fock reductions. At κ=0, decompose by occupation m of battery's anchor site, Bin(M,1/n). Every sector has exact Jacobi chain with first edge g sqrt m and actual tail t_k. Comparing full target uses amplitude weight sqrt(m/(M/n)) for all charged components because a_i depletes condensate. No classical mixture substitution: coherent joint overlap reconstructed before squaring. Nine cases with 72 snapshots, n up to7, M up to4096 and D up to256; tails of binomial sums omitted ≤1e−12 and all analytic error inequalities pass to numerical tolerance. At n7 M1024 D32 midpoint charge .999999999529, joint fidelity .99566718297; D256 midpoint charge .999999999999996, joint fidelity .99568880310, norm error .06569516 < bound .07654655. n7 M4096 D32 joint fidelity .99891550604, error .03293612. Constant error vs D verified rather than assumed.

Nine full Fock cases with κ=0,.25,4 (54 snapshots), exact orbit matrix, dimensions up to196; all H_b condensate kernel, a_i forward, reverse leakage and Duhamel checks passed. At n3 M6 D8 κ=4 actual full joint fidelity .99998225644 at midpoint, norm error .0058564 (conservative bound .57735). κ=0 result .76608071679 matches independent binomial calculation. A finite positive κ noticeably helps small reservoir but proof does not require it. Six spatial-condensate checks (n up to7), exact formula for resource fidelity vs uniform-mode occupation numerically confirmed, relative annihilator stacked nullity one, equal-number product negative control. Prefix beta factors verified through D4096.

Replay python prep.py (NumPy/SciPy). Actual script executed. Frozen stdout JSON. Physical resource caveats: bosonic capacity finite but grows with M; work quantum N and ring/clock profiles supplied; no actual hardware, no global spontaneous geometry from a battery; no fixed-strength exponential random-tail retention. The main exact result is that a finite coherent work reservoir can remove the prior reset's anchor-record obstruction and provide a time-uniform microscopic charging error independent of engineered plateau length, without taking interaction penalties to infinity.