# Pass 12768 (Claude track): the selection rule is electroweak (SO(4)) and D-parity closed; reconstruction survives imperfect tiles; the portal floor depends on the UV boundary scale; equal-bit-rate link budget; a clock gate on the SM code

- **Scripts:** `analysis/explore_pass12768_round.py` → `data/explore_pass12768_round.json`; `analysis/explore_pass12768_eqrate.py` → `data/explore_pass12768_eqrate.json`.
- **Tests:** `tests/test_toe_pass12768.py` (6 pass).

## 1. Where the twisted-charge rule comes from
- **Setup:** the SM-type code was rebuilt with its twist along each SO(10) weight direction k. The checks are the sign bits of the other four components, with weights c = −w_k. All five versions are weighted-triorthogonal.

| twist direction | gauge-neutral single-N operators in the code |
|---|---|
| w₄ or w₅ (electroweak SO(4) = SU(2)_L × SU(2)_R) | exactly the scalar N-operators: O_LNLe, O_LNQd/O_LdQN, O_QuNL (+ h.c.) |
| w₁, w₂ or w₃ (colour) | O_duNe, **O_uddN (B-violating)**, Q Q d̄ᶜ ν̄ᶜ-type, O_LNQd; no O_LNLe or O_QuNL |

- **D-parity check:** left-right parity (w → (−w₁..−w₄, w₅), n → −n) maps L ↔ (ν̄ᶜ, ēᶜ). The rule is invariant under it, and it maps the code's operator set onto itself (each operator to its conjugate).
- **Verdict:** choosing scalar, baryon-number-conserving operators is the same thing as twisting along the left-right (SO(4)) direction of SO(10). A colour twist would admit proton-decay-type logical errors.

## 2. Holographic reconstruction with perfect vs random stabilizer tiles
- **Setup:** an edge-inflation {5,4} patch (21 tiles, 55 boundary legs), with the central bulk leg kept as reference.
- **Perfect AME(6,3) tiles:** full reconstruction thresholds are 26–36 legs (mean 30.5, about 55% of the boundary). Each logical label has 3¹⁷–3²⁸ representatives at threshold, so the W33-track locality norm at threshold is 3⁻¹⁷ to 3⁻²⁸.
- **12 random stabilizer tile sets** (each tile perfect on only 51–60% of its 3|3 cuts): the central qutrit stays recoverable from all 55 starts. The mean threshold rises to 30.5–41.4 (typically about 33).
- **Verdict:** entanglement scaling and the d = 3 radix optimum need perfect tiles (Pass 12767), but wedge reconstruction is robust. Imperfect tiles cost only about 10% more boundary.

## 3. Portal boundary conditions (fuller β: gauge + anomalous dimensions + 4κ²)

| boundary | κ at boundary | κ(2.5e9 GeV) | floor shift at 1.74 TeV |
|---|---|---|---|
| M_GUT = 1e16 | 0 | −0.048 | +0.012 |
| M_Pl | 0 | −0.096 | **+0.046** (2.7 FCC σ) |
| M_GUT | ±0.05 | +0.048 / −0.150 | +0.019 / +0.085 |
| M_Pl | ±0.05 | +0.038 / −0.243 | +0.013 / +0.158 |

- **Zero at the scalar mass:** κ(M_S) = 0 needs κ(M_GUT) = +0.025 or κ(M_Pl) = +0.035.
- **Tree-level matching through a heavy singlet Φ:** gives δκ = −A_H A_S / M_Φ². This vanishes only if a Φ → −Φ-type symmetry kills a trilinear coupling, so matching does not naturally give zero.
- **Every shift is positive:** the base lower edge of the falsifier stays portal-proof, and only the reading of κ from a measured y′ is affected.
- **Correction to Pass 12767:** that pass's gauge-only +0.019 underestimated the Planck-boundary case.

## 4. Die-to-die link budget with jitter and crosstalk (real 4b/4s and 9b/8s decoders; erasures from invalid words and the fixed final mid symbol)
- **Equal symbol rate:** NRZ is best on slicer links, PAM3 with a DFE on moderate channels, and NRZ on harsh ones. No-jump PAM3 does not lead anywhere.
- **Equal bit rate** (impairments scaled with baud): every scheme delivers 100% on clean links. No-jump 9b/8s then has the lowest switching energy per bit: 0.124 against 0.226 for PAM3 and 0.500 for NRZ (swing² units), 4× below NRZ.
  - Moderate slicer: NRZ 0.995, 9b/8s 0.930, 4b/4s 0.832, PAM3 0.745.
  - Harsh channels: NRZ is best (0.33 slicer, 0.94 DFE).
- **Verdict:** no-jump coding is the energy choice for clean, short (advanced-package, UCIe-class) links. It is not the choice for impaired channels.

## 5. A charge-conserving clock gate on the SM code (the W33 track's finite clock)
- **Reference reproduced:** 1 − F = 7.704×10⁻⁴ at N = 129, which matches the W33 track's F_ent = 0.9992295804.
- **Clock cost:** the SM code's logical basis states spread over physical charge.

| charge used | variance of the gate's charge difference | clock size vs bare qutrit |
|---|---|---|
| bare qutrit (W33 reference) | 4/3 | 1× |
| Σ n_j over all 15 qutrits | 20 | √15 ≈ 3.9× |
| Σ n_j over a weight-3 Z-logical support | 4 | √3 ≈ 1.7× |

- **Faist et al. bound:** an exactly U(1)-covariant 15-qutrit code has ε_worst ≥ ΔT_L / (2n max ΔT_i) = 1/30. This is why the gate must borrow its charge from a clock.

## Reading of the other track's new commits (22:57–23:04)
- **What's new:** Golay virtual sectors and three-state Potts criticality (c ≈ 0.81 against 0.8), Niemeier/Leech/Monster characters, Gauss-invariant hopping with third-order magnetic ring exchange (K/J ≈ 10.36 (Δ/g)²), and an all-cycle Catalan path sum.
- **Key structural point:** with a distance-5 vertex code, hopping comes at order 5 and plaquettes at order 3. A distance-3 vertex code (the SM code's phase sector) would put both at the same order, g³/Δ². That is proposed as a next step.

Sources:
- Faist et al. arXiv:1902.07714 (Eq. 2 / Thm 1)
- Hayden et al. 1601.01694
- Duarte et al. 1905.11375
- UCIe 3.0 rates and BER (Synopsys technical articles)
- Other-track commits 9d2f84eed, 23ea1b5ca, b59b9740a, 0abebb129, 4db88f646, d62f95f64
