# Pass 12931 — Exact scale invariance survives the top mass at a price; its real pressure point is n_s; the vacuum cannot tell the prescriptions apart

Claude track. Script `analysis/toe_pass12931_round.py`. Data `data/toe_pass12931_round.json`. Test `tests/test_toe_pass12931.py`. This pass follows Pass 12930.

## 1. "Living beyond the edge": how big a threshold does scale-invariant Higgs inflation need?

Bezrukov–Rubio–Shaposhnikov ([1412.3811](https://arxiv.org/abs/1412.3811)) let λ jump at μ ~ M_P/√ξ, from λ(M_P/√ξ) < 0 to λ₊ > 0. The CMB amplitude then fixes ξ ≈ 47000·√λ₊.

| M_t | λ₊ | ξ | λ below | jump | jump / one-loop factor 1/(16π²) |
|---|---|---|---|---|---|
| 172.56 | 10⁻⁴ / 10⁻³ / 10⁻² | 470 / 1486 / 4700 | −0.010 | 0.010 / 0.011 / 0.020 | 1.6 / 1.8 / 3.2 |
| 172.80 | same | same | −0.012 | 0.012 / 0.013 / 0.022 | 1.9 / 2.0 / 3.4 |

**Reading:** the jump must be about twice a generic one-loop threshold, with a definite sign. That is not fine-tuning, but it is a real UV requirement. **Exact scale invariance survives the top mass, at the price of an O(2×loop) threshold at M_P/ξ.** This revises Pass 12930's "excluded at ≳ 5σ", which held only for the minimal model with no jump.

## 2. Its real pressure point: the spectral index

Scale-invariant plateau inflation, with the Higgs or any non-Higgs inflaton S, follows the universality relation n_s = 1 − 8c·coth(4cN) ≤ 1 − 2/N ([1406.5182](https://arxiv.org/pdf/1406.5182)). With hot reheating (N ≈ 55–57):

| N | n_s | vs CMB-SPA | vs CMB-SPA + DESI DR2 | r |
|---|---|---|---|---|
| 55 | 0.9636 | −1.3σ | −3.2σ | 0.004 |
| 57 | 0.9649 | −0.9σ | −2.7σ | 0.004 |

**Reading:**
- If the DESI-driven shift to n_s ≈ 0.973 holds up, scale-invariant attractor inflation is disfavoured at about 3σ.
- That makes n_s, not dark energy (Pass 12930 §3), **the sharpest cosmological test of exact scale invariance.**
- Escape: the "criticality" regime of 1406.5182, where an inflection point breaks universality.

## 3. Metastability selection as a top-mass prediction

From the flat-space bounce on our two-loop running:
- stability boundary: **M_t = 170.98 GeV**;
- lifetime boundary (decay probability in the past light cone = 1): **M_t = 178.24 GeV**, matching the literature value of ≈ 178.

| M_t | λ_min | at μ (GeV) | bounce action S | log₁₀ P(decay) |
|---|---|---|---|---|
| 172.56 | −0.0102 | 3.7×10¹⁷ | 2577 | −882 |
| 172.80 | −0.0118 | 3.5×10¹⁷ | 2233 | −732 |
| 178.0 | −0.0472 | 4.7×10¹⁶ | 558 | −8 |

**Under metastability selection, M_t is uniform on [171.0, 178.2] GeV.**
- The observed distance from the stability edge (1.8 GeV) has probability 0.25 under that selection, against 0.06 with no selection. That is a Bayes factor of about 4, consistent with Pass 12927.
- Its prediction is flat, so FCC-ee cannot test it.
- **Near-criticality is therefore unremarkable under metastability selection, and selection does not explain μ₀.**

## 4. Vacuum lifetime under prescription I vs II

The prescriptions differ in the Coleman–Weinberg logs by ln Ω² = ξh²/M_P². At the bounce scale, with ξ = 1/6 and β_λ ≈ 0 at the minimum (a floor of 10⁻⁴ is used for safety):
- δλ_eff ≤ 4×10⁻⁷;
- δS ≤ 0.1 out of S ≈ 2200–2600.

**The lifetime differs by at most ~10% between the prescriptions: unobservable.** Standard gravitational corrections to the bounce are larger, since the bounce scale ~0.15 M_P is close to the Planck scale, but they are common to both prescriptions.

## 5. Haloscopes in A's band (64–658 μeV)

**No 2026 result above 60 μeV** was found. The 2026 result we did find is a Korean search near 4.3 μeV ([2602.05388](https://pith.science/paper/2602.05388)), and ORGAN's 2017 point at 110 μeV is ~50× KSVZ ([1706.00209](https://ar5iv.labs.arxiv.org/html/1706.00209)).

**Result:** A's band is fully open, and the ledger is unchanged.

## Net, for the prescription question C depends on

- **Top mass:** prescription II's flagship needs an O(2×loop) threshold. Survivable.
- **n_s:** generic scale-invariant inflation sits 2.7–3.2σ low with DESI. This is the strongest test.
- **Dark energy:** weak (Pass 12930).
- **Vacuum lifetime:** blind to the prescription.

**Prescription I (C's) remains mildly favoured, mainly through n_s.**
