# Pass 12939 — A's own isocurvature bound rescues the string corner; a calibration correction to the 2026 Higgsino paper; parallel-track review

Claude track. Script `analysis/toe_pass12939_round.py`. Data `data/toe_pass12939_round.json`. Test `tests/test_toe_pass12939.py`.

## 0. Parallel commits (other track, Dec 12)

- **8cd4b0e27:** all 36 bounded tetraquadric split-bundle candidates have vanishing cubic 16·16·10 Yukawas, proved by an ambient-cohomology argument. Masses need deformation away from the split locus or nonperturbative terms.
- **05dc64b55:** an exact one-loop "no stable real fixed point" theorem for their eight-invariant scalar comparator (Rychkov–Stergiou bound, [1810.10541](https://arxiv.org/abs/1810.10541)); a ninth-order cyclic deformation; Regge curvature; gauge fixing.
- Their note records our Pass 12934 U(1)′ comparator as preserved.
- **No overlap with the quartic-zero programme, and no reply to our requests.**
- One link worth noting: vanishing perturbative Yukawas plus instanton-generated ones give exponentially hierarchical masses. That is a natural cross-track direction, not pursued here.

## 1. The volume modulus under A's isocurvature bound (items 1–2 of Pass 12938)

**The bound.** A's pre-inflation axion requires H_I ≲ 0.9×10⁷ GeV·(f_a/10¹¹)^0.408 (order of magnitude), i.e. **H_I ≲ 3.5–7.8×10⁶ GeV** across A's f_a band.

**Sequestered LVS at M_SS = μ₀.** There m_V ≈ μ₀ = 3.3×10¹⁰ ≫ H_I, so the modulus is displaced only by δ ≈ (H_I/m_V)² M_P ≈ 10⁻⁸ M_P.
- Its energy fraction when it decays (T_d ≈ 1.7×10⁵ GeV) is 3×10⁻⁸ – 7×10⁻⁷.
- So **ΔN_eff ~ 10⁻⁷ – 10⁻⁶**. There is no dark-radiation problem and no dilution of earlier relics.
- The 10–12 Higgs-doublet requirement of Pass 12938 is therefore moot, and the bino and leptogenesis windows of Passes 12935–12936 survive.

**Unsequestered.** There m_V ≈ 4×10⁶ ~ H_I, so δ ~ M_P and ΔN_eff ≈ 1.8. That case still fails.

**Result:** A's own isocurvature constraint picks the sequestered corner, the same corner that proton decay (Pass 12937) and FI = 0 / GS quality (Pass 12938) pick.

**Prior art:** [Cicoli–Hebecker–Jaeckel–Wittner, JHEP 09 (2022) 198](https://cris.unibo.it/retrieve/7e9049e2-737e-4783-b795-e1555aeedc4e/JHEP09%282022%29198.pdf) argued that isocurvature forces low-scale inflation in LVS, with fast Higgs decay solving the dark-radiation problem. For moduli lighter than H, see adiabatic suppression ([Ho–Takahashi–Yin 1901.01240](https://arxiv.org/pdf/1901.01240v2)). **New here:** the m_V ≫ H_I regime at M_SS = μ₀, with numbers.

**Assumptions:**
- an O(1) coefficient in the Hubble-induced shift;
- a low-scale inflaton (for example Kähler-moduli inflation, as in CHJW);
- no thermal or other displacement.

## 2. Higgs-doublet count

Moot under §1 for the sequestered corner. If the modulus did dominate, 10–12 shift-symmetric doublets would be needed. That is unusual in D-brane quivers, which typically give 1–6 Higgs pairs, but no census was done.

## 3. Affleck–Dine along L H_u

n_B/s ≈ 10⁻¹⁰ (m_ν1/10⁻⁹ eV)⁻¹ (T_R/10⁶ GeV) ([Fujii–Hamaguchi–Yanagida, hep-ph/0102187](https://arxiv.org/abs/hep-ph/0102187), order of magnitude). It needs **m_ν1 ≈ 1×10⁻⁹ / 10⁻⁷ / 10⁻⁶ eV for T_R = 10⁶ / 10⁸ / 10⁹ GeV.**
- An essentially massless lightest neutrino is consistent with A's normal-ordering preference (Pass 12902), and predicts **Σm_ν ≈ 0.059 eV**, the NO minimum.
- With §1 removing the dilution, thermal leptogenesis (Pass 12936's window) is also available. Affleck–Dine is an option, not a requirement.

## 4. B′'s analogue cost: its radion

B′'s radion (m ≥ 5 meV, Pass 12915) is far lighter than any inflationary H. Misalignment overcloses unless its displacement is **≤ 1×10¹² GeV ≈ 5×10⁻⁷ M_P**.
- That needs tuned initial conditions, or adiabatic suppression with long, low-scale inflation (Ho–Takahashi–Yin).
- **This is B′'s counterpart of A's moduli question, and it is harsher:** B′'s modulus is light, while A's is heavy.
- It is not charged in the ledger, because it is prior-dependent and B′'s dark-dimension cosmology literature may address it. Flagged for a fair comparison.

## 5. μ₀ calibration against the NNLO literature fit

> **Label corrected in Pass 12940.** Buttazzo et al. Eq. (67) fits **Λ_V**, the barrier height, not Λ_I. The paper states Λ_λ ≈ 2Λ_V for the MS-bar zero. Our μ₀ = 2.2–2.4 Λ_V at the reference point therefore agrees with their NNLO running. Their stability condition also reproduces our M_t,crit = 171.0. The linearisation finding below is unchanged., and a correction to 2609.28740

We compare with the fit log₁₀Λ_I = 9.5 + 0.7(M_h − 125.15) − 1.0(M_t − 173.34) + 0.3(α_s − 0.1184)/0.0007 ([Buttazzo et al. 1307.3536](https://arxiv.org/abs/1307.3536)).

| M_t, α_s | our log₁₀ μ₀ | fit log₁₀ Λ_I | difference |
|---|---|---|---|
| 173.34, 0.1184 (fit reference) | 9.89 | 9.53 | +0.35 |
| 172.71, 0.1180 | 10.52 | 9.99 | +0.53 |
| 172.52, 0.1180 | 10.81 | 10.18 | +0.63 |

**Reading:**
- **At the fit's reference point our μ₀ (where the MS-bar λ crosses zero) is 2.2 Λ_I.** That matches the "λ = 0 at ≈ 2Λ_I" relation Unwin uses ([2609.28740](https://arxiv.org/html/2609.28740)), so our running is consistent with NNLO there.
- **Away from the reference the linear fit fails:** our local slope is −1.46 dex/GeV against the fit's −1.0, because log μ₀ diverges as M_t → 171.
- **Consequence for Unwin's paper:** at his M_t = 172.52 the superpartner scale is ~10^10.8 GeV, not 10^10.5 ± 0.7.
- So his Higgsino dark matter, which needs m̃ ≳ 7.8×10¹⁰, requires **M_t ≲ 172.47 (Pass 12932), not his "M_t ≃ 172.1".** That is a factor-2 relief of his tension, from the linearisation alone.

## Net

The quartic-zero string corner is now self-consistent end to end:
- **The corner:** sequestered LVS (proton decay); FI = 0 with α_A⁻¹ ≈ 150–220 (GS axion quality); low-scale inflation H ≲ 10⁷ GeV (A's isocurvature). The low-scale inflation also removes the moduli and dark-radiation problems.
- **The physics in it:** axion dark matter at 85–513 μeV (GS route), and bino or thermal-leptogenesis windows intact.

**Falsifiers:**
- no primordial tensors (r ~ 10⁻¹⁸);
- ΔN_eff ≈ 0;
- an axion in A's band;
- Σm_ν ≈ 0.06 eV, if Affleck–Dine is the baryogenesis route.
