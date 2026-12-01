# Pass 12771 (Claude track): Gauss-law tori, where the deconfined window opens in K/J, the d-tensor portal is not new, a Ramsey protocol for the 12J gap, and a corrected pion verdict

- **Scripts:** `analysis/explore_pass12771_{gauss,kj,trotter,round}.py` → `data/explore_pass12771_{gauss,kj,trotter,round}.json`.
- **Tests:** `tests/test_toe_pass12771.py`.

## 1. Gauss-law-projected Z3 gauge theory: the 9 sectors and their h^(cut) splitting
- **Method.** Pass 12770's 243-fold manifold came from static charges, so here the Hilbert space is restricted to gauge-invariant states:
  - Use tree gauge, with E − V + 1 free links.
  - An electric shift on a tree link becomes a simultaneous shift of the non-tree links across the cut that link separates.
  - Each level is resolved within an electric centre-symmetry sector, labelled by the eigenvalues of Z₁ and Z₂. Each Z shifts all links crossing a non-contractible dual cycle. Without this projection, Lanczos silently drops copies of exactly degenerate levels.
- **2×2 torus (3⁹ states).**
  - **Degeneracy:** exactly 9 levels at h → 0, with a gap of 6K to the first flux pair. Both cuts cross 4 links.
  - **Pattern:** the sectors split 1 + 6 + 2 (at h/K = 0.1, by 0, 1.25×10⁻⁴ and 1.87×10⁻⁴).
  - **Scaling:** the local exponent d ln δ / d ln h is 4.17 → 4.28 → 4.50 for h/K from 0.1 to 0.3, so δ ∝ h⁴ (fourth order across a 4-link cut).
  - **Above the window:** by h/K = 0.7 the sector splitting (1.49K) equals the first excitation. The window has closed.
- **2×3 torus (3¹³ = 1.6M states; one point, about 65 min per sector sweep).** The Z₁ cut crosses 6 links and the Z₂ cut crosses 4. At h/K = 0.1:
  - the Z₁ sector splits by **9.3×10⁻⁷**;
  - the Z₂, Z₁Z₂ and Z₁Z₂² sectors split by **9.4×10⁻⁵**;
  - their ratio is **0.0099 against h² = 0.010**.
  - Each electric sector splits as **h^(length of its shortest cut)**. That is the finite-size signature of deconfined Z₃ topological order.
- **What remains:** this is the clean test that the unitary-gauge "9 levels" was trying to be. The dynamical-matter version (J ≠ 0) has no Gauss constraint left to project, so there the 12J lifting of Pass 12770 is the whole story.

## 2. Where the deconfined window opens as K/J is tuned (2×2 torus, unitary gauge)
| K/J | 3 | 49/12 (SM) | 8 | 16 | 32 | 64 | 128 | 256 | 1036 (Golay) |
|---|---|---|---|---|---|---|---|---|---|
| χ_F per link, peak | 0.61 | 0.87 | 1.83 | 2.36 | 3.23 | 4.85 | 4.41 | 6.23 | 4.56 |
| h/K at peak | 0.99 | 0.99 | 0.72 | 0.72 | 0.53 | 0.53 | 0.53 | 0.38 | 0.28 |
| small-h gap 12J / K | 4.00 | 2.94 | 1.50 | 0.75 | 0.375 | 0.19 | 0.094 | 0.047 | 0.012 |

- **Crossover:** the χ_F peak passes 2 at about K/J ≈ 10–16. That is where a Golay-like sharp crossover replaces the smooth Higgs crossover, and its position moves from h/K ≈ 1 down to ≈ 0.3.
- **Grid resolution:** the coarse 17-point grid caps the large-r peaks (Golay reached 8.3 on the 22-point grid of Pass 12770). The non-monotone values at 128 and 1036 are a grid effect.
- **Which codes give which K/J.** K/J(1, n, n) = 3(n² + 2)/(2n + 1) ≈ 3n/2. The cheapest syndrome patterns are (1, 5, 6) for K/J ≥ 8, (1, 11, 11) for ≥ 16, (1, 20, 24) for ≥ 32 and (1, 40, 47) for ≥ 64.
- **Verdict:** a weight-3 logical needs one leg with a single syndrome bit and two legs each in about (2/3)·K/J checks. A small SO(10)-spinor code (s ≤ 4) cannot get there. Deconfinement needs highly unbalanced, high-degree checks: LDPC-like codes with one weakly checked site.

