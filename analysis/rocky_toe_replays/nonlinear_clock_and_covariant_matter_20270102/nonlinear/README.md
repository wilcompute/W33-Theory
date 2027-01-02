# Nonlinear reciprocal product-clock response: the beta–readiness obstruction
This packet resolves the illustrative independent-source product from Life 0.218 into a genuine reciprocal product READINESS SOURCE. It does not assume that the different clock layers each respond to separate externally assigned fields. The weakly perturbed Hamiltonian itself contains the product gate. We obtain a conditional exact second-order far-field coefficient, and a severe obstruction to its Einstein limit.

## 1. Exact connected response of the interacting source
Take r independent copies of the fixed-k activity SWAP clock on a connected graph of n sites. All have the same p=k/n and c=k(n−k)/(n(n−1)). Use

    H0 = J sum_l sum_edges (I − SWAP^(l)),
    R_x = ∏_(l=1)^r n_(x,l),
    H = H0 + ε R_y.

Here ε is the bare fixed internal source energy (one actual product interaction), rather than r separately controlled fields. Normalize the test clock lapse N_x=<R_x>/p^r. The finite-volume unperturbed ground is the tensor product of unique uniform k-subset ground states. The positive graph resolvent is well defined for each finite connected nontrivial sector.

The centered single-layer two-point function in imaginary time is exactly c K_t(x,y), with K_t=(exp(−J|t| L)−1/n). This follows from the earlier Dicke-to-Laplacian intertwiner (and also from the Markov representation of the exchange graph). The product readout leads to the exact first-order response

    δ<R_x> = −ε Σ_(s=1)^r binom(r,s) p^(2r−2s) c^s I_s(x,y),
    I_s=∫_R K_t(x,y)^s dt.

At half filling each single-layer odd centered correlation vanishes by particle-hole symmetry. The second-order response is (ε²/2)∫∫ the connected imaginary-time three-point function of R_x,R_y,R_y. Each layer contributes either no centered occupation or a pair between one of the three possible time vertices. If a,b,c0 are the numbers of layers joining readout-to-source1, readout-to-source2, and source1-to-source2, the term has coefficient

    r!/(a! b! c0! (r−a−b−c0)!) *
    p^(3r−2(a+b+c0)) c^(a+b+c0).

The cumulant cancels all disconnected patterns; at least two edge types must be present. For eigenvalues α,β,γ on the three connecting edges, the exact two-time integral of exp[−α|t1|−β|t2|−γ|t1−t2|] is

    2 [1/((α+β)(α+γ)) + 1/((α+β)(β+γ)) + 1/((α+γ)(β+γ))].

This is obtained by ordering the three time vertices in six ways. Each eigenvalue here can be a sum over independently excited layers. product_beta.py tests finite product perturbation against the full reduced many-clock resolvent through 1296-dimensional bases.

## 2. General filling—not just the particle-hole special point
Let d=k(n−k)(n−2k)/(n(n−1)(n−2)), the exact third centered occupation coefficient. Reversibility and the Markov action on linear densities give an exact ordered correlation, for the position order x,y,z and time gaps s,t,

    <(n_x−p)(n_y−p)(n_z−p)>_(s,t)
       = d [K_s(x,y) K_t(y,z) − K_(s+t)(x,z)/n].

Proof: condition the earlier and later linear functions on the middle configuration; they are independent conditional on it by the Markov property. Contract three linear functions using uniform-subset third moments. The finite 1/n term is crucial to enforce centered total activity. (The quantum imaginary-time identity follows because H0 acts as the reversible exclusion generator in the configuration basis and its unique ground is uniform.) Thus for general filling each independent layer contributes also a triple vertex; the same six orderings reduce all terms to positive-frequency integrals. general_filling.py checks 45 full multiple-layer quantum response examples across r=1..3 and n=4,6, including k=1,n−1 and half fill, against these ordered products. An exact collective derivative arises, not a fit.

## 3. Far field at second source order, after monopole renormalization
Take the thermodynamic limit at fixed p,r, and then large separation R on the three-dimensional cubic graph. The usual heat kernel has sup_t K_t(R)=O(R^-3) and ∫_0∞K_t(R)dt=G(R)/J~1/(4πJR); the on-site kernel is integrable in 3D. These estimates follow from the separable continuous-time simple random walk Fourier kernel/Bessel representation; general heat kernel background: https://arxiv.org/abs/1102.2265. At finite n the 1/n subtraction in the ordered third moment disappears in this order of limits (including its time-integrated term, bounded by O(n^{2/3}/n) for one time integral or O(n^{1/3}/n) for the return-kernel first moment).

The first-order monopole of the normalized lapse is

    Φ_1(R)=−2 ε r p^(r−2) c G(R)/J.

The second-order diagrams fall into:
- readout-centered trees with one far propagator per arm in two separate layers: exactly (r−1)/(2r) Φ_1²;
- one-layer triples with readout at the middle time: exactly p d/(4r c²) Φ_1²;
- trees with readout at an extreme and one far arm: 1/R source monopole corrections, to be absorbed in the asymptotic gravitational mass definition;
- additional far propagators or cycles: subleading O(R^-4) or faster for fixed r. To check the power, an extra far kernel is bounded by O(R^-3) while an integrated far arm is O(R^-1); source-local kernel factors are integrable. A source-local factor joining both far arms when readout is in the middle similarly bounds the double integral by sup K_R times ∫ K_R times an on-site integral. For extreme readout, source-local factors depend on the remaining interval and integrate independently if there is only one far arm. Terms with two independent far arms and no source-local factor are precisely the readout-centered tree terms. This argument is about the static Taylor coefficients, not convergence of a series at fixed source in infinite volume.

