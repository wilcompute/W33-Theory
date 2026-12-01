# Pass 12773 (Claude track): the matter charge gap is derived (weight-7 conjugate logical: Higgs side), a universal crossover g* = 2.34 J, holomorphic vs mixed-chirality invariants, copy-resolved portal bands, and a differential Ramsey test

- **Scripts:** `analysis/explore_pass12773_{round,phase,portal,diff}.py` → `data/explore_pass12773_*.json`.
- **Tests:** `tests/test_toe_pass12773.py`.

## 1. Deriving the matter on-site coupling of SM-code vertices
- **What generates it:** the on-site term −g_m(P_v + P_v†) shifts the matter charge, so it is the *conjugate* (shift-type) logical acting on one vertex code.
- **Weights:** in the SM code [[15,1,3]]₃ the conjugate logical has minimum weight **7** (20 representatives; weight spectrum 7:20, 9:50, 10:22, 11:60, 15:10). The hopping logical has weight 3.
- **Couplings:** g_m = 66.57·g⁷/Δ⁶, while J = C_J·g³/Δ² with C_J ∈ {1/4, 1/3, 1/2, 1}. So **g_m/J = (66.57/C_J)(g/Δ)⁴**.
- **Threshold:** the deconfined regime needs g_m ≳ g\* = 2.34J (§2), which means g/Δ ≥ 0.31 (C_J = 1/4), 0.33, 0.36 or 0.43 (C_J = 1). That is at or beyond where the perturbative expansion holds.
- **Verdict:** in the controlled regime, SM-code vertices are on the **Higgs side**. Pass 12770's verdict is derived, not an artefact of setting g = 0.
  - Distance 3 for hopping against distance 7 for the conjugate logical is the asymmetry that decides the phase. The same quantum-RM-like structure that makes the code triorthogonal (transversal T) also suppresses the charge gap.
  - A code with balanced logical weights would put g_m and J at the same order.

## 2. The crossover is g* = 2.34 J, independent of J and h
- **Setup:** 2×2 torus with dynamical matter; order parameter r = (E1 − E0)/12J, with g\* defined at r = ½.

| J | h/K | g\* | g\*/J |
|---|---|---|---|
| 0.05 | 0.1 | 0.117 | 2.33 |
| 0.1 | 0.1 | 0.236 | 2.36 |
| 12/49 | 0.1 | 0.575 | 2.35 |
| 12/49 | 0.3 | 0.565 | 2.31 |

- **Result:** constant to 1.5 % over a 5× range of J and insensitive to h. The ratio is close to 7/3, which may be a coincidence. This replaces the rough Pass 12772 estimate of 1.5J.
- **Not done:** the 2×3 torus with matter needs 3¹⁸ = 3.9×10⁸ states, so scaling with system size is untested.

## 3. Charge selection rule across all twists and both embeddings (correction to Pass 12772)
With full gauge neutrality (hypercharge, T₃, colour, conjugate fields allowed), the census is the same for every twist w1–w5, in both the standard (logical ν^c) and flipped (logical e^c) embeddings:

| K/J class | charged | gauge-neutral (× logical) |
|---|---|---|
| 27/8 | 6 | **3: L N Q̄ ū (O_QuNL), mixed chirality** |
| 49/12 | 12 | 0 |
| 169/32 | 0 | **4: L L e^c N, L Q d^c N, holomorphic** |

- **Pass 12772 overstated this:** the top class is exactly the **holomorphic** (superpotential-like) gauge invariants, and the **mixed-chirality** invariant sits in the *lowest* class.
- **The rule:** within this code family, chirality structure, not gauge neutrality alone, orders the gauge–matter ratio.

## 4. Copy-resolved portal running
- **Setup:** the 48 scalars are split by copy, 32 with κ_a and 16 with κ_b. Each κ runs separately, and β_λH gets (32κ_a² + 16κ_b²)/32π².
- **Sanity check:** equal κ_GUT = 0.02 reproduces the Pass 12769 floor shift exactly (0.00018).
- **Profile over κ_a:**

| Δ = 2λ₇₈ + λ_x/4 | −0.12 | −0.08 | −0.04 | 0 | +0.04 | +0.08 | +0.12 |
|---|---|---|---|---|---|---|---|
| min floor shift | 0.060 | 0.034 | 0.009 | 0.0004 | 0.009 | 0.033 | 0.059 |
| per-copy average (12772) | 0.060 | 0.031 | 0.009 | 0.0004 | 0.009 | 0.029 | 0.059 |

- **Bands:** **Δ ∈ [−0.055, 0.056] at 1σ** and **[−0.080, 0.083] at 2σ**. The per-copy average was within about 10 % and slightly too permissive at 2σ (it gave ±0.09).

## 5. Differential Ramsey
- **Setup:** start from (|0⟩ + Σᵢ|fᵢ⟩)/√13 over all 12 flat 4-link configurations, evolve exactly to T = π/12J′, and read the per-configuration slopes. Run at h/K = 0.1 and 0.3, with A = 1 and 16.
- **No-go:** the differential slopes vanish identically (spread 2×10⁻¹³ to 2×10⁻¹⁴, numerical zero) in every case. The 12 configurations are mapped into each other by lattice symmetries and static-charge gauge transformations, so no phase *difference* between them can carry information. The proposed observable is dead by symmetry.
- **What it reveals:** the symmetric superposition gives a mean slope/12J of 0.997 / 0.997 (h/K = 0.1) and **0.994** / 0.983 (h/K = 0.3) for A = 1 / 16. A single configuration gave **1.071** at h/K = 0.3 (Pass 12772).
  - So the "+7 % edge dressing" was a **beat between eigenstates of the 12-fold multiplet** (tunnelling splitting): a single |f⟩ overlaps several multiplet eigenstates, while the symmetric combination is close to one of them.
  - Correction to Pass 12772: amplification erased a beat, not a renormalised gap.
- **Better observable (next step):** a Ramsey experiment *between different symmetry components* of the 12-fold multiplet. Its splitting comes from tunnelling among same-cost configurations, so it should be J-independent at leading order and survive amplification.

## Sources
- Pass 12769 vertex-code construction (perturbative couplings); Pass 12768 RG system; Pass 12772 dynamical-matter model

> Corrected in Pass 12776: the g/Delta >~ 0.3-0.4 threshold for SM-code vertices is perturbative; exact single-vertex couplings give 0.2-0.4.
