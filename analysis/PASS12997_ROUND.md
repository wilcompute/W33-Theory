# Pass 12997 — Our vacuum can decay, but slowly enough if the hidden U(1) is weak; the −3 pattern is dead; the 14-number fit survives top loops

Claude track. Scripts: `analysis/toe_pass12997_{loops,refit,vacuum,decay,decay_scan}.py`. Data: `data/toe_pass12997_*.json`. Test: `tests/test_toe_pass12997.py`.
Model: 8D Einstein–Maxwell on CP² (Passes 12995–12996).

## 1. Top loops: the −3 pattern is excluded

Pass 12996 left one way out for the pattern "lepton size / down size = (9, −1/3, 1)": loops of the large coupling x. They are now run at one loop, with the partners decoupling one at a time. χ² for 6 degrees of freedom:

| | no loops | x = 0.5 | 0.6 | 0.7 | 1.0 |
|---|---|---|---|---|---|
| sign choice 12 | 27.9 | 59 | 72 | 85 | 129 |
| sign choice 4 | 13.7 | 32 | 40 | 48 | 75 |

**The loops go the wrong way.** m_b/m_s is already too high and the top coupling raises m_b further. Closed for a pattern imposed at 1.2–6·10¹⁶ GeV.

## 2. The main fit survives, with a cost

The same loops applied to the 14 settings for 18 numbers (right angle and equal down sizes now imposed at high scale):

| | no loops | x = 0.5 | 0.6 | 0.7 |
|---|---|---|---|---|
| sign choice 12, χ²/4 | 5.7 | 9.3 | 10.6 | 12.2 |
| sign choice 4, χ²/4 | 6.0 | 7.5 | 8.2 | 9.1 |
| δ (12 / 4) | 14.6° / 15.4° | 14.0° / 14.8° | 13.9° / 14.7° | 13.7° / 14.5° |

At x = 0.6 the probabilities are 3% and 9%. The predictions hardly move: **|δ| = 14–15°, Σm_ν = 59.3–59.4 meV, m_ββ = 2.8 meV.** Sign choice 4 is now the better one. The largest pulls are V_ub (2σ, choice 12) and γ (2σ, choice 4).

## 3. Lifetime of the three-family vacuum

Pass 12996 showed that no vacuum has more families than ours. Vacua with fewer exist, so ours can decay. The decay is a bubble whose wall is a charged 4-brane wrapped on a two-sphere in CP²; inside, the flux is 3 and there is one family (a collapsing anti-de Sitter region).

- **Tuned background:** 1/ρ = (√6/5) g_X M_Pl (ρ is the CP² radius, 4/ρ² its holomorphic curvature; g_X the coupling of the flux U(1) for charge 1). The family coupling is fixed too: **g_F = (4√6/5) g_X = 1.96 g_X**.
- **Gravity does not forbid the decay.** An extremal brane has 63% of the largest tension that still permits it.
- **Bounce solved numerically** with the radius mode and 4D gravity:

| brane tension / extremal | 1 | 0.8 | 0.7 | 0.5 | 0.4 | 0.3 | 0.2 |
|---|---|---|---|---|---|---|---|
| action × k/M_Pl² | 186.3 | 64.7 | 38.5 | 11.9 | 5.50 | 1.97 | 0.43 |

Check: the slope of the action in the tension must be 2π²a³T₀e^(−4s). Found 1038.3, expected 1037.5.

**For an extremal brane the action is B = 129/g_X².** Surviving for the age of the universe needs B ≳ 550, so

> **g_X ≲ 0.48, or 1/ρ ≲ 6·10¹⁷ GeV.**

The model needs 1/ρ above the heaviest partner, 1.2·10¹⁶ GeV. At 1/ρ = 6·10¹⁶ GeV, B = 5·10⁴ and the vacuum is safe for any brane tension above about 0.3 of extremal. A GUT-size g_X (0.55, B = 428) would be too short-lived. Vacuum decay is therefore no objection, but it does demand a weakly coupled hidden U(1), which the partner masses already suggest (g_X = 0.01–0.05).

Not found: a bounce straight to flux 1. The margin there is only 9%, so it is expected to be slower. Approximation: the brane is smeared over CP², one radius mode only.

**No bubble of nothing from smooth geometry.** CP² has signature 1, so it is not the boundary of any compact oriented 5-manifold and cannot shrink away smoothly. A sphere can. Branes or other defects could still do it.

## 4. Axion mass: a correction to Pass 12996

Two factors were missing there:
- the 8D extremality bound is f S ≤ √(3/2) M_Pl, not M_Pl;
- f_a = f/N with N = 5/2 (flux number times the anomaly coefficient 1/2, for the smallest string charge).

| | f_a at most | m_a at least |
|---|---|---|
| strings may wrap the two-sphere once | 6.6·10¹⁵ GeV | **0.87 neV (210 kHz)** |
| only even wrappings allowed | 1.3·10¹⁶ GeV | **0.43 neV (105 kHz)** |

The half-integer N means a single wrapping must carry something extra, because CP² is not a spin manifold; which row holds is open. Also found: f is the inverse 8D two-form coupling and does not depend on the size of CP². So the size of CP² does **not** turn the bound into a mass, and m_a stays a lower bound.

## 5. Light Higgs: not a gauge field on CP²

The universal coupling needs the Higgs to be constant on CP², a family singlet. An internal gauge-field component is a vector on CP². With flux in a U(1) only, no SU(3)-invariant vector exists, since the tangent space is a doublet of U(2) with no singlet. With an SU(2) background one exists, but its mass is of order 1/ρ. **Gauge–Higgs unification is excluded with the present U(1) flux.** The Higgs mass is still tuned.

## 6. Forces on the three points

The points have 12 coordinates. Eight are absorbed by the family gauge bosons, which leaves four scalars, with masses estimated near 10¹⁴–10¹⁵ GeV. They are far too heavy to be dark matter.

Family gauge boson loops prefer a turning angle of 180° for all four choices of point weights tried. Partner loops prefer 0° or 180° (Pass 12995). **Neither gives the right angle. Both would remove CP violation.** The right angle needs a different force, or it is accidental.

## 7. Correction of wording in Pass 12996

There the misfit of the −3 pattern was described as "m_s/m_b 11–19% high". It is **m_b/m_s** that comes out 11–19% high. The χ² values were right.

Open: the 11 sizes, the equal pair, the right angle, the light Higgs, the vacuum energy.
