# Observer-energy clock renormalization: unique additive repair and sharp digital precision threshold

This continues `relay.py` in the preceding recursive maximum-volume relay packet. A seed timelike pair generated a binary tree of paired tetrahedral null legs. Child intervals are τ/√6, but uniformly weighted binary exchange counts define a singular-continuous time measure on [0,1]. Here we identify a locally conserved observer-energy weighting that repairs that clock exactly, and prove a sharp information-precision criterion for approximating it. The argument is conditional on the same supplied flat causal geometry and seed interval, not a derivation of their physical origin.

Mathematical context: [Kabanov–Liptser–Shiryaev, On the question of absolute continuity and singularity of probability measures (1977)](https://www.mathnet.ru/php/archive.phtml?jrnid=sm&option_lang=eng&paperid=3876&wshow=paper) extends Kakutani's product-measure criterion to adapted sequences. Our proofs below use elementary likelihood/Hellinger martingales for the actual recursive relay. Context for the absence of an intrinsic frame is [Bombelli–Henson–Sorkin, Discreteness without symmetry breaking](https://arxiv.org/abs/gr-qc/0605006).

## 1. Additive positive clock conservation forces a relational observer covector

Suppose a physical clock increment is a continuous positive function T(v) of future timelike displacements. Require additivity over arbitrary resolved consecutive exchange displacements: T(v+w)=T(v)+T(w). This is stronger than additivity only for the particular tetrahedral refinement. The positive future cone generates the full real vector space: every x=p−q is a difference of future timelike vectors. Extend T(x)=T(p)−T(q); this is well-defined because equality p−q=p'−q' implies p+q'=p'+q, and additivity. The resulting continuous additive real functional is linear. Positivity implies its covector lies in the dual future cone (with metric signs accounted for). There is no nonzero Lorentz-invariant fixed covector, so no nonzero additive positive intrinsic clock exists as a scalar of a single unconditioned displacement.

If a seed timelike pair supplies normalized future u, require only invariance under its compact little group SO(3). In its rest frame the spatial part of the linear covector must vanish. The unique normalized functional with T_u(u)=1 is

    T_u(v)=−η(u,v).

This is the ordinary observer-time component, derived here from additivity and relative isotropy, not a new spacetime metric. A function depending only on invariant interval τ cannot satisfy arbitrary composition; on the restricted binary split alone T(τ)=2T(τ/√6) would instead admit τ^d times a log-periodic modulation, d=log 2/log√6, and both children would still receive equal weight. Such a scalar fit does not repair the prior singular coordinate-time measure.

For the actual relay v_±=v/2±τe/(2√3), e a unit spacelike vector perpendicular to v, let U=v/τ and E=−η(u,U)>0. E is the normalized relative observer-energy (no physical mass or energy scale identified). Then exact transported local conservation is

    E_± = sqrt(3/2) E(1±βX/√3),
    f_± = T_u(v_±)/T_u(v) = E_±/(√6 E),
    f_++f_−=1.

Here β=sqrt(1−E^-2) and X is the signed cosine of the split direction relative to the projected root observer in the parent rest frame. The relative observer record simply transforms into each child's rest frame by Lorentz boosts; no global coordinate time query is needed. A parent-only invariant scalar cannot distinguish the equal-invariant-length child intervals. The scalar relative speed β without direction is also insufficient to compute the realized f for arbitrary split direction (unless β=0), since different X give different weights. Root time-direction information, or equivalent record of its projection, is necessary for this exact correction.

Along any root-conditioned path define the address allocation using these fractions instead of 1/2. They telescope: the address measure of a level-n leaf is T_u(v_leaf)/T_u(v_root). The renormalized address equals normalized observer time exactly. This yields a constant lapse in the new address and the common kinematic null cone for every limiting relay curve referred to the same root observer, because the previous null-tangent limit satisfies |dx/dT_u|=1 a.e. Changing timelike root observer changes both spatial coordinates and clock via the supplied Lorentz metric, preserves the null condition, and produces conventional Doppler factors. This is **not** a derivation of the dynamical photon speed or gravity's cone, and does not establish one global spacetime-independent observer direction.

The executable checks 512 randomly boosted root/parent choices, relative energy transfer, independent frame covariance and null speed in a different root frame. Maximum frame-covariant fraction error 9.39e−15; null speed residual 2.36e−14.

## 2. Precision criterion for a fixed realized exchange tree

On a fixed realized tree, let μ be the true observer-time probability measure and ν an implemented address measure. Their local conditional left weights are f and w. Here f is in [c,1−c], c=(1−1/√3)/2, uniformly at every node. First take w also in some compact subinterval of (0,1). Along any address, define likelihood density

    Z_n=ν(I_n)/μ(I_n)=∏_{j≤n} w_{chosen,j}/f_{chosen,j}.

Under μ this is a nonnegative martingale. The conditional mean log increment is −D(Bern(f)||Bern(w)), and its conditional variance is at most C(w−f)^2, by the mean-value theorem for the logarithm on the compact interval. The KL divergence obeys 2(w−f)^2≤D≤C'(w−f)^2 (Pinsker and the χ² bound). The constants depend only on the compact interval. Let P_n=Σ_{j≤n}(w_j−f_j)^2, predictable along the realized address. If P_∞<∞, martingale convergence localized to bounded P_n gives finite log-density. If P_∞ diverges, sum the centered martingale increments divided by 1+P_n: their variance sum is at most C Σ ΔP_n/(1+P_n)^2≤C. Martingale convergence and Kronecker's lemma imply that the original centered sum divided by P_n tends to zero. Its negative KL drift is at least 2P_n in magnitude, hence Z_n→0 on the divergent event. Under ν the analogous argument holds for 1/Z_n. In particular:
* If the square error budget is finite on both measures' typical paths, μ and ν are equivalent.
* If the square error budget diverges on μ-typical paths, Z_n→0 μ-a.s., so ν is singular with respect to μ.

The divergence conclusion is actually valid even if w approaches 0 or 1 or equals an endpoint. At each node the conditional Hellinger affinity is A=√(fw)+√((1−f)(1−w))>0, and 1−A≥(f−w)^2/2 by the Cauchy–Schwarz relation between total variation and affinity. The process √Z_n/∏ A_j is a nonnegative μ-martingale (if a previous Z=0 the process remains zero). It converges finite μ-a.s. When P_n diverges the denominator product tends to zero, forcing Z_n→0. The martingale limit gives the absolutely continuous component of ν relative to μ, so ν is singular if the divergence occurs μ-a.s.

For the sufficient direction, if δ_n is a deterministic bound on |w−f| at depth n and Σδ_n²<∞ and both conditional probabilities stay in compact positive intervals, there is an immediate uniform L² certificate. At a node:

    E_μ[(w_chosen/f_chosen)^2 | past]
       = 1+(w−f)^2/[f(1−f)] ≤ 1+Cδ_n².

Thus sup_n E_μ Z_n² ≤ exp(CΣδ_n²), and similarly for the inverse under ν. Both densities are uniformly integrable, so equivalence holds on **every** such realized tree, not merely almost all. If Σδ_n<∞, log likelihood increments are uniformly summable, so the two densities are bounded above and below by positive constants.

As long as the allocation is nonatomic/full support, reparametrize addresses by the increasing CDF F_ν. The physical clock in its new parameter s' is F_μ(F_ν^−1(s')). Equivalence gives an absolutely continuous clock with finite positive lapse a.e. and absolutely continuous inverse, not necessarily C1; a bounded-density pair gives a bi-Lipschitz clock. Singularity produces a singular clock function (when the CDFs are homeomorphisms). Exact allocation w=f gives identity and hence a truly constant smooth lapse. Approximate equivalence alone cannot force a common cone with a globally uniform metric lapse.

