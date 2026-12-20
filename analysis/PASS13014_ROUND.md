# Pass 13014 — The factor 3 returns without a lepton parameter, and neutrinos raise the parity scale

Claude track. Scripts `analysis/toe_pass13014_*.py`, data `data/toe_pass13014_*.json`, test `tests/test_toe_pass13014.py`.

## 1. Leptons from the quark matrices

Pass 13013 showed that the lepton matrix in SO(10) must be real and symmetric. Its arrow term was taken as v vᵀ, with three free numbers for three masses. Here the symmetric product of the same arrow is used, (|eps|A)_ij = |eps_ijk| A_k:

    M_u = S + i r A     M_D = r (S + mu_d + i[A]x)     M_Delta = r k (3 S + |eps|A)

and the tau is mostly its heavy partner ("direct third generation", [2506.20708](https://arxiv.org/abs/2506.20708)), so y = C/sqrt(1 + (C/x)²) with one coupling x_d for down quarks and leptons.

| | χ² (10 numbers for 13) | one number freed |
|---|---|---|
| v′ = 9·10¹⁰, L = 3·10¹⁶ | **2.4** (sign −) / 3.2 (sign +) | factor 3 → **3.007 ± 0.025**; strength 1 → 0.998 ± 0.008; blind mass 0 → 0.0001 ± 0.0003 |
| v′ = 10¹² | 3.1 / 3.7 | 3.002 ± 0.025 |
| c = 2.5 / 3.5 instead of 3 | 354 / 401 | |

- The three freed numbers are **one** test, not three: m_mu/m_e. The textbook rule 9 m_s/m_d is 15% off; this form is 4% off with quark numbers alone and fits after they move by 0.7 sigma at most.
- **Chance:** 3% if only c = 3 is considered, 13% for any of 10 simple factors, 33% if the strength may also be a simple factor. The symmetric and the imaginary form predict nearly the same ratio. So this is a compact description, **not strong evidence**.
- **Group theory.** The symmetric product is forbidden in SO(3) and allowed in S₄, A₄ and similar groups. S₄ is the quotient found in the parallel track's wall group. But the factor 3, the equal strength and the absence of the same term in M_D each need a relation between singlet and 54 couplings that is not explained.
- k = 0.85 instead of 1 remains: a 15% difference between the lepton and quark partner masses at L.

## 2. The arrow in the up sector is harmless

The direct tau fixes x_d = 0.009 at L. Then r ≈ 10⁻⁴, and **an equally strong B − L arrow in the up sector changes χ² by only 0.1**. This removes the weakest point of Pass 13013. No abelian symmetry could have forbidden it: S couples to both bilinears 10·10 and 45·45, so they carry the same charge, and then the arrow is allowed in both. The price: r, the ratio of the S couplings, is a small number that is put in.

The down and lepton partners are then light: heaviest 10¹² to 10¹³ GeV, lightest near x v′ ≈ 10⁹ GeV.

## 3. Neutrinos raise the parity scale

Complete 45s contain T_L, T_R and S. With one 45 mass matrix: **m_nu = (2/5) y v²/v′** per family, y the up-type Yukawa coupling (recomputed here, agrees with 2506.20708, eq. 3.18).

| v′ | second family, before mixing |
|---|---|
| 9·10¹⁰ GeV | **242 meV**, limit about 50 |
| 3·10¹¹ | 71 |
| 10¹² | 21 |

- At v′ = 9·10¹⁰ a 54 contribution would have to cancel it to 8%; that happens for 11 to 20% of the 54 to singlet ratios scanned. Running of the neutrino mass is not included (about 25%), nor the missing QCD factor, which lowers the numbers by up to about 1.7.
- Natural range: v′ ≈ 2·10¹¹ to 2·10¹², M_t ≈ 172.1 to 172.7 GeV. Compatible with 172.60 ± 0.27.

**Neutrino angles:** in the minimal form M_nu = k E (U_eᵀ C_u U_e) E is fixed completely. It **fails** (theta_12 and theta_13 near zero, χ² above 1000) for this lepton matrix, for v vᵀ, and for 24 random directions. With v vᵀ, sin² theta_23 = 0.49 and a mass ratio of 0.144 (observed 0.173) came out with one adjusted number, but the electron decouples. So T, S and U need different mass matrices (54 contributions), and then the angles are not predicted.

**Double beta decay** with real mixing: m_ee is 1.5 or 3.7 meV for a massless lightest neutrino, and one of four values in general. Below planned experiments.

## 4. Stress test of the quark core

- **Control:** 800 random mixing matrices, 4 numbers for 6 observables: 1 below χ² 5 (at 1.6), 2 below 10. Data: 1.5 to 1.9. So the chance is about **1 in 800** for this form, about 1% allowing for the eight variants tried in Pass 13007. Many other textures were tried before (Passes 13005, 13006); that is not included.
- **Each quantity predicted from the rest** (joint fit):

| | predicted | measured | difference |
|---|---|---|---|
| \|V_us\| | 0.2240 ± 0.0012 | 0.2252 ± 0.0007 | 0.8σ |
| \|V_cb\| at v′ | 0.0506 ± 0.0045 | 0.0461 ± 0.0005 | 1.0σ |
| \|V_ub\| at v′ | 0.00376 ± 0.00036 | 0.00414 ± 0.00007 | 1.0σ |
| gamma | 63.8° ± 0.3° | 65.3° ± 1.4° (average used) | 1.0σ |

All four pull by one sigma or less. The sensitive ones are gamma and |V_us|.

## 5. Status

Ten numbers for 13 quark and charged-lepton observables with x_u fixed, in a form SO(10) allows. Open: why 3 and 1, why k = 0.85, the neutrino angles, and the baryon asymmetry.
