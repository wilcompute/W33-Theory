# Autonomous coherent parking: geometry retention at fixed finite interaction penalty

## Context and research boundary

Baseline master fbef3e6e318dca4767204ace06c4d00fff05b679. The [previous preparation packet](https://github.com/wilcompute/W33-Theory/blob/fbef3e6e318dca4767204ace06c4d00fff05b679/analysis/rocky_toe_replays/autonomous_record_frames_20261229/prep.md) produced an actual bounded-degree mobile-work paired-colour SU(2) preparation ladder, but its endpoint was transient, and making the large-N approximation accurate by a norm estimate required growing penalty. Parallel rounds 13133–13135 still report copying-cone anisotropy/hidden response, finite density-area disagreement, and mixed parent families rather than a demonstrated physical manifold; this retention comparator neither assumes nor derives those claims. Targeted repository search "parking determinant retention" returned no matching code; not an exhaustive audit. Established precedents are [perfect spin-chain state transfer](https://arxiv.org/abs/quant-ph/0309131), [Feynman-Kitaev clock idling](https://arxiv.org/abs/1712.07395), and [Aldous' spectral gap theorem](https://arxiv.org/abs/0906.1238). The contribution is an actual paired determinant creator plus bounded-degree parking implementation, an exact Pascal time-average, and a uniform finite-J error bound which improves as the auxiliary parking space grows. The spin-transfer and history padding concepts are standard.

## 1. Local retained parking resource

Take the prior oriented cycle of N+1 vertices with paired conjugate colour registers and exactly one mobile head carrying work N-m. Its connected prefix of m occupied pairs is created and erased by a Hermitian nearest-neighbour Bell creator. The adjacent two-layer positive swap parent H0 has energy J per symmetric component; at m≤N the unique joint SU(N)-invariant kernel is the column determinant pair D_m. The append overlap is
   a_m = sqrt[(N-m)/(N(m+1))].
Instead of stopping at m=N, add an identical dangling linear path of length M-N to each cycle vertex, where M>N. The head may enter the path attached to the sole vacancy when m=N. On that parking tail it moves as a single particle, leaving the N paired colours unchanged. The counter needs no additional internal levels at fixed N: each parking position is a single-head occupancy, and the cycle local dimension and maximal degree are constant with M (cycle vertices degree 3, path vertices degree ≤2). The path position is a retained record of elapsed progress. This family is covariant under cyclic translations, not homogeneous along each tail: the static edge strengths are engineered as below and copied identically at all possible anchors.

The reached state graph has progress index m=0,...,M. For m<N the head has work N-m and one birth appends a pair; m≥N refers to parking positions, all with zero remaining battery work and N occupied pairs. The total assigned bare energy Σ occupied pairs + remaining head work is N units exactly. Reverse terms restore work and may erase geometry. The oriented cycle, initial one-head/work preparation, finite tails, and fixed coupling profile remain supplied. No external bias sweep, timing pulses, fresh reservoir, entropy disposal, or measurement during evolution.

Define projected edge t_m=Ω sqrt[(m+1)(M-m)]. For m<N choose physical birth amplitude
   b_m=t_m/a_m=Ω sqrt(N)(m+1)sqrt[(M-m)/(N-m)],
and for m≥N use the bare parking-hopping amplitude b_m=t_m (including the edge N→N+1). Choose
   Ω=g/max{N sqrt[N(M-N+1)], (M+1)/2}.
Both types then ≤g: b_m increases through birth so its maximum is b_(N−1); t_m≤Ω(M+1)/2. The pair penalties J remain fixed independent of tail length. This differs from the previous primitive with b_m proportional to m+1; here the counter-dependent square-root factor is an engineered fixed local operator. It introduces no absolute label and no time variation, but is not asserted to arise from already-derived natural matter.

On the exact zero-penalty column subspace P the full ladder is spin-M/2, with H_P=−2Ω S_x. Starting blank, the probability in history m at time t is exactly Bin(M,p), p=sin²(Ωt). Geometry retention is m≥N, not the terminal state m=M:
   F_(N,M)(t) = Pr[Bin(M,sin²Ωt)≥N].
The first projected period is T0=π/Ω. For any fixed central fraction δ..1−δ of that period the binomial failure tends exponentially to zero as M grows at fixed N. This includes both outbound and returning parked head positions. Uniform coherent initial anchor is preserved in the full state: all anchor sectors are unitarily identical with phase convention squared between the conjugate determinant layers. Conditional success is a coherent relation between geometry and the retained tail location. Tracing the physical head/path label dephases the positional vacancy superposition; retention is not an unconditioned pure spatial state of the colours.

## 2. Exact time-average and Pascal geometry

Integrating the binomial probability over uniform phase θ=Ωt in [0,π] gives
  avg(F) = 1 − Σ_(m=0)^(N−1) [C(2m,m) C(2(M-m),M-m)/4^M].
Indeed the phase average uses the beta integral of sin^(2m) cos^(2(M-m)). Write c_m=C(2m,m)/4^m; telescoping the ratios yields Σ_(m<N)c_m=2N c_N, hence at fixed N
  1−avg(F) ~ 2N c_N/sqrt(π M).
For N≪M with N large this is asymptotic 2 sqrt(N/M)/π. This genuinely reverses the former bare endpoint result avg= c_N ~1/sqrt(πN): adding physical memory positions that all mean "geometry complete" gives an untimed high-retention ensemble during one recurrence. M=N reduces exactly to the earlier endpoint law.

For example N=6, M=16 ideal average .5978813; M=64 .8068880; 1,024 .9522394; 65,536 .9940340; 1,048,576 .9985085. These are analytic, not simulations of million-site microscopic Hilbert spaces. At M≫N³, Ω~2g/M, so the length of the high-retention interval grows linearly M/g and initial threshold time ~sqrt(NM)/g. Increasing lifetime takes space and time and slows the birth interactions; no instantaneous storage gain.

## 3. Finite J proof with no cumulative dwell-time penalty

The previous preparation bound grew proportionally to the entire evolution time, which would undermine long parking. Here colour errors can only be generated during the first N creation steps; parking hops preserve P and Q separately. The exact invariant colour symmetry sector has a positive gap to all noncolumn states
  Δ = 2J(2−2cos(π/N)).
For occupancy m this is bounded by the smaller path gap at m=N. The sign-twisted adjacent swap Laplacian acts once in each matching permutation irreducible factor (Aldous theorem); each noncolumn factor must be nontrivial, giving the factor two. Full parking repeats the same m=N penalty with no change in its gap. No penalty increase with M.

Let A=PVP, V the full birth+parking Hamiltonian, ψ=e^(−itA)ψ0 projected ideal, Q=1-P. The dressed comparison
  χ(t)=−(H0|_Q)^(-1) QV ψ(t)
  φ=ψ+χ
has residual (i∂t−H)φ=iχ'−Vχ since H0χ cancels QVψ. At blank QVψ0=0 exactly because one pair is already the column, so φ(0)=ψ0. Duhamel controls actual evolution by the integral of this residual and final norm χ; no stochastic assumptions or external stop. The crucial point is QVψ is supported only at m≤N, so χ only samples birth strengths and the first parking edge, not the far-tail norm.

Let q=Ω N^(3/2)√M, upper bound on every birth edge, and r=Ω√[(N+1)M]≤q for N≥2, upper bound on adjacent projected edges near creation. Then ||QV P||≤2q and the source only sees P_(≤N). The derivative P_(≤N)A has norm ≤2r on P_(≤N+1). V restricted to χ support has norm ≤2q+r≤3q. Hence
  ||χ||≤2q/Δ,
  ||iχ'−Vχ||≤10q²/Δ sqrt[Pr(Bin(M,sin²Ωt)≤N+1)].
For M≥2(N+1), split the phase on [0,π/2] at θ0=(π/2)sqrt[2(N+1)/M]. Above θ0, binomial mean ≥2(N+1); multiplicative Chernoff and sinθ≥2θ/π give sqrt(lower tail)≤exp[−M θ²/(4π²)]. Integrating and reflecting the second half of the period gives
   ∫_0^T0 sqrt(lower tail) dt ≤ [π sqrt(2(N+1)) + 2π sqrtπ]/(Ω√M).
Therefore the actual vector error, uniformly in the entire first projected period, is at most
   ε(M)=2q/Δ + 10q²[π sqrt(2(N+1))+2π sqrtπ]/(Δ Ω√M).
At fixed N,g,J, Ω~2g/M, so ε(M)=O(M^−1/2). In particular true finite-J success tends to 1 uniformly on any fixed central fraction, with failure ≤(sqrt(1-F)+ε)^2 = O(M^−1). The actual first-period average also tends to 1 by integrating the same inequality and the beta-binomial formula. The generic estimate is conservative; at fixed J,g and growing N it is sufficient to grow M faster than N^11 to achieve vanishing norm error, not a minimal resource bound. This eliminates a growing *local penalty* even in a scaled family at the price of enormous auxiliary volume and weak birth amplitudes. For fixed target N=6, local dimension is fixed. This does not establish high retention for infinite time at fixed finite M.

### Sharper beta-function certificate

An even better bound uses the column structure. Reverse Bell removal on a column maps exactly to the preceding column: the partial trace of the antisymmetrizer is proportional to the smaller antisymmetrizer by symmetry and trace. Thus QV P acting on |D_m> is solely forward creation, orthogonal to all column levels except m+1 where its norm is b_m sqrt(1-a_m²). At m=0 that vanishes, and park stages also have none. Define for 1≤m≤N−1
  u_m=b_m sqrt(1-a_m²)/[2J(2−2cos(π/(m+1)))].
Each virtual correction in level m+1 has norm ≤u_m; distinct m corrections are orthogonal. Its V norm ≤sqrt(b_m²+b_(m+1)²)u_m because append and reverse images occupy distinct levels. The ideal coefficient c_m(θ)=i^m sqrt[C(M,m)] sin^mθ cos^(M-m)θ has absolute max
  A_m = sqrt[C(M,m)(m/M)^m(1−m/M)^(M-m)].
Its total variation over the first period is 4 A_m and integral absolute amplitude
  I_m = sqrt[C(M,m)] B((m+1)/2,(M-m+1)/2)/Ω.
Consequently a sharper full-period upper bound on actual-vector error is
  ε_sharp = max_m u_m + Σ_(1≤m<N) u_m[4 A_m + hypot(b_m,b_(m+1)) I_m].
Again fixed N,J,g gives O(M^−1/2), and this certifies smaller resources than the generic Chernoff bound, although still pessimistic. N6,J/g10 at M=2^28 gives ε_sharp≤.01318944 (sufficient, not necessary); ε_sharp sqrt(M) approaches approximately216.096. These very large M are analytic bounds only. No simulation of such enormous microscopic systems.

## 4. Actual finite-J tests (not a truncated projected evolution)

The previous full permutation-vector basis e_π=vec(S_π)/N^(m/2) is used for each occupancy m≤N; dimension m!. The Gram matrix N^(cycles(π^-1σ)−m) is Cholesky transformed to an orthonormal basis, and the full colour penalty diagonalized. Reverse partial trace adjoint matches append after this Gram transform. Parking stages repeat the *entire* N! block, including excited noncolumn sectors; parking hops carry identity in colour. Thus the full invariant dimension is Σ_(m<N)m! + (M−N+1)N!. Tests N2,3,4,6 have maximum Hermiticity/adjoint defect 5.25e−14 and correct gap. Exact dense eigensimulation for N≤4; actual N6 sparse propagation by Chebyshev expansion with spectral enclosure [−2g,4(N−1)J+2g], and analytic Bessel contour truncation error <7e−62 in the tested cases. Small numerical roundoff matrix elements below 1e−13 are dropped and their Frobenius norms checked <1e−10; this is not an interval-certified propagator.

Thirteen cases, 109 time snapshots verified, all norms within 5e−12. Projected success means *actual* probability of the determinant pair at m≥N (not merely occupied site count). Both finite-J error bounds checked against vector differences.

- N2 J/g=2, M16/64/256/512 midpoint retention .999936708/.999994677/.999999649/.999999911; M512 all sampled fractions .2–.8 retain ≥.999999911.
- N3 J/g=5, M12/48/192/512 midpoint .998791950/.999999301/.999999989/.999999998; M512 all sampled fractions .2–.8 retain >.99999999846.
- N4 J/g=5, M16/64/128 midpoint .994694794/.999979556/.9999999498; at M128 sampled central min .999128639.
- Actual N6, J/g=10: M18 has 9,514-state invariant dimension, midpoint .976688328, 0.35-period .975537607. M36 has 22,474-state dimension, midpoint .999371912, 0.35-period .977497983, 0.65-period .999824558. Norm residual <5e−12. Full-vector error can be much larger than retention error (wavepacket phase and position within parking tail differ while determinant record remains completed); e.g. M36 central vector error ~.345. The moderate N6 results are useful qualified tests, not assertions of arbitrarily high uniform success at those exact M. The asymptotic uniform theorem provides that at sufficiently large M.

Exact time-averages through M=2^20 cross-checked against direct phase quadrature (asserted tolerance through M=4096, larger values diagnostic). Sharp analytic bounds evaluated to M=2^28. These are finite autonomous comparators, no hardware or full CI.

## 5. Physical conclusion and next question

A long-lived coherent geometry can persist for an asymptotically full fraction of a finite internal recurrence with *fixed local energy scale*, no external stop and no discarded stabilizing record. The retained spatial parking resource is the price. This is not irreversible stabilization: at each fixed finite M the closed unitary still has recurrences, and at the end of a projected period the state returns blank. The finite-J proof is uniform only over one supplied projected period; accumulated deviations in many repeats require separate analysis. No literal absorbing state can arise in finite closed Hermitian evolution from an orthogonal initial sector. Long-lived geometry therefore needs a retained return path, effective thermodynamic limit, or external/open control. The next goal is deriving the required distribution and coupling profile from homogeneous native local matter rather than engineering it, and replacing one particle parking tails with an internal network of recyclable records while respecting the same work and recurrence constraints.

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python prep.py. Actual function bodies executed in the Python cloud; the extra sharper bound was separately evaluated on all frozen trajectories and all assertions passed. The replay outputs JSON; results frozen in prep.json. No push from this worker.
