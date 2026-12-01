# Pass 12770 (Claude track): vertex-code phases on small lattices, the index-exchange E6 invariant, flipped-code Wilson ratios vs pion decay, an equaliser-aware chiplet, wedge bottlenecks, and a universal K/J spectrum

- **Scripts:** `analysis/explore_pass12770_round.py`, `analysis/explore_pass12770_torus.py`, `analysis/explore_pass12770_tinker.py` → `data/explore_pass12770_{round,torus,tinker}.json`.
- **Tests:** `tests/test_toe_pass12770.py`.

## 1. Finite-size behaviour of the vertex-code gauge-Higgs model
- **Ladders** (5, 9, 13 links): the fidelity-susceptibility peak per link stays about 1 for SM-code vertices (K/J = 49/12; size exponent −0.06), an extensive but smooth crossover. For Golay vertices (K/J = 1036) it is 85 → 45 → 31 at h/K ≈ 0.04 (exponent −1.06, total about constant). Ladders are quasi-one-dimensional, so neither shows a 2D transition. The 2×2 torus peaks at 1.0 (SM, h/K = 0.82) against 8.3 (Golay, h/K = 0.25).
- **Correction:** the seam-twist "gap" was exactly zero for both codes. That is because a seam phase is a pure gauge transformation on this lattice (each plaquette crosses the seam with net sign zero), so it carries no information.
- **Topological test (lowest 10 torus levels).** A "9 holonomy sectors" count is ill-posed in unitary gauge. With J = 0, matter sits at static charges, so the flat manifold has 3^(V−1)·9 = **243** states: 27 charge sectors × 9 holonomies. That is why the spread/gap ratio is meaningless here; a cleaner version needs a Gauss-law projection.
  - **Pure gauge (J = 0):** these 243 states split as **h⁴/K³**, with fitted exponents 4.04, 4.10 and 4.25 for h/K from 0.02 to 0.2. That is tunnelling across the minimal 4-link nontrivial cocycle of the 2×2 triangular torus. On larger tori it should become h^L, which is the finite-size deconfined signature.
  - **Both codes:** the matter coupling lifts the manifold *linearly*. E1 − E0 = **12J exactly** (to 3×10⁻⁵): the cheapest excitation is a 4-link flat sector costing 3J per link.
    - Golay: 12J = 0.0116 K, a plateau that survives to h/K ≈ 0.2. The gap then closes and reopens at 1.48 K by h/K = 0.8 (confined), consistent with the χ_F peak at 0.25.
    - SM code: 12J = 2.94 K. The ground state is unique with a gap of 2.9 K for all h/K ≤ 0.4. It is in the Higgs phase throughout, with no topological window at all.
- **Verdict:** SM-code vertices (K/J = 49/12) leave no room for a deconfined regime on this lattice. Golay-like vertices (K/J ≈ 10³) open a window of width about h/K ≲ 0.2. **The gauge–matter ratio fixed by spinor geometry (§6) therefore puts SM-type codes in the Higgs phase.**

## 2. The index-exchange E6 invariant
- **Definition:** I_x = Φ̄ⁱΦ_jΨ̄ʲᵏΨ_ik, an SU(27) invariant carrying 650-channel together with 1- and 78-channel pieces. It is computed for H in the 10 of the 27 and the (3,2,1/6) states of 351′. These are not 27̄ weights, so no subtraction is needed.
- **Result:** I_x = **0** on the −5/6 class (two copies) and **1/4** on the +7/6 class (one copy). So it splits the copies.
- **One-σ region:** λ₁ − (5/6)λ₇₈ ∈ [0, 0.04] and λ₁ + (7/6)λ₇₈ + λ_x/4 ∈ [0, 0.04]. Together these give **|2λ₇₈ + λ_x/4| ≤ 0.04**.
- **Correction to Pass 12769:** its |λ₇₈| ≤ 0.02 holds only if λ_x = 0. The d-tensor (cubic-invariant) quartics remain to be added; the W33 track has now stored the signed E6 cubic.

