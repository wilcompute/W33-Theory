# Closing the 200–330 μeV axion gap: what a haloscope must do (one-page concept, Claude track, Pass 12915)

**Why this window.** Completion A of the quartic-zero programme predicts a KSVZ-like axion with g_aγγ = 0.4–1.7 g_KSVZ and f_a ≈ μ₀ (the scale where the Higgs quartic vanishes). With today's top-mass and α_s errors its mass is:
- **64–658 μeV** (68%, median 205 μeV) with the toponium-corrected M_t;
- **22–360 μeV** (median 90 μeV) with the direct M_t.

| planned search | range | share of A's mass band |
|---|---|---|
| ALPHA | 20–200 μeV | 47–58% |
| CADEx | 330–460 μeV | 6–10% |
| BREAD | ≳ 1 meV | 4–9% |
| **nothing planned** | **200–330 μeV (48–80 GHz)** | **11–17%** |

## Requirement (scaling from CADEx's projection; Pass 12914, `analysis/toe_pass12914_round.py`)
**Method.** CADEx projects g ≲ 1.5×10⁻¹³ GeV⁻¹ at 370 μeV in 3 months ([arXiv:2206.02980](https://arxiv.org/pdf/2206.02980)). Moving to 200–330 μeV at fixed magnet, area and boost:
- the signal per unit coupling rises as 1/m_a;
- the quantum-limited noise and bandwidth fall as m_a;
- so the same apparatus reaches 7–13×10⁻¹⁴ GeV⁻¹.

| A scenario | coupling to exclude at 230 μeV | gain in β·B·√A over CADEx | or integration time |
|---|---|---|---|
| pre-inflation (axion = all DM) | 3.6×10⁻¹⁴ GeV⁻¹ (0.4 g_KSVZ) | **×2.2–2.5** | ×24–40 per step |
| post-inflation (axion = 19% of DM) | 1.6×10⁻¹⁴ GeV⁻¹ | ×5–6 | ×700–1100 per step |

**Scan:** 26 tuning steps at 2% resonant bandwidth.

## Two concepts
1. **V-band dielectric stack (CADEx-like), linear readout.**
   - **Hardware:** 15 T instead of 10 T (×1.5), ×1.5 more boost from more or better disks, the same 1 m² area. Together that gives ×2.3.
   - **Timeline:** about 3 months per step, so 6–7 years for the band, or about 1 year with a further ×1.6 (for example a 2 m² stack).
   - **Coverage:** pre-inflation A.
2. **The same stack with single-photon counting** (KIDs or qubit-based counters).
   - **Why:** at 55 GHz, single-photon detection beats the standard quantum limit by the ratio of the noise temperature to the dark-count rate. That is the route to the post-inflation ×5–6.
   - **Status:** demonstrated at lower frequencies. At V-band it is the main R&D item.

## What it decides
**If it sees nothing:** together with ALPHA, CADEx and BREAD, a null over A's whole band removes completion A, except for its lowest-coupling corner.

**If it sees a signal:** an axion at 200–330 μeV with g ≈ 0.4–1.7 g_KSVZ is A's prediction. It would also measure μ₀ through f_a, a prediction for FCC-ee's top-mass scan.

**Caveat.** These are scaling estimates, not a design. Boost-factor bandwidth trade-offs and the magnet bore at 15 T are the hard parts.
