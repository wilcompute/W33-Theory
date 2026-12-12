# Pass 12923 — The sign of the gravitational Higgs-mass shift, and the conformal-Higgs prediction

Claude track. Script `analysis/toe_pass12923_conformal.py`. Data `data/toe_pass12923_conformal.json`. Test `tests/test_toe_pass12923.py`. This pass follows Pass 12922 (conjecture C).

**Status: inference plus prediction band. Ledger unchanged.**

## The sign: an inference, now half-built

Pass 12922 marked the sign of the shift as unbuilt. This pass infers it from the paper's own equations ([arXiv:2504.17846](https://arxiv.org/html/2504.17846v2), appendix):

- **The conformal value is ξ = −1/6 in this convention.** The paper's action is ½[M̄² + ξ(h+v)²]R. Its tree-level shift M_h² = m²[1 + ξ(1+6ξ)v²/M̄²] (S7) vanishes at ξ = −1/6, which identifies that value as conformal coupling. This is the same convention as Higgs inflation (Bezrukov–Shaposhnikov).
- **Negative ξ lowers the Higgs mass-squared.** Eq. (5), δm_H² = 4ξN M⁴/((4π)²M̄²), is linear in ξ and adds to +½m²h² in V. So ξ < 0 lowers the Higgs mass-squared, which is the electroweak-breaking direction.
- **Conclusion:** a conformally coupled Higgs is the one symmetry-motivated value of ξ whose sign can *generate* the weak scale, not merely bound it.
- **Caveats:**
  - The paper states no sign.
  - The sign of a finite threshold is scheme-dependent beyond leading log.
  - Eq. (5) assumes |ξ| ≪ 1, and 1/6 is only moderately small.

## Prediction at ξ = −1/6

| N (heavy Dirac equivalents) | M = f_a (GeV) | m_a (μeV) | M_t at α_s 0.1180 / 0.1183 (GeV) |
|---|---|---|---|
| 1 | 6.85e10 | 83 | 172.505 / 172.614 |
| 3 | 5.20e10 | 109 | 172.581 / 172.689 |
| 9 | 3.95e10 | 144 | 172.659 / 172.767 |
| 12 | 3.68e10 | 155 | 172.680 / 172.788 |

- The band is **M_t = 172.51–172.79 GeV** and **m_a = 83–155 μeV**, if the heavy sector is the PQ sector.
- The band spans both top-mass readings (direct 172.56 GeV, toponium 172.80 GeV), so today it discriminates nothing.
- With FCC-ee at 40 MeV the band becomes a test. A value below about 172.45 GeV or above about 172.85 GeV needs N < 1 or N > 12.
- Inside the band, M_t reads off N.
- A haloscope signal at 83–155 μeV combined with the measured M_t is a two-observable consistency check.

## An idea from this pass (unbuilt: no mechanism yet, do not cite as a result)

Suppose the SM is classically scale-invariant apart from gravity. Then μ₀ is the SM's own dimensional-transmutation scale: the only scale its running quartic produces. With C saturated, the weak scale would be the gravitational image of that scale, v² ∝ |ξ|N μ₀⁴/((4π)²M̄²).

- **Missing piece:** a reason the heavy sector's mass equals μ₀.
- **Candidate:** a Gildener–Weinberg flat direction in an H+S sector. The finite-naturalness requirement λ_HS ≈ 0 reduces that flat-direction condition to λ_H(M)·λ_S(M) = 0.
- **Open:** λ_S(M) = 0 is the natural branch, and that does not force λ_H(M) = 0.

## Still imposed

λ(M) = 0 is still imposed, not derived. As in Pass 12922, this is a conjecture and not evidence.