## 3. Exact threshold for local thermodynamic-style power allocation

Consider the supplied local alternative

    w_p = f^p/[f^p+(1−f)^p],   0≤p≤P<∞.

p=0 is the original equal count, p=1 is observer-energy conservation. Let p_n be any deterministic bounded sequence. Uniform compactness gives |w_{p_n}−f|≤C|p_n−1|. Hence Σ(p_n−1)^2<∞ is sufficient for equivalent measures on every geometry tree. For the converse, sample true observer-time paths in the random Haar-mark tree. In its parent frame, each fresh raw cosine X is independent uniform on [−1,1]. Under μ the signed chosen cosine has density (1+bX)/2, b=β/√3, after integrating over the chosen branch. Convexity gives E[(1+bX)log(1+bX)]≥0; the log of the relative energy has drift at least log sqrt(3/2)>0, with bounded increments. The martingale strong law forces β→1 almost surely.

Once β≥1/2, the logarithmic odds λ=log(f/(1−f)) have a nondegenerate uniform orientation range. Since ∂_p w_p=w_p(1−w_p)λ, the mean squared difference, conditional before drawing that mark, is bounded below by c_P(p_n−1)^2 uniformly in β≥1/2. More explicitly, integrate over |X|≥1/2, where |λ|≥log[(1+a/4)/(1−a/4)]>0, and use the positive minimum of w_p(1−w_p) on the compact p and f range. The squared error is itself bounded by C(p_n−1)^2. Weighted martingale strong law implies that its sum diverges whenever the deterministic square budget diverges: the centered variance is O((p_n−1)^4), bounded by a constant times (p_n−1)^2, so the weighted variance sum is finite just as above. Therefore by Fubini and the likelihood argument the measures are singular for almost every random relay tree.

