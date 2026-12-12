# Pass 12904: the hybrid's heavy-sector Yukawa couplings matter at two loops (90% of shifts under 0.30 for couplings ≤ 1, up to 8 at couplings ~3), so its unification odds are 51–53% for perturbative couplings; the proton-lifetime formula used since Pass 12717 was ≥ 6× too short, pushing every hybrid channel to ≥ 6×10³⁵ yr; Dimopoulos–Wilczek splitting is closed for every abelian symmetry tried; the "3+2" E₆ vacuum is the hypercharge direction, and its 27 pairs give δ from −1.1 to +0.9

Claude track. Follows Pass 12903. **Not a theory of everything.**
- Scripts:
  - `analysis/toe_pass12904_hybrid.py` (≈2 min);
  - `analysis/toe_pass12904_zn.py` (≈5 s);
  - `analysis/toe_pass12904_e6_3plus2.py` (≈10 s).
- Certificates: `data/toe_pass12904_{hybrid,zn,e6_3plus2}.json`.
- Tests: `tests/test_toe_pass12904.py`, 5 tests passing, plus 12903's 5.

## Erratum (Passes 12717–12903): proton lifetimes were too short
**The old formula:** τ(e⁺π⁰) ≈ 1.6×10³⁴ yr (M_X/10¹⁶)⁴ (α_G⁻¹/25)² was introduced in Pass 12717 **without a source**.

