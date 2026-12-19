# Pass 12996 — The 8D model contains a QCD axion near 0.4 neV; three families is the largest number its vacuum allows; the sign of δ tests quark–lepton unification

Claude track. Scripts: `analysis/toe_pass12996_{sizes,axion}.py`. Data: `data/toe_pass12996_*.json`. Test: `tests/test_toe_pass12996.py`.
Model: 8D Einstein–Maxwell on CP² of Pass 12995, gauge group SU(3)×SU(2)_L×SU(2)_R×U(1)_{B−L}×U(1)_X. X = +1 on Q, −1 on Q^c, e = ±1 on L, −e on L^c.

## 1. The axion comes for free

The anomaly is X₄X₆ with X₄ = tr F_L² − tr F_R², cancelled by one two-form B. On CP²:

- The four-dimensional part of B is eaten by the X gauge field, which becomes heavy (coefficient 12 for e = +1, 6 for e = −1, never zero).
- The internal part, B = b(x) J, stays massless. Through X₆ and the flux it couples to G G̃ with a non-zero coefficient. **b is a QCD axion. It was not put in; anomaly cancellation requires it.**

| | e = +1 (leptons 3) | e = −1 (leptons 3̄) |
|---|---|---|
| E/N, from the anomaly polynomial | **4/3** | **0** |
| photon coupling at f_a = 1.3·10¹⁶ GeV | 5·10⁻²⁰ GeV⁻¹ | 1.7·10⁻¹⁹ GeV⁻¹ |

**Mass.** The shift symmetry is broken only by strings wrapping a two-sphere in CP², with weight e^{−S}. Two assumptions fix the window:
- the axion solves strong CP to 10⁻¹⁰: S ≥ 181;
- the weak gravity bound f_a S ≲ M_Pl, up to a factor of order one.

Then f_a ≲ 1.3·10¹⁶ GeV and **m_a ≳ 0.43 neV (103 kHz)** (Pass 12997: 0.87 neV if strings can wrap once, 0.43 neV if only even wrappings exist). An extra-dimensional f_a is expected near this bound ([arXiv:2505.15884](https://arxiv.org/abs/2505.15884) finds 0.5 neV in its benchmark). DMRadio-GUT is designed for 0.4–120 neV ([arXiv:2203.11246](https://arxiv.org/abs/2203.11246)).

**Consequences.**
- Strong CP is now solved twice: by parity and by the axion. Corrections at the points can no longer generate a large neutron EDM through θ̄.
- If the axion is all the dark matter, the initial angle must be about 0.004 (not explained), and isocurvature requires H_inf ≲ 10⁹ GeV. **Detected primordial gravitational waves would exclude axion dark matter in this model.**

## 2. Three families is the maximum

With flux n (odd), families are (n² − 1)/8: 0, 1, 3, 6 … The radius potential is V = y²(Λ − Ay + Bn²y²), y = 1/r². If one flux gives nearly zero vacuum energy, a vacuum at another flux needs n'² ≤ (9/8) n².

| n | families | vacuum |
|---|---|---|
| 1 | 0 | yes, negative energy |
| 3 | 1 | yes, negative energy |
| **5** | **3** | **flat** |
| 7, 9 … | 6, 10 … | **none: the extra space decompactifies** |

**Given that our vacuum energy is nearly zero at n = 5, no vacuum with more than three families exists.** This is conditional: Λ is tuned so that n = 5 is the flat one. With other values of Λ, another flux would be the flat one. So the cosmological constant is **not** solved, and only one discrete flux is available to scan it. Decay of our vacuum to the one-family one has not been computed.

## 3. Sign of δ

The 8D anomaly factorises for both signs of e, so **consistency does not select the sign.** The sign is tied to something else:

| | leptons 3, δ = +14.6° | leptons 3̄, δ = −14.6° |
|---|---|---|
| X charge | 3B + L | 3B − L |
| quark–lepton (Pati–Salam) multiplets | possible | **impossible** |
| axion E/N | 4/3 | 0 |
| data (NuFIT 7.0, all tables) | outside 3σ | inside 3σ |

Within the real-size version, one neutrino measurement decides whether quarks and leptons can unify. The data lean towards no.

## 4. Sizes

**(a) Charged leptons against down quarks.** The ratios of the sizes at the three points, common factor removed, are close to powers of −3, the ratio of B−L charges of leptons and quarks, including the signs:

| | point 1 | point 2 | point 3 |
|---|---|---|---|
| pattern | (−3)² = 9 | (−3)⁻¹ = −1/3 | 1 |
| exponent found, sign choice 12 | 2.12 ± 0.02 | −0.96 ± 0.02 | 0 |
| exponent found, sign choice 4 | 2.07 ± 0.02 | −0.95 ± 0.02 | 0 |

**Imposed exactly, it fails at the stated errors:** χ² = 28.6 (sign choice 12) or 14.3 (sign choice 4) for 6 degrees of freedom, because m_b/m_s comes out 11–19% high (wording corrected in Pass 12997, which also shows that loops make this worse). One-loop QCD running between the partner scales cancels, so it does not help. Loops of the large top coupling could shift sizes by a few per cent (estimate). Random lepton masses come as close in 6% of cases, and the pattern was found by looking. **Status: a hint, not a result.** It would also need quark–lepton multiplets, so it goes with δ = +14.6°, the sign the data like less.

**(b) Small-integer relations** among the log sizes of the four sectors: nothing (chance 46%).

**(c)** One common source point with a power law per sector is excluded: the down sizes are equal at points 1 and 2 and the others are not.

The 11 sizes remain inputs.

## 5. Proton decay

- Every four-fermion operator of the type QQQL or QQQ^c†L^c† has non-zero SU(3) family triality and X charge 3 ± 1. **In the bulk it is forbidden twice.** It can arise only at the three points, where X and family symmetry are broken.
- Without that suppression, a contact term of strength 1/M² at M = 1.2·10¹⁶ GeV would give 1.3·10³⁴ years (Super-Kamiokande: > 2.4·10³⁴), and at 6·10¹⁶ GeV 8·10³⁶ years. So Hyper-Kamiokande should probably see nothing.

## 6. Tests added

| observation | effect |
|---|---|
| QCD axion found at 0.4 neV to a few neV | strong support; its photon coupling separates E/N = 0 from 4/3 |
| QCD axion found at μeV | this 8D version is wrong |
| primordial gravitational waves detected | axion is not the dark matter here |
| δ near −15° or +15° | which lepton version |

Open: the sizes, the equal pair, the light Higgs, the vacuum energy, a derivation of f_a.
