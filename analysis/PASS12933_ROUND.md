# Pass 12933 — Intermediate-scale SUSY at μ₀: what it gives, what it costs; the prescription Bayes factor made self-consistent

Claude track. Script `analysis/toe_pass12933_round.py`. Data `data/toe_pass12933_round.json`. Test `tests/test_toe_pass12933.py`.

**Inputs:** combined M_t = 172.71 GeV (Pass 12932), α_s = 0.1180, giving μ₀ = 3.33×10¹⁰ GeV.

## 1. The axion scale in intermediate-scale SUSY

**Natural mechanisms give f_a ≈ √(M_SS·M̄) ≈ 2.8×10¹⁴ GeV, not M_SS.** Both of these produce it:
- a flat-direction PQ field lifted at n = 4;
- the Kim–Nilles μ-term with μ ~ M_SS, which tan β = 1 needs.

That gives m_a = 0.02 μeV, a misalignment angle θ_i ≈ 0.035 for all of the dark matter, and isocurvature requiring H_inf ≲ 3×10⁸ GeV. **So these mechanisms do not produce A's f_a ≈ μ₀ (171 μeV).**

The prior art agrees: the anomalous-U(1) D-term framework gives v_PQ ~ √(m_SUSY·M_Pl) ([1411.4724](https://web3.arxiv.org/pdf/1411.4724)), and gauged PQ with SUSY breaking sits near 10¹¹–10¹² GeV ([JHEP07(2018)128](https://link.springer.com/10.1007/JHEP07(2018)128)).

**An open lead (unbuilt; not a result).** If a gauged U(1)′ is broken by a tachyonic soft mass (the Cvetič–Langacker mechanism, moved from the TeV scale to M_SS):
- with m_X² < 0 and m_X² + m_Y² > 0 (no runaway along the D-flat direction), the vev is |X| = |m_X|/(g′q), of order M_SS/g′;
- if the axion is an accidental PQ symmetry of that sector, with its quality protected by the gauged U(1)′, then f_a ≈ μ₀/(g′q);
- for g′q ∈ [0.3, 1] that gives **m_a ≈ 52–171 μeV**, inside MADMAX's planned range.

**Missing:** an anomaly-free field content with the right PQ charges. Until a map is named, the A ledger keeps its 1/8 coincidence factor.

## 2. Dark matter with SUSY at μ₀

- **Higgsino:** disfavoured by LZ at 1.1σ (Pass 12932; first found in Pass 12731).
- **Bino LSP:** it has no Z coupling, and at tan β = 1 its mixing with the Higgsino is ~m_Z/M_SS. So freeze-in through gauge interactions is negligible, and a bino LSP stays harmless for T_rh < M_SS/30 ≈ 10⁹ GeV.
- **Combined picture:** axion dark matter with a never-thermal LSP is consistent. T_rh ~ 10⁹ GeV still allows thermal leptogenesis with M₁ ~ 10⁹ GeV.
- **Gravitino:** m₃/₂ ~ M_SS, which is harmless.

## 3. Proton decay at the F-theory unification scale

1206.2655 fixes M_c ~ 3×10¹⁴ GeV. Gauge-boson exchange at that mass gives τ(p → e⁺π⁰) ~ 10²⁹–10³⁰ yr, **short of Super-K's 2.4×10³⁴ by ≥ 3×10⁴.** (At 10¹⁵ GeV it is still short by about 200.)

The F-theory intermediate-scale MSSM is therefore viable only if X-boson-mediated dimension-6 decay is suppressed, for example by flux or geometric selection. We did not check whether 1206.2655 supplies such a mechanism. This is the sharpest test of the SUSY-derivation route.

## 4. Threshold tolerance of M_SS = μ₀

λ_SM(M_SS) = (g² + g′²)/8·cos²2β + 3y_t⁴/(8π²)·X̃t²(1 − X̃t²/12). Both terms are ≥ 0 for X̃t² ≤ 12, so **M_SS ≤ μ₀ always**.

How far below depends on stop mixing:
- **Small mixing with tan β = 1:** M_SS = μ₀.
- **Maximal mixing (X̃t² = 6):** Δλ = 0.0084, and with β_λ(μ₀) = −1.8×10⁻³ that drags M_SS down to **0.01 μ₀**, equivalent to 1.5 GeV in M_t.

**Consequences:**
- Pass 12932's "0.5σ agreement" with F-theory's M_SS ~ 5×10¹⁰ is really the inequality μ₀ ≥ M_SS, i.e. M_t ≤ 172.59 at any mixing. The combined M_t sits 0.5σ above that, so the inequality holds at 0.5σ. It is not a sharp match.
- This is also consistent with Pass 12920: a SUSY scale above μ₀ needs X̃t² ≳ 12.

## 5. Prescription Bayes factor, made self-consistent (corrects Pass 12932 §2)

McDonough–Ferreira ([2512.05108](https://arxiv.org/html/2512.05108v2), Tables 1–3) show the DESI-driven n_s shift exists only in ΛCDM:
- CMB-SPA alone: 0.9693 ± 0.0029.
- CMB-SPA + DESI: 0.9737 ± 0.0025.
- With w₀w_a (Planck + DESI): 0.9638 ± 0.0038. The shift disappears.

So **dark energy and n_s are entangled.** Pass 12932 multiplied them as independent factors. Here each dark-energy hypothesis carries its own n_s:
- I = ½ΛCDM + ½CPL;
- II = bounded Higgs-dilaton, which behaves as ΛCDM;
- the threshold factor is as before.

| n_s data | BF(I : II) |
|---|---|
| CMB-SPA + DESI | **41** |
| CMB-SPA alone | **2.9** |

These differ from Pass 12932's 26 and 1.1 because of the paper's updated n_s values and the consistent treatment. The conclusion is unchanged: **the prescription question (whether conjecture C can exist) rides on the ΛCDM-only DESI n_s shift.**

## Net

Intermediate-scale SUSY with tan β = 1 derives λ(μ₀) = 0 as an upper bound, M_SS ≤ μ₀, sharp only for small stop mixing. Its costs:
- no natural route to f_a ≈ μ₀;
- proton decay forbids its 2012 F-theory unification scale unless gauge-mediated decay is suppressed;
- Higgsino dark matter is 1.1σ off.

**The one open lead is U(1)′ breaking by soft terms at M_SS (a sketch).** If it can be built, it ties the axion scale to μ₀ and predicts m_a ≈ 52–171 μeV.
