# Pass 12924 — The gravitational Higgs-mass shift derived, its prescription dependence, and what can carry it

Claude track. Script `analysis/toe_pass12924_derivation.py`. Data `data/toe_pass12924_derivation.json`. Test `tests/test_toe_pass12924.py`. This pass follows Passes 12922–12923 (conjecture C).

**Status:**
- (1) is a derivation, symbolic and exact at O(φ²).
- (2)–(5) are estimates.
- C remains a conjecture; λ(M) = 0 is still imposed.
- Ledger unchanged.

## 1. Own derivation (replaces reliance on 2504.17846 Eq. 5)

**Setup.**
- Einstein frame, with field-dependent heavy masses m_i² = M_i²/Ω² and Ω² = 1 + ξφ²/M̄².
- One-loop Coleman–Weinberg potential.
- The Jordan-frame cosmological constant is tuned so that V_E(0) = 0. A constant in the Jordan frame is the natural object; a constant in the Einstein frame would be Λ·Ω⁴ in the Jordan frame.

**Results (sympy, asserted):**

| prescription | Dirac fermion | real scalar | general |
|---|---|---|---|
| I: μ fixed in the Einstein frame | +ξM⁴/(8π²M̄²) | −ξM⁴/(32π²M̄²) | **δm² = −ξ·STr M⁴/(32π²M̄²)** |
| II: μ ∝ 1/Ω (Jordan frame, scale-invariant regularisation) | 0 | 0 | **0** |

**What follows:**
- The coefficient is exactly linear in ξ at O(φ²), so the small-ξ assumption of 2504.17846 is not needed for the mass term.
- Our Dirac coefficient is half of their Eq. (5).
- With the generation convention δm² = −m_h²/2 and ξ = −1/6, we recover Pass 12923's formula M⁴ = 24π²M̄²m_h²/N exactly. So the 12923 band, M_t = 172.51–172.79, stands in prescription I.
- **New structure: the shift is a supertrace.**
  - An unbroken-SUSY heavy sector gives zero.
  - Bosons and fermions enter with opposite signs.
  - For the electroweak-breaking sign with conformal ξ = −1/6, the heavy sector must be fermion-heavy.
- **New caveat: C exists only in prescription I.** In the scale-invariant prescription used by Shaposhnikov–Zenhäusern and successors, heavy gravity-only sectors leave m_h untouched. If C were confirmed, it would be indirect evidence on how gravity regularises the SM, which is a new kind of observable for this question.

## 2. Gildener–Weinberg route to λ_H(M) = 0: closed

A second field S cannot force λ_H(M) = 0:
- Finite naturalness requires the portal λ_HS ≈ 0, which reduces the flat-direction condition to λ_H·λ_S = 0. Generically the λ_S branch fires.
- If instead the flat direction is along H at μ₀, the one-loop B coefficient along H is top-dominated and negative, so the flat direction is a maximum. That is the known SM instability, not a vacuum.

**Status:** closed for the two-field (H, S) potential with λ_HS ≈ 0. Open: three or more fields with portal structure.

## 3. Heavy content of PQ-assisted unification (Passes 12603–12608)

The content is (3,1,−1/3) + 2×(3,2,1/6): 15 Dirac colour components at M_Q.
- C at ξ = −1/6 then gives M_Q = 3.48e10 GeV and **M_t = 172.70 (α_s 0.1180) or 172.80 (0.1183)**.
- The axion window m_a = 25–60 μeV of that model needs y_Q = 0.22–0.52, which is perturbative.
- **But** the same quarks carry SU(2)×U(1). Their two-loop gauge shift is ~g⁴nM²/(4π)⁴ ≈ 5e16 GeV² ≈ **3e12 m_h²** (scaling as in [Farina–Pappadopulo–Strumia 1303.7244](https://arxiv.org/abs/1303.7244)).
- So they cannot be C's carrier unless that shift is tuned away. The ledger's naturalness factor for A already charges this.

## 4. Gravity-only dark matter as the carrier (outside the box)

A fermion-heavy dark sector with no SM charges, coupled only through gravity, is the self-consistent carrier. This is Planckian-interacting dark matter ([Garny et al. 1511.03278](https://arxiv.org/pdf/1511.03278), [1709.09688](https://arxiv.org/pdf/1709.09688)).

- **Scale:** C fixes M = 4.8–6.9e10 GeV for 4–16 fermion dof, giving M_t = 172.51–172.71.
- **Relic abundance:** in the heavy limit, gravitational freeze-in gives the measured abundance for T_rh ≈ √γ·m_X up to logs. So **T_rh ≈ M ≈ μ₀**.
- **CORRECTED in Pass 12925:** the T_rh ≈ m_X relation is Garny et al.'s heavy-mass limit and was misapplied here. With the Clery–Mambrini–Olive–Verner rate, the relic needs **T_rh ≈ 1.1–1.7×10¹³ GeV**, not μ₀. The "reheating at the same scale" sentence below is withdrawn.
- **The resulting picture:** one gravity-only sector sets the dark-matter abundance, sources the weak scale through ξ = −1/6, and sits at the quartic zero, with reheating at the same scale.
- **Costs:**
  - The sector must be stable, for example through a Z₂.
  - There is no axion prediction in this reading, so it is a separate completion "C-DM", not a variant of A.
  - It is very hard to test directly. The handles are M_t at FCC-ee and the reheating temperature, through the gravitational-wave background and inflation-model consistency.

**Not yet done:** a precise relic computation and the inflationary gravitational-production contribution.

## 5. Haloscope coverage of the A-reading band (83–155 μeV, Pass 12923)

- [MADMAX](https://cerncourier.com/a/in-pursuit-of-the-post-inflation-axion/) targets 40–400 μeV, with installation in the Morpurgo magnet during LS3 (2026–2029).
- ALPHA Phase I covers 40–80 μeV ([2608.10292](https://arxiv.org/pdf/2608.10292)), with 80–200 μeV planned for later.
- **The band is covered by plans, not by data; realistic first reach is about 2029–2032.**

Note that §3–4 weaken the axion reading of C: the axion's own quarks cannot carry it.

## 6. Note to Catinari et al.

Drafted as `analysis/DRAFT_NOTE_CATINARI_ET_AL.md`. **Not sent, and not needed now.**
- The sign question is answered by §1.
- The real question for them, the prescription dependence and the factor 2, is one we can state precisely ourselves.
- Worth sending only if C becomes testable, that is, after an FCC-ee-class M_t.
