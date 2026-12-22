# The F1 model, end to end (status as of Pass 13091)

This file collects, in one place, the heterotic construction the Claude track has assembled in Passes 13044–13084. Each line is tagged:
- **[derived]**: computed and checked, with a control where possible;
- **[chosen]**: a choice among allowed options;
- **[open]**: not done.

> **Pass 13091: this is not one consistent model.** (a) The de Sitter vacua of section 4 used curvature and flux coefficients that geometry does not allow; the chosen point t = 63.35 is withdrawn. (b) On F1 the visible gauge coupling diverges unless S is very large, and the hidden condensate is then far too weak to break supersymmetry at μ0. (c) Section 4 was computed on K3 × T² with hidden F4, while the best five-brane solution here has hidden E7 on F1. (d) The smooth threefold is simply connected, so no Wilson line can break E6, and no other breaking is built. Sections 1–3 stand as separate geometric results. **A better starting point already exists:** `papers/toe_core/toe_core.pdf` (Passes 12882–12900) has three families on the Tian–Yau manifold with a free ℤ₃, Wilson-line breaking and no five-branes (Pass 13092).

It is not a theory of everything. It is a single candidate vacuum with its known gaps listed.

## 1. Geometry

| item | content | status | pass |
|---|---|---|---|
| Calabi–Yau threefold | elliptic over the Hirzebruch surface F1, (h11, h21) = (3, 243) | [chosen] | 13080 |
| hexagonal fibres | j = 0 locus (f = 0); the 120° rotation acts on every fibre | [chosen] | 13080 |
| global family translations | the rotation-fixed 3-torsion points become sections exactly on the Z3-torsion locus y² + a1xy + a3y = x³ (with a1 = 0 for j = 0) | [derived] | 13080–81 |
| torsion threefold | SU(3)/Z3 over a3 = 0 (genus 25, 25 adjoints, no fundamentals); (h11, h21) = (5, 101) both from the anomaly and from 51 + 50 moduli; χ = −192 | [derived] | 13081, 13083 |

## 2. Visible sector

| item | content | status | pass |
|---|---|---|---|
| bundle | SU(3) spectral cover; commutant E6 | [derived] | 13080–82 |
| three families | η = 7S + 9E (λ = 3/2, matter curve S) or 6S + 10E (λ = 1/2, matter curve a fibre E); N = λ D·(D + 3c1) = 3 | [derived] (parity corrected in 13082) | 13082 |
| matter curve | a smooth P1; families = H⁰(O(2)), the spin-1 representation, charges (0, 1, 2) | [derived] | 13081–82 |
| U(1)′ charges | 7 × (+1) + 2 × (−2) forced by the U(2) form; 13060's flux construction survives with f2 = −3 (27 chiral 10s, six same-sign Δ pairs) | [derived] (in the K3 × T² frame) | 13078 |
| heavy family | any symmetric Higgs profile gives rank 1 | [derived] | 13081 |
| light families | P1 charges with O(1) coefficients make the measured step ratio 0.973 typical (68% band 0.71–1.33); real spin-2 vev excluded (sum rule); complex spin-2 or spin 0 + 2 fits | natural, not predicted | 13082–84 |
| family symmetry | G162 / modular data of SU(3)₁ (R = S T^∓2), the Z3 torus-code qutrit | [derived] | 13066–71 |

## 3. Hidden sector

| item | content | status | pass |
|---|---|---|---|
| bundle | SU(2) spectral cover through the short-root SU(2) of G2 (index 3); commutant F4 × SU(2); 12 completions on F1 | [derived] | 13082 |
| excluded routes | principal SU(2) (index 28); SO(4) ⊂ G2 (needs at least 16S + 28E of room) | [derived] | 13081, 13084 |
| Fibonacci | F4 at level 1 survives in every hidden remnant: E8₁ ⊃ G2₁ × F4₁, E7₁ ⊃ F4₁ × SU(2)₃, E6₁ ⊃ F4₁ × Potts | [derived] | 13083 |
| five-branes | unavoidable in single-bundle FMW constructions on F1 and on all of F0, F2, dP2–dP8: base class about 5S + 6E and 73–112 fibre branes, giving about 100 U(1)s and about 300 moduli | [derived] (cost) / [open] (stabilisation) | 13082–85 |
| dark radiation | ~100 brane U(1)s: ΔN_eff ≈ 5.4 if ever thermal (excluded); a decaying modulus must branch into them at under 5–10% of its rate into the SM | [derived] constraint | 13085 |
| brane U(1) couplings | fibre-wrapping M5 U(1)s have gauge kinetic function set by the fibre τ, frozen at e^{iπ/3} (α ≈ 0.58), so S and T do not couple at tree level; loop branching ~4×10⁻³ is below the bound | [derived] (estimate) | 13086 |
| brane moduli | the genus-24 base brane carries 49 deformation + 24 Jacobian + 1 interval moduli; only the interval position feels the condensate | [derived] count / [open] stabilisation | 13088 |
| five-brane absorption | 20 hidden spectral covers absorb all fibre five-branes (small-instanton transitions); the best leaves one base brane on 4S + 11E, genus 24, so 24 U(1)s instead of ~100 (hidden SU(2) leaving E7, which still contains Fibonacci) | [derived] | 13087 |
| monad hidden bundles | positive monads (one C entry, small degrees) reach c2·J0 ≤ 65 at index 1 (94–100 needed) and match nothing at index 3 | [derived] no-go in scanned range | 13086 |