The exact classification for the supplied bounded exponent family is

    μ ~ ν   iff Σ(p_n−1)^2 < ∞;
    μ ⟂ ν  iff Σ(p_n−1)^2 = ∞,

with the necessity holding for almost every random tree. Any fixed exponent different from one gives mutually singular clocks. Departures p_n=1+c n^(-α), nonzero c and nonnegative bounded p_n, give threshold α>1/2. α>1 is sufficient for bi-Lipschitz via absolute summability. The marginal α=1/2 still fails although the error vanishes at every individual level.

A leading asymptotic sharp drift is available when p_n→1 but the square budget diverges. At f=(1+aX)/2, a=1/√3,

    I = E_uniform [f(1−f) log²(f/(1−f))] = 0.10272529932...
    D(f||w_{1+δ}) = (I_local/2) δ²+O(δ³).

The local coefficient is the Bernoulli logistic Fisher information, and the average I/2≈0.05136264966 is the limiting coefficient as β→1. Taylor's bound is uniform. Therefore log Z_n/Σδ²→−I/2 along true-time typical paths by the same weighted martingale law (averaging raw orientation at each step). Implemented-time typical paths have reciprocal asymptotic sign +I/2, because for p≥0 their signed cosine density w_p((1+bX)/2) (with respect to dX) biases toward positive X, ensuring relative energy drifts at least as fast as the uniform branch case. This is a model-specific nonzero information-distance constant, not a physical fundamental constant.

## 4. Finite integer counts: a sharp lower bound even against adaptive feedback

A directly implementable count scheme gives each node M_n equiprobable integer labels and allocates k_n labels to its left child, w=k_n/M_n. Deterministic M_n≥3 are the available local resolutions. Nearest rounding has |w−f|≤1/(2M_n), and w stays uniformly positive away from 0 or 1. Thus ΣM_n^-2<∞ guarantees equivalent repaired address and physical time on every tree; ΣM_n^-1<∞ suffices for the stronger bounded lapse.

