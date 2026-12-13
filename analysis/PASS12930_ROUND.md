# Pass 12930 — Testing exact scale invariance: the top mass, not dark energy, decides its minimal cosmology

Claude track. Script `analysis/toe_pass12930_scaleinv.py`. Data `data/toe_pass12930_scaleinv.json`. Test `tests/test_toe_pass12930.py`.

**Context:** prescription II (exact quantum scale invariance; Shaposhnikov–Zenhäusern) is where conjecture C vanishes (Pass 12924). Its worked cosmology is Higgs-dilaton (Passes 12928–12929).

## 1. The measured quartic excludes minimal Higgs-dilaton

Minimal Higgs-dilaton inflates with the Higgs ([1107.2163](https://arxiv.org/pdf/1107.2163)), with ξ_h ~ 10³–10⁴. The Einstein-frame plateau is λM_P⁴/(4ξ_h²), so λ must be positive at μ ~ M_P/√ξ_h ≈ 3×10¹⁶ – 8×10¹⁶ GeV.

Two-loop SM running (as in Pass 12918):

| | λ(3–8×10¹⁶ GeV) | requirement |
|---|---|---|
| direct M_t = 172.56 | −0.0101 | **M_t < 171.0 GeV** |
| toponium M_t = 172.80 | −0.0117 | |

**Exclusion:** 5.0σ against the direct M_t and 6.9σ against toponium, counting experimental errors only. With α_s and running-theory errors it is still ≳ 4σ.

**Prior art and scope:**
- The requirement is the known Higgs-inflation stability condition (critical Higgs inflation: [Bezrukov–Shaposhnikov 1403.6078](https://arxiv.org/abs/1403.6078)).
- [Bezrukov–Rubio–Shaposhnikov 1412.3811](https://arxiv.org/abs/1412.3811) ("Living beyond the edge") keep Higgs inflation alive with a metastable vacuum, through threshold corrections from new physics at M_P/ξ. So the exclusion covers the **minimal** model.
- New here: with the current top-mass determinations, the scale-invariant prescription's flagship cosmology needs exactly that extra UV input, at ≳ 5σ. **This is a stronger test of its minimal form than dark energy** (§3).

## 2. Can scale invariance explain λ(μ₀) = 0? No

In the scale-invariant SM the renormalisation scale is tied to the dilaton, μ ∝ χ.
- For h ≪ χ₀ the Coleman–Weinberg logs are still ln(y²h²/μ²). So the Higgs potential's running, and the instability at h > μ₀, are those of the ordinary SM. Prescription-dependent terms enter only at order (v/χ₀)² ~ (v/M_P)² ≈ 10⁻³².
- The Higgs mass parameter ζ²χ² runs multiplicatively, which is Shaposhnikov–Zenhäusern's hierarchy argument. Nothing in that structure requires λ to vanish at any particular scale.
- The flat-direction condition fixes the dilaton-direction quartic (the cosmological-constant condition), not λ_H.

**Result: no link.** λ(μ₀) = 0 is unexplained in both prescriptions.

## 3. Asimov forecast: dark energy will not decide the prescription

**Setup:**
- Truth = today's CPL best fit (w₀ = −0.857, w_a = −0.497).
- Same likelihood as Pass 12929, with covariances scaled.
- Occam penalty grown as the posterior narrows.

| scenario | Δχ² vs ΛCDM | Δχ² vs bounded HD | ln B(CPL : HD) |
|---|---|---|---|
| today's errors (check: observed 6.96) | 7.6 | 7.1 | −2.1 |
| DESI DR3-like BAO (cov ×0.6) | 8.6 | 8.0 | −1.9 |
| final DESI + next-generation SN (BAO ×0.4, SN ×0.5) | 14.5 | 13.3 | +0.2 |

**Even if today's evolving-dark-energy signal is exactly true, the final DESI-era data reach only ln B ≈ 0.** The Planck distance priors are held fixed here; better CMB data help somewhat. The dark-energy test of Pass 12928 is real but weak, and it is not the decisive test of scale invariance.

## 4. Phantom crossing is impossible in any exactly scale-invariant, ghost-free scalar sector

In the Einstein frame, a scale-invariant theory of N scalars has the dilaton among them, with a positive-definite field-space metric G_ij (no ghosts), minimally coupled. Then ρ + p = G_ij φ̇ⁱ φ̇ʲ ≥ 0 (the null energy condition), so **w ≥ −1 at all times, for any number of dilaton-like fields.**

- **No coupled-dark-energy route:** an effective crossing via a dark-matter–dark-energy coupling is unavailable, because exact scale invariance makes all masses scale with χ, and the dilaton then decouples from matter in the Einstein frame (no fifth force).
- **Escape routes:** ghosts, or higher-derivative (Horndeski-type) dilaton sectors.
- **What this changes:** the dark-energy discriminant of Pass 12928 is generic for canonical scale-invariant sectors, not just Higgs-dilaton. But §3 shows it stays weak.

## 5. Completion A is unaffected by the prescription

A's PQ sector at f_a ≈ 2.5×10¹⁰ GeV, with one KSVZ quark (y = 0.3–1), gets a gravitational shift of 2×10⁻⁵ – 2×10⁻³ m_h² under prescription I. That is negligible next to its ~10¹⁰ m_h² gauge and QCD thresholds. **A : B′ is unchanged at 1.10.**

## Net

- **Exact scale invariance, minimal form:** in trouble at ≳ 5σ through the top mass. It needs new physics at M_P/ξ to inflate.
- **Exact scale invariance, general form:** cannot cross w = −1, but dark-energy data will not decide it this decade.
- **The prescription question:** stays open, with prescription I (needed by C) mildly favoured, because the minimal prescription-II cosmology fails.
- **λ(μ₀) = 0:** unexplained in both prescriptions.
