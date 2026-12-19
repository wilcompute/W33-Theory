# Pass 13002 — The flux rule is a right angle in disguise, which makes it robust; random data fit this well in 4% of cases

Claude track. Scripts: `analysis/toe_pass13002_{tangent,control,summary,alpha,octet}.py`. Data: `data/toe_pass13002_*.json`. Test: `tests/test_toe_pass13002.py`.
Builds on the parallel track's `CP2_TREES.md`, `FLUX_MEDIATOR.md` and `LOOP_AND_TENSOR.md`.

## 1. The flux rule equals a right angle with phases taken along side 1–3

Let e₁, e₃ be the directions from point 2 to points 1 and 3, and x = ⟨e₁|e₃⟩. Its phase has a meaning only after the phases of points 1 and 3 are compared.

- Compared through point 2: Re x = 0 means 90° exactly. The data disfavour this (Pass 13001).
- **Compared directly, with ⟨1|3⟩ real and positive: Re x = 0 is the same equation as cos t = −f tan θ₁₂ tan θ₂₃, the flux rule.** (One line: ⟨1|3⟩ ∝ 1 + r e^{it}, and Re[e^{it}(1 + r e^{−it})] = cos t + r.)

So the parallel track's real-tangent energy E = −√(1+c) − √(1−c), with c = Re x in this frame, has its minimum exactly on the flux rule. It also removes the weak point of the oscillator model:

| stray pair force ε·\|⟨1\|3⟩\|² | oscillator model: shift | **real-tangent energy: shift** |
|---|---|---|
| 0.01 | 9° | **0.2°** |
| 0.03 | 27–28° | **0.6–0.8°** |
| 0.1 | 86° | **2.2–2.7°** |

(Energies in their own natural units, coefficient one.) The energy gained by turning to the right angle is 40–50 times larger than in the oscillator model. The data allow about ±1.2°, so a stray force up to about 4% is harmless.

The neutrino fit works equally well with phases referred to point 1 (Pass 13001: 11.3/8), a choice that also makes ⟨1|3⟩ real. **One phase convention could therefore serve both the neutrino masses and the angle; it gives |δ| ≈ 10°.**

Not derived: why two fermion modes are filled, why they feel the real metric, and why the 1–3 link sets their phases.

## 2. How special is the fit?

**Neutrino side.** The four neutrino numbers were replaced by random ones in the box of Pass 12995 around the data; everything else kept; 14 settings refitted; best of versions 12 and 3.

| | |
|---|---|
| real data | χ² = 11.1 |
| random data as good | **3 of 84 (4%)** |
| median of random data | 98 |

Pass 12995 found 11% with older data and rules. Random sets had two starts per version, so a few may not have reached their best fit; the true fraction can be somewhat higher.

**Quark side.** With masses and mixing magnitudes fixed, the flux rule holds to 1.2° for only 1.4–1.5% of all values of the CKM phase. The real phase is one of them.

**Both must be discounted for choices made along the way:** two of eight sign versions, one of two or three angle rules, one of five neutrino origins, two usable phase centers. The product of the two fractions, 5·10⁻⁴, times some tens of choices, is a few per cent. **Suggestive, not conclusive.**

## 3. Where the low α comes from

Isospin analysis repeated here:

| channel | preferred α | Δχ² at 84° | Δχ² at 93.2° |
|---|---|---|---|
| ρρ (inputs from the PDG 2026 text) | 92° (88°–97°) | 2.5 | 0.0 |
| ππ (branching fractions recalled, not checked) | several solutions, 79°–124° | 0.2 | 2.0 |
| ρρ + ππ | 94° | 0.7 | 0.0 |

So ρρ and ππ together do not prefer 84°. The low PDG average must come largely from ρπ, where a 2017 review reports a 3σ internal discrepancy ([arXiv:1705.02981](https://arxiv.org/abs/1705.02981)). **With α taken from ρρ alone the main tension of both versions disappears** (the α pull of 2.5σ falls to about 0.1σ). Free CKM gains in the same way. The test: a new ρπ analysis from Belle II.

## 4. One octet cannot tilt all three points

Random CP-conserving renormalisable potentials for one complex family octet: 99 bounded cases. In 85 the vacuum has orthogonal points, in 14 some pair is tilted. **In none are all three points tilted, and none breaks CP.** With Pass 13001: the "zeros of one field" idea needs a second source of tilt.

## 5. Sizes

If all sectors see one common function of the field, linear in c, 1/c, ln|c|, √|c| or 1/√|c|, a certain ratio of size differences must be the same for up, down, electron and neutrino. It is not, for any of the five (for example 0.98, 0.99, 0.78 and 2.3 for 1/c). Closed. The 11 sizes remain inputs.
