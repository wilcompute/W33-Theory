# Pass 13049: three families from the E6 gauge multiplet with one flux unit (index 3 = U(1)_ψ charge of the 16 in the 78); the data fix the S step ratio at 0.973 ± 0.007; a stable hexagonal point always has positive Casimir energy

Claude track, 21 December 2026. Follows [Pass 13048](PASS13048_ROUND.md). Scripts: `toe_pass13049.py`, `research/flavour_check/step_ratio.py`;
data `data/toe_pass13049.json`, `research/flavour_check/step_ratio_*.json`. No new parallel commits.

## 1. Heterotic E8 × E8 on K3 × (hexagonal T² with U(1)_ψ flux)

**Charges.** From the E8 root system (E6 = roots orthogonal to an A2), in units of the 16 in the 27:

| E6 multiplet | SO(10) × U(1)_ψ content |
|---|---|
| 27 | 16₁ + 10₋₂ + 1₄ |
| 78 | 45₀ + 1₀ + **16₋₃ + 1̄6₃** |

**Index.** A 6D Weyl fermion of chirality ε and charge q gives εqM net zero modes on a T² with M flux units. Gauginos (ε = +1) and
hyperinos (ε = −1) have opposite chirality. Control: a (1,1) vector, i.e. a (1,0) vector plus an adjoint hyper, gives −3M + 3M = 0, non-chiral
as it must be. The net number of 16s is

  |n₁₆| = (3 + n₂₇) M.

**Three families exactly when n₂₇ = 0 and M = 1.** They then come from the E6 gauge multiplet itself (gauge-matter unification). The
three is the U(1)_ψ charge of the 16 in the 78. With unit flux the family modes see 3 effective flux units: the qutrit torus whose
magnetic translations and rotations are G162 (Passes 13023–24). On the fourfold cover (Pass 13045) they see 12, the partners' torus. So
the twelve-flux structure, the factor 3 = |E[2]| − 1 and the three families all come from one flux unit and the charge 3.

**K3.** An SU(3) bundle of instanton number k in one E8 gives E6 with n₂₇ = k/2 − 3 hypers (index theorem). n₂₇ = 0 needs **k = 6**, with
the other E8 carrying 18 (total 24). The E6 content (n₂₇, n₇₈) = (0, 0) passes Green–Schwarz with H₀ = 322 (Pass 13044).

**Open.** With n₂₇ = 0 there are no 10s from this E6. The partners X (10) must come from elsewhere: the other E8, or 27 + 27̄ pairs with zero
net index. Where the 45 partners and Σ live in this picture: the T² components of the E6 gauge field give 4D adjoint (45₀) chiral fields.
A constant one along B−L is a Hosotani Wilson line, i.e. Σ_a and the Z3 B−L line of Pass 13024. Not built further.

**Caveat.** The repository's earlier finding "three is T⁶'s three planes, not W(3,3)" (Holotrade ade6ba9) concerned orbifolds. Here three
is the charge ratio 3 : 1 between the 16s of the 78 and the 27. It is a group-theory fact of E6 ⊃ SO(10) × U(1), well known in that form.
What is new is its role as the flux-3 qutrit torus of the family symmetry.

## 2. The S hierarchy: data-allowed step ratio

Constrained refits with the full running model, log S₂ = log S₁ − κ log(S₀/S₁):

| κ | 0.90 | 0.93 | 0.95 | **0.97** | 0.99 | 1.01 |
|---|---|---|---|---|---|---|
| χ² | 129.8 | 45.1 | 14.2 | **2.78** | 9.6 | 33.3 |

A parabola through 0.95–0.99 gives **κ = 0.973 ± 0.007** (Δχ² = 1). Equal steps (κ = 1) are 4σ away, consistent with Pass 13031.

Any hierarchy mechanism must give κ in [0.96, 0.99]. Integer-area instantons give κ = m/n. The smallest simple ratios in the band are 32/33,
35/36 and so on, i.e. large integers. This is not natural, so the hierarchy is unlikely to be pure instanton areas. It is now a sharp target.

## 3. Casimir energy at the stable hexagonal point is positive

With the rotation-invariant Z3 R twist, the Casimir vacuum energy at ω and its curvature are both proportional to
(E_p − E₃)(ω) · 4(H₀ − T − V₀ − 3). The value is **E_p − E₃ = 4.14 − (−1.84) = +5.98 > 0.** So **whenever the hexagonal shape is a minimum
(H₀ > T + V₀ + 3), the Casimir energy there is positive.** Consequences:
- it cannot be the negative middle term of the paper's +, −, + volume stabilisation (arXiv:2612.30255 needs negative Casimir), so the volume
  needs another negative source (orientifold tension, gaugino condensation);
- it adds a positive contribution of order H₀ M_c⁴/(16π²), far above the observed Λ. The cosmological constant is not addressed, as
  before.

## Status

- **Found:** three families from the E6 gauge multiplet with one flux unit, given n₂₇ = 0 (SU(3) instanton number 6). This unifies the
  qutrit torus, the twelve-flux cover and the family count in one charge.
- **Fixed:** the S step ratio at 0.973 ± 0.007.
- **Shown:** shape stability implies positive Casimir energy.
- **Open:** the 10 partners, the S mechanism, the volume stabilisation and Λ.

This is not a theory of everything.
