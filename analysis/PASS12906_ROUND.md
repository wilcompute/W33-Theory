# Pass 12906: setting the 54's cubic coupling κ = 0 (technically natural, though no symmetry can forbid it) gives the hybrid's best realisation: unification in 63% of vacua, and 80–84% once the orbifold doublet–triplet threshold is added, which now helps; a generic κ flows to an IR quasi-fixed point κ ≈ 0.46, where only 28% unify; Δ(27) cannot carry the DW chain, and the X obstruction is an identity (harmful dimension ≤ d_μ + 3); a minimal-coupling 650 leaves the 3+2 vacuum ρ-dominated

Claude track. Follows Pass 12905. **Not a theory of everything.**
- Scripts:
  - `analysis/toe_pass12906_kappa.py` (≈3.5 min);
  - `analysis/toe_pass12906_orbifold.py` (<1 s);
  - `analysis/toe_pass12906_d27.py` (≈5 s);
  - `analysis/toe_pass12906_e6_650.py` (≈75 s).
- Certificates: `data/toe_pass12906_{kappa,orbifold,d27,e6_650}.json`.
- Tests: `tests/test_toe_pass12906.py`, 6 tests passing, plus 12905's 5.
- Status note for both tracks: **`analysis/HYBRID_STATUS_12906.md`**.

## (1) The natural size of κ
**Method.** Couplings start log-flat in [0.1, √4π] at M_Pl and run down to the heavy scale with the one-loop RGEs of Pass 12905.

**Results:**
- **The 54's cubic is IR-attracted to γ₅₄ = 0:** κ* = √(40g²/100.8) = **0.464**.
- **The induced distribution at M_GUT:** κ = 0.19 / 0.44 / 0.52 (5 / 50 / 95%), and λ = 0.17 / 0.70 / 1.21. 58% of the Planck-scale prior lands in κ ∈ [0.3, 0.5].
- **Thresholds with these couplings** (500 vacua; one loop + two-loop gauge + two-loop Yukawa, as in Pass 12904):
  - |δ| < 0.5 in **28%**;
  - median δ = −0.25;
  - F(0.3) = 0.19–0.20.

So a generic κ is not small: it sits near 0.46, where the threshold shifts are large and negative.

## (2) The κ = 0 vacuum
**Can κ be zero?**
- **Not by symmetry.** No symmetry can forbid tr S³ while keeping S², Σ² and Σ²S: those three force q_S = 0, and R-symmetries are excluded (Pass 12904).
- **But it is stable.** SUSY non-renormalisation keeps κ = 0 to all orders, because β_κ ∝ κ. So κ = 0 is technically natural.

**The vacuum** a² = 2μs/(0.4λ) exists for μ < 0. It has **exactly 30 zero modes** at all 500 scanned points.

| realisation | \|δ\| < 0.5 | median δ | F(σ = 0.3) | evidence (W = 15 GeV) |
|---|---|---|---|---|
| κ = 0, λ ≤ 1.25, 4D only | **63%** | +0.37 | 0.44 | 0.0018–0.0026 |
| κ = 0 + orbifold DT threshold, ΛR = 10 / 12 / 14 | **80% / 82% / 84%** | — | **0.67–0.68** | **0.0027–0.0041** |
| κ IR-focused, 4D only | 28% | −0.25 | 0.19–0.20 | 0.0008–0.0012 |
| κ IR-focused + orbifold | 19% | — | 0.14–0.15 | 0.0006–0.0009 |

- **The orbifold threshold is always negative.** It hurts vacua with δ < 0 (κ ≠ 0, Pass 12905) and **helps the κ = 0 vacua, whose median is +0.37.**
- **The preferred hybrid is therefore κ = 0 plus orbifold doublet–triplet splitting**, with unification in 80–84% of vacua.
- **Evidence:** 0.0027–0.0041, still below A (0.025–0.039) and B′ (0.055).

## (3) Δ(27) and the general reason Dimopoulos–Wilczek fails
**Δ(27) explicitly.**
- **Construction:** 27 elements, closure checked, 11 irreps, invariants counted by character averaging (3⊗3 → 0 singlets, 3⊗3̄ → 1, 3⊗3⊗3 → 3).
- **Result:** **no assignment** of (10, Σ, 10′, X, 16) has the DW structure (Σ², 10Σ10′, 10′10′X, 16·16·10 allowed; 10·10 and 10·10′ forbidden).
- **Why:** Σ is a single real 45, so Σ² needs Σ in a self-conjugate representation. Δ(27)'s only one is the trivial singlet, and with Σ neutral 10Σ10′ and 10·10′ carry the same charge.

