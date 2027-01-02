# Three-reference clock odds, spin chirality and the cost of sampling time

The incoming parallel return_gravity_20270101 packet (fbfbc98) proposes stationary scalar-clock odds from complementary populations p=(1−u)/2 and q=(1+u)/2: N=p/q, v=p/(4q³), hence N/v=4q²=(1+u)². With harmonic u this conditionally gives the correct isotropic Schwarzschild exterior, but assumes three independent reference samples. The earlier correlated two-clock result established exact baseline readiness with orthogonal spin axes in an SU(2)-invariant state. We test whether correlated three-reference quantum states can replace independence.

## Three-axis coincidence is a chirality detector

Let σ denote Pauli spin matrices, and χ=σ₁·(σ₂×σ₃). For any globally SO(3)-invariant three-spin density matrix, the one-point averages vanish, the two-point tensor is proportional to δ_ab, and the three-point tensor is κ ε_abc, where κ=〈χ〉/6. Measure distinct orthonormal Pauli axes on the three sites. The commuting joint outcome distribution is exactly

    P(s₁,s₂,s₃)=(1+κ s₁s₂s₃)/8, sᵢ=±1.

All single and pair measurements are uniformly random; the triple is uniformly random iff κ=0. Time reversal flips χ, so any time-reversal-invariant rotationally symmetric state gives exact q³=1/8 without independent spins. This extends the orthogonal two-axis readiness result at the unbiased vacuum.

A chiral spin-half triangle with ordinary exchange H₀=Σ S_i·S_j and a supplied scalar chirality term Dχ is diagnostic. The square relation χ²=12 P_(j=1/2) follows from the swap algebra; thus |κ|≤1/√3. At inverse temperature β, J=1, H=H₀+Dχ has spin-3/2 energies +3/4 (four states) and spin-1/2 energies −3/4±2√3 D (two states each), yielding

    κ = −(4/√3)e^(3β/4) sinh(2√3 βD) /
          [4 e^(−3β/4)+4 e^(3β/4) cosh(2√3 βD)].

Opposite signs D,−D have identical global spectra, total entropy, and all proper one- and two-spin marginals. Nevertheless the triple changes. For β=8,D=.5, the odds spatial factor, if read directly from this ordered triple, is 4 P(+++) / q = 1+κ ≈ .42264973; the reverse orientation yields 1.57735027. The one-site clock rate stays one. This is not a measured parity-violating gravitational metric; it is a test of a supplied readout.

Averaging the six assignments of three orthogonal axes cancels the antisymmetric chirality contribution exactly at the rotationally invariant point. This is a classical measurement randomization, not physical antiunitary time reversal.

Primary context: [Subrahmanyam, Chirality operators for Heisenberg spin systems](https://doi.org/10.1103/PhysRevB.50.6468); Pauli normalization here is eight times spin scalar chirality.

## The low-spin clock obstruction beyond zero bias

Let P project onto total spin one half of three spin halves, and M_sym be the average over all six assignments of orthogonal axes of their +++ projector. With E=Σ_iΣ_a σ_i^a, direct Gaussian-integer matrix arithmetic gives

    P M_sym P = P (I/8 + E/24) P.

Via irreducible tensor selection the symmetrized off-diagonal pairs have rank 2 and fully symmetric distinct-axis triple has rank 3; neither has matrix elements within total spin 1/2. Define q as the average of nine positive marginal probabilities (equal in the cyclic diagonal-field controls), q=1/2+〈E〉/18. Then

    R₃ = 〈M_sym〉 = (3q−1)/4.

For u=2q−1 the odds spatial factor is

    4 R₃/q = (1+3u)/(1+u) = 1 + 2u − 2u² + 2u³ + ...

instead of the required (1+u)². Difference starts at −3u²: this correlated low-spin reference fails already at quadratic metric order despite agreeing at baseline and linear order. Independent of details of the state within that spin subspace; applies to this orthogonal-axis readout, not arbitrary clocks. Thermal controls include uniform field along (1,1,1), projected and full triangle. At β=30,D=.12,h=.5, projected q≈.596225, actual factor≈1.32278 versus desired≈1.42194.

More generally an exact universal single-shot effect producing q³ from only one or two identical copies of arbitrary marginal cannot exist: on the affine family ρ(q) any fixed POVM on n independent copies has probability polynomial of degree≤n, including any finite adaptive instrument condensed into a POVM. Three independent preparations suffice. Reusing one carrier is possible if reset to statistically independent samples, but mere temporal self-entanglement with dependent history cannot be assumed to do so. This is not a ban on repeated-trial estimation and postprocessing. See [Brun, Measuring polynomial functions of states](https://doi.org/10.26421/QIC4.5-5).

## Shared counting records stabilize inferred space but not the rare clock tick

Suppose each trial makes three independent reference draws with probability q. Let Q count the first reference's successes and Q₃ count all-three successes (a subset of Q). Conditional on Q, Q₃ is Binomial(Q,q²). Therefore on Q>0,

    E[Q₃/Q | Q>0]=q²,
    Var(Q₃/Q | Q>0)=q²(1−q²) E[1/Q | Q>0].

Using the same forward numerator P in the two odds estimates cancels P from N_hat/v_hat=4 Q₃/Q where the rates are defined. Near p=0 the spatial ratio can be estimated accurately without dividing two rare-event estimates. If P=0 the individual clock and speed estimates are zero or undefined as a ratio; the reference-only geometry estimate is still defined.

On the other hand the probability of no forward tick in n trials is q^n. To see at least one with 99% probability requires n≥ceil(log(.01)/log q), diverging like 4.605/p as p→0. At q=.999,n=256, reference-ratio variance is 7.80e−6 while probability of no forward tick is .774, and the 99% threshold is 4,603 trials. Exact iid count statements; stochastic sampling dynamics and curved clock transport still need derivation.

Replay triple_odds.py: exact eight-dimensional Pauli projection, 16 reversal checks, 60 biased controls, 20 rational binomial checks. No hardware or measured gravity claim.
