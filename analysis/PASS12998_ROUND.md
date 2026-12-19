# Pass 12998 — The right angle survives top loops and has a possible cause; the axion limit is settled at 0.87 neV; flux 5 is the only vacuum that lasts

Claude track. Scripts: `analysis/toe_pass12998_{patterns,revive,angle,global}.py`. Data: `data/toe_pass12998_*.json`. Test: `tests/test_toe_pass12998.py`.

## 1. Which pattern costs the fit?

One-loop running as in Pass 12997 (x = 0.6, imposed at 6·10¹⁶ GeV). Each pattern is released in turn.

| released | sign choice 12 | sign choice 4 |
|---|---|---|
| nothing | 10.6 / 4 | 8.2 / 4 |
| equal down sizes | **4.8 / 3**, d₁/d₂ = 0.91 ± 0.04 | 7.3 / 3, d₁/d₂ = 0.96 ± 0.04 |
| right angle | 8.3 / 3, angle 94.3° ± 2.9° | 8.0 / 3, angle within 1.1° ± 2.9° of 90° |
| both | 3.7 / 2 | 7.3 / 2 |

- **The right angle holds in both** (within 1.5σ).
- **Equal sizes** are 2.4σ off with sign choice 12 and fine (1σ) with choice 4. So choice 4 keeps both patterns, and choice 12 keeps only the right angle.
- Releasing the equal sizes does not change the predictions: δ = 15°, Σm_ν = 59.4 meV, m_ββ = 2.8 meV.
- With both patterns, γ should come out at **60° (choice 4) or 62° (choice 12)**, against the input 65.9° ± 3°. A measurement to ±1° tests this.
- The (9, −1/3, 1) lepton pattern does **not** return when the down sizes are free: χ² 65 and 38 for 5. Closed.

## 2. A possible cause of the right angle

The only phase of three points is that of D = ⟨1|2⟩⟨2|3⟩⟨3|1⟩ ∝ 1 + a e^{it}, with t the turning angle and |a| ≈ 0.07.

- Energies even under CP depend on Re D and choose t = 0° or 180°: no CP violation. This is why the loops of Passes 12995 and 12997 failed.
- **A CP-odd scalar coupled to Im D, when exchanged, gives an energy −(Im D)². Its minimum is at exactly 90°, for any sizes and distances.** The sign is fixed, because exchange of a heavy scalar always lowers the energy. CP is then broken spontaneously and as strongly as these sides allow.
- Candidates exist: the massive CP² modes of the two-form B couple to the flux through the triangle.

**What is missing:** the CP-even energy must be small. If it is 5% of the CP-odd one (relative to twice its strength) the angle moves to 92.9°, at 10% to 95.7°. The data allow at most about that. (Pass 13000: because |a| ≈ 0.06, this means a pair force of about 1% of the CP-odd energy; and the full data disfavour exactly 90° and prefer the rival rule below.) No reason for such a suppression has been found, and the coupling has not been derived.

A rival rule, "the triangle encloses the most flux at fixed sides", gives cos t = −a, an angle of 93.5–94.1° (choice 12). It fits choice 12 slightly better (3.7 against 4.8, equal sizes free) and choice 4 slightly worse (8.4 against 7.3). The data cannot tell the two apart.

## 3. Axion limit settled

Pass 12997 left a factor of two open: may a string wrap the two-sphere in CP² once?

- **A charged 3-brane cannot wrap it once.** Index theorem on CP² × S² for an SU(2) doublet with flux 5/2 and instanton class k: index = 6m − 5k/2, an integer only for even k. So axion strings built from SU(2) instantons wind by 4π, and the QCD coupling is 5 per period, an integer. That is how the half-integer 5/2 is made consistent.
- **A string can.** By anomaly inflow its world-sheet needs only SU(2)_L × SU(2)_R currents at level one, which a boson theory supplies without a spin structure. Nothing forbids the single wrapping.

Hence the stricter row applies, for this minimal world-sheet content: **f_a ≲ 6.6·10¹⁵ GeV, m_a ≳ 0.87 neV (210 kHz), domain-wall number 5.** The other assumptions of Pass 12996 (axion quality, weak gravity) remain.

## 4. Why the hidden force is weak

The flat background fixes the 8D coupling: g₈ M₈² = √(25/6) / (M₈ρ). For 1/ρ between 1.2·10¹⁶ and 6·10¹⁷ GeV this is 0.45 to 1.65. **In eight dimensions the hidden force has ordinary strength**; in four it looks weak because it is diluted over CP². Setting it to exactly 1, a natural guess and not a derivation:

| 1/ρ | g_X | family coupling g_F | vacuum decay action |
|---|---|---|---|
| 1.3·10¹⁷ GeV | 0.11 | 0.21 | 1.1·10⁴ (safe) |

M₈ρ is only 2.0 there, so the 8D description is at the edge of control. The Standard Model couplings are then the ones that need explaining.

## 5. Every flux has a fate

| flux | families | fate |
|---|---|---|
| 1 | 0 | negative energy: collapses |
| 3 | 1 | negative energy: collapses within about 1.2/√k |
| **5** | **3** | **flat, lives long** |
| 7, 9, 11 … | 6, 10, 15 … | no vacuum: CP² grows without limit |

**If any flux is nearly flat, it is the only one that gives a long-lived four-dimensional world.** This holds for every choice of flat flux below 33, so it does not explain why the flat one is 5 rather than 7: that is still the tuned Λ. The radius mode cannot drive inflation (η = −4/3 at the top of the barrier).

CP² also cannot appear from, or disappear into, smooth 8D space, since its signature is 1.

Open: the sizes, the small CP-even energy, Λ, the light Higgs.
