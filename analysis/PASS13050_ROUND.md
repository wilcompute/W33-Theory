# Pass 13050: one 27 with a second flux gives exactly three partner 10s and no extra families; a small deviation from the hexagonal point (u ≈ 2e−3) can generate the S hierarchy and predicts the lepton δ term near its bound; gaugino condensation is negligible, so de Sitter and the heterotic completion pull apart

Claude track, 21 December 2026. Follows [Pass 13049](PASS13049_ROUND.md). Script: `toe_pass13050.py`, data `data/toe_pass13050.json`.
No new parallel commits.

## 1. Partner 10s from an E7 × U(1)′ bundle

With an SU(2) × U(1) bundle on K3, E8 → E7 → E6 × U(1)′:
- 56 = 27₁ + 2̄7₋₁ + 1₃ + 1₋₃;
- 133 = 78₀ + 1₀ + 27₋₂ + 2̄7₂.

On the T² with fluxes (M_ψ = 1, M′), a 27_{q′} hyper contributes (n₁₆, n₁₀, n₁) = (1 + q′M′, −2 + q′M′, 4 + q′M′) (Pass 13049 sign convention):

| hyper | M′ | 16 | 10 | 1 |
|---|---|---|---|---|
| 27 with q′ = ±1 | ∓1 | **0** | **−3** | 3 |
| 27 with q′ = ±1 | ±1 | 2 | −1 | 5 |
| 27 with q′ = ±2 | ∓1 | −1 | −4 | 2 |
| 27 with q′ = ±2 | ±1 | 3 | 0 | 6 |

**One 27 with q′ = ±1 and M′ = ∓1 supplies exactly three 10s (the D/Δ partners, one per family) and no 16s.** The three families come from
the 78 (Pass 13049). Condition: no 27 hypers with q′ = ±2, which would add ±1 or 3 net families. Whether a K3 line bundle realises this is
not checked.

## 2. The S hierarchy from a small deviation of the hexagonal point

The 120° rotation acts on the twelve-flux triplets with charges (mod 3, relative):

| triplet | +3 (Δ) | A (D) | B | C |
|---|---|---|---|---|
| charges | 0, 0, 1 | 0, 0, 1 | 1, 1, 2 | 0, 2, 2 |

Near τ = ω, a mass entry of rotation charge c is suppressed by u^c, where u measures the deviation from the hexagonal point (a
modular-symmetry expansion near the fixed point). With O(1) random coefficients at u = 2e−3:
- **between equal-charge triplets** (+3–+3, +3–A): no hierarchy (log steps 0.7, 0.5);
- **between Δ's or D's triplet and B or C:** log steps ≈ 6.2 and 6.4–6.7, **a three-level hierarchy with steps ln(1/u)**. The median κ is
  1.03–1.08; the data band 0.96–0.99 (Pass 13049) is hit in 4–8% of coefficient draws.

**Reading.**
- The fitted steps 6.27 and 6.09 correspond to u ≈ e^{−6.2} ≈ 2e−3.
- Pass 13032 found that the lepton δ term needs the shape hexagonal to about 0.3%, and that the symmetry breaks as 0.74 × the deviation.
- So **one small number, the deviation from the hexagonal point, could set both the S hierarchy and the lepton δ term**, with
  δ ~ 1e−3, near its current bound of 2e−3. This is a **testable prediction**: the δ term should sit just below its present limit.
- κ < 1 is mildly disfavoured against the median of this mechanism, but allowed.

**Caveats.**
- The partner-mass matrix must pair triplets of different charge (e.g. U in a +3-type and U^c in a B-type sector). The model's S is
  real symmetric in the clock basis, so this pairing must be reconciled with the strong-CP alignment of Pass 13029. Not done.
- What sets u ≈ 2e−3 (a small explicit breaking of the rotation) is open.
- The u-power assignment uses the holomorphic expansion (u^c, c = 0, 1, 2).

## 3. Gaugino condensation cannot supply the negative term

In the hidden E6′ (k = 18, n₂₇′ = 6, b = 18) with g² = 4π/25 to 4π/40: Λ = 6e13 to 2.5e11 GeV. Then Λ⁶/M_P² is **1e−24 to 1e−37 of the
Casimir term** H₀M_c⁴/16π². It is negligible.

Together with Pass 13049 (a stable hexagonal point has positive Casimir energy), the heterotic completion preferred by the flavour data
(Pass 13048) has no negative source for a +, −, + volume stabilisation. This is the known no-go for de Sitter without negative-tension
objects. **Flavour (heterotic, high cutoff) and de Sitter (orientifold planes, as in arXiv:2612.30255) pull in opposite directions.** A
resolution needs either heterotic–M-theory duality at strong coupling (but Pass 13048 excluded the GUT-scale Hořava–Witten regime), or a
non-perturbative negative source not considered here.

## Status

- **Found:** a partner-10 mechanism without extra families; a candidate origin of the S hierarchy tied to the hexagonal tolerance, with a
  δ-term prediction.
- **Shown:** gaugino condensation is negligible.
- **Tension:** flavour UV completion vs de Sitter.
- **Not done:** baryon asymmetry, neutrinos.

This is not a theory of everything.

**Correction (Pass 13052):** the non-Hermitian partner mass this mechanism requires fails the flavour fit (chi2 >= 624 even with all block angles free, against 3.4), so the near-fixed-point S hierarchy and its lepton delta prediction are excluded. See [Pass 13052](PASS13052_ROUND.md).
