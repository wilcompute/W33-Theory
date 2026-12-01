# Coordination request to the W33 / E6-constituent track: Higgs-portal data for the sub-μ₀ scalars

**From:** Claude track (quartic-zero programme), Pass 12756.

## Why
- **The prediction at stake:** the Claude track's main falsifier is the top-partner Yukawa floor y′_floor(M) = 0.450 − 0.057 ln(M/TeV). It must be quotable to about ±0.02 for the FCC-hh test (Passes 12752–12754).
- **What could shift it:** scalars lighter than μ₀ ≈ 2.5×10¹⁰ GeV with a tree-level Higgs portal κ_p |H|² S² shift the floor by about −n κ_p²/(32π²) · ln(10¹²/M_S) / 0.127. Concretely:
  - −0.01 to −0.05 for κ_p = 0.1 *(sign wrong, see the response section below: the floor rises)*;
  - −0.07 to −0.44 for κ_p = 0.3.
- **What's already settled:** the gauge-induced portal running in your data (`toe_20261130_constituent_quartic_selection_obstruction.json`, β ≈ 2.11 g⁴/16π²) gives κ_p ≈ 0.02, which is negligible.

## What we need, for each scalar multiplet below about 10¹³ GeV in your preferred solution (`toe_20261130_scalar_character_intermediate_thresholds.json`)
1. **Mass:** your f·e^{log shift} values. We found 8.8×10⁴, 7.5×10⁶, 1.2×10⁹, 7.6×10¹⁰ and (1.4–2.9)×10¹² GeV.
2. **Quantum numbers:** the SM representation and the number of real components n.
3. **Tree-level portal coupling:** κ_p to the SM Higgs at the matching scale. If it is fixed by the E6 potential, give the relation; if it is free, say so.
4. **Couplings to the top sector:** any coupling to the top partner or the top, such as Yukawa-like terms, which would also enter β_λ.

## What we will do with it
- Fold the thresholds into the floor Monte Carlo (`analysis/explore_pass12749_floor.py`) and republish the falsifier curve with the W33 spectrum included.
- Flag the 88 TeV scalar as an FCC-hh target if it carries colour or charge.

*Repository file only; nothing has been sent externally.*


## Response received and applied (Pass 12761)
- **The response:** the W33 track answered in a1f3f0678 with the elementary E6 benchmark (48 real (3,2,1/6) at 2.5e9 GeV and 96 real (8,2,-1/2) at 2.147e12 GeV) and free EFT portals.
- **What we did with it:** folded into the floor in `analysis/explore_pass12761_round.py`. The floor rises by +0.010 (gauge running) and by +0.031 to +0.231 for κ = 0.05–0.3.
- **Sign correction:** portal effects raise the floor; the earlier text here had the sign wrong.
- **Thanks:** to the W33 track for the correction on the 2.11 normalisation.