## 3. The E6 d-tensor portal is not an independent coupling
- **Definition:** I_d = Φ̄ᵃΦ_b Ψ̄ᶜᵈΨ_ed d_acg dᵇᵉᵍ.
- **The 27³ singlet:** it has 45 monomials, one per weight triple summing to zero, and all have unit magnitude. So the W33 track's signs do not enter |d|² sums.
- **Test:** on all 243 multiplicity-one weight states of 351′ (with H a fixed weight of the 10), the vectors (1, ⟨w_H, μ⟩, I_x, I_d) have rank **3**.
- **Result:** **I_d = 1/3 − ½·O₇₈ + I_x exactly**, with residual 10⁻⁷ from 6-decimal weight keys. Rescaling the U(1) axis by ½ or 2 raises the rank to 4, which checks the E6 normalisation.
- **Why:** 27⊗27̄ = 1 + 78 + 650, so there are exactly three portal quartics, and the Pass 12770 band |2λ₇₈ + λ_x/4| ≤ 0.04 is the complete constraint.
- **On the (3,2,1/6) classes:** I_d = 3/4 on the −5/6 copies and 0 on the +7/6 copy.

## 4. A Ramsey protocol for the 12J gap (12 link qutrits, exact statevector)
- **Protocol.** There are 12 flat 4-link configurations. |0⟩ and one of them, |f⟩, are both product states, so (|0⟩ + |f⟩)/√2 needs one single-qutrit gate and 3 two-qutrit gates. Then:
  - evolve with second-order Trotter steps (32 two-qutrit gates per step);
  - read the phase of ⟨0|ψ⟩⟨ψ|f⟩;
  - compare with exact `expm_multiply` evolution.

| vertices | h/K | exact slope (12J) | largest dt with < 5 % error | 2-qutrit gates | contrast at ε₂ = 1.3×10⁻² | at 10⁻³ |
|---|---|---|---|---|---|---|
| SM code | 0.1 | 2.933 (2.939) | 0.4 (0.1 % error) | **102** | 0.26 | **0.90** |
| SM code | 0.3 | 2.896 | 0.4 (1.1 %) | 102 | 0.26 | 0.90 |
| Golay | 0.1 | 0.01158 (0.01159) | 1.6 (1.0 %) | 5414 | 10⁻³¹ | 0.004 |
| Golay | 0.3 | 0.01256 | 0.2 (2.4 %) | 43270 | 0 | 0 |

- **Verdict:** the SM-code gap can be measured with about 100 entangling gates: marginal on today's qutrit ions (light-shift gate 98.7 %), comfortable at 99.9 %.
- **Golay's small gap is the obstacle:** it needs T ≈ π/12J ≈ 270/K of evolution. Resolving a deconfined plateau needs 10³–10⁴× more gates than the Higgs-phase gap.
- **The tradeoff:** the very regime where topological order exists is the one a noisy device can't reach.

## 5. Correction: the flipped-code Wilson ratio against R_π and the Fierz term
- **The error in Pass 12770:** it used |ε_P| < 2.8×10⁻⁴. That is the *wrong-flavour* (incoherent) bound. O_lequ and O_ledq contain the left-handed neutrino and interfere with the SM, so R_π/R_π^SM = (1 − (B₀/m_e) ε_P)² with B₀/m_e = 3.6×10³.
- **Corrected bound:** with R_exp = 1.2327(23)×10⁻⁴ and R_SM = 1.2352(1)×10⁻⁴, R_π/R_π^SM = 0.9980(19). That gives **ε_P^ee ∈ [−1.5×10⁻⁷, 7.1×10⁻⁷]** at 90 % (plus a fine-tuned mirror shell at 5.55×10⁻⁴).
- **Implied scalar:** the flipped ratio ε_S = 7ε_P then gives |ε_S| ≤ 5×10⁻⁶. The superallowed Fierz bound is −1.0×10⁻³ < g_S ε_S < 3.2×10⁻³.
- **Verdict:** **the pion dominates by about 600×**, with reach Λ/√c₀ ≈ 290 TeV against 12 TeV. The 7× pseudoscalar suppression of the flipped toy does not rescue β decay as the leading probe.
- **O_LNLe:** it is purely leptonic, so muon decay (Michel parameters) is its probe, not pions.

## Cross-track
- **Coordination request:** the Gauss-law sector method (centre operators in tree gauge) is the projection to compare against the W33 track's Krylov sector projection (0e5496a17).
- **Since Pass 12770:** the other track has added E6 vortex and monopole work (d000b7220, 28efd8127), the FCC soft-graviton and Ward-identity series, and a cubic-induced fundamental projector (03d84c122).

Sources:
- Bhattacharya et al. 1110.6448 (Eq. 26–28: R_π formula, B₀/m_e = 3.6×10³, ε_P^ee and wrong-flavour bounds; Eq. 20: g_S ε_S from b₀⁺)
- PIENU 2015 (R_exp); Cirigliano–Rosell 0707.3439 (R_SM)
- Hrmo et al. 2206.04104 (light-shift qudit gate, d = 3 fidelity 98.7 %)
- Yb⁺ qudit processor 2402.03121
- Pass 12770 (12J lifting, 243-fold manifold)
