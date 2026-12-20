# Pass 13013 — Leptons have no arrow: an SO(10) version with exactly equal couplings

Claude track. Scripts `analysis/toe_pass13013_*.py`, data `data/toe_pass13013_*.json`, test `tests/test_toe_pass13013.py`.

## 1. Correction to Pass 13012

Pass 13012 claimed that a pair of 10s per family carries an SO(10)-singlet arrow to down quarks and leptons with equal strength. **This is wrong for the light masses.** The light matrix is the coefficient of [psi_i phi]₁₀ · [psi_j phi]₁₀, which is symmetric in i and j for any number of 10s and any singlet masses. Checked with explicit 16, 10 and 45 matrices:

| heavy sector | antisymmetric part, down | antisymmetric part, lepton |
|---|---|---|
| one 10, singlet masses | 0 | 0 |
| two 10s, singlet masses with an arrow between them | **0** | **0** |
| with 45 (B − L) and 54 vacua | 0.7 | **0** |

- So the arrow must come from the B − L vacuum of a 45. It reaches down quarks, **never charged leptons** (at this level). The second half is known: [Carrasco-Martinez, Hall, Harigaya, Langhoff](https://arxiv.org/abs/2506.20708) call CP an accidental symmetry of the lepton sector.
- The other half of Pass 13012 stands: a real 45 has no singlet arrow. A B − L arrow is allowed for U, so its absence there is a condition on one coupling.

## 2. Loops of complete multiplets

Passes 13011 and 13012 used partial multiplets. With all of 10 and 45 and only H_L, H_R light (16 pi² units, x_u and x_d couplings of the singlets U and D):

| | before | complete |
|---|---|---|
| a_u | ½ K_u − 3/2 K_d | 3/2 K_u − 1/6 K_d |
| a_d | ½ K_d − 3/2 K_u | ½ K_d − ½ K_u |
| a_e | K_e + ½ K_n | K_e − 3/8 K_u |

The top loop now acts almost equally on b and tau. The limit on the down coupling relaxes from about 0.7 to about 1.0 (χ² 5 to 9 there). Approximation: U and Q of the 45 are taken degenerate, and the factor 2 from their two equal contributions to the up masses is not followed in the thresholds.

## 3. Fit without a lepton arrow

M_u = S, M_d = r(S + mu_d + i[A]x), M_e = r(c S + mu_e + t v vᵀ), v the unit arrow. The last term is symmetric, hence allowed for leptons. **x_e = x_d exactly, as SO(10) demands.**

| L | x_u, x_d | χ² (1% lepton error) | c | gamma | \|V_us\| |
|---|---|---|---|---|---|
| 3·10¹⁶ | 0.55, 0.3 | **2.3** | 2.56 ± 0.07 | 64.0° | 0.2250 |
| 3·10¹⁶ | 0.8, 0.7 | 3.5 | 2.58 ± 0.07 | 64.1° | 0.2249 |
| 2·10¹⁷ | 0.8, 0.7 | 3.3 | 2.52 ± 0.07 | 64.1° | 0.2249 |

- The 10% coupling difference of Pass 13012 is no longer needed.
- **The factor 3 is gone.** With leptons carrying an arrow, c = 3 still needs x_e/x_d = 1.06 to 1.10. Without it c = 2.5 to 2.6. Pure 54 (c = 3/2) gives χ² 355.
- **Honest count:** c, mu_e and t are three numbers for three lepton ratios. Any lepton masses can be fitted, so the lepton sector is **no evidence** in this version. The quark part keeps 8 numbers for 10 observables. Simple relations mu_e = k mu_d (k = 0, ±½, ±⅔, ±1, ±3/2, ±2) fail with χ² above 90; k = ±4 fits (3.7), one of 18 values tried.
- **New prediction:** charged leptons and neutrinos both conserve CP, so **delta_CP = 180° or 0°**. Data prefer 180° (Δχ² 0.3) over 0° (5.0). A measured delta away from both excludes this version.

## 4. Baryon asymmetry against the top mass

The 2025 paper gets the right order from the second right-handed neutrino, for v′ between 4·10¹² and 10¹³ GeV.

| v′ (GeV) | M_t at alpha_s = 0.1171 / 0.1180 / 0.1189 | largest asymmetry per decay |
|---|---|---|
| 9·10¹⁰ (this frame) | 172.54 / 172.87 / 173.19 | 3·10⁻¹⁰ |
| 4·10¹² | 171.62 / 171.95 / 172.28 | 6·10⁻⁷ |
| 10¹³ | 171.47 / 171.80 / 172.13 | 3·10⁻⁶ |

(no top-partner threshold; ± about 0.2 from other sources)

So their source is closed at our v′, and opens if M_t is near 171.8 to 172.0 instead of 172.60 ± 0.27. A precise top mass decides between the two. Their flavour fit of the neutrino and asymmetry sector uses 5 to 6 numbers for 5 to 6 observables; they do not predict gamma.

## 5. A family group in the parallel track's construction

Three octads survive all eight code choices in their wall construction (HOPF_AND_WALL.md). New here: the group of order 192 permutes them as the **full S₃**, and it has **exactly one quotient S₄** above that S₃. S₄ is the smallest group with a real family triplet.

- In an S₄ basis a diagonal S is a singlet plus a doublet, and the arrow is a triplet. This is the split used in the fits.
- S₄ also allows a vacuum with one S and one arrow with all components nonzero, which SO(3) forbids (Pass 13007): the term sum of a_k⁴ gives a_k² = alpha + beta S_k + ... But the fitted arrow (0.001, −0.01, 0.25) with S = (1, 0.002, 10⁻⁵) needs these coefficients tuned to about 10⁻⁵. So it is possible, not natural.
- The link is a match of groups. No dynamics connects their octads with particle families.

## 6. Status

Gained: a version that respects SO(10), with equal couplings, affordable gauge running, and a sharp CP prediction. Lost: the factor 3 and any evidence from lepton masses. The quark structure (gamma, alpha, beta, V_us) is unaffected and remains the testable core.