Necessity is independent of the rounding algorithm, even if it uses feedback, tree lookahead, or zeros/ones. Every w on the grid has error at least d(f,(1/M_n)Z). Under true-time sampling, β→1 independent of implementation. Raw f is uniform on an interval of width b=β/√3≥1/(2√3) eventually. For large M, at least M b−2 complete rounding bins lie in that interval; each integrates squared distance 1/(12M³). Consequently once M b≥4 the averaged squared error is ≥1/(24M²). The finitely many smaller M≥3 also have a strictly positive lower scaled bound by continuity and the nonzero interval width. The minimum grid distance squared has uniform upper bound 1/(4M_n²), so if ΣM_n^-2 diverges its realized summed error diverges by the weighted martingale argument. This lower bound uses only the random true-time path, so even a future-aware algorithm cannot reduce it. For almost every tree, the Hellinger proof in section 2 now forces ν singular with respect to μ. Hence **no adaptive finite-grid clock allocation can evade the divergence threshold** (for the specified deterministic available M_n).

In particular, for bits M_n=2^{b_n}, constant b or b_n=ceil((1/2)log_2 n) fails. b_n=ceil(α log_2 n), α>1/2, suffices for equivalent clock. This precision threshold concerns integer multiplicities of *addresses* or sampling labels, not physical cloning of an unknown quantum state. A finite register with a uniform label and conditional comparison realizes the allocation distribution, while any reversible quantum implementation must retain label/gate garbage unless corrected.

High-resolution rounding has a second exact asymptotic coefficient. The mean squared nearest-grid error multiplied by M² approaches 1/12 (uniform fine-bin average). Uniform Taylor expansion on compact f and a Riemann sum over bins then gives

    lim_{M→∞} M² E_orientation D(f||round(Mf)/M)
     = log[(1+a)/(1−a)]/(12a)
     = 0.190086499075237...

at β→1. Same leading term in reverse KL. For diverging square budget, M_n→∞, nearest rounding, log-likelihood normalized by ΣM_n^-2 tends to minus this constant under μ, by bounded martingale law and the uniform fine-bin limit for β in a fixed compact neighborhood of 1. This is an exact precision-cost coefficient in the model.

## 5. Computational controls

512 independent finite boosted clock/relative-observer/null-cone checks, and 64 full independent trees of depth 13, 524288 final leaves, certify finite likelihood normalization and both L² inequalities. For exponent decay α=.75, measured E_μ Z²=1.06881477 with finite-tree upper certificate 1.19799195; inverse measured 1.07143633 with upper 1.24655515. These finite inequalities support the analytic square-summable argument, though finite depth alone cannot certify singularity.

22 independent path ensembles (2048 paths each; 4096 levels) compare count, six exponent correction/decay modes, exact repair and digital precision schedules under both measures. Representative true-time mean log likelihood versus negative accumulated conditional KL:
* equal counts: −236.277 vs −235.727;
* p=.75: −13.390 vs −13.590;
* exact p=1: 2.22e−14 vs 1.92e−14 at roundoff;
* p=1+n^-0.25: −6.3119 vs −6.1956;
* marginal p=1+n^-0.5: −.35459 vs −.36324;
* square-summable exponent decay n^-0.75: −.06698 vs −.05961;
* fixed M=8: −10.8944 vs −10.9566;
* M=max(3,ceil(sqrt(n))): −1.28913 vs −1.25128;
* M=max(3,ceil(n^0.75)): −.26031 vs −.26834.

All sampled likelihood means agree with their expected cumulative drifts within six standard errors. Grid integration through M=512 gives scaled mean squared error .08342756 versus exact limit .08333333; scaled forward KL .19036976 versus .19008650. The finite marginal power/precision cases converge slowly, illustrating why numerical observation of very long but finite histories cannot decide clock equivalence without the analytical theorem.

Replay: `OPENBLAS_NUM_THREADS=1 python clock.py` (Python+NumPy). The previous packet's analytic tetrahedral split and singular uniform-count measure are premises; no external datasets needed. This supplies exact conditional clock renormalization and a resource-scaling obstruction to fixed-resolution counting. Neither the additive law, seed observer, reference-memory evolution, metric, nor physical Lorentz symmetry is derived from more primitive quantum dynamics. No standalone smooth gravitating spacetime or experimentally confirmed speed of light is claimed.
