# Reciprocal Lorentz event law: conservation fixes the shell, not the scattering clock

Prior work proved that a normalized Lorentz-invariant event successor with no relational data is necessarily stationary, and that independently isotropic boosts of a massive carrier inject energy exponentially. We replace that unsuitable single-body process with a reciprocal elastic two-body collision, classify the remaining angular freedom, and identify an exact obstruction to deriving elapsed time from the number of these collisions alone.

## 1. The total momentum supplies the missing relational frame

Use metric (+---), c=1, two future-directed mass shells with masses m1,m2 and total P. For nonthreshold timelike P, let M=sqrt(P²)>m1+m2 and U=P/M. The two-body outgoing momenta are necessarily

    p'=e1 U+k N, q'=e2 U−k N,
    e1=(M²+m1²−m2²)/(2M), e2=M−e1,
    k=sqrt(e1²−m1²), N²=−1, N·U=0.

This is an exact compact two-sphere of possibilities. Each exchange conserves both mass shells and full four-momentum, and does not require a distinguished external inertial frame. The total momentum supplies an intrinsic frame of this pair, not a universal ether. This is standard relativistic two-body phase space, seen here as a relational finite-state-update target; compare [Strain et al. on center-of-momentum forms of relativistic kinetic collisions](https://arxiv.org/abs/1012.1158).

If total P is null and constituents are nonnegative future momenta, they must both be collinear null (since p·q≥0 and equality forces collinearity). There is no compact rest-frame sphere in this case: no elastic deflection at all, only possible redistribution of energy fractions along the same direction if allowed by the interaction. In particular a single null carrier cannot substitute for the timelike relational center-of-momentum frame of a noncollinear pair.

## 2. Complete covariant angular-kernel classification and exact recoil response

Fix incoming N and total P. Every Lorentz-covariant probability kernel on the outgoing two-body shell with no further variables is invariant under the SO(2) little group about incoming N. It is therefore exactly specified by an arbitrary probability law ν on μ=−N·N'∈[-1,1], and a uniform azimuth at each nonpolar μ. Conversely every such law gives an equivariant normalized transition. Neither conservation nor covariance determines ν. They also do not select forward versus backward time: the joint distribution of two consecutive directions with a uniform initial direction is exchangeable, since conditional law depends only on their mutual angle and the rotational measure is invariant. Therefore these kernels obey detailed balance with respect to uniform CM directions, including singular fixed-angle laws.

The spherical-harmonic multipliers of the angular update are

    a_l = integral P_l(μ) dν(μ),

by the addition theorem, or by the unique rotationally invariant harmonic projection. Thus exact n-event conditional harmonics are a_l^n times their initial values.

For an observer boosted by β along the chosen axis relative to the pair's CM, write γ=(1−β²)^(-1/2), z=cos(angle to boost), and E_n=γ(e1+βk z_n). Then

    E[E_n]=γe1+γβk a1^n z0,
    E[E_n²]=γ²[e1²+2e1βk a1^n z0
                 +(βk)²(1/3+(2/3)a2^n P2(z0))].

The recoil partner's energy is exactly γM−E_n at every step, and hence its fluctuations are equal and perfectly anticorrelated. The full energy always lies in γ[e1−βk,e1+βk], independent of event count. This avoids the earlier independent-kick exponential energy injection exactly.

For an isotropic reset ν uniform, all a_l above l=0 vanish; the lab energy is uniform on the stated finite interval after one collision. For a fixed cone μ=.6, a1=.6, a2=.04 and the above moments approach the uniform equilibrium at distinct rates. We checked 120,000 paths through 12 successive reciprocal update indices, with all mass and conservation residuals <1e−11, plus 40,000 independently boosted shell samples across four mass/coupling choices. These are momentum-update experiments, not simulated collisions of particles returning to each other in real space.

A particularly sharp ambiguity is ν=(1+αP3(μ))dμ/2 for α∈[-1,1]. It is nonnegative, normalized and gives the same first and second angular multipliers (zero) for every α, hence identical first/second recoil energy moments at every count. But a3=α/7; α=+.8 and -.8 give opposite third-harmonic responses at odd counts. Energy and simple variance measurements cannot derive even the angular law, despite reciprocal energy accounting. The verifier integrates these laws independently.

## 3. A collision law cannot make its own next collision

After a pointlike elastic collision at x0, let two free outgoing trajectories be x0+λp' and x0+ηq', λ,η>0. They meet again iff λp'=ηq', i.e. their positive-energy momenta are proportional. In the pair's CM frame for k>0, the spatial components are opposite, so proportionality is impossible. This applies to massive geodesics and massless affine rays alike. Consequently a nonthreshold isolated two-body point collision, with free propagation in Minkowski space, has NO future repeated collision at all. The iterate count in Section 2 is a mathematically admissible reciprocal Markov kernel, not an automatically realized physical history.

Additional forces, a bound state, third bodies, boundaries, or extended interactions are required to schedule further physical encounters. At threshold the two bodies can share a velocity but there is no nontrivial directional scattering shell. This identifies a separate obstruction beyond energy conservation: a microscopic rule selecting the postcollision momenta is not a rule selecting the next spacetime event. A geometric finite cross section or collision-rate law and propagation structure remain necessary.

## 4. Photon recoil provides an exact observable event-count inequality

Consider a massless carrier of energy E scattering elastically against a NEW target of fixed mass m initially at rest in a chosen lab, through lab deflection θ. On-shell conservation gives the standard Compton kinematic identity

    1/E'−1/E=(1−cosθ)/m.

No QED matrix element or particular polarization law is needed for this identity. Sum it over n distinct fresh rest targets:

    m(1/E_n−1/E_0)=Σ_j(1−cosθ_j) ∈[0,2n].

Thus a measured redshift in this explicit fresh-target model gives a rigorous LOWER bound on actual events n≥ceil[m(1/E_n−1/E_0)/2]. There is no upper bound from energy alone, since forward/near-forward deflection can make arbitrarily many events invisible to energy. Equality in the lower bound (before integer rounding) requires every collision to backscatter. The target recoil is counted in total energy throughout; supplying repeated rest targets introduces additional material resources. If the same massive target is retained rather than reset, its four-momentum changes and the fresh-target reciprocal-energy accumulation does not hold: the fixed total P shell of Section 1 instead bounds both energies. This sharp contrast matters for a one-photon exchange-count interpretation. It is not a new electromagnetic prediction; it states what any ordinary positive-energy elastic implementation must obey.

Verified ten actual random CM deflections, boosted into each distinct rest-target lab, including exact target mass-shell/recoil and reciprocal energy law. No assertion that QED scattering is CM-isotropic; angular distributions are supplied test kernels throughout.

## 5. Null-event gauge: why observations cannot recover an unqualified exchange count

Even if some external recurrence mechanism permits scattering and an invariant affine/proper-time parameter τ has been chosen, suppose events occur at Poisson rate λ with momentum-transition operator K. The physical visible evolution is exp[τ λ(K−I)]. For any 0<q≤1 introduce a different event model

    K_q=(1−q)I+qK,     λ_q=λ/q.

Then λ_q(K_q−I)=λ(K−I), exactly. The complete continuous-time visible Markov process has the same law (standard Poisson thinning), not just matching means. Yet the nominal number of elementary update opportunities has mean λτ/q, arbitrarily larger than λτ. Null updates are unobservable from the momentum process. This is a precise event-count gauge ambiguity, surviving energy conservation, reciprocal recoil, covariance and detailed balance. The verifier compares full matrix exponentials for fifteen combinations. The example applies to any Markov kernel, including its restriction to finitely many angular test modes or the full shell operator.

A theory can remove this ambiguity by defining an event as a nontrivial physical state change that leaves an independently identifiable record, as in the invariant charge-transfer detector, and excluding null opportunities. Under that definition the visible jump generator identifies the visible rate, not a deeper nominal count. Neither its magnitude nor a proper-time law follows from the momentum shell: multiplying any invariant scalar rate by a positive number preserves all the same conservation and covariance properties. In the special equal-mass collinear 1D collision, outgoing momenta may merely permute identical particles, illustrating why an unrecorded label exchange might not even change the unlabeled physical state. The next-event mechanism and record criterion are indispensable parts of the proposed physical time law.

## 6. Repo/primary reconciliation and replay

Repository searches for “two body Lorentz invariant recoil event”, “Compton recoil scattering angular” and “Lorentz swerves event clock” identified the immediate [previous invariant-event successor and independent-swerve energy obstruction](https://github.com/wilcompute/W33-Theory/blob/4024939784ed637585c9f466c10122f7305c6b2b/analysis/rocky_toe_replays/sourced_curvature_exchange_mass_20261231/lorentz_events.md), and current Life event/geometry findings. The present reciprocal shell resolves the specific energy growth under independent kicks, but does not falsely identify an autonomous next event. Prior primary foundation [Bombelli, Henson and Sorkin](https://arxiv.org/abs/gr-qc/0605006) concerns Lorentz invariant causal discretization; [Dudley diffusion comparator](https://arxiv.org/abs/gr-qc/0311055) addresses relativistic momentum processes. Our exact angular freedom, recoil diagnostics, recollision obstruction and event-count equivalence are conditional mathematical consequences of the supplied kinetic model. No priority claim for standard scattering or Markov identities is made.

Replay OPENBLAS_NUM_THREADS=1 python temporal.py. Checks boosted mass shells, 120,000 repeated momentum paths, angular-law integrals, ten fresh-target reciprocal-energy identities and fifteen Poissonized matrix-exponential equalities. No physical QED deviation, actual autonomous spacetime dynamics, derivation of a fundamental clock rate, or completed TOE is claimed.