Let Φ denote the asymptotic Newtonian potential with its 1/R source renormalization at second order included. Then

    N_x=1+Φ + B Φ² + subleading terms at this source order,
    B=(r−1)/(2r)+ p d/(4r c²).

In the large-n limit c→p(1−p), d→p(1−p)(1−2p). Using the same clock-lapse metric convention g_tt=−N_x² gives the CONDITIONAL weak static coefficient

    β=1/2+B=1−1/[4r(1−p)].

At p=1/2 this is 1−1/(2r), confirming the basic independent product limit by a genuinely coupled product source and including the source-only renormalization terms properly. For r=1 it generalizes the previous half-filling β=1/2 obstruction. For distinct layers the first-order spatial two-endpoint arity remains twice the local rate in the leading monopole, yielding the previously conditional γ=1. This is a fixed external matter-energy eigenvalue model with independent SWAP clocks on a supplied host, not a fully coupled covariant gravitational field or an all-orders PPN solution.

All finite r and p∈(0,1) have β<1. The apparent Einstein limit is costly:

    log(p^r)=r log p ≤ −r(1−p)=−1/[4(1−β)].

Thus imposing β≥.999 would require the *base* all-active readiness ≤e^(−250), i.e. <10^−108. This is not a physical bound on actual measured clocks without identifying the model parameters. It is an exact incompatibility for this independent-layer architecture between near-Einstein beta and a fixed nonzero all-ready probability. Holding the physical energy scale fixed by rescaling the bare source can require exponentially large bare/clock ratio; the perturbative small-source sufficient bound may then disappear. At fixed finite r, the far-field heat kernel controls use a stable scaled Bessel evaluation plus explicit continuum tail approximation, numerical illustration only.

## 4. Correlating the layers: actual local lock suppresses collective switching
Rather than require independent layers to be ready, lock their activity locally. Take two data positions, with one conserved token per layer. Each layer is a two-state record specifying which position is active. Couple local neighbors across layers by a positive mismatch cost and allow the same elementary interposition swap on each layer:

    H = 2K sum_(i=1)^(r−1) (1−Z_i Z_(i+1))/2 − J sum_i X_i,

up to constant. In the strong-lock subspace the all-ready product is simply the single collective position projector. For an open chain, the shortest virtual transitions from an aligned state to its opposite have r flips. Exact subset dynamic programming gives weighted history sum 2^(r−1) using the number of mismatched bonds as denominator. Therefore the leading switch amplitude is J^r/K^(r−1). Equivalently the standard transverse-field Ising/Majorana mapping gives the EXACT parity gap 2 σ_min(JI+K S_+). See Pfeuty (1970), https://www.sciencedirect.com/science/article/pii/0003491670902708 and Kitaev, https://arxiv.org/abs/cond-mat/0010440 .

For 0<g=J/K<1 the normalized inverse corner construction gives a positive bidiagonal inverse norm with entries at most one, largest corner one. Its Frobenius norm squared is at most sum_(k≥0) (k+1)g^(2k)=(1−g²)^−2. Thus

    2K(1−g²)g^r ≤ gap ≤ 2K g^r.

The code evaluates the scaled inverse, not ordinary smallest-singular-value cancellation, through r=128. It checks actual parity block ED through r=12 and weighted history sums. At r=12, J/K=.1, probability of the all-A readout is .4943867 (versus 2^-12 independent), while the physical switch gap is ~1.98e−12 K. Correlation therefore repairs rare activity in this strong-lock comparator at the cost of an exponentially slow switch and collapse of the readiness observable to one effective bit. This does not prove a bound for arbitrary correlated clocks; critical or differently structured couplings remain possibilities. In particular finite spin alignment at fixed J/K is not asserted uniformly at arbitrarily large r.

## Replay and boundaries
product_beta.py, general_filling.py, locking.py each emit corresponding JSON and independently test the finite states and exact identities. NumPy/SciPy. The central achievement is a concrete reciprocal nonlinear static beta law with a parameter-free readiness tradeoff; the scalar and tensor dynamical closure, relativistic energy localization, physical clock-rate normalization, source self-stress, and actual Newton constant remain unproved. Prior Life arity/phaseclock/layer_force and one-clock cubic response are the input, not claimed newly derived.

## 5. Heterogeneous independent layers: optimizing all clocks still cannot escape
Allow different fillings p_i and independent positive elementary swap strengths J_i on the same host. Let P=prod p_i and a_i=(1-p_i)/(p_i J_i), w_i=a_i/sum a_j. The first monopole is -2 epsilon P G sum a_i. The same connected-diagram classification gives the readout-centered star coefficient sum_{i<j} w_i w_j and the one-layer triple coefficient sum_i w_i^2(1-2p_i)/(4(1-p_i)). Consequently

    beta = 1 - (1/4) sum_i w_i^2/(1-p_i).
    1/(4(1-beta)) <= sum_i(1-p_i), by weighted Cauchy-Schwarz.
    log P <= -sum_i(1-p_i) <= -1/(4(1-beta)).

This extends the identical-layer readiness obstruction to **arbitrary unequal positive swap rates and unequal fixed fillings**. At fixed fillings, the optimal rates satisfy J_i proportional to 1/p_i so that w_i=(1-p_i)/sum(1-p_i). Even this optimal allocation cannot beat the bound. The exact coefficient is verified by 36 finite heterogeneous quantum resolvent and ordered-diagram comparisons and the bound and optimal-rate identity by 1,024 rational tests across depths 1..64. Replay heterogeneous.py. Assumptions and far-field order of limits as above; independent layers with common spatial Green function, not arbitrary correlated clocks.
