# Pass 13000 — Full flavour audit: equal sizes and the exact right angle are out; "the triangle encloses the most flux" survives

Claude track. Scripts: `analysis/toe_pass13000_{audit,reopen,joint,zero,flux,forces}.py`. Data: `data/toe_pass13000_*.json`. Test: `tests/test_toe_pass13000.py`.
Uses the parallel track's audit of this model, `research/coherent_pencil_20261218/CP2_TREES.md` (commit 7e2f6d229).

## 1. Audit

Added to Pass 12999: |V_td/V_ts| and |V_ts| from B mixing, ε_K, and the lattice mass ratios of the [PDG 2026 quark-mass review](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-quark-masses.pdf) (m_c/m_s = 11.77, m_b/m_c = 4.58, errors below 1%; 1.8% allowed here for running and, for m_s/m_d, the light-quark ratios). Earlier fits used 4–5% errors. A free CKM matrix gives χ² = 7.3 for 5.

| | χ² | p | excess over free CKM |
|---|---|---|---|
| version 12, right angle, equal sizes | 34.3 / 9 | 0.01% | 27.0 / 4 |
| version 12, right angle | 19.9 / 8 | 1.1% | 12.5 / 3 |
| version 4, right angle, equal sizes | 26.9 / 9 | 0.15% | 19.6 / 4 |
| version 4, right angle | 26.7 / 8 | 0.08% | 19.4 / 3 |

**Equal down sizes are excluded** in version 12 (3.7σ), and version 4 is excluded (p_excess = 0.02%).

**Second relation.** Twelve relations between settings were listed before looking. One agrees within 0.25σ; 2.4 are expected by chance. Nothing found.

## 2. All sign versions reopened

Versions 12 and 4 had been kept for the equal-sizes pattern. That reason is gone, so all versions were refitted: all sizes free, angle free or 90°. (Versions 1, 2, 13 and 14 have χ² above 2000 at fixed quark points and were not refitted.)

| version | angle free: χ²/7 | angle | 90° imposed: χ²/8 |
|---|---|---|---|
| **12** | **14.1** (p 5%) | 92.7° ± 1.1° | 19.9 |
| **3** | **14.2** (p 5%) | 94.3° ± 1.2° | 27.6 |
| 4 | 26.6 | 89.6° | 26.7 |
| 11 | 27.6 | 91.0° | 28.3 |
| 8 | 40.4 | 95.8° | 65.8 |
| 0 | 19.7 (p 0.6%, excess 12.4/2) | 98.6° | not run |

**Versions 12 and 3 survive. In both, an angle of exactly 90° is disfavoured** (2.4σ and 3.7σ).

## 3. The flux rule

Pass 12998 stated a rival rule before these data were used: at fixed sides 1–2 and 2–3, the triangle encloses the most flux, cos t = −f tan θ₁₂ tan θ₂₃. It has no free number.

| | version 12 | version 3 |
|---|---|---|
| angle from the rule | 93.6° | 93.4° |
| angle wanted by the data | 92.7° ± 1.1° | 94.3° ± 1.2° |
| **χ²** | **14.6 / 8 (p 7%)** | **14.8 / 8 (p 6%)** |
| cost of the rule | 0.5 | 0.6 |
| γ (LHCb: 63.2° ± 2.3°) | 62.2° ± 0.5° | 63.4° ± 0.6° |
| α (PDG 84.1°, Belle II ρρ alone 92.6° ± 4.6°) | 94.9° ± 0.2° | 93.4° ± 0.4° |
| sin 2β (0.710 ± 0.011) | 0.717 | 0.725 |
| Σm_ν, m_ββ | 59.4, 2.9 meV | 59.5, 2.7 meV |

With the rule the model has **15 settings for 18 independent numbers** (the neutrino scale included). It passes three tests at p = 6%, with free CKM as the baseline. The largest pull is α (2.5–2.9σ; 2.1σ already for free CKM). That is survival, not evidence.

The physics reason of Pass 12998, a heavy mode of the two-form B coupled to the flux Φ through the triangle, gives an energy −Φ². That is this rule, not exactly 90°. (For −(Im D)² the minimum is at 90°.) The γ and α values of Pass 12999 (65°/61°, 92°/96°) assumed 90° and are replaced.

## 4. δ depends on a convention (found by the parallel track)

Real Majorana sizes have a meaning only after the phases of the three points are fixed relative to one of them, the center. Earlier passes used point 2 without saying so. Center 1 fits equally well and gives δ = 9–10° in place of 13–14°; center 3 fits much worse. So **|δ| = 9° to 14°**; the error ±0.7° quoted earlier was too small. Σm_ν and m_ββ do not change.

## 5. Forces

- **Massless fields cannot hold the points.** On CP² the energy of any charge in the field of the others satisfies ΔU = −q²/V < 0, because the total charge is zero; gravity has the same sign. So there is no minimum (Earnshaw's theorem on CP²). The arrangement (q, −2q, q) of Pass 12999 is unstable unless massive fields act.
- **Size of the unwanted force.** The flux energy varies only at order a² (a ≈ 0.06), the pair force between points 1 and 3 at order a. So the pair force must be about 1% of the flux energy or less. Pass 12998 quoted 10% for the ratio of the amplitudes, which hid this factor.
- **The parallel track's real-tangent mechanism** avoids that problem. In a four-dimensional loop I find it works for fermions with mass below about half the cutoff and has the opposite sign for bosons, such as the positions of the points themselves. It needs real (Majorana) partners: with complex ones the angle drops out. Its minimum is at exactly 90°, which the audit now disfavours unless corrected by 3°.
- Loops of the neutrino partners prefer 0° with amplitude 2·10⁶² GeV⁴, 200 times the charged partners.

## 6. Unified group for the hidden U(1)

The hidden charge is +1 on (4,2,1) and −1 on (4̄,1,2). If one simple group acts on exactly these 16 states, it needs a complex irreducible 16 containing this charge. The simple algebras with 16-dimensional irreducible representations are A₁, B₄, C₈, D₈ (real or pseudoreal), D₅ (no room for the charge) and A₁₅. **Only SU(16) remains**, and its 8D anomaly tr F⁵ is irreducible, so a two-form cannot cancel it. The coupling g_U/√8 guessed in Pass 12999 needs extra fermions, or is wrong.

Open: the sizes, a derivation of the flux energy, what holds the points, λ, the light Higgs.
