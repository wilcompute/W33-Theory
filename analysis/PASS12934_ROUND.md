# Pass 12934 — A built model: gauged U(1)′ broken by soft terms at μ₀ gives an anomaly-free, quality-safe axion with m_a ≈ 40–610 μeV

Claude track. Scripts `analysis/toe_pass12934_u1prime_axion.py` and `analysis/toe_pass12934_extras.py`. Data `data/toe_pass12934_*.json`. Test `tests/test_toe_pass12934.py`.

**Status:** a constructed model with every check stated. It is a candidate upgrade of completion A, not a ledger change; the costs are listed below.

## 1. The model (builds Pass 12933's open lead)

**Content:**
- MSSM with SUSY at M_SS = μ₀ and tan β = 1. That derives λ(μ₀) = 0 (Passes 12932–12933).
- A gauged U(1)′ with φ₁ (charge +a, PQ +1), φ₂ (charge −b, PQ +1) and Z (charge b − a), with W = λZφ₁φ₂.
- b pairs of (5 + 5̄) coupled to φ₁ and a pairs coupled to φ₂. Complete SU(5) multiplets keep unification.
- **PQ is accidental.** a and b are coprime, so the lowest PQ-violating gauge invariant is φ₁^b φ₂^a, of degree a + b.

**Anomalies.** We used no extra singlets. Several cancellations are automatic:
- U(1)′²Y vanishes, because Tr Y over a 5 is zero.
- SU(3)²U′, SU(2)²U′ and Y²U′ need only N₁a = N₂b.
- The gravitational anomaly cancels exactly among φ₁, φ₂ and Z.

Only U(1)′³ remains. It is solved over integer charge splits by dynamic programming, and **every solution is re-verified against all six anomalies with exact fractions.**

**Quality:** V ~ m_soft·v^n/M_P^(n−3) < 10⁻¹⁰ χ_QCD needs n ≥ 10–12 for v/μ₀ = 0.1–10. So a + b ≥ 11, which forces **N_DW = a + b = 11–13**, with that many 5+5̄ pairs.

**Vacuum:** V = m₁²u + m₂²w + λ²uw + (g′²/2)(au − bw)². An interior minimum exists iff 0 < λ² < 2g′²ab, with v ~ m_soft/(g′q). This is Cvetič–Langacker-type breaking by soft terms, moved to M_SS.

**Perturbativity (decisive):**
- b′ = Σq² = 2000–11000, so a U(1)′ that stays perturbative up to M_P needs **g′ ≲ 0.02–0.05**.
- That raises v to 10¹¹–10¹² GeV.
- Of 90 configurations, 22 are both quality-safe and perturbative (U(1)′, and SU(3) with the extra pairs, up to M_P).

| N_DW | (a, b) | f_a (GeV) | m_a (μeV) | axion DM share, uniform θ | α₃⁻¹(M_P) |
|---|---|---|---|---|---|
| 11 | (1, 10) | 9.8×10⁹ | 578 | 0.03 | 7.2 |
| 12 | (1, 11), (5, 7) | 2.4–2.8×10¹⁰ | 203–233 | 0.07–0.09 | 4.4 |
| 13 | (3, 10), (4, 9), (5, 8), … | 5×10¹⁰ – 1.4×10¹¹ | 41–112 | 0.18–0.56 | 1.5 |

**Result:**
- The axion scale is tied to μ₀ up to the factor v/μ₀ ~ 3–40, which comes from 1/g′. That turns A's f_a ≈ μ₀ coincidence into a derived O(1–10) relation.
- The predicted range, **m_a ≈ 41–609 μeV**, overlaps A's band (64–658).
- **Fingerprint:** E/N = 8/3 from complete 5+5̄ pairs, so |g_aγγ| ≈ 0.39 × KSVZ, at the low end of A's assumed 0.4–1.7. N_DW = 11–13 requires PQ to be broken before inflation.

**Costs (why the ledger does not change yet):**
- 11–13 vectorlike 5+5̄ pairs with charges up to |q| ≈ 16. α₃ is near strong coupling at M_P when N_DW = 13.
- With a uniform initial angle, the axion supplies only 2–56% of the dark matter. The rest needs a larger angle or a second component.
- SUSY at μ₀ with a protected tan β = 1.
- Proton decay (§2).
- The prior volume of this construction has not been charged. That needs a statement of how many comparably simple models exist, which is not done.

## 2. Proton decay at the F-theory unification scale

1206.2655 claims hypercharge-flux suppression of dimension-6 decay at M_c ≈ 3×10¹⁴ GeV ([1206.2655](https://arxiv.org/pdf/1206.2655)). Hebecker–Unwin ([1405.2930](https://ar5iv.labs.arxiv.org/html/1405.2930)) find that the simplest scenarios cannot achieve the needed exponential suppression.

**So the 2012 unification scale is in tension with Super-K** (short by ≥ 3×10⁴, Pass 12933). The SUSY derivation of λ(μ₀) = 0 does not need F-theory unification. The model of §1 keeps standard MSSM-like unification, with α_GUT strengthened by the extra pairs.

## 3. Stop-mixing tolerance of M_SS = μ₀ (tan β = 1)

| X_t/M_SS | 0 | 0.3 | 0.5 | 1.0 | 1.5 | 2.0 |
|---|---|---|---|---|---|---|
| M_SS/μ₀ | 1.00 | 0.87 | 0.68 | 0.23 | 0.05 | 0.01 |

M_SS is pinned to μ₀ within 30% only if |X_t| ≲ 0.5 M_SS.

## 4. Robustness of the prescription Bayes factor across n_s data sets

Data from McDonough–Ferreira, [2512.05108](https://arxiv.org/html/2512.05108v2):

| data | n_s | BF(I : II) |
|---|---|---|
| Planck PR4 | 0.9638 ± 0.0040 | 0.3 |
| Planck PR4 + DESI | 0.9690 ± 0.0035 | 1.6 |
| CMB-SPA | 0.9693 ± 0.0029 | 2.9 |
| P-ACT | 0.9709 ± 0.0038 | 3.2 |
| Planck PR3 + DESI | 0.9713 ± 0.0033 | 6.5 |
| CMB-SPA + lensing + DESI | 0.9730 ± 0.0026 | 36 |
| CMB-SPA + DESI | 0.9737 ± 0.0025 | 41 |

**The verdict spans 0.3–41 depending on the data choice.** It is decisive only for the CMB-SPA+DESI ΛCDM combination. The prescription question remains open.
