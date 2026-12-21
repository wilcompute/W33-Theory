# Pass 13029: strong CP needs aligned couplings, not equal ones; neutral partners on a clock orbit work

Claude track, 20 December 2026. Follows [Pass 13028](PASS13028_ROUND.md). No new parallel commits. Scripts: `toe_pass13029_aligned.py`,
`toe_pass13029_orbit.py`.

## 1. The central result: alignment suffices

The two-loop θ̄ of 2109.01630 is evaluated with the physical loop functions of Pass 13023. Couplings X_u = x_u diag(p),
X_d = x_d diag(q) are taken in the basis where S is diagonal, with O(1) profiles (factors up to 2.6):

| couplings | θ̄ |
|---|---|
| universal | 1.4e-21 |
| aligned, same profile in u and d | 4e-22 to 3e-20 |
| aligned, different profiles | 1e-22 to 3e-20 |
| control: same profiles rotated by a real orthogonal matrix | 2e-7 to 2e-6 |
| control: rotated by a random unitary | 4e-8 to 4e-6 |

Aligned couplings are at numerical zero; misaligned ones of the same size exceed the 1.2e-10 limit by factors of 10³–10⁴.

Reason. With Y_u = D_p and Y_d = D_q V_d, the gauge-type trace becomes q_i²|V_ij|², which is real. The Yukawa-type trace becomes real
term by term after symmetrisation in its two down-partner lines. That uses the j↔k symmetry of its loop function, assumed from the
structure of 2109.01630 and built into the evaluation.

So **strong CP needs the light–heavy couplings to be diagonal in the partner-mass basis, not equal.** Passes 13021–13028 demanded
equality to 3e-5–3e-4 against generic deviations. Aligned deviations of any size are harmless; the dangerous shapes of Passes 13022–23
are exactly the misaligned ones.

The data add a weaker condition (Pass 13022 §4): the first two families' up and down profiles must be proportional within ~3%. The
top-partner direction is free.

## 2. Partners revisited: alignment from one Z3 charge

Alignment needs only a Z3 clock charge on each partner, so that ψ_a (clock phase ω^a) couples only to partner a. The full G162 triplet
of Passes 13023–28 is not needed for the up sector.

**Neutral 45s on a clock orbit.** Place three neutral partners at z₀, z₀+1/3, z₀+2/3 along the cycle whose translation acts on the
flux families as the clock Q. In the twisted discrete-Fourier basis of the three sites (a site rephasing plus a Fourier transform):
- the coupling is **exactly diagonal** (off-diagonal 4e-16), with profile |ψ_a(z₀)|;
- a translation-invariant (circulant) Hermitian partner mass is diagonal in the same basis (off-diagonal 3.5e-16);
- at z₀ = (0.092, 0.667) the first two profiles are exactly equal (profile 1 : 1 : 0.25), as the fit asks.

This removes the neutral-45 obstruction (7b214cb3c) for the up-type partners, which no longer need to carry family flux. It reverses
the no-go of Pass 13026, which tested equality rather than alignment.

Costs and open points:
- S comes from a circulant with three real parameters (a Koide-like form), so its hierarchy is not explained.
- The arrow corrections allowed by the clock charge (ψ_a U_n φ a_k with k ≡ n−a) are misaligned. Their size is
  (a/Λ)/x_u ≈ 3e-6, below the up-only generic tolerance of 1.6e-3 (Pass 13023).

## 3. Composite partners (part 1 of the request)

A meson 45 of a family-flux triplet of 10s (the parallel's confinement ansatz) is symmetric in family. Under G162, S²V = V* ⊕ χV*
(χ(D) = ω, χ(R) = +1) and Λ²V = σχV*. So the composite contains exactly one triplet with the identity coupling, plus an extra triplet
of 45s, which adds to the gauge running. It works, but costs more than the clock-orbit partners.

## 4. Non-adjoint homes of the 45

In a diagonal (level-2) embedding SO(10) ⊂ SO(10)×SO(10) the 45 arises from the bifundamental (10,10). But the commutant of the diagonal
SO(10) acting on it is discrete (the exchange), so no flux can charge it. With section 2 this search is no longer needed.

## 5. The winding mediator

The factor-3 operator acts on the D and Δ partners, whose heaviest mass is r·3k·S₁ ≈ 4.4e13 GeV. A compactification scale R⁻¹ above that
and a mediator with m ≳ 10 R⁻¹ (Pass 13028) leave a wide window. For example, R⁻¹ ~ 10¹⁴–10¹⁵ GeV with the mediator at the GUT-breaking
scale. No specific field is derived.

## 6. Calibration

Snapshot `data/toe_pass13029_control_snapshot.json`: 140 random data sets, 9 better than the data (6.4%), 16 below χ² 2.3 (11%).

## Status

The partner problem that dominated Passes 13026–28 dissolves for the up sector. What strong CP needs is alignment, which one clock
charge provides, and neutral partners on a clock orbit realise it. Remaining assumptions:
- the up and down profiles proportional to ~3% for the first two families;
- the circulant S, whose hierarchy is unexplained;
- the winding mediator.

This is not a theory of everything.

**Correction (Pass 13034):** the clock translation that commutes with the 120-degree rotation is the sqrt(-3) translation (the vortex direction), not x -> x+1/3; the fit results here are basis-independent. See [Pass 13034](PASS13034_ROUND.md).
