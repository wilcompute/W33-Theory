# Autonomous syndrome recovery as an error-driven clock: full H27 Fourier and renewal law

## Scope and relationship to earlier work

The preceding exchange-eligibility packet constructed a static syndrome-swapping Hamiltonian for a known-location one-share shift family while proving that a readable logical eligibility flag cannot preserve arbitrary logical coherence. Here the full level-two native H27 code is acted on repeatedly by a time-independent autonomous error/recovery generator. We ask whether the actual state-dependent correction events can constitute a clock, and compute exactly the clock statistics, logical failure and emitted syndrome information from the same model.

Repository searches for continuous error correction, autonomous Lindblad recovery, H27 syndrome clocks and entropy identified the prior `retained_dynamics_controller_20261229/control.md` coherent Steane extractor, `reciprocal_exchange_history_20270101/h27/h27.md` intrinsic H27 exchange algebra, and recursive-code/noise work, plus `reversible_clock_and_protected_dynamics_20261231/entropy.md`. Those are credited; the native level-two code and syndrome arithmetic are not new. The new calculation is the full 59,049-class continuous-time noise/recovery **renewal law**, exact ordered fault counts through order five, clock Fano spectrum and labeled-information rate. Not an exhaustive historical audit.

Primary sources: [Paz and Zurek, Continuous Error Correction](https://arxiv.org/abs/quant-ph/9707049); [method for quantum-jump continuous-time stabilizer correction](https://doi.org/10.1103/PhysRevA.93.022321); [Evans, Majumdar and Schehr, stochastic resetting and applications](https://arxiv.org/abs/1910.07993); [Knill–Laflamme QEC](https://arxiv.org/abs/quant-ph/9604034); [del Rio et al., conditional erasure and thermodynamic meaning of negative entropy](https://www.nature.com/articles/nature10123). Standard continuous recovery and Poisson resetting are established techniques. The results here specialize them to the actual native code and directly relate its correction records to clock performance and logical protection.

## 1. Concrete autonomous generator

Use the nine-qutrit CSS code with X and Z stabilizer rows both spanning

    H = [111000000;
         000111000;
         000000111;
         012012012].

The logical X and Z vector can both be chosen x=(0,1,2) tensor (0,1,2). Over F3, HH^T=0, Hx=0, x^Tx=1. Thus its Pauli error quotient is labelled by eight syndrome trits s=(Ha,Hb) and two logical trits l=(x.a,x.b), for an error X(a)Z(b). There are 3^10=59,049 distinct classes. Phases and stabilizer degeneracy do not affect stochastic Pauli channels on the code. The full 72 physical one-site nonidentity Pauli errors are the elementary shifts v_i in this quotient, all with distinct nonzero syndromes. The known code distance is four.

Supply a time-independent Lindblad evolution with independent physical noise jumps sqrt(lambda/72) W_i for all 72 errors, total physical event rate lambda. For every nonzero syndrome s supply one recovery jump

    L_s = sqrt(kappa) R_s P_s,

where P_s projects onto that syndrome and R_s is a Pauli returning s to zero, with prescribed logical representative f(s). All jumps are coupled simultaneously; the event is eligible only in its actual occupied syndrome subspace. No external recovery pulse schedule, measurement-conditioned feedback choice or trial stopping time is used by the generator. A jump labelled s!=0 is our operational correction tick. Preparation starts in the code with arbitrary logical reference entanglement.

In each trajectory the quotient process has transitions

    (s,l) -> (s,l)+v_i      rate lambda/72 each;
    (s,l) -> (0,l-f(s))    rate kappa when s!=0.

These are exact for the supplied stochastic Pauli model: every error/recovery path maps the unknown logical code state to a definite Pauli coset, and probabilities are independent of that unknown state. The logical subsystem is therefore never measured to determine eligibility. They are **not** a reduction of arbitrary coherent physical errors or of a faulty syndrome-extraction circuit.

The recovery jump algebra uses supplied high-weight projectors. A Markov reservoir and both rates lambda,kappa are supplied; neither autonomous microscopic proper time nor a local two-body implementation is derived.

## 2. Exact joint law from the full Fourier transform

One may introduce virtual reset attempts at the times of an independent Poisson process of rate kappa, doing nothing whenever s=0 and otherwise performing the actual recovery jump. These invisible attempts are a probabilistic representation of the same quotient generator, not additional physically counted correction ticks. Following each attempt the syndrome is zero, and subsequent logical Pauli increments are independent of the current logical label. This holds on the code-origin stochastic trajectories used here; addition of a virtual zero-syndrome jump to a general coherent Lindbladian need not preserve inter-syndrome coherence.

Measure time in units 1/kappa and denote r=lambda/kappa. Between attempts, the noise generator in Fourier mode u on F3^10 has real eigenvalue r eta_u, with

    eta_u = -(3/2) #{i : u.v_i != 0}/72.

This follows from inverse pairing of Pauli shifts, so every nonzero symplectic character contributes real part -1/2 rather than one. Character sums give the exact Laplace-weighted joint law of syndrome and logical label at the next attempt:

    mu_z(s,l) = FourierInverse[1/(1+z-r eta_u)](s,l).

In particular mu_0 is the normalized probability distribution averaged over exponentially distributed attempt duration T. The exact forward resolvent equation is

    (1+r) mu - (r/72) sum_i shift_(v_i) mu = delta_(0,0).

Equivalently use the geometric mixture of independent noise-event counts N,

    P(N=n)= r^n/(1+r)^(n+1).

Neither expression involves truncating the number of faults. The Fourier modes have exact integer character counts; inverse transforms are evaluated numerically and independently checked against the full convolution identity. At small r the first six exact count terms are checked against the known omitted geometric tail.

Given a static correction table f(s), the net logical increment distribution at each attempt is

    nu_f(l)=sum_s mu(s,l+f(s)),  f(0)=0.

It is an exact Pauli channel on the logical qutrit. A physically real zero-syndrome attempt is invisible and does not correct an accumulated undetectable logical. The optimal fixed syndrome-dependent decoder for each r chooses the maximum mu(s,l) per nonzero s. This maximizes the single-attempt entanglement fidelity not only over Pauli corrections but over arbitrary syndrome-conditioned logical CPTP correction: for a conditional Pauli mixture with weights p_l and correction Kraus operators C_a, that fidelity is sum_l p_l sum_a |Tr(C_a W_l)|²/9. By completeness of the Weyl basis and trace preservation the factors multiplying p_l are nonnegative and sum to one, so the largest probability is optimal and attained by its inverse Weyl. This is a one-attempt local decision, not an optimization over future side information or a changing decoder. It uses only the observed syndrome, not elapsed waiting time. The optimal table depends on the supplied r.

Renewal reward then gives event rates for logical Pauli *increments* and correction ticks. These count nonidentity logical changes even when a later change cancels them. They are not the long-time probability that a net Pauli error has occurred. The packet also checks composition for two independent attempt increments. Since durations and marks are correlated, a simple Poisson logical error generator inferred only from the mean increment rate would not be exact.

## 3. Exact fault-history census and the robust low-noise hierarchy

Integer convolution enumerates all ordered strings of elementary noise events, without collapsing the multiplicities of identical error cosets. Minimum-weight recovery is built independently by breadth-first search on the 6,561 syndromes. A lexicographic small-r MAP decoder yields the same two-fault leading coefficient. Results:

| ordered noise events before attempt | histories | minimum-weight logical failures | syndrome-zero nonidentity logical increments |
|---:|---:|---:|---:|
| 1 | 72 | 0 | 0 |
| 2 | 5,184 | 672 | 0 |
| 3 | 373,248 | 213,408 | 0 |
| 4 | 26,873,856 | 19,857,312 | 5,184 |
| 5 | 1,934,917,632 | 1,583,621,280 | 466,560 |

The first nonzero undetected logical increment occurs at order four, as required by the code distance. In particular the optimal low-r active logical failure per attempt begins with the exact coefficient 672/5184=7/54. The undetectable order-four coefficient is 5184/72^4=1/5184. With physical units restored:

    total logical increment rate = (7/54) lambda^2/kappa + O(lambda^3/kappa^2),
    silent logical increment rate = lambda^4/(5184 kappa^3) + O(lambda^5/kappa^4).

The first coefficient is also the per-order maximal-likelihood optimum in the two-fault ensemble. This is an ideal independent Pauli noise model; correlated or coherent noise can violate these scalings. The exact code geometry supplies these rational coefficients, not a fit.

## 4. Correction records form a renewal clock, with a strict regularity bound

Define N_s=3^8=6561, and let eta^s_u be the restricted Fourier spectrum of the syndrome walk alone (logical character zero). Write

    p0 = (1/N_s) sum_u 1/(1-r eta^s_u),
    c = 1-p0.

An attempt is a real correction tick precisely when its syndrome is nonzero, hence the mean physical tick rate is kappa c. The zero-syndrome probability above is the syndrome marginal at a random attempt and also the stationary marginal in this reset model. The independent cycles yield the exact active-tick interarrival transform

    A0(z) = (1/N_s) sum_u 1/(1+z-r eta^s_u);
    A1(z) = 1/(1+z)-A0(z);
    Phi_tick(z) = A1(z)/(1-A0(z)).

It sums over arbitrarily many invisible zero-syndrome attempts. In particular mean intertick duration is 1/(kappa c). The clock is renewal because the syndrome resets at each active tick, and neither its evolution nor the eligibility depends on the logical state.

For an attempt T~Exp(1) in dimensionless units and real tick indicator X, E[X]=c, E[T X]=1-(1/N_s)sum_u(1-r eta^s_u)^-2. Standard renewal-reward variance gives long-time correction count Fano factor

    F = E[(X-cT)^2]/c.

An exact spectral simplification is

    z_u = -r eta^s_u/(1-r eta^s_u),  c=mean(z_u);
    F = 1 - 2 mean[z_u(1-z_u)]
      = c²+(1-c)² + 2 Var(z_u).

This ties the precision directly to the noise-transition spectrum and is **independent of the correction decoder**. Since each z lies in [0,1], F>=1/2. With exactly one zero Fourier mode among the 6,561 syndrome modes we obtain the slightly stronger

    F >= 1/2 + 1/(2*6561).

Unlike a conventional externally stepped clock, even this ideal autonomous correction clock cannot have arbitrarily sharp regular ticks at fixed dimensionless rates. Its near-optimal precision occurs when the correction and noise rates are comparable, not when errors are negligible. At small r,

    tick rate = lambda [1-(1+1/72)r+O(r²)],
    F = 1-2r+O(r²).

The code's ideal high-protection limit is thus a nearly Poisson clock. At lambda=0 its tick rate is identically zero, regardless of kappa. At fixed lambda and kappa→0, tick rate goes to zero again, despite the apparent relative suppression of logical changes per unit physical time (there is simply no effective recovery). At fixed kappa and lambda→infinity, rate saturates at kappa(1−1/6561), while logical fidelity tends to random Pauli output (1/9). Tick speed alone is not a protection measure.

Numerical controls (rates normalized by total physical noise rate lambda):

| r=lambda/kappa | tick/lambda | Fano | MAP logical increments/lambda | syndrome entropy nats/tick |
|---:|---:|---:|---:|---:|
| .001 | .998987 | .998004 | .000129812 | 4.28613 |
| .01 | .989964 | .980399 | .00131383 | 4.35112 |
| .1 | .908035 | .835078 | .0141543 | 4.79969 |
| 1 | .498108 | .502118 | .101353 | 6.69067 |
| 3 | .249233 | .624218 | .113778 | 7.85441 |
| 10 | .090772 | .833020 | .0639454 | 8.55198 |

At r=1 the clock is nearly as regular as the universal bound permits, but its logical increment probability per active tick is approximately .203. The central physical lesson is a quantitative tension, not a claim that clock regularity universally causes decoherence.

## 5. What a repeated autonomous record costs

Actual active tick syndrome labels form an independent sequence with distribution p(s|s!=0)=sum_l mu(s,l)/c. Each active tick returns the syndrome to zero and the next noise/recovery cycle does not depend on the logical label. The marginal Shannon information per tick is therefore

    H_tick = -sum_(s!=0) [p(s)/c] log[p(s)/c].

It tends to ln72 (distinct single-error labels) at low r and ln6560 at high r. For exact lossless storage of N such labels, every nonzero syndrome is reachable with positive probability for r>0, so the total record alphabet is 6560^N, requiring a record Hilbert space of at least that dimension if all classical labels remain perfectly distinguishable. Asymptotically typical compressed record capacity grows N H_tick nats. The emitted label information rate is kappa c H_tick. In a degenerate standalone classical memory that erases the label record isothermally without side information, the Landauer work bound per retained tick is k_B T H_tick (conditional side information, including known waiting times, may reduce it). This is not a derivation of total heat dissipation by the actual Lindblad reservoir and does not include controller reset implementation or noise source cost.

Thus a repeated syndrome-driven clock can protect unknown logical information and export independent record labels, but an indefinite lossless record is not possible in a fixed finite closed store. Introducing a reservoir is a genuine resource assumption. Clocking grounded only in actual error correction also halts when errors halt. A vacuum-independent physical proper-time law would require another mechanism or a microscopic derivation of the driving events and their relation to stress/energy.

## 6. Reproduction and boundaries

Run `OPENBLAS_NUM_THREADS=1 python continuous_clock.py` (Python3 + NumPy, standalone). JSON records the complete correction table, syndrome weight spectrum, all physical shifts, full integer character count histogram, exact ordered-fault histories through 1,934,917,632 strings (via integer convolution), and 11 nonperturbative Fourier rate settings. Independent checks: direct 59,049-class convolution equation, zero-syndrome marginal Fourier transform, initial geometric-mixture tail, intertick Laplace mean, Fano decomposition, and 540,000 sampled attempt cycles across r=.1,1,3. Worst convolution residual 7.78e-16. Very small silent probabilities near floating-point precision are controlled by the exact count expansion rather than their floating-point display.

This is a fully specified autonomous open-system model and an exact quotient analysis for the given stochastic Pauli noise. It neither derives the reservoir nor supplies circuit-level fault-tolerant recovery gates, absolute physical time, a universal entropy-arrow law, a force or a theory of everything. The new research gate is whether an actual native local interaction can autonomously realize the syndrome jumps while respecting the real energy, current and quantum resource accounting, rather than merely producing an abstract syndrome projector and externally supplied clock rate.
