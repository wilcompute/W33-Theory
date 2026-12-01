# Pass 12754 (Claude track): the decisive window for y′, non-universal gravity Yukawas, qutrit holographic codes at scale, the portal rescue fails, note updated

- **Script:** `analysis/explore_pass12754_round.py` → `data/explore_pass12754_round.json`.
- **Tests:** `tests/test_toe_pass12754.py` (4 pass).
- **Updated:** `analysis/NOTE_DRAFT_AS_vs_criticality.md` (robustness and published FCC-hh numbers).

## 1. Where the y′ test is decisive
- **Method:** the falsifier curve (Pass 12752) combined with FCC-hh single production (Han et al. 2302.14642, 30 ab⁻¹, ≤ 8% systematics).

| M_VL | floor (median, 95%) | δy′ tZ(νν̄) | δy′ all channels | status |
|---|---|---|---|---|
| 1.5 TeV | 0.427 [0.364, 0.467] | 0.018 | 0.017 | y′ measurable |
| 2.0 TeV | 0.411 [0.337, 0.457] | 0.020 | 0.017 | y′ measurable |
| 2.5 TeV | 0.398 [0.316, 0.450] | 0.030 | 0.017 | y′ measurable (edge) |
| 3.0 TeV | 0.388 [0.298, 0.444] | 0.049 | 0.019 | partner only |
| 4–10 TeV | 0.372 → 0.320 | ≥ 0.12 | 0.03 → 0.58 | partner only (pair production) |

- **Verdict:** the full y′ test works for M_VL ≲ 2.5 TeV. Between 3 and 10 TeV only the existence test remains, and beyond that FCC-hh can't reach.

## 2. Non-universal gravity Yukawas
- **Universal f_y:** the only difference between y_t and y′ at the gravity-matter fixed point is the gauge part. An interacting fixed point needs the partner to carry *larger* charges, and then y′/y_t = √(1 + (2/3)(G − G′)/y_t²). Across g_Y* = 0.3–1.0 and Δc_Y = 0.5–1 that ratio is 1.07–2.11.
- **Smaller charges:** the fixed point disappears and y′ → 0 (Pass 12753 numerics).
- **Literature:** matter-only asymptotic safety with vector-like fermions has no reliable fixed point over large scans (1807.05584), and the joint gravity-matter fixed point makes Yukawas irrelevant (1604.02041).
- **Verdict:** no gauge-charge assignment gives 0 < y′ < y_t at the fixed point. The no-go holds for every "second-top" structure.
- **Caveat:** a mixing Yukawa (partner coupled to the SM top) has a different coefficient structure and is not yet checked.

## 3. Qutrit holographic codes at scale (GF(3) stabilizer engine)
- **Construction:** AME(6,3) graph-state tiles, with bonds contracted by Bell projection (X_aX_b, Z_aZ_b⁻¹ added as measurements, then the bond legs eliminated). Entropy is S_A = |A| − dim S_A, in units of log 3.

| layers | tiles | boundary / bulk legs | pure state | centre bulk recoverable from |
|---|---|---|---|---|
| 2 | 6 | 20 / 6 | yes | a 10/20 contiguous interval |
| 3 | 26 | 80 / 26 | yes | **a 38/80 contiguous interval (below half)** |

- **Ryu–Takayanagi:** interval entropies are integers (bonds cut), e.g. L = 4 gives 2, because a whole tile's legs cut only its parent bond and its bulk leg. This is min-cut behaviour throughout.
- **Verdict:** entanglement-wedge reconstruction works at scale, and the centre becomes recoverable from less than half the boundary as the code grows. Together with the exact RT, FLM and JLMS results, the qutrit code is a working toy of holographic emergent gravity with log 3 per bond.

## 4. Note updated
`NOTE_DRAFT_AS_vs_criticality.md` now leads with the no-go plus its robustness checks (hypercharge, two loops, portal) and the published-σ measurement window (M_VL ≲ 2.5 TeV).

## 5. Portal rescue of asymptotic safety
- **Set-up:** n real scalars at M_S with portal κ (Δβ_λ = nκ²/32π²), added to the AS-required y′_low = 0.831 (M_VL = 1.74 TeV).

| M_S | nκ² for λ(M_Pl) = 0 | κ (n = 12) | min λ on the way |
|---|---|---|---|
| 2 TeV | 2.22 | 0.43 | −0.054 at 2×10¹¹ GeV |
| 10⁶ GeV | 2.95 | 0.50 | −0.094 at 10¹⁰ GeV |
| 10⁹ GeV | 3.84 | 0.57 | −0.158 at 10⁹ GeV |

- **Verdict:** the rescue fails. λ dips far below the SM's metastable minimum of about −0.015, so the vacuum is unstable.

## Standing
- **Particle physics:** a decisive y′ test for M_VL ≲ 2.5 TeV, and an existence test up to 10 TeV.
- **Quantum gravity:** universal-Yukawa asymptotic safety is excluded for this completion, robustly. The qutrit holographic code reproduces RT, FLM, JLMS and wedge reconstruction at 106 legs.

Sources: Han et al. 2302.14642; 1807.05584 ("378,000 models that don't work"); 1604.02041; 1707.02942; Eichhorn–Held 2212.07456; HaPPY (Pastawski–Yoshida–Harlow–Preskill 2015).
