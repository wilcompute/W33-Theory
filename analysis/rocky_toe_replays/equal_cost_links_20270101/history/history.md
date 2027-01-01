# Operational proper time from directional exchange coherence: exact 1D law, accelerated two-reference repair and higher-dimensional obstructions

Previous work established causal-depth duration bounds for protected history schedules and an exact count-clock Fisher-information law. Those bounds alone did not produce the relativistic factor sqrt(1−v²). Here an explicit local Dirac exchange automaton supplies that factor through an internal relational clock at every lattice momentum, not only in the low-momentum dispersion approximation. We connect the factor to the volume/coherence of two directional records, use it to slow an entire exceptional history clock, distinguish a second rest-calibrated clock that fails the same test, and prove limits on any exact finite-phase or three-dimensional extension of this mechanism.

## 1. One local exchange automaton and two inequivalent clocks

Use the established one-dimensional Dirac QCA of [Bisio, D'Ariano and Tosini, PRA 88 032301 (2013)](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.88.032301). Let a∈(0,π/2), n=cos a, μ=sin a. On two directional subcells the momentum-space unitary is

    U_a(k) = n exp(−ik Z) − i μ X
           = [[n exp(−ik), −i μ], [−i μ, n exp(ik)]].

Each update is exactly unitary and finite range one. In particular it factors as S_- exp(−ia X) S_+, where S_-=diag(exp(−ik),1) and S_+=diag(1,exp(ik)). Equivalently conjugate the coin by S_- and multiply by the balanced shifts S_- S_+; the conjugated coin couples neighboring directional subcells and balanced shifts can be realized by onsite and intercell SWAP layers. Thus this is a local exchange comparator, not merely a specified continuum dispersion.

The positive branch has cos E=n cos k and mean velocity

    v=∂_k E=n sin k/sin E.

Write U_a=cos E·I−i sin E·(D X+v Z). Its normalized positive eigenstate has

    D=μ/sin E,
    ⟨Z⟩=v,       ⟨X⟩=D,       ⟨Y⟩=0.

Since sin²E=μ²+n²sin²k, we obtain the exact full-lattice identity

    ⟨X⟩²+v²=1,
    D=√(1−v²).

The Bloch mass-component X is a local coherence between opposite directions. Directional populations are p_±=(1±v)/2, so

    D=2√(p_+p_-).

This is the same determinant-type relational structure that earlier work obtained from two null records, but now realized in an actual finite local propagation update. It is not merely a numerical equality of spectra: the expectation of a concrete onsite exchange operator equals the special-relativistic clock response.

To read it operationally, supply an internal Ramsey selector with opposite eigenvalues ±1 and the onsite tick coupling exp(−ig X⊗Z_clock) per update. Conditioned carrier updates are U_±=exp(∓ig X)U_a. Their quasienergies satisfy

    cos E_±(g)=n cos k cos g ∓ μ sin g.

At rest k=0, E_±=a±g for small g, so the relative Ramsey phase is exactly 2g per tick. The moving infinitesimal clock rate, normalized to this rest calibration, is

    lim_(g→0) (E_+(g)−E_−(g))/(2g)
        = μ/sin E = √(1−v²).

This is an exact operational Lorentz-dilation response across the entire Brillouin zone of the supplied one-dimensional automaton. The bare QCA dispersion is not exactly relativistic in canonical k,E; this property of the chosen internal coupling is distinct.

Now compare a second clock that is calibrated to the same rest phase but changes the propagation coin angle a itself by ±g. Its moving response is

    ∂_a E = μ cos k/sin E = cos k √(1−v²).

The two clocks agree at k=0 and in the continuum limit, but at finite lattice momentum they disagree (maximally at k=π/2, where this coin-angle clock stops while the onsite clock ticks at rate μ). At k=π the coin-angle clock even reverses its local phase orientation while the onsite clock has rate one. This is a precise nonuniversality diagnostic, not an assumption that all rest-calibrated clocks measure the same quantity. Perturbing the spatial propagation coin is not the same operation as reading the local directional coherence.

Within Hermitian onsite clock generators that are parity even under exchange of the two directional subcells (parity X combined with k↔−k), a further conditional selector is exact. Such a generator is C=cI+dX. Rest calibration demands c+d=1, and demanding a vanishing tick rate in the massless propagating limit at fixed nonzero generic momentum demands c=0. Thus C=X is unique in this specified normalized parity-even onsite class. These are physically motivated consistency conditions, not a derivation that nature enforces them.

This analysis complements operational quantum-clock work such as [Smith and Ahmadi, Nature Communications 11, 5360 (2020)](https://www.nature.com/articles/s41467-020-18264-4). The automaton itself and relativistic internal clocks are known; the project-specific result is identifying the exact all-momentum onsite exchange response, contrasting the other rest-calibrated local phase, and connecting this to the previous causal-history processor.

## 2. Finite-resolution clock correction and a strict finite-range obstruction

Set A=n cos k and B=μ. For a symmetric clock phase define E(g)=acos(A cos g−B sin g). Let f=A cos g−B sin g and C²=A²+B²≤1. Then

    E''(g)=f (1−C²)/(1−f²)^(3/2),
    E'''(g)= f'(g)(1−C²)(1+2f²)/(1−f²)^(5/2).

For |g|≤a/2 the derivative f' remains negative, hence E' is concave. Except at momenta with sin k=0, the concavity is strict. Therefore

    [E(g)−E(−g)]/(2g) ≤ D,

strictly below the ideal infinitesimal proper-time response for nonzero g and generic k. A finite-clock correction is not a sign mistake or a failure of rest calibration; it follows from actual composition of local unitaries. Since sin E(g)≥sin(a−|g|), a conservative exact error bound is

    0 ≤ D − [E(g)−E(−g)]/(2g) ≤ g²/[2 sin^5(a−|g|)].

At k=π/2 the exact finite normalized rate is asin(μ sin g)/g. This tends to μ but differs at any fixed nonzero small g. The verifier checks this concavity inequality in 6,168 momentum/mass/coupling choices, all successful.

There is also a stronger algebraic obstruction to demanding an exactly linear finite clock phase for this same D(k) over the full torus. A strictly finite-range translationally invariant unitary with finite-dimensional local internal space has Laurent-polynomial matrix entries in z=exp(ik). All eigenvalues are algebraic functions of z (roots of its characteristic polynomial), hence all nonzero eigenvalue ratios are algebraic over C(z). The desired finite relative clock phase would be exp(−ib D(k)) for fixed b≠0. But D(k)=μ/[1−n² cos²k]^(1/2) is a nonconstant algebraic function with poles on its spectral double cover at the complex points cos k=±1/n. Exponentiating a nonzero multiple of a pole produces an essential singularity on that cover. Algebraic functions admit only algebraic branch singularities/poles, not essential singularities. Equality on an open real interval would give equality by analytic continuation, which is impossible.

Thus no such finite-range finite-internal-space update can have an exact finite nonzero eigenphase ratio exp(−ib D(k)) for this lattice D at every k. Infinitesimal derivatives, approximate clock rates, additional slow reference limits and different dispersion laws remain available. This no-go is not a general prohibition on ideal continuum clocks.

## 3. Coherence rather than population is the time reference

The directional populations alone cannot determine whether this physical clock runs. Dephase an initially positive-band carrier in the Z directional basis, retaining its same p_± and initial mean velocity v. The resulting density matrix is (I+vZ)/2. Its populations in the positive/negative *energy* branches of U_a are now (1±v²)/2. In the weak-clock limit with s=ng fixed after n ticks, coherent positive-band preparation yields Ramsey overlap exp(−2isD). The dephased preparation instead yields

    C_dephased = cos(2sD) − i v² sin(2sD).

At rest, the dephased carrier is maximally mixed and this signal has no directed phase at all despite unchanged directional populations. Thus the original directional coherence, not just the count imbalance, is a genuine reference resource. This does not mean measurement induces a gravitational acceleration: dephasing is a physically different state involving both energy bands.

We directly simulate the two exact finite unitaries and compare their overlap for both initial states. We also initialize normalized momentum wavepackets and compute the unconditional Ramsey overlap by tracing momentum and carrier. In the weak limit the ideal response is the characteristic function of the proper-rate distribution, Σ_k |f(k)|² exp(−2isD(k)), not generally one sharp phase at its mean rate. In an equal-weight two-momentum experiment at k=0 and 1.2, a=.35, the proper rates are 1 and .364674. Choosing 1,236 ticks at g=.002 nearly cancels their coherent phases: observed clock visibility .000271735 versus ideal .000271561, even though individual momentum-component visibility is above .9999984. The reduction follows entanglement with momentum, not an irreversible loss of the whole state. Retaining the momentum reference can reveal the separate phases.

## 4. Slowing the entire exceptional history/MPS processor

Let A_hist denote the actual positive-amplitude history adjacency from the previous causal-poset pass, normalized to operator norm one (its invariant rank-spin generator is 2S_x/R). Couple the carrier onsite to the internal clock through exp(−iδ X⊗A_hist), then propagate the carrier with U_a. In the history eigenbasis each eigenvalue λ of A_hist gives the same two-component carrier update with g=δλ.

For an initially positive-band wave and fixed accumulated interaction parameter s=Nδ, the exact carrier-clock evolution converges as δ→0 to

    exp(−i N E_0)|carrier> ⊗ exp(−i s D A_hist)|history>,

so the **whole** initialized history processor follows its original binomial progress law with slowed parameter sD. The result transfers the clock response beyond one Ramsey qubit. The operator A_hist is supplied from the previous compressed path/MPS clock; a moving carrier physically coupled to all its logical terms in parallel is a supplied internal control, not an already compiled microscopic multi-cell circuit.

A direct uniform finite-coupling estimate supports the limit. For δ<a, sin E(g)≥q=sin(a−|δ|). The normalized carrier Bloch vector changes by at most 2|g|/q, hence the positive-band projector changes by at most |g|/q. Initial band mismatch contributes norm ≤2|g|/q under any number of exact updates. Also |E(g)−E(0)−gD|≤g²/(2q³), since |E''|≤1/q³. For any normalized history input (|λ|≤1),

    full joint-state error ≤ 2δ/q + N δ²/(2q³).

This bound is conservative and does not assume that an individual ideal state is isolated from other history sectors. The supplied A_hist leaves its rank-spin subspace invariant, and the full joint evolution is unitary.

We explicitly reconstruct and diagonalize the actual E6 27-dimensional and the repaired 232-dimensional successor history matrices from their causal posets. We evolve every history eigenvalue using the exact carrier matrix powers, trace the carrier and evaluate both rank probabilities and full clock fidelity. At a=.35,k=.4,D=.683890 and δ=.001, the 56-event clock completes after 128,624 primitive carrier ticks instead of the rest-clock duration about 87,965; its final completion probability is .999997798 (target .999999999879). At k=1.2,D=.364674, the completion interval is 241,214 ticks and actual completion .999999090. The two moving examples use finite clock coupling; the analytic weak-limit law is exact, not claimed as an exact finite-phase identity in contradiction with the previous theorem. All 26 history-clock evolutions pass the explicit norm bound.

The previous causal-depth resource bound applies to the intrinsic internal history Hamiltonian. On a moving carrier its available rank-spin rate is further scaled by D in the weak limit; the same necessary internal causal duration is therefore expressed in larger external update count by the factor 1/D. This is a direct combination of bounded exchange resources and operational kinematic time, rather than equating total global events with elapsed time.

We also test a protected Ramsey reference using the earlier [[3,1,2]]_3 qutrit code, encoding the two clock signs in logical levels 0,1 (third level unused). The parity of the slope between any surviving two shares determines the logical diagonal generator Z_L=diag(1,−1,0). Before a located loss average the three pair lifts; afterward use only the intact pair. For the actual carrier update, arbitrary tested loss ticks and each missing share, the full carrier-clock encoded evolution agrees with unencoded ideal evolution (54-dimensional physical comparator, 54 loss-timing checks, max purification norm residual 9.72e−16). Missing axes are retained solely as inaccessible purification witnesses. This verifies the internal clock reference, not circuit-level fault tolerance for a moving encoded processor. Full E6/232 protected moving history compilation remains open.

## 5. Two local timing references repair an acceleration artefact

An external-force comparator advances momentum by small steps along a prescribed k_t path (equivalent to a uniform position-phase force in this finite-range walk). No field dynamics is derived here. Let ψ_t=U_a(k_t)ψ_(t−1) be the actual carrier trajectory. Weak Ramsey readout immediately after each propagation measures Σ_t <X>_(ψ_t), whereas reading immediately before measures Σ_t <X>_(ψ_(t−1)). Their difference telescopes exactly:

    τ_post−τ_pre = <X>_final − <X>_initial.

A symmetric reference step exp(−igX/2) U_a(k_t) exp(−igX/2) therefore measures the arithmetic mean of the two responses at first order, retaining a local reversible exchange on both sides of propagation.

In a slowly varying momentum ramp, the adiabatic target is Σ_t D(k_t). The post-only clock develops a finite end-point artefact. First-order discrete adiabatic expansion explains it: if c=<−|∂_k+> in the real eigenbasis and δk is the increment, the slowly transported relative negative-band amplitude satisfies approximately η=e^(2iE)(η−δk c). The real part of its quasi-steady value is δk c/2, which corrects post-step <X> by δk D'(k)/2. Summing produces the boundary term [D(k_end)−D(k_start)]/2. The symmetric reference removes the leading boundary artefact. This is an adiabatic expansion for smooth, uniformly gapped ramps, not an asserted exact arbitrary-acceleration Lorentz law.

The actual discrete mean velocity for each step is measured by the operator

    V=i U_a† ∂_k U_a = n² Z+μ n sin k X+μ n cos k Y,

so we also compare Σ sqrt(1−<V>²) with the clock response, rather than assuming the actual state remains exactly in its instantaneous eigenband.

At a=.35 for the ramp k=.1→1.2 over 5,120 ticks, the post-only clock differs from the adiabatic target by −.301484, near the predicted boundary offset −.299951. The symmetric clock differs by only −.001170, and differs from the measured velocity-worldline sum by −.002440. For the reverse ramp the post bias +.299421 becomes symmetric bias −.000567. The finite ±g symmetric Ramsey unitary (g=.2/N) independently reproduces the weak timing response. Faster acceleration gives larger discrepancies. Thus two local references, straddling the same exchange, repair a time-discretization asymmetry; this is not a derivation of spacetime curvature or arbitrary accelerated proper time.

## 6. Why exact one-dimensional clock dilation is not full Lorentz symmetry

There is a useful exact nonlinear shell map in the one-dimensional automaton:

    effective energy ε=sin E,
    effective momentum P=n sin k,
    invariant mass μ=sin a,
    ε²=P²+μ²,  v=P/ε,  D=μ/ε.

The identity is algebraic and exact. Nevertheless ε and P are not the additive generators of independent time and spatial translations; the quasiphase E and Bloch momentum k are. For two independent updates phases add modulo their period, whereas sin(E_1+E_2) generally differs from sin E_1+sin E_2. Moreover at fixed a, allowed group velocities satisfy |v|≤n<1. For example a=.4 allows v=.8, but ordinary relativistic addition of that speed to itself gives .9756, outside this fixed mass lattice velocity range. Exact single-carrier dilation is not sufficient to establish the noncompact boost group, universal composition law or observer equivalence. Modified Lorentz transformations for automata have been studied, e.g. [Bibeau-Delisle et al., Doubly Special Relativity from QCA](https://arxiv.org/abs/1310.6760); no particular deformed boost is derived here.

A further sharp obstruction occurs when extending the same clock mechanism to an isotropic three-dimensional finite-range Dirac automaton. Let W(k)=u(k)I−i b(k)·σ be a unitary Weyl block, u²+|b|²=1, and consider the supplied Dirac block

    U = [[nW, −iμI], [−iμI, nW†]].

The quasienergy cos E=n u, positive-band projector P, and beta mass coupling β=τ_x⊗I obey exactly

    P β P = (μ/sin E) P,   v=−n∇u/sin E.

Thus the same onsite clock response D=μ/sin E and group-velocity relation D²+|v|²=1 would hold precisely if

    u²+|∇u|²=1.

For a real finite Laurent polynomial u on a unit cubic reciprocal torus, this identity is extraordinarily restrictive. Choose an extreme Fourier mode p with nonzero coefficient c_p and a generic supporting direction. The coefficient at 2p in u²+|∇u|² has only one contribution, (1−|p|²)c_p², and must vanish. Thus each nonzero extreme mode has |p|=1. Reality gives symmetric support; all other lattice modes lie within the convex hull of these extremes. The only integer lattice vectors there have norm ≤1, so only 0 and the axial ±e_i can occur. If two distinct axes have nonzero coefficients, the mixed coefficient at e_i±e_j is 2c_i c_±j and cannot vanish, contradiction. The coefficient at e_i similarly forces the constant term to vanish if any nonzero mode is present. Normalization then gives u=cos(k_i+φ) for a single axis, or the trivial constant ±1.

Therefore no *genuinely three-dimensional isotropic block of this restricted finite-range scalar-Weyl form on the unit cubic torus* admits the exact all-momentum onsite proper-clock identity. This is a new limitation of extending the 1D success, not a prohibition on continuum Lorentz invariance, different lattices, more internal bands, emergent symmetry, or higher-order approximate clocks.

We test a concrete 3D finite-range product W=exp(−ik_x X)exp(−ik_y Y)exp(−ik_z Z), with u=cos k_x cos k_y cos k_z−sin k_x sin k_y sin k_z. Its projected mass response identity is exact and unitary, but in 729 momentum configurations the proper-clock metric identity D²+|v|²=1 exhibits maximum discrepancy .7860. Its small-k isotropic cone is recovered as the discrepancy decreases; e.g. for k=(q,q,q), a=.35, the discrepancy is .023789 at q=.1 and .000058407 at q=.0125. Opposite diagonal orientation changes the leading sign. This compares against the low-energy cone normalization c=1, not the maximum diagonal microscopic displacement of the product update.

## 7. Verification and boundaries

The replay checks 1,542 carrier momentum/mass choices (max exact identity residual 3.78e−14), 6,168 finite clock couplings, Ramsey coherence/dephasing, finite-width momentum visibility, the protected 54-dimensional Ramsey carrier, actual E6/232 history-clock evolutions, accelerated pre/post/symmetric references, and the 729-sample 3D Dirac block. Exact analytic identities and explicit finite-coupling error controls accompany the numerical data.

Replay: `OPENBLAS_NUM_THREADS=1 python history.py > history.json`. NumPy/SciPy.

The local Dirac automaton, parity/coherence criterion, internal reference coupling, exceptional history generator and accelerated momentum protocol are supplied comparative ingredients. The result is a concrete operational time law emerging from the composition of specified local exchanges, with exact scope and a falsifiable second-clock distinction. It is not a derivation of universal spacetime invariance, gravitational redshift, a complete protected moving processor, fundamental mass or the TOE.
