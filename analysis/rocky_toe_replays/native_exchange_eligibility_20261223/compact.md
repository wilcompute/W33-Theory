# Finite modular Gauss penalty: exact all-residue reduction and common-branch activation tradeoff

## Context

Continuation of [local neutral exchange](https://github.com/wilcompute/W33-Theory/blob/daf701e121430647c74fe49c3719522864a9acd1/analysis/rocky_toe_replays/local_neutral_exchange_20261223/LOCAL_NEUTRAL_EXCHANGE.md) and its unsynchronized external monopole comparator compact.md. The native polar fibre has N=27,360 vertices, 85,050 edges, connected incidence B1, and prior integral first homology zero. Hard Gauss B1 b=n mod N enforces integer average external Villain branch. The previous exact perimeter bound with effective beta=N beta held under that arithmetic constraint; the unrestricted fractional residue sector has sign cancellations. Here remove the hard modular constraint by a finite local violation cost, derive the precise induced residue weighting and finite-volume Wilson bounds, and construct explicit finite-energy common-branch paths. Context for modified Villain branches: [Sulejmanpasic–Gattringer](https://doi.org/10.1016/j.nuclphysb.2019.114616), [Fazza–Sulejmanpasic](https://doi.org/10.1007/JHEP05(2023)017); the comparison theorem we use is [Guth](https://doi.org/10.1103/PhysRevD.21.2291).

## 1. Exact finite-penalty reduction

For each external plaquette independently, n is the sheet integer branch and b is an oriented fibre edge register in Z_N. The modular violation g=B1 b−n mod N has a supplied local positive weight f(g_i) at each vertex. B1 has image all sum-zero vectors over Z_N, and every allowed image has N^(E−N+1) preimages (spanning-tree argument in preceding report). Hence for fixed n

    sum_b product_i f(g_i) = N^(E−N+1) (f^{*N})(−r),
    r = sum_i n_i mod N.

Here * is cyclic convolution, r is the fractional average residue field, and normalization of f cancels. This identity is exact, including all auxiliary cycle multiplicities (or quotient by the local face-translation redundancy as before). For every strictly positive f, every residue has nonzero weight; there is no imposed arithmetic neutrality. Write p=f^{*N}/(sum f)^N. For symmetric positive-definite f, p(0) is maximal, so w_r=p(r)/p(0)∈(0,1].

### Uniform excited energy (flat modular projector softening)

Let f(0)=1 and f(s)=u=exp(−Delta) for s≠0. The Fourier coefficients are a=1+(N−1)u at trivial character and b=1−u at all others. Thus

    p(0)=[1+(N−1)(b/a)^N]/N,
    p(r!=0)=[1−(b/a)^N]/N,
    w_r=w=[1−(b/a)^N]/[1+(N−1)(b/a)^N].

Under uniform prior over residues, nonzero residue probability equals (1−1/N)[1−(b/a)^N]. For u=c/N² this tends to 1−exp(−c), so a large fibre requires Delta≈2 log N + log(1/epsilon) for small epsilon. A fixed finite Delta does not uniformly implement a hard arithmetic constraint as N grows. At actual N, Delta=20 gives p0=.213795 and w=.000134412; Delta=24 gives p0=.972137 and w=.00000104761. These are properties of the penalty alone, not the gauge-weighted equilibrium residue density.

### Charge-sensitive heat-kernel penalty

Instead choose f_t(s)=p_t(s), the continuous-time random walk kernel on Z_N making +1 and −1 jumps each with rate 1. All f_t(s)>0 at finite t>0, and Fourier eigenvalues exp[−2t(1−cos(2pi k/N))]. The local dimensionless energy is E_t(s)=−log[f_t(s)/f_t(0)], normalized to zero at s=0. Exact semigroup convolution gives p=f_{Nt}. This penalty has a local elementary charge cost asymptotic to −log t at small t, so static suppression t=O(1/N) needs only log N unit-charge cost rather than 2 log N flat cost.

For cyclic distance d(s,0), a walk reaching s needs at least d jumps. Poisson tail and no-jump probability imply

    1−f_{Nt}(0) <= 2Nt,
    w_s <= exp(2Nt) (2Nt)^d/d!,
    E_t(s) >= d log[1/(2t)]−2t+log(d!).

The tail bound follows from Markov applied to the falling factorial of the Poisson count (or direct series), not a Gaussian approximation. All probabilities positive for arbitrarily large charge at finite t. The replay independently checks the flat Fourier and heat semigroup formulas on six small moduli, four parameters each, for 48 comparisons.

## 2. Finite-volume Wilson bound, even without gradient penalty

For a fixed pattern r on P external plaquettes, the real diagonal and relative action split as in the preceding arithmetic-neutral report: diagonal Villain has fractional offset r/N, and the relative Gaussian theta lattice is shifted by r/N. After integration over real gauge directions and compact common link lifts, the first partition ratio to r=0 is a translated theta on the common coexact integer quotient; the second is a translated theta on the full relative integer lattice. Both separately <=1 by Poisson positivity: a translated Gaussian theta is maximized at the unshifted lattice. This remains true with no relative gradient penalty eta, because beta,kappa>0 make relative Q strictly positive. Therefore Z_r<=Z_0 for each fixed r pattern.

With the finite local modular penalty (after summing b), write Z_soft normalized by the all-zero residue auxiliary weight, and Z_hard=Z_0. Then

    Z_soft/Z_hard <= (sum_r w_r)^P = p(0)^(-P).
    Pr_soft(any nonzero residue) <= 1−p(0)^P.

The all-zero residue conditional measure is exactly the preceding arithmetic-neutral gauge ensemble. For any unit-norm observable, including a Wilson loop, the expectation discrepancy is <=2 Pr_soft(bad). For flat and heat penalties respectively:

    Pr_bad <= P N(N−1) exp(−Delta);
    Pr_bad <= 2NtP.

For the flat case, union-bound all independent vertex excitations before total residue summation; p0>=probability no local excitations. For heat, union-bound all jumps over NP independent walk factors. Gauge weights can only tighten the above conditional mixture estimate, by Z_r<=Z_0. This is a genuine finite-parameter, finite-volume estimate allowing all fractional residues.

Suppose on a sequence of finite bases the hard perimeter lower bound for loops length<=L is exp(−c L), using the conditional theorem and the ordinary Villain lower bound with some c>0. Choosing

    t <= exp(−cL)/(8NP), or
    Delta >= log(4PN(N−1)) + c L

ensures W_soft>=W_hard−exp(−cL)/2>=exp(−cL)/2. A perimeter estimate therefore carries along an explicit growing-penalty sequence, not a fixed finite Delta or t thermodynamic phase. This is a controlled limit, not a solution of unrestricted finite-penalty gauge deconfinement. The previous negative residue-sector example still precludes simply dropping nonneutral sectors at fixed penalty.

### Combining with the exact polar cut gas

Let A bound the total oriented cut weight. From the previous report Z over all gradient classes at one external plaquette <=1/(1−A); the neutral contribution <=B0=1+A²/(1−A), since no single nontrivial cut has zero-sum integer representative. The total nonneutral contribution is <=B1=A/(1−A), by summing all nonempty cut sequences. Drop the positive integrated relative Gaussian action; apply the common shifted theta bound relative to unshifted. Since the hard relative partition >=1, the ratio of the weighted bad-sector partition to hard is bounded by

    Z_bad/Z_hard <= (B0+w_max B1)^P−B0^P,

where w_max=max_{r!=0} w_r. Subtraction here is only the difference of two explicit combinatorial upper-bound expansions, not subtraction of an upper bound on an actual partition. It precisely selects terms with at least one nonneutral plaquette. Pr_bad<=min(1,Z_bad/Z_hard). At eta=15 (gradient weight exp[−eta ||d_Y n||²/2]), A<=4.43261457e−9. On 16^4 base, P=393216:

    Delta=20: Pr_bad <= 2.343e−7.
    Delta=24: Pr_bad <= 1.826e−9.
    Delta=30: Pr_bad <= 4.463e−12.

These sharply improve the raw auxiliary-only bound, which can be nearly one on this volume. For heat kernel t=1e−11, use w_max<=min(1,expm1(2Nt)); Pr_bad<=9.538e−10. None of these finite numbers support exchanging volume and finite penalty limits to claim a fixed-parameter Coulomb phase.

## 3. Local common monopole activation once modular penalties finite

In the hard modular law, bounded local exact moves preserve total integer n and cannot change its common branch. With finite penalty a simple legal route reaches a different common branch all +1 from n=0. Keep cumulative Gauss violation at root of a fibre spanning tree. Increment each n_i once, then route its unit negative violation to root: increasing oriented edge flow along the path cancels the violation at its current vertex and shifts one to the next vertex. Throughout, at most the root and one moving vertex violate modular Gauss. At the end the root accumulated −N, zero mod N. Thus every intermediate n remains binary, the number of primitive unit increments/edge shifts is N+sum_i distance(i,root), and the flat Gauss penalty barrier is <=2 Delta. The final b is a valid affine flow for n=1. For a chosen external plaquette, the common change can carry nonzero external d_2 nbar (not just gauge bookkeeping). This construction is a path in the supplied branch register graph, not a transition-rate calculation.

Actual prior flag-root distance histogram is [1,4,25,858,5800,7232,13440] (distance 0 to 6); sum distances=142628, total primitive count=169988. For a binary intermediate the gradient energy J sum_edges(n_i−n_j)^2 is <=85050 J, crude route upper bound. Seven finite tree fixtures replay all unit shifts and verify at most two violated vertices.

In contrast, **every** unit-total-change path between these common branch endpoints, including nonmonotone integer intermediate configurations, must reach sum_i n_i=N/2. For mean 1/2 each integer n_i has squared deviation >=1/4. The actual analytical graph Laplacian lower lambda>=.15 then gives

    gradient barrier >= J ||d_Y n||² >= J lambda N/4 = 1026 J.

Add at least one Delta for a flat modular penalty, since half-sum is nonzero mod N. For moves of bounded total change magnitude T, some intermediate has mean within T/(2N) of 1/2. The minimum variance at fixed integer total K is obtained by entries differing by at most one (balancing argument), yielding a barrier >= J lambda (N/4−T²/(4N)). The gradient bound therefore persists when any bounded number of increments occur simultaneously. This is a potential-energy barrier, not full interacting gauge free energy or tunnelling amplitude.

### Additional static/dynamic penalty tradeoff

The heat-kernel penalty reduces the local energy needed to suppress equilibrium fractional residues statically, but charges cannot be accumulated cheaply at one vertex. At the common branch midpoint, sum g≡N/2 mod N since incidence sums vanish. Cyclic triangle inequality gives sum_i d(g_i,0)>=N/2. Apply the energy bound of section 1:

    midpoint modular activation >= (N/2) log[1/(2t)]−2Nt,

for t<1/2, even if J=eta=0. At t=epsilon/(2N) (fixed static suppression target), dynamic barrier >= (N/2) log(N/epsilon)−epsilon. For t=1e−6, actual N gives 179,513.88 dimensionless energy units; for t=1e−11 gives 337,010.75. The flat modular penalty instead has at most 2 Delta over the explicit path (gradient barrier separate), and Delta scales logarithmically in N for static suppression. This exact tradeoff distinguishes a local charge-sensitive suppression mechanism from a flat penalty reservoir. No universal claim for all weight shapes or physical units.

The remaining challenge is a fixed-parameter Wilson perimeter bound in the presence of arbitrary nonclosed fractional residue cochains (the finite-volume TV estimates cannot give this), and deriving a physical update law avoiding the explicit activation tradeoff without hand-supplied clock or a nonlocal common branch operation. A valid alternative may change the microscopic penalty or use separate dynamical diagonal branch registers; no such completion claimed.

Replay: Node compact.js, exact cyclic convolution comparisons (48), finite tree path checks (7), actual incidence number and prior cut bounds evaluated. Calculations executed in V8. Wrapped heat kernel numerical p0 on actual N uses its no-wrapping Bessel sum at listed tiny total Poisson means; neglected wrap probability requires >=N jumps and is negligible but numerical values are not interval-certified. Stated inequalities use exact finite-group kernel. No hardware or full repository CI.
