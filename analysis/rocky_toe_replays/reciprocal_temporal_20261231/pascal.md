# Conserving Pascal reference reuse, temporal cumulants, and finite probe-driven supply

Baseline 00f0ee0, following the finite-reference Toeplitz theorem in the preceding pass (Life v0.87 research line). The prescribed physical interface transfers charge from sender battery to receiver battery while converting neutral labels to physical occupation and back. Other operations, including dense coding, act on neutral labels. The batteries have fixed joint global inventory, and remain inaccessible in the data path except for the prescribed shift. This pass compares repeated use of ONE such reference, rather than a fresh independent copy each time. Relevant primary literature: Åberg's catalytic coherence (https://doi.org/10.1103/PhysRevLett.113.150402), Bartlett et al. reference degradation and quadratic longevity (https://arxiv.org/abs/quant-ph/0602069), Lostaglio–Müller no broadcasting of coherence/asymmetry (https://doi.org/10.1103/PhysRevLett.123.020403). These general resource-theory results are not claimed as novel; the exact sector-polynomial recycling, finite-budget witness, matched W33 temporal discriminator and explicit relative-reference preparation below are comparators within the project's model.

## 1. Reuse is a coherent history sum, not repeated marginal fidelity

Let F be the feasible sector patterns r per trial, width m_r=product of local sector dimensions, P(z)=sum_F m_r z^r, independent fresh Bell inputs with product dimension D per trial. The same pure battery reference c_x over finite support Lambda is used for t trials (with no recovery/feedback during the unknown-input task). Supply enough deterministic initial sender charge at each arm to execute any allowed route in all t trials, and paired receiver capacity; e.g. t times max local number plus the extra reference width. The reference remains in fixed global total number, but each transfer consumes physical sender inventory. All shifted final states lie in the finite physical battery range. This is not a limitless cyclic return of the charge.

For routes R=(r_1,...,r_t) and S=(s_1,...,s_t), their post-interface battery states are translates by the TOTAL numbers |R| and |S|. Their Gram is therefore

    G_RS = sum_{x,y: x-|R|=y-|S|} conj(c_x)c_y,

not the product of independent-route Grams. If independently imposed additional phase-damping Grams H occur at each use, multiply by product_j H_{r_j,s_j}. This is a coherent channel on the whole history, since intermediate battery labels are not measured and shifts commute.