## 3. Flipped-code Wilson ratios vs pion decay
- **Ratios:** third-order virtual coefficients in the flipped embedding (h.c. included) give C_ledq : C_lequ : C_LNLe = **6 : 8 : 8/3**.
- **Low-energy reading:** in standard SMEFT→LEFT matching, ε_P ∝ C_lequ(1) − C_ledq = 2 and ε_S ∝ C_lequ(1) + C_ledq = 14. The chirally enhanced pseudoscalar is suppressed 7× relative to the scalar.
- **Corrected in Pass 12771** (the 2.8×10⁻⁴ figure is the wrong-flavour bound; with interference ε_P^ee ≲ 7×10⁻⁷ and the pion dominates). **Original implication:** the pion bound (|ε_P| < 2.8×10⁻⁴) and the β-decay scalar bound (|ε_S| of order 10⁻³) bite at comparable scales. The toy lands near the corner where the pion constraint is weakened, but it is not exactly cancelled.
- **Caveat:** this is a basis-dependent toy, colour-summed and flavour-blind.

## 4. Equaliser-aware chiplet (1-tap DFE, error propagation as a two-state Markov chain, interleaving, RS(15,15−2t))
- **Model:** p₀ is the error probability after a correct decision, p₁ after an error.

| channel | target | cheapest (10 fJ tap) | cheapest (83 fJ tap) |
|---|---|---|---|
| clean D2D | 10⁻¹² | PAM3 + RS t = 1 **without** DFE, 7.8 fJ/bit (Pass 12769) | same |
| clean D2D | 10⁻¹⁵ | PAM3 + RS t = 1 without DFE, 7.8 fJ/bit | same |
| moderate | 10⁻¹² / 10⁻¹⁵ | **NRZ + DFE + RS t = 1, 22.9 fJ/bit** (p₀ 2.4e-9, p₁ 3.7e-2) | 107 fJ/bit |
| harsh | both | none (p₀ ≥ 9e-4) | none |

- **Error propagation:** DFE error propagation (p₁/p₀ up to 10⁷) is harmless once nibbles are interleaved across codewords.
- **Verdict:** at these targets, the tap energy decides the cost, not the line code.

## 5. Wedge bottlenecks vs tile perfectness
- **Essential legs:** across 8 random stabilizer networks, about half of the essential legs of minimal reconstruction intervals are interior bottlenecks, not endpoints.
- **Correlation:** their Spearman correlation with the perfectness of their own boundary tile scatters around zero (−0.27 to +0.28). Only one network shows bottlenecks on poor tiles (0.21 against 0.48).
- **Verdict:** bottlenecks are set by deeper tiles, not by the boundary tile that holds the leg.

## 6. Tinkering: the K/J spectrum is universal
- **Every prime:** for the sign-bit SM code with weights c = −w_k, the weighted triorthogonality sums vanish over the integers, for every twist k. So the same checks give a distance-3 code for every prime p, matching Prakash–Ramya's [[15,1,3]]_p family.
- **Census:** weight-3 phase logicals number 25(p − 1). Their K/J values are always **27/8 : 49/12 : 169/32 in proportion 9 : 12 : 4**, for p = 3, 5, 7 and all five twist directions.
- **Bound:** the other track's bound K/J ≥ 3 is never reached (minimum 27/8), because no weight-3 logical support has equal syndrome weights.
- **Verdict:** the gauge–matter balance of SM-code vertices is fixed by SO(10) spinor geometry alone.
- **Hardware sketch:** the 2×2-torus model is 12 link qutrits, with 8 three-qutrit diagonal plaquette gates, 12 single-qutrit phases and 12 shift rotations per Trotter step. That is within reach of trapped-ion qutrit processors (Quantinuum's 24-qutrit Z₃ toric code, 2025). A Z₃ gauge theory with dynamical matter on qudits has not been run yet.

## Cross-track
- **Independent confirmation:** the W33 track (commit d32431cdc) recomputed the SM-code vertex ratios: 27/8 (9 supports), 49/12 (12), 169/32 (4). It also proved K/J ≥ 3.
- **New since:** an E6 signed cubic, U(1) quantum links, Regge incidence dynamics, a Potts block RG and Krylov sector projection.

Sources:
- Prakash & Ramya 2610.21879 (and its code repository)
- Quantinuum Z₃ toric code, Nat. Commun. 2025; trapped-ion qudit lattice QED, Nat. Phys. 2025
- González-Alonso, Naviliat-Cuncic & Severijns 1803.08732 (ε_S, ε_P); pion-decay review 0810.4918
- Fradkin–Shenker via cond-mat/0411163
- Faist et al. 1902.07714
- Shahramian & Chan Carusone JSSC 2015
- Other-track commits d32431cdc, 81ec9e3d6, fb6e78b83, 0e5496a17, e947c914a
