# Pass 12976 — The colour-centre orbifold: one ternary twist gives split families, the left-right group and the Higgs Parity doublets, and the proton conflict of Pass 12975 is resolved

> **Corrected by Pass 12977:** the flavour failure in §5 holds only in the seesaw limit; with exact light states P = 0.021 against 0.19. The W(3,3) link called "only a resemblance" in §3 now has an explicit map: the splitting twist is the A₈ twist.

Claude track. Scripts: `analysis/toe_pass12976_{colour_centre_orbifold,e8_family,threshold,flavour_ledger}.py`. Data: `data/toe_pass12976_*.json`. Test: `tests/test_toe_pass12976.py`.

**Status in one line:** this is a consistent-looking skeleton for the non-gravitational part, not a theory of everything. Flavour, gravity, the hierarchy and the cosmological constant are not explained.

## 1. The construction (exact, from weights)

6D SO(10) on T²/ℤ₃. The gauge twists at the three fixed points are (1, P, P²), where **P = exp 2πi(B−L) is the centre of SU(3)_colour**.

1. **Gauge group.** The centraliser of P is SU(3)×SU(2)_L×SU(2)_R×U(1)_{B−L}: 15 A_μ zero modes and no A₅,₆ zero modes.
2. **Uniqueness.** SO(10) has six classes of order-3 inner twist (census in the data file). **Only the colour centre both keeps the SM group and separates every lepton from every quark.** ℤ₂ twists cannot: Q travels with L.
3. **Split families.** A bulk 16 has a zero mode of one kind only: {Q}, {Q^c} or {L, L^c}, chosen by its ℤ₃ phases. There are no mirrors or exotics. One family needs three 16s.
4. **Higgs.** A bulk scalar 16 in the lepton class has zero modes **H_L(1,2,1) + H_R(1,1,2) and no colour triplet**. This is exactly the Higgs Parity content.
5. **Left-right symmetry.** D-parity sends P → P⁻¹, and a rotation by π swaps fixed points 1 and 2. The product is a symmetry of the orbifold, exchanging 16_Q ↔ 16_{Q^c}. So λ(v′) = 0 at tree level survives.
6. **Local anomalies.** 3221 gauge anomalies cancel at *each* fixed point if and only if the three 16s of a family have the same 6D chirality (2 of 8 choices). The left-right symmetry independently requires this for Q and Q^c.
7. **Bulk box anomaly.** tr₁₆F⁴ = −tr₁₀F⁴ + ¾(trF²)², so nine 16s never cancel alone. One 10 per net 16 does. 16 + 10 + 1 is the 27 of E₆, which has no quartic Casimir.

**Why the proton survives:** Q and L are in different 16s, so tree-level X-boson exchange between zero modes is absent *even for κ = 0*. Cutoff operators (16_Q)³16_L remain allowed unless κ ≠ 0. With κ = ±1/3 they are forbidden too. A bonus: L and L^c share a 16, so their charges are opposite, which forces 2b ∈ ℤ. That is exactly the Majorana condition of Pass 12975.

**The κ = ±1/3 versus SO(10) conflict is therefore resolved by an explicit model.** What it costs is b–τ unification: quark and lepton masses are now unrelated.

**Not checked:** reducible (Green–Schwarz) and gravitational anomalies, 6D global anomalies, boundary operators, radius stabilisation. The gauged-κ anomalies at fixed points 1 and 2 are fractional (for example q·SU(2)_L² = 5/3 and 4/3) and only their sum is the integer 3, so they need local Green–Schwarz terms.

## 2. E₈: one adjoint is one split family (exact)

Scanning all 6561 order-3 twists X that commute with the E₆×SU(3)_F twist:

- For X = (colour centre) × diag(1, ω, ω²)_F, a single 248 has exactly 27 chiral zero modes: **one trinification family, with Q, Q^c and L on three different SU(3)_F weights**. The gauge group is SU(3)³×U(1)².
- **The only cubic coupling among them is Q·Q^c·L** (27 root triples, none of another type). This reinterprets the parallel track's split xyz cubic: as a *family* matrix it forces m₃ = m₁ + m₂, but here its three slots are Q, Q^c and the lepton/Higgs of *one* family.
- **3B is a Cartan generator of SU(3)_F** on these modes, so baryon number is gauged inside E₈. Its charges on the 248 are 0, ±1, ±2.

Scope: this is 4D group theory for zero modes. Three families would need three E₈ factors (or another source), and the 6D gaugino theory has its own anomaly conditions, not checked.

## 3. Where κ = 1/3 can come from

- **A vev from one 248** has |B| ≤ 2/3, so it breaks B completely: κ = 0.
- **Green–Schwarz:** a gauged U(1)_B whose SU(2)_L² anomaly N_g is cancelled by an axion becomes massive, and instantons violate B only in units of N_g. The remnant is ℤ_{N_g}, so **κ = 1/N_g, and three families give baryon triality without choosing a charge-3 field**. The condition is that no other instanton carries a smaller charge, which is not shown.
- **The W(3,3) link is partial.** Pass 11862 identified the central translation with colour triality and proposed an orbifold condition "gauge phase × character phase = 1". Section 1 is an explicit realisation of such a condition. But the family phase that splits the 16s acts trivially on zero modes (it is inverse colour triality), so **it is not the κ = 1/3 symmetry**, and no map from the E₈ A8 anomaly to baryon triality was found. The "three copies" match of Pass 12975 remains a resemblance.

## 4. The quartic threshold, computed