## 4. Vacuum

| item | content | status | pass |
|---|---|---|---|
| shape modulus | frozen by the Z6 action at τ = e^{iπ/3} | [derived] | 13075 |
| **[withdrawn 13091]** dilaton and size | no perturbative de Sitter (exact null-space criterion); F4 gaugino condensate + one-loop + curvature + flux gives de Sitter with the axion stable (18 natural-sign points) | [derived] (two-modulus model) | 13076–77 |
| **[withdrawn 13091]** spectrum | moduli 2–10 × m3/2; V = 0.2–8 m3/2² M_P² | [derived] | 13078 |
| **[withdrawn 13091]** vacuum choice | of the 18 natural points, three have m3/2 near μ0; only t = 63.35 (m3/2 = 2.2×10¹⁰ GeV) makes Im T a high-quality QCD axion (quality needs t > 28.3): f = 4.3×10¹⁵ GeV, m_a = 1.3×10⁻⁹ eV, dark-matter abundance needs θ_i ≈ 7×10⁻³ | [chosen] by quality + μ0 | 13087 |
| **[withdrawn 13091]** Im T axion | exactly flat perturbatively; worldsheet instantons give m ~ e^{-πt}: heavy for t ≲ 26, ultralight (10^-23.6 eV) at t ≈ 35, frozen (dark-energy-like) for t ≳ 60 | [derived] estimate (A_ws = 1) | 13085–86 |
| cosmological constant | needs about 10¹⁰¹ vacua; F1's 488 flux integers give that at Σn² ≤ 65 (the best base tested) | landscape selection, not explanation | 13079–83 |
| **[withdrawn 13091]** SUSY scale and Higgs | m3/2 near μ0 at 3 of 18 points; tan β in [0.84, 1.19] (Higgs Parity); stop mixing below 1.25 M_S | [derived] window | 13078–80 |

## 5. Predictions and tests

| quantity | statement | pass |
|---|---|---|
| δ_CP (leptons) | 0° or 180°; Hyper-K excludes the model if the measured value differs from 180° by more than about 35° | 13070 |
| axion-like particle | g_aγ = 12α/(2πf) ≈ 1.7–6.6 × 10⁻¹¹ GeV⁻¹ (BabyIAXO) | 13064 |
| fit | p = 0.45; look-elsewhere about 7% (weak evidence from existing data) | 13069 |
| **[withdrawn 13091]** QCD axion (Im T at t = 63.35) | m_a = 1.33 neV (321 kHz), inside DMRadio-GUT's 0.4–120 neV range; g_aγγ ≈ 2–5 × 10⁻¹⁹ GeV⁻¹ | 13088 |
| global gauge group | all SM pieces of the E6 27 and 78 are ℤ₆-neutral, so Γ = ℤ₆: minimal monopole = 1 Dirac unit | [derived] | 13090 |
| **[withdrawn 13091]** inflation class | H from the F4 scale needs a plateau potential: n_s ≈ 0.96 (fits Planck, ~4σ below ACT DR6 combined) | [derived] class / [open] potential | 13089–90 |
| **[withdrawn 13091]** tensor ratio | axion dark matter with θ_i ≈ 7×10⁻³ and isocurvature β < 0.038 needs H_inf < 9×10⁸ GeV, so r < 1.3×10⁻¹¹; a LiteBIRD/CMB-S4 detection would exclude this scenario | 13088 |
| photonic | single-photon Fibonacci/Jones register and OAM modular-group test (proposal) | 13079–82 |
| family × Fibonacci | Potts ≅ Fib (G2₁) ⊠ ℤ₃ (E6₁ family data), a known MTC identity; its modular group (order 1440 projectively) fits one photon's 6 modes | 13086 |

## 6. Open items, in priority order

1. Five-brane moduli and their 100 or so U(1)s: stabilisation, or a hidden bundle that removes them. These U(1)s are now also a dark-radiation constraint (13085).
1a. The Im T axion: its mass from worldsheet instantons, and its role (dark matter, dark energy or QCD axion).
2. The visible bundle on the resolved torsion threefold. The cover meets the type-IV points 75–78 times.
3. Predicting the light-family coefficients.
4. Dynamical gravity and the photon/graviton speed relation.
5. The cosmological constant beyond landscape selection.

## 7. Corrections made while building it (for the audit trail)

- 13061: line-bundle instanton number was off by a factor 2 (fixed in 13076).
- 13074: G2 index formula wrong (fixed in 13075).
- 13075: Fibonacci versus (9,0) exclusion reversed (13076).
- 13080–81: FMW parity condition mis-stated (fixed in 13082).
- 13082: path-basis entanglement gave the wrong central charge (fixed by the energy method in 13083).
- 13083: spin-2 sum-rule exclusion was too broad (13084).
