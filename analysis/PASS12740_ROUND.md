# Pass 12740: B′'s quintessence-coupled dark matter must be a light boson (5×10⁻²¹ eV < m < 0.02 eV). KSVZ axino dark matter lifts the hybrid's evidence from 0.006 to about 0.034 (still below A and B′). A's 230 μeV axion sits at 55.6 GHz, above ALPHA's reach and inside MADMAX's in the 2030s. The top mass is unchanged. Ternary loses its carry edge in carry-free multipliers.

Claude track. **Not a theory of everything.**
- Script: `explore_pass12740_round.py`.
- Tests: `tests/test_toe_pass12740.py`, 3 tests passing.
- Page: version 19.

## (1) B′: what the coupled second component can be
- **The problem:** a dark particle χ with m_χ(φ) = m₀e^{−βφ/M_Pl} gives the quintessence φ a loop potential δV ∼ m_χ⁴/(64π²) ln m_χ². So V″ ∼ β²m_χ⁴/(16π²M_Pl²), which must stay below H₀².
- **GeV particle:** it overshoots by **5×10⁴²**. The standard WIMP-like coupled dark matter is radiatively inconsistent.
- **Mass ceiling:** m_χ < (16π²M_Pl²H₀²/β²)^{1/4} = **0.030, 0.021, 0.012 eV** for β = 0.05, 0.1, 0.3.
- **Window:** combined with Lyman-α (about 5×10⁻²¹ eV for a 50% fraction), **5×10⁻²¹ eV < m < 0.02 eV**. That is a non-thermal light boson (misalignment-produced, axion-like).
- **Fifth forces:** the force acts only inside the dark sector, so lunar laser ranging does not apply. CMB and tidal-stream limits are borderline at β_eff = √f·β ≈ 0.07.
- **Cross-link:** a 230 μeV axion-like field lies inside this window.
- **B′ now reads:** dark dimension + B-mesogenesis (at most 50%) + a light misalignment boson coupled to quintessence (at least 50%).

## (3) Hybrid with axino instead of bino freeze-in
- **Axino abundance:** KSVZ thermal production (Brandenburg–Steffen) with f_a = μ₀ = 2.48×10¹⁰ GeV gives Ω_ã h² = 0.12 for **m_ã = 0.75 MeV at T_R = 10⁴ GeV** (7.5 keV at 10⁶ GeV, which is warm, so low T_R is preferred).
- **Tuning factor:** because the abundance is linear in T_R, the dark-matter factor improves **24×** (0.008 → 0.18).
- **Evidence:** with a ×1/4 penalty for the added PQ sector and a free axino mass, the **hybrid rises from 0.0057 to 0.034** (W = 15 GeV), still below A-escape (0.057) and B′ (0.055).
- **Caveat:** an MeV axino with soft masses near 10¹⁰ GeV needs a reason for the light axino (model-dependent).
- **Side effect:** the hybrid then shares f_a = μ₀ with completion A, so its axion is the same 230 μeV particle (about 19% of the dark matter after inflation).

## (5) Completion A's axion as a haloscope target
- **Target:** m_a = 230 μeV, i.e. **55.6 GHz**. g_KSVZ = 9.0×10⁻¹⁴ GeV⁻¹ and g_DFSZ = 3.5×10⁻¹⁴ GeV⁻¹.
- **Dark-matter fraction:** at 19% the signal power drops ×0.19, so the effective couplings are **3.9×10⁻¹⁴ (KSVZ)** and 1.5×10⁻¹⁴ (DFSZ).
- **Coverage:**
  - ALPHA: Phase I 40–80 μeV, axion search 2027–28, later 80–200 μeV. **It stops below 230 μeV.**
  - **MADMAX:** 40–400 μeV goal; a prototype booster runs during LS3 (2026–29) and the full search comes in the 2030s. It is the experiment for A.
  - BREAD: broadband, pilot results only.
  - CADEx: not confirmed in 2026 sources.
- **Kill line:** a 2030s MADMAX exclusion of g_eff = √0.19·g_KSVZ at 230 μeV kills post-inflation A (and the hybrid with axino).

## (4) Top mass
- **Searches:** no 2026 ATLAS+CMS combination. The latest is Run 1 at 172.52 ± 0.33 GeV (2024); the new ATLAS J/ψ result is 172.17 ± 1.56 GeV.
- **Inputs:** our toponium-corrected 172.80 ± 0.26 GeV stands, and μ₀, the vacuum-stability probability and the y′ floor are unchanged.

## (2) Carry-free ternary multiplier on native cells
- **Carry-free in binary too:** radix-2 signed digits (Avizienis) are carry-free as well, so **ternary's carry advantage vanishes in carry-free multipliers**.
- **Native cells:** with 32 nm CNTFET cells, ternary and quaternary carry-propagate adders are less efficient than binary (Etiemble).
- **What remains for ternary:** density (log₂3 bits per line or cell) and PAM3-style links. The verdict "arithmetic: mixed" stands.

## Status (evidence at W = 15 GeV)
- **Ranking:** A-escape 0.057 ≈ B′ 0.055 > hybrid with axino 0.034 > hybrid with bino 0.006.
- **Sharpened definitions:**
  - B′'s second component is now a light boson in a defined window;
  - A's axion has a dated experiment (MADMAX).
