# A channel-summed inclusive search for B → baryon + missing energy at Belle II (one-page proposal, Claude track, Pass 12912)

**Goal.** Reach branching fractions of 10⁻⁷–10⁻⁶ for B-meson decays into a visible baryon plus an invisible dark baryon ψ, summed over baryon species. This is the decisive test of B-mesogenesis with a light dark sector: in our quartic-zero completion "B′", the dark baryon carries part of the dark matter and the reheating temperature is 6–17 MeV.

## Why inclusive
- **The underlying operator** is a four-fermion b·q·q′·ψ coupling (via a heavy coloured mediator), with flavour structure udb, usb, cdb or csb. It produces ψ together with *any* baryon: p, n, Λ, Σ, Λ_c, often with extra pions.
- **Exclusive two-body modes capture only part of the rate.** They include B⁺ → ψp and B⁰ → ψΛ (Belle: 2.1–3.8×10⁻⁵ at 711 fb⁻¹, [arXiv:2110.14086](https://arxiv.org/pdf/2110.14086); BaBar B⁺ → ψp: 10⁻⁷–10⁻⁵, [arXiv:2306.08490](https://arxiv.org/pdf/2306.08490)). The rest of the rate sits in multibody final states.
- **What summing buys.** Summing the baryon species and allowing extra charged and neutral pions on the signal side raises the signal fraction by an inclusive gain g. We estimate g ≈ 3–10.

## Suggested selection
1. Fully reconstruct the tag B with hadronic FEI. Tag efficiency is below 1% ([arXiv:2507.00359](https://arxiv.org/html/2507.00359v2)), so the analysis should combine hadronic and semileptonic tags.
2. On the signal side, require exactly one identified baryon (p, Λ → pπ, Σ⁺ → pπ⁰, Λ_c → pKπ) plus up to two pions.
3. Require no extra charged tracks, low extra-calorimeter energy E_ECL, and large missing mass.
4. Fit in the missing-mass variable M²_miss over the full kinematic range of the ψ mass. Belle 2026 already excludes m_ψ > 2.5 GeV for minimal mesogenesis, so the analysis can concentrate below 2.5 GeV.
5. Main backgrounds: B → baryon + ν̄ + X modes with lost particles, B → K_L + baryons, and continuum. Use off-resonance data and sideband control regions.

## What it buys (our estimate, `analysis/toe_pass12911_round.py`)
**Method.** The reach is scaled from Belle's Λ + invisible limit, with tagging ×2 and the inclusive gain g:

| | g = 1 | g = 3 | g = 10 |
|---|---|---|---|
| 10 ab⁻¹, background-limited | 4×10⁻⁶ (covers 25% of B′) | 1.3×10⁻⁶ (54%) | 4×10⁻⁷ (84%) |
| 50 ab⁻¹, background-limited | 1.8×10⁻⁶ (46%) | 6×10⁻⁷ (75%) | 1.8×10⁻⁷ (95%) |
| 50 ab⁻¹, background-free | 2×10⁻⁷ (93%) | 7×10⁻⁸ (100%) | 2×10⁻⁸ (100%) |

- **Coverage** is the fraction of B′'s parameter space reproducing the observed baryon asymmetry that would be seen. It uses Dark_CP mesogenesis, with log priors on A_CP and BR and B′'s reheating window.
- **Expected information** about A vs B′ at today's odds: about **0.5 bit (10 ab⁻¹) and 0.7 bit (50 ab⁻¹)**. That makes it the most informative measurement before the 2040s. No projected haloscope covers the competing completion's axion at 230 μeV at KSVZ coupling.

## Caveats
- The inclusive gain g and the background level are our estimates, not a detector study.
- The reach scaling assumes Belle-like background rejection with improved tagging.
- The mesogenesis rate formula is that of Dark_CP ([arXiv:2509.18246](https://arxiv.org/abs/2509.18246)), valid for T_R = 5–60 MeV.