**General statement.** With one copy of each field in the DW chain, every field sits in a one-dimensional representation, so any discrete group acts through its abelianisation. The abelian searches of Passes 12904–12905 therefore cover every group whose abelianisation is among those searched.

**Why the abelian searches fail: an identity.**
- **The identity:** in every DW assignment 2q₁₀ ≡ x (computed for all N ≤ 40), so 10·10 carries the charge of X.
- **Consequence:** the μ operator 10·10·X^e(H̄H)^c (dimension d_μ) and the harmful H̄Σ²H·X^{1+e}(H̄H)^{c−1} have the same charge. So **harmful dimension ≤ d_μ + 3**.
- **The bound:** μ ≥ 1 TeV needs a(a/M_Pl)^{d_μ−1} ≥ 10³, i.e. d_μ ≤ 6, so harmful ≤ 9 < 11.
- **Matter-free check** (no 16 conditions, no anomaly, N ≤ 40): 596 candidates, maximum harmful dimension 9, none pass.
- **Giudice–Masiero variant:** dropping the superpotential μ (μ from SUSY breaking) also gives 0 assignments over N ≤ 40. The obstruction does not hinge on μ alone.

**Cost of the non-minimal escape.** Tripling the Higgs 10 (a Δ(27) triplet) leaves three light Higgs pairs. One extra pair from 10³ / 10⁶ / M_SS / 10¹² / 10¹⁴ GeV shifts δ by +7.3 / +5.6 / +3.5 / +2.3 / +1.2 (one loop); two extra pairs shift it by +7.7 already from M_SS. **4D DW splitting is excluded.**

## (4) The 650 of the "3+2" vacuum, with minimal coupling
**Method:**
- **The 650:** End(27) minus 78 minus 1, built from the Pass 12903 generators.
- **Check:** its index is **150 in every factor**, matching the other track's certificate value.
- **Couplings:** the 650 is coupled to A = 6Y through the symmetric 650·650·78 coupling, P{A,·}P/2, which has 36 levels from −3.36 to +4.53 (in units of A's entries). The 78's octet and triplet remnants get a free common mass.
- **Scan:** 20,000 points over ρ, h_x, h_y, M₆₅₀ (both signs), h₆₅₀ and M₇₈.

**Results:**
- **Control:** a degenerate 650 (h₆₅₀ = 0) reproduces Pass 12904 exactly.
- **The 78 remnants at equal mass drop out.** This is the known minimal-SUSY-SU(5) result that an equal-mass octet and triplet do not change the α₃ prediction (Hisano–Murayama–Yanagida), an independent check of the code.
- **Distribution:** δ median +0.40, 5–95% from −1.07 to +1.22. |δ| < 0.5 in **26%**.
- **What drives δ:** almost entirely ρ (Spearman +0.85); every other parameter has |ρ_s| < 0.1.

**The 3+2 route is decided by the 27-to-78 VEV ratio, which the other track's kinetic normalisation fixes.** With minimal couplings the 650 does not rescue or spoil it. The cross-track request (Pass 12905) stands, and ρ is now the one number needed.

## (5) The hybrid status note
**`analysis/HYBRID_STATUS_12906.md`**, written for both tracks, gives the verdict: **downgraded, not retired.**
- **Its preferred form:** κ = 0 with orbifold doublet–triplet splitting.
- **Its numbers:** unification 80–84%, proton decay unobservable at Hyper-K, evidence 0.003–0.004.
- **Its tests and threats:** its only decisive test is FCC-hh's y′(M_VL), and the note lists what would revive or kill it.

## Status (W = 15 GeV)
- **Evidence:** B′ 0.055 > A 0.025–0.039 > hybrid **0.0027–0.0041** (κ = 0 + orbifold).
- **What the hybrid still pays for:** its bino freeze-in dark matter (×0.008).

## Prior art
- **IR quasi-fixed points:** Pendleton–Ross and Hill style.
- **Equal-mass adjoint remnants dropping out of α₃:** Hisano–Murayama–Yanagida (minimal SUSY SU(5)).
- **DW theorem and searches:** Passes 12719 and 12904–12905.
- **The 3+2 vacuum:** the other track (2026-12-01).
- **RGEs:** Martin–Vaughn ([hep-ph/9311340](https://arxiv.org/abs/hep-ph/9311340)).