**What replaces it:**
- **Review value:** the SUSY-GUT review [arXiv:2202.01404](https://arxiv.org/pdf/2202.01404) gives 1×10³⁵ yr (M_X/10¹⁶)⁴.
- **Direct lattice computation:** this uses
  - the continuum W₀ of [Yoo et al., arXiv:2111.01608](https://arxiv.org/abs/2111.01608) (Table 8, read verbatim);
  - their width formula (eq. 2);
  - C = g²/M_X² × flavour factor after Fierz;
  - A_L = 1.25 and A_S = 1.3–1.5.

  It gives 3.7–4.9×10³⁵ yr at M_X = 10¹⁶ GeV and α_G⁻¹ = 23.16, against 1.37×10³⁴ from the old formula.
- **Adopted correction:** ×6.25 (the review). It is the smaller and therefore conservative choice; the lattice estimate gives ×27–36.

**Consequences:**

| claim | before | after |
|---|---|---|
| SO(10) hybrid, shortest e⁺π⁰ among unifying vacua | 2.0×10³⁵ yr (12903) | **1.2×10³⁶ yr** |
| … n → e⁺π⁻ / ν̄π⁺ / ν̄K⁺ / K⁰e⁺ | 9.8×10³⁴ / 2.9×10³⁵ / 1.7×10³⁷ / 5.7×10³⁷ | **6.1×10³⁵ / 1.8×10³⁶ / 7.6×10³⁷ / 4.0×10³⁸** |
| SO(10) vacua excluded by Super-K (400-row sample, X′ included) | 2.5% | 1.8% (lattice: 1.0%) |
| E₆ 650 + 78 vacua below Super-K | "seven" (12902) | the certificate actually lists **8** (the eighth at 1.27×10³⁴); after the correction **7** (lattice: 5) |
| Hyper-K signal from the hybrid | none (marginal, ×2.5) | **none, by ≥ 8× in e⁺π⁰** |

The 12902 "seven" was a miscount of its own certificate. The corrected number happens to be seven again.

## (1) Heavy-sector Yukawa couplings at two loops
**Method:**
- **Formula:** Martin–Vaughn: dα_a⁻¹/d ln μ ⊃ +(1/2π)·C^Y_a/16π², with C^Y_a = Σ Y^{ijk}Y_{ijk}C_a(k)/d(G_a).
- **Couplings:** Y^{ijk} = ∂³W for W = m tr Σ² + μ tr S² + λ tr(Σ²S) + κ tr S³. The tensors are built once and checked against W itself.
- **Leading-log placement:** each mass-basis triple is active above the heaviest of its three states.
- **Goldstone modes:** these are bracketed by treating them either as light or as heavier than everything.

**Checks:**
- Summed over all triples, the Yukawa piece is SO(10)-universal to 6.5×10⁻¹⁶, as it must be.
- The coefficient reproduces the MSSM top term −4y_t² (checked by hand).
- Sample: the first 600 vacua of Pass 12902's scan.

| couplings max(\|λ\|, \|κ\|) | n | \|δ\| < 0.5, gauge two-loop only | + Yukawa (Goldstones light / heavy) | 90% of \|Yukawa shift\| below |
|---|---|---|---|---|
| ≤ 0.5 | 41 | 37% | 44% / 44% | 0.11 |
| ≤ 1.0 | 125 | 42% | **51% / 53%** | 0.30 |
| ≤ 1.5 | 211 | 45% | 57% / 59% | 0.64 |
| ≤ 3 (12902 prior) | 600 | 58% | **35% / 43%** | 2.45 |

**Reading:**
- **Couplings ≤ 1:** the Yukawa term is a modest correction, and it slightly *helps* unification (51–53%).
- **Couplings up to 3:** the "59%" of Pass 12902 leaned on large couplings, where the two-loop Yukawa term shifts δ by up to 8. That signals a sector at the edge of perturbation theory, not a reliable prediction.
- **Honest statement:** the pseudo-Goldstone hybrid unifies in about half of its **perturbative** vacua. Large-coupling vacua need a non-perturbative treatment.
- **Not included:** the H-sector couplings (unspecified by the model) and three-loop terms.

## (2) Lattice matrix elements per channel
**Inputs:**
- Continuum W₀ from Table 8 of 2111.01608, read verbatim (GeV²):
  - ⟨π⁺|(ud)_L d_R|p⟩ = −0.159;
  - ⟨K⁰|(us)_L u_R|p⟩ = 0.0854;
  - ⟨K⁺|(us)_L d_R|p⟩ = −0.0398;
  - ⟨K⁺|(ud)_L s_R|p⟩ = −0.109.
- π⁰ follows by isospin (their eq. 10).
- Operator coefficients as in Pass 12903 (Nath–Fileviez Pérez).

| τ(channel)/τ(e⁺π⁰) at M_X′/M_X = 1.1 | lattice | chiral Lagrangian (12903) |
|---|---|---|
| n → e⁺π⁻ | 0.50 | 0.50 |
| ν̄π⁺ | 1.10 | 1.10 |
| ν̄K⁺ | **77** | 109 |
| K⁰e⁺ | 276 | 248 |

- The pion channels are unchanged (isospin).
- The kaon mode is 30% faster on the lattice. It stays about 2 orders of magnitude below e⁺π⁰, so **ν̄K⁺ is not a hybrid channel at Hyper-K or DUNE.**

## (3) Doublet–triplet splitting in the 4D realisation: Dimopoulos–Wilczek is closed for abelian symmetries
**Prior art.** Pass 12719 proved that DW with Σ², 10′10′ and 10Σ10′ forces 2q₁₀ ≡ 0, and hence a GUT-scale μ, for every Z_N. It also found zero Z₁₀ assignments with a singlet-driven 10′ mass (10′X10′).

**Extended here:**
- **No R-symmetry:** the 45 + 54 superpotential admits **no Z_N^R with N > 2** (enumerated to N = 40). The R-symmetry escape is closed.
- **The 12719 theorem holds for q_Σ ∈ {0, N/2},** with no counterexample up to N = 40. For a continuous U(1), q_Σ = 0 forces 10·10′ to be allowed, which kills DW outright.
- **A condition 12719 did not impose:** forbidding 10·10′ requires q_Σ = N/2, i.e. Σ odd under a Z₂.

**The singlet escape, searched:**
- **Search space:** every single Z_N with N ≤ 40, and Z₂ × Z_N with N ≤ 30 (Σ odd under the Z₂). The H-sector driver power was left free (n ≤ 6).
- **Conditions:** 12719's (quality to dimension 11, BBN-safe Q + U decay, anomaly), plus 10·10′ forbidden and 1 TeV ≤ μ ≤ 10¹⁰ GeV.

| search | assignments passing everything | highest harmful dimension reached |
|---|---|---|
| single Z_N, N ≤ 40 | **0** | 8 (with X); **12** without X insertions (864 assignments ≥ 11, the control) |
| Z₂ × Z_N, N ≤ 30 | **0** | 10 |

- **The cause is measured:** the X-insertions X^e·H̄ΣᵏH always bring a Goldstone-quality-violating operator below dimension 11. Removing them restores quality.
- **So DW splitting is incompatible with Goldstone protection** for every abelian discrete symmetry tried. The 4D pseudo-Goldstone hybrid must get its doublet–triplet splitting elsewhere:
  - the orbifold window of Passes 12730–12731;
  - the light-5 + 5̄ variant of Pass 12721, which is disfavoured by Pass 12722.
- **Not covered:** non-abelian discrete groups and Z_M × Z_N with gcd > 1 other than Z₂ × Z_N.

## (4) The "3+2" E₆ vacuum: its 78 VEV is the hypercharge, and its 27 pairs
- **A = 6Y exactly on the 27** (computed): eigenvalues −4, −3, −2, 0, +1, +2, +3, +6 on (3,1)_{−2/3}, (1,2)_{−1/2}, (3,1)_{−1/3}, the two singlets, Q, (3,1)_{1/3}, (1,2)_{1/2} and e^c-type states.
- **The two 27 VEVs (x, y) are the two SM singlets.** These are the ν^c- and S-type states, at a = 0.
- **Pair masses:** with the minimal coupling x̄(M + hA)x, F = 0 fixes M = −h a₁₀ = 0. Each 27-pair component then gets mass h|6Y|, and **only SM singlets stay massless (no leftover light states).**
- **Combined δ:** vectors (Pass 12903) plus both 27 pairs, over ρ ∈ [10⁻², 10²] and h_x, h_y ∈ [0.03, 3]·g.
  - δ = −1.09 to +0.92 (median +0.36); |δ| < 0.5 on 24% of the grid.
  - The vectors' exact cancellation at ρ = 3 does not survive: there δ = +0.67 with h = g.
  - The 650 and the 78's own non-Goldstone states still need the other track's mediator superpotential.

## (5) A, ready for JUNO
| JUNO result | A/SM ordering factor K | A's evidence (W = 15 GeV) |
|---|---|---|
| inconclusive (today) | 0.84–0.92 (Pass 12903) | 0.025–0.039 |
| normal ordering at ≥ 3σ | **0.842** | 0.025–0.036 |
| inverted ordering at ≥ 3σ | **1.158** | 0.035–0.050, and m_ββ = 22–48 meV must then appear at LEGEND-1000/nEXO |

## Status (W = 15 GeV)
- **Evidence:** B′ 0.055; A 0.025–0.039; hybrid 0.0009–0.0034 (Pass 12903 ledger, unchanged here).
- **The hybrid's threshold factor:** for perturbative couplings, the Yukawa two-loop term *raises* survival back to 51–53%. That keeps F within the 0.21–0.57 range already used.
- **Hybrid proton decay:** unobservable in every channel at Hyper-K.

## Prior art
- **Two-loop β functions:** Martin–Vaughn [hep-ph/9311340](https://arxiv.org/abs/hep-ph/9311340).
- **Operator coefficients:** [hep-ph/0601023](https://arxiv.org/abs/hep-ph/0601023).
- **Matrix elements:** [2111.01608](https://arxiv.org/abs/2111.01608).
- **Normalisation:** [2202.01404](https://arxiv.org/pdf/2202.01404).
- **DW no-go:** Pass 12719, the theorem and the Z₁₀ singlet search, extended here.
- **The 3+2 vacuum:** the other track's (2026-12-01).