Apply the established no-saturation coherent support theorem to the compound t-trial channel, with local target dimension d_i^t, local mode dimensions T_i^t<=d_i^t. This upper bound even permits a collective encoder across all the fresh inputs and collective neutral decoding within each isolated recipient, provided the same specified shift-only reference channel is used. The lower bound does not require foreknowledge of future inputs: perform the neutral projected dense-code protocol independently as each fresh input arrives (with local corrections on that trial's neutral output). Projection/fallback is entirely neutral, and every failure branch is orthogonal to its correct dense-code label; the battery interface commutes with previously completed neutral measurements. Deferring those measurements until the end makes the cumulative Gram expression manifest. No success conditioning is used to report the data fidelity.

With one battery and no extra phase noise, the exact joint all-Bell optimum is

    F_opt(t)=lambda_max(W_t)/D^(2t),
    W_t[x,y]=sum_{R,S} m_R m_S 1[x-|R|=y-|S|],

where m_R=product_j m_{r_j}. W_t is the finite convolution compression of P(z)^t P(z^-1)^t, and a nonnegative Perron reference realizes it. Extra Gram factors H simply weight each R,S term. This extends the previous single-use Toeplitz theorem to retentive references. It is not a bound on protocols that access the battery as an extra message system, recycle charge by a reverse path, or change reference state using fresh input-dependent feedback.

### Explicit two-arm binomial law

Consider exactly one excitation per trial, two equal occupied mode counts M=1, fixed extra sender reference allocation x in {0,...,N}. Relative number shifts count which arm received the excitation after factoring the deterministic shift of the total sender count. There are binom(t,j) distinct paths with arm-1 count j. Vandermonde convolution gives

    W_t[x,y] = binom(2t,t+y-x)

(with zero if |y-x|>t). In particular a number eigenstate, N=0, has no initial relative phase coherence, yet

    F_opt(t,0)=binom(2t,t)/D^(2t).

Resetting the reference to its initial number eigenstate each trial would instead produce (2/D^2)^t. At t=2, reused numerator is 6 vs reset numerator 4. Individual marginal probabilities have not improved: ignoring all preceding observations yields the same marginal shift-overlap and hence the same one-use number-eigenstate Bell success 2/D^2. The higher all-success probability reflects correlation among trials, not independent extra channels! Reusing a battery with no phase information initially has restored interference between different temporal paths ending at the same total route counts.

In general the outgoing t probes prepared with equal route superpositions have Fourier representation as a mixture of product phase states with a **common** latent phase theta, density |sum_x c_x exp(i x theta)|^2/(2pi). An independent reset gives independent phases instead. At initial x=0, the common phase is uniform: each single probe is exactly diagonal, while the joint state is a mixture of pure Dicke states with weights binom(t,j)/2^t and entropy H(Binomial(t,1/2)). This carries relational history and is separable into product probe phase states after averaging. It is not independent broadcast coherence. The physical reference also changes even if marginal shift overlaps do not.

## 2. Exact finite-resource scaling for a whole run

Define L=N+1 and the relative performance compared with the ideal coherent occupation capacity for the complete t-trial run,

    R(t,L) = lambda_max(W_t)/4^t.

The normalized kernel K_t = 4^-t W_t is the t-step transition probability of a lazy symmetric random walk on the integer line, compressed only at its beginning and end to L sites (steps ±1 with probability 1/4 each, 0 with probability 1/2). It differs from killing/reprojecting the reference at every intermediate step. This distinction is physically essential because the deterministic sender buffer permits intermediate shifts outside the initial extra-support interval.

Rigorous bounds:

    cos^(2t)( pi/[2(L+1)] ) <= R(t,L)
                              <= min(1, L binom(2t,t)/4^t,
                                    1 - (1-cos^(2t)(pi/[4L]))/2).

Lower: K_t entrywise dominates the t-th power of the one-step killed walk on the interval; the latter Perron root is cos^(2t)(pi/[2(L+1)]), from the sine vector. First upper: each row sum <= L p_t(0). Second upper: for normalized c supported L sites, |c_hat(theta)|^2<=L. At most half its Fourier mass is within |theta|<=pi/(2L). The exact Rayleigh symbol cos^(2t)(theta/2) is monotone on [0,pi], yielding the bound. It also implies a simple logarithmic necessary condition because cos u<=exp(-u^2/2) for |u|<pi/2.

For desired relative retention R>=1-epsilon, 0<epsilon<1/2, necessary and sufficient width estimates are therefore

    L >= pi sqrt(t) / [4 sqrt(-log(1-2 epsilon))]     (necessary)
    L+1 >= (pi/2) sqrt(t/epsilon)                     (sufficient).

The sufficiency uses 1-(1-a)^t<=t a and sin u<=u. Thus the extra coherent reference width is Theta(sqrt(t/epsilon)) in the small-epsilon regime, **besides** the deterministic physical number buffer proportional to t that supplies the actual transmitted charge. For a fixed L, row bounds L p_t(L-1)<=R<=L p_t(0) imply R~L/sqrt(pi t) as t→infinity, so single-use marginal quality can persist while the joint relative capacity vanishes. This is an explicit finite-run obstruction, not a general no-broadcast theorem about all resource protocols.

## 3. Preparing a useful relative phase from fresh neutral probes

A physically unobserved route superposition of two neutral output labels produces the reference channel rho -> (S1 rho S1^dagger + S2 rho S2^dagger)/2 after neutral outputs are traced. Its first shift moment remains constant when shifts have sufficient buffer, but the battery is translated and mixed. Starting with a number eigenstate, its purity after t probes is binom(2t,t)/4^t, which decays as t^-1/2. This is not strict catalytic return. It supplies the relational record structure of the common unknown phase in section 1.

There is, however, a preparation protocol with known *input-independent* neutral calibration probes, not data-pair postselection. Before unknown-input communication, prepare equal neutral route superposition, send the corresponding one-excitation signal through the conserving interface, then measure each neutral route flag in a local equal-superposition basis; compare the two signs by classical messaging AFTER the trial. Such operations on neutral labels conserve number. A chosen local phase setting phi gives relative sign sigma = ±1 and the battery Kraus (after factoring a deterministic common shift)

    K_(sigma,phi) = (I + sigma exp(-i phi) S)/2.

There are two local outcomes for each parity, giving exactly this parity instrument up to irrelevant phase. Each operation commutes with fixed *global* number because the full transfer consumes one physical excitation from the fixed-inventory sender batteries and deposits it on the receiver side; S is a relative shift after factoring that shared bookkeeping. All calibration messages are input-independent, allowed before the actual data run. This needs the supplied neutral phase control and classical communication, not an external absolute-number superposition.

### Polynomial-probability heralded preparation

Use phi=0 every trial and keep favorable parity (+). Start from one number eigenstate, and provide t units of charge buffer in each arm. The unnormalized reference is 2^-t (I+S)^t |0>, hence

    P(all favorable calibration parity) = binom(2t,t)/4^t ~ 1/sqrt(pi t).
    c_j = binom(t,j)/sqrt(binom(2t,t)), 0<=j<=t.
    <S> = t/(t+1).

This follows directly by the binomial identity for consecutive overlaps. In a future one-excitation two-arm data trial the success numerator increases from 2 to 2+2t/(t+1)=4-2/(t+1), tending to ideal coherent 4. The same state also appears conditionally on all t Bell successes in the data comparator, but the known-probe protocol truly provides accessible independent preparation flags. The calibration cost includes consumed transmissions, transferred charge, classical records and occasional discarded preparation runs.

### Deterministic average phase preparation by two quadratures and feedback

We can do better without rejecting any calibration outcome. For number-eigenstate initial battery, Fourier phase begins uniform. The probability of a parity result sigma given a common theta is [1+sigma cos(theta-phi)]/2. All Kraus factors commute after factoring deterministic shifts, so the posterior phase distribution is exactly classical Bayesian conditioning of that uniform latent phase on independent Bernoulli probes. The post-measurement battery remains a coherent polynomial state with squared Fourier modulus equal to this posterior; this is an equality, not an assumption of a physical hidden phase.

Take m probes at phi=0 and m at phi=pi/2, total t=2m. Let X,Y be the two sample means of the signs, v=(X,Y), u=(cos theta,sin theta). Apply the number-conserving relative phase rotation calibrated by arg(v) (arbitrary angle if v=0). For unit estimator u_hat=v/|v|, |u_hat-u|<=2|v-u|, and the two independent sample variances sum to [sin^2 theta+cos^2 theta]/m=1/m. Therefore

    E[1 - cos(theta - estimated_theta)] <= 2/m = 4/t.

The corrected average real first overlap is at least 1-4/t, with all outcome records retained/no postselection; choosing the posterior first moment phase is at least as good. This is an explicit supply of a reusable relative reference with finite data-independent probe costs. It is not free asymmetry from nowhere: it uses correlated charge allocations, transfers physical excitations and consumes a neutral comparison resource; the battery must later be replenished or its buffer eventually runs out. It does not solve preparation under a fully autonomous native no-clock law.

## 4. Matched W33 temporal coherence witness

When no initial relative phase reference is supplied (N=0), let the 40 arms be W(3,3) projective nonzero vectors modulo sign, one mode per arm, fixed one excitation per use. Suppose in addition a supplied environment independently tags routes with a per-use Gram H (real nonnegative, diagonal 1). On battery reuse, the surviving temporal histories share the same occupation count vector; extra phase environments weight each matched permutation by product_j H_{r_j,s_j}. The exact all-Bell fidelity numerator at t uses is

    Z_t = sum_{route words r,s with same multisets} product_j H_{r_j,s_j}.

These are the first three exact expressions for n arms:

    Z_1 = n,
    Z_2 = n^2 + 2 sum_{i<j} H_ij^2,
    Z_3 = n^3 + 6n sum_{i<j} H_ij^2 + 12 sum_{i<j<k} H_ij H_jk H_ki.

Proof by multisets: at t=2 only equal labels and distinct two-permutation words appear. At t=3, types all same, two same, all distinct give diagonal n^3; off-diagonal transpositions supply 6n times the pair sum, and the two 3-cycles in each six-word distinct-label class supply 12 times the triangle sum. This is a direct orientation-insensitive temporal triangle witness, not a gravitational variable.

Let A be the W33 collinearity graph with SRG parameters (40,12,2,4), and B its noncollinear complement with parameters (40,27,18,18). Choose H_A=I+A/4, H_B=I+B/6. These are PSD (eigenvalues A:12,2,-4; B:27,3,-3). They have equal pair sum 15 (240/16 vs 540/36). Yet their triangle counts 160 vs 3240 yield different third-order terms:

    model            Z_1    Z_2    Z_3
    commuting          40   1630   67630
    noncommuting       40   1630   67780

The exact normalized third-order difference is 150/D^6 (D=product target dimensions for one 40-arm trial). This demonstrates a geometric temporal signature not reducible to the first two support capacities, conditional on supplied phase kernels. It is not a proof that W33 must be the photon geometry, or that this comparison is efficient for real physical discrimination at 40 targets. Smaller embedded subgraphs and randomized protocols should next be investigated to avoid the severe D denominator.

## 5. Replay and scope

OPENBLAS_NUM_THREADS=1 python pascal.py emits frozen pascal.json. It checks the cumulative-shift-gram equality on explicitly enumerated finite charge transfers through t=8 and L=6, 81 normalized Toeplitz eigenvalue bounds through t=256/L=129, parity calibration probabilities and two-quadrature feedback through t=96, binomial overlap/purity through t=128, and direct W33 temporal-word permutations through all 40^3 histories in both graphs. No physical optical hardware was used.

All results assume a particular conserving shift-only interface with inaccessible batteries during data, independent known preparation resources, finite neutral encodings, number-sector support and no-saturation from the preceding theorem. Data marginals may retain useful coherence temporarily without returning the reference exactly or broadcasting independent states. The joint spectral budget, buffer depletion, calibration records and conditional correlations are concrete constraints on a candidate autonomous information law; they do not constitute that law.
