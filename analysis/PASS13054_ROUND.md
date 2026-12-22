# Pass 13054: all five items taken to a definite answer. The radiative S lead survives at 1.2–1.5σ but is not a mechanism; no two-parameter neutrino texture fits; the baryon asymmetry points to a 7–15 meV QCD axion; a dark dimension is excluded by the partner spectrum

Claude track, 21 December 2026. Follows [Pass 13053](PASS13053_ROUND.md). Scripts: `analysis/toe_pass13054.py`, `analysis/toe_pass13054_nu.py`,
`research/flavour_check/step_profile.py`; data `data/toe_pass13054*.json`, `research/flavour_check/step_profile_*.json`.

## 1. Can a family gauge boson make the radiative S hierarchy?

**Loop coefficient.** For partner 0 (tree mass S₀) feeding partner 1 through a horizontal gauge boson of mass M_X, with group factor C = ½
for the off-diagonal generators, the finite one-loop mass is

  S₁ = (g_F²/16π²) · 4C · F(x) · S₀,  F(x) = x ln x/(x − 1),  x = M_X²/S₀².

| M_X / S₀ | 0.1 | 0.3 | **0.534** | 1 | 2 | 5 |
|---|---|---|---|---|---|---|
| f = 4C F | 0.09 | 0.48 | **1.00** | 2.0 | 3.7 | 6.7 |

The unit coefficient of the Pass 13053 match needs M_X ≈ 0.53 S₀ and g_F = g_s at that scale.

**Second step.** It needs a second boson at ≈ 0.53 S₁, i.e. a breaking scale at S₁. **The hierarchy moves into the family-breaking scales
and is not explained.** A unit coefficient is an O(1) mass ratio, not a prediction.

**Precision of the target.** Profile fits with the full running model (each step fixed, everything else refitted):
- step₁ = **6.269 ± 0.025**, step₂ = **6.096 ± 0.027** (Δχ² = 1 parabolas, minimum 2.65);
- the radiative values 6.239 and 6.057 sit at **−1.2σ and −1.45σ**.

The lead survives as a numerical match but has **no mechanism**. Item closed as "coincidence until a model fixes M_X/S₀ and g_F".

## 2. Neutrinos: is there a predictive two-parameter texture?

The triplet mass M_T = μ_T + sS + tQ (Pass 13015) has three parameters for four observables (three angles, splitting ratio). I refitted
with one parameter set to zero:
- 4 lepton-side solutions × 3 arrow forms × 2 seeds × 40 starts per case;
- 48 random-arrow controls per case.

| reduced texture | best χ² (2 dof expected ≈ 2) |
|---|---|
| μ_T = 0 | 74.4 |
| **s = 0** | **11.1** |
| t = 0 | 780 |
| full three-parameter fit (Pass 13015, positive control) | 0.04 |

**No two-parameter texture fits.** The three-parameter form is minimal, so the neutrino sector makes **no prediction beyond consistency**
(random arrows match 26% of the time, Pass 13015). The real, CP-conserving structure (δ_CP = 0 or 180°) remains the sector's only
prediction. The wall's 1 + 8 character split does not single out a reduced texture: none works.

## 3. Baryon asymmetry: what can the source be?

Pass 13018–19 needs a primordial right-handed electron charge of about 1e−9 per entropy at T ≈ 2–4e5 GeV, from a rolling CP-odd field with
φ̇/f ≈ 900 GeV and f < 8e8 GeV.
- **The Nelson–Barr CP-breaking scalar is excluded.** With a mass ≥ 1e8 GeV it freezes at T ≈ 8e12 to 3e15 GeV, long before 3e5 GeV, so
  φ̇ = 0 when needed.
- **A field still rolling at 3e5 GeV** needs m ≲ H(3e5 GeV) = 1.3e−7 GeV.
- **The natural candidate is axiogenesis** (Co–Harigaya: a rotating QCD axion). f ≤ 8e8 GeV gives m_a = 5.7 meV × (1e9/f) ≥ 7 meV.
  Supernova cooling limits m_a to roughly ≲ 15–20 meV. **Prediction: a QCD axion with m_a ≈ 7–15 meV**, within reach of IAXO-class
  helioscopes.
- The axion is not needed for strong CP here (Nelson–Barr solves it). It would be added for cosmology, and its PQ quarks must not spoil
  the Nelson–Barr alignment. Not checked.

The draft's baryogenesis paragraph now states the exclusion and the axion window.

## 4. Dark energy: is a micron-size extra dimension possible?

One circle of radius R with the rest at the string length gives M_P² ≈ (2π)⁶ M_s³ R/g_s². For R = 1 μm: **M_s ≈ 2–3e7 GeV**. The heaviest up
partner (1.75e17 GeV) must lie below the string scale, so this is **incompatible by ten orders of magnitude**. Together with Passes 13050–51
(no negative source in the heterotic completion; radion slopes 2–4), **the model's preferred UV completion offers no dynamical dark
energy**. Λ must be a tuned constant (landscape) or come from a sector not yet considered.

## Status (per item)

| item | verdict |
|---|---|
| radiative S hierarchy | matches at 1.2–1.5σ; family-gauge loop gives f = 1 only for M_X ≈ 0.53 S₀; hierarchy moved, not explained. **Lead, not mechanism** |
| step uncertainties | 6.269 ± 0.025, 6.096 ± 0.027 |
| neutrinos | no two-parameter texture (best χ² 11); three-parameter fit is minimal: **no prediction beyond δ_CP ∈ {0, 180°}** |
| baryon asymmetry | Nelson–Barr scalar excluded; **QCD axion at 7–15 meV** predicted if axiogenesis is the source |
| dark energy | dark dimension excluded (M_s 2e7 vs partner 1.75e17); **no dynamical dark energy** in the preferred completion |

This is not a theory of everything.

**Correction (Pass 13055):** the 7-15 meV QCD-axion window of section 3 is wrong: the rotation's conserved charge overproduces axion dark matter (7.4x at f = 8e8 GeV); see [Pass 13055](PASS13055_ROUND.md).
