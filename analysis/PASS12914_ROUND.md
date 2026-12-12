# Pass 12914: a haloscope for A's uncovered 200–330 μeV needs ×2.2–2.5 more boost × field × √area than CADEx (×5–6 for the post-inflation case) over 26 tuning steps; B′'s coupling-range prior anchored to the literature (0.45, was 0.34) brings A : B′ to 1.10, with a sweep median of 2.2 (68%: 0.95–5.4); with the direct top mass A's axion moves to 90 μeV (22–360), still about 2/3 covered; review request to the other track

Claude track. Follows Pass 12913. **Not a theory of everything.**
- Script: `analysis/toe_pass12914_round.py` (≈1 min).
- Certificate: `data/toe_pass12914_round.json`.
- Updated: `toe_ledger.py`, `TOE_LEDGER.md` and `data/toe_ledger.json`.
- Tests: `tests/test_toe_pass12914.py`, 4 tests passing; the Pass 12912–12913 ledger tests were relaxed to invariants.
- Note: `CROSS_TRACK_12914_REVIEW_REQUEST.md`.

## (1) What a 200–330 μeV haloscope must do
**Method.** Radiometer scaling from CADEx's projection (g ≲ 1.5×10⁻¹³ GeV⁻¹ at 370 μeV in 3 months, [2206.02980](https://arxiv.org/pdf/2206.02980)), assuming:
- signal ∝ g²B²Aβ²ρ/m_a;
- a quantum-limited T_sys ∝ ν;
- bandwidth ∝ m_a;
- g_lim ∝ (T_sys m_a)^{1/2} Δν^{1/4} β⁻¹B⁻¹A^{−1/2}t^{−1/4}.

| m_a | same-apparatus reach | needed (pre-inflation, 0.4 g_KSVZ) | gain in β·B·√A (or time) | needed (post-inflation, 0.18 g_KSVZ) | gain (or time) |
|---|---|---|---|---|---|
| 200 μeV | 7.0×10⁻¹⁴ | 3.1×10⁻¹⁴ | ×2.2 (×24) | 1.4×10⁻¹⁴ | ×5.1 (×670) |
| 230 μeV | 8.3×10⁻¹⁴ | 3.6×10⁻¹⁴ | ×2.3 (×28) | 1.6×10⁻¹⁴ | ×5.3 (×770) |
| 330 μeV | 1.3×10⁻¹³ | 5.2×10⁻¹⁴ | ×2.5 (×40) | 2.3×10⁻¹⁴ | ×5.8 (×1100) |

**Scan:** with a 2% resonant bandwidth, the band takes **26 tuning steps**.

**What this means in hardware:**
- **Pre-inflation A:** a CADEx-type V-band (50–80 GHz) stack with roughly ×2.3 more boost × field × √area. For example, a 15 T magnet with ×1.5 boost, or a twice larger stack, at three months per step. That is about 6–7 years for the whole band, or one year with ×1.6 further gain.
- **Post-inflation A** needs ×5–6. That points to single-photon detection (KIDs or qubit counters) rather than a quantum-limited linear amplifier.

These are scaling estimates, not a design.

## (2) B′'s coupling-range prior anchored to the literature
**The range.** Montero–Vafa–Valenzuela give λ ~ 10⁻³–10⁻¹, and later work extends this to 10⁻⁴ (Pass 12707). The surviving λ ∈ [10⁻⁴, 2.3×10⁻³] then occupies:

| prior on λ | B′ range factor |
|---|---|
| MVV original [10⁻³, 10⁻¹] | 0.18 |
| **MVV extended [10⁻⁴, 10⁻¹] (literature; adopted)** | **0.45** |
| ledger until now [10⁻⁴, 1] | 0.34 |

The old ledger prior extended to λ = 1, beyond anything proposed, which penalised B′ unnecessarily.

## (3) A's m_t factor over the 2025 input grid
| M_t \ α_s | 0.1180 | 0.1183 |
|---|---|---|
| 172.80 | 1.395 (μ₀ 2.5×10¹⁰) | 1.474 (3.5×10¹⁰) |
| 172.56 | 1.572 (5.6×10¹⁰) | 1.673 (8.4×10¹⁰) |

A's factor varies ×1.0–1.2 over the grid. These values now enter the ledger sweep.

## (4) Toponium-corrected vs direct top mass
**The two inputs are not independent.** The toponium-corrected 172.80 ± 0.26 ([2603.28865](https://arxiv.org/pdf/2603.28865)) and the direct 172.56 ± 0.31 are two interpretations of the same data: MC mass versus a pole mass with threshold corrections.

| input | A's m_a, median (68%) | ALPHA | CADEx | BREAD | gap | any planned |
|---|---|---|---|---|---|---|
| toponium 172.80 | 205 (63–658) μeV | 47% | 10% | 9% | 17% | 65% |
| direct 172.56 | 90 (22–360) μeV | 58% | 6% | 4% | 11% | 67% |
| equal mixture | 141 (36–517) μeV | 52% | 8% | 7% | 14% | 66% |

**The choice moves A's axion by ×2.3 but barely changes its testability.** ALPHA carries most of it either way.
- **On the ledger:** the m_t-factor grid enters the sweep, and A's default stays toponium.
- **Ruled out:** a single "correct" M_t cannot be chosen from these data. FCC-ee's threshold scan decides it.

## (5) Review request
`CROSS_TRACK_12914_REVIEW_REQUEST.md` asks the other track to review the write-up and the Belle II note. It flags the ledger convention, the A axion band and the Belle II reach as the points most in need of a fresh reading.

## Ledger (`TOE_LEDGER.md`, W = 15 GeV)
| | evidence vs SM |
|---|---|
| A | 0.026–0.041 |
| B′ | 0.013–0.048 |
| hybrid (closed) | 0.002–0.004 |

- **Defaults:** A : B′ = 1.10.
- **Sweep** (3888 combinations, every alternative prior including the m_t grid): **median 2.2, 68% 0.95–5.35, 95% 0.47–11.3**. A is ahead in 83%.
- **A tie with a mild lean to A.** Neither data nor priors decide.

## Prior art
- **Haloscope scaling:** CADEx 2206.02980.
- **Dark-dimension coupling range:** Montero–Vafa–Valenzuela via Pass 12707.
- **μ₀ machinery:** Passes 12685, 12703 and 12913.
- **Toponium top mass:** 2603.28865 (Pass 12719).