Using eqs. 51, 54, 59 and 62 of Hall–Harigaya ([arXiv:1905.12722](https://arxiv.org/abs/1905.12722)) in place of Pass 12975's "±3y_t⁴/8π²".

**Correction to Pass 12975:** the gauge couplings must be matched at m_W′ = g v′/√2 ≈ 0.4 v′, not at v′. That lowers the tree-level prediction from 172.70 to **172.44** GeV, and the threshold then raises it.

| top's heavy partner | r = x_Q/y_t | M_t (GeV) | pull vs 172.60 ± 0.27 |
|---|---|---|---|
| 54, r fixed by b/τ (published) | 1.5 | **172.45** | −0.3 |
| 45, r fixed by b/τ (published) | 1.01 | **172.86** | +0.5 |
| 45, r free (κ ≠ 0: no b/τ condition) | 1–1.5 | 172.1–172.9 | within 1 |

- Error: α_s ±0.35, GUT thresholds ±0.11 (unit shifts in 2π/α, all directions), SM matching ±0.15 (estimate). **Total ±0.40 GeV**, down from ±0.60. α_s now dominates.
- v′ = 8.8·10¹⁰ GeV, M_U = 3.0·10¹⁶ GeV.
- **Upper limit:** no case scanned exceeds 172.90 (±0.40).
- The two published cases differ by 0.41 GeV. FCC-ee plus a better α_s would separate them.
- In the orbifold the non-universal running above 1/R is slowed to 23/33 (gauge) and 2/3 (Higgs). **M_t moves by less than 0.01 GeV** for ΛR ≤ 8, and 1/R can be as low as 7·10¹⁵ GeV.

**Perturbativity separates the cases.** Complete SO(10) multiplets must supply the heavy fermions. With κ ≠ 0 they are Dirac and the quark and lepton sets are separate, so they cost about twice as much running. With couplings x = 1: all-54 hits a Landau pole below M_U, (45, 45, 54) is marginal (α_U ≈ 1.3), all-45 gives α_U = 0.09. **So κ = ±1/3 favours the top partner in a 45.** One loop; it depends on x ≲ 1.6.

## 5. Flavour under parity: bad news

Parity forces hermitian Y = x M⁻¹ x†. Same seven observables and windows as the earlier nulls:

| model | P |
|---|---|
| textbook Froggatt–Nielsen (control) | 0.19 |
| parity, hierarchical heavy masses, anarchic x | < 10⁻⁴ |
| parity, family charges | 0.0003 |
| parity, family charges + heavy masses | 0.0004 |

With Q and Q^c sharing one charge, V_cb ~ √(m_s/m_b) ~ √(m_c/m_t), which the data do not satisfy together. **Higgs Parity does not explain flavour generically, and is about 400 times worse than the null.** Scope: O(1) coefficients with no texture zeros or aligned x. The m₃ = m₁ + m₂ obstruction does not apply here, but that alone does not help.

## 6. Dark matter, leptogenesis, strong CP, and a separate evidence row

From Dunsky–Hall–Harigaya ([arXiv:2007.12711](https://arxiv.org/abs/2007.12711)), partly read through summaries:

- **Dark matter:** the lightest right-handed neutrino N₁ by freeze-in. Our v′ needs T_RH ~ (0.9–4.6)·10⁸ GeV for M₁ = 150–10 keV. **Its stability is not natural:** Yukawas must be ≲ 10⁻¹³.
- **Leptogenesis** works for v_R > 10⁹ GeV in the freeze-in case.
- **Strong CP:** θ = 0 at tree level from parity. Residual two-loop size is model dependent, between 10⁻¹¹ and 10⁻⁶ in the literature. The parity argument was not re-derived in the orbifold.
- **Prediction:** the lightest neutrino is essentially massless, because N₁ contributes only ~10⁻¹³ eV. So Σm_ν is at its minimum, 0.059 eV for normal ordering.

| factor | value |
|---|---|
| M_t predicted by unification (W = 15 GeV) | 7.6–12.5 |
| dark matter, T_RH log-uniform | 0.012 |
| trials | 1/8 |
| leptogenesis density (taken over from A) | 1.08 |
| **evidence** | **0.013–0.021** |

For comparison A is 0.029–0.042 and B′ 0.001–0.045. **Higgs Parity is competitive but not ahead.** The row is not merged into the ledger; A : B′ = 1.53 is unchanged. As for A and B′, strong CP and naturalness are tracked outside the number. The flavour failure and N₁ tuning are also not charged.

## 7. Days 3–4 of parallel work

The physics sections of the 14–15 December notes were read; the quantum-computing sections were only skimmed by heading. Used here: the E₈-adjoint hypercharge obstruction (14 Dec, H₂₄₃ holonomy), which is why Section 2 checks content from weights; and the split xyz cubic. Their split-bundle cubic of rank ≤ 2 is another case of three *families* on one cubic.

## 8. Prior art

- T²/ℤ₃ orbifold family unification: Goto–Kawamura–Miura [arXiv:1307.2631](https://arxiv.org/abs/1307.2631); E₈ with a ℤ₃ twist: [hep-ph/0202178](https://arxiv.org/abs/hep-ph/0202178).
- Quarks and leptons from different bulk fields with gauged B and Green–Schwarz cancellation: Kawamura–Kojima–Yamashita, SU(9) on T²/ℤ₄, [arXiv:2608.24050](https://arxiv.org/abs/2608.24050). Its quarks come from the **84** and leptons from the 36.
- No proton decay from gauge exchange: [arXiv:1606.02303](https://arxiv.org/abs/1606.02303).
- New as far as these searches show: the colour-centre twist (1, P, P²), its uniqueness among order-3 twists, the Higgs Parity doublets from the same twist, and the one-E₈-one-split-family statement. The search was short, so treat novelty as provisional.
