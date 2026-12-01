# Pass 12764 (Claude track): operator reading is robust in count but not in B/L; no proton-decay-type logical errors; a generation-coupled [[45,3,3]]₃ code; link bit-error rates; the essay published as a doc

- **Script:** `analysis/explore_pass12764_round.py` → `data/explore_pass12764_round.json`.
- **Tests:** `tests/test_toe_pass12764.py` (4 pass).
- **Doc:** "Where ternary structure genuinely matters", https://claude.ai/artifact/6mwPFiU9qR5Z66QQt4jV9x (private until shared).

## 1. Convention robustness of the four-fermion reading
- **Conventions tested:** both weighted-triorthogonal coefficient patterns, crossed with both readings of the pattern values (1 = ψ or 1 = ψ†).
- **Count:** **14 of 50 minimal (weight-3) logical errors are gauge-neutral in all four conventions**, i.e. 7 of the 25 supports.
- **B/L assignment:**
  - coefficient pattern #0: all 14 conserve B and L;
  - pattern #1 (which flips the νᶜ sign): the same 7 supports read as **ΔL = ±2, ΔB = 0** operators, i.e. Majorana-type lepton-number violation.
- **Verdict:** the gauge-invariant structure is robust, but whether those operators conserve lepton number is a convention choice tied to the logical's sign.

## 2. No proton-decay-type logical errors at low weight
- **Search:** logical errors of weight 4 (110) and weight 5 (954) were checked with signed charges in all four conventions.
- **Result:** **none is gauge-neutral**, so no gauge-invariant five- or six-fermion operator, and in particular no baryon-number-violating one, appears as a logical error up to weight 5.
- **Reading:** all gauge-invariant low-weight logical errors sit at weight 3, and they are B-conserving.

## 3. A generation-coupled code
- **Construction:** 45 qutrits (three generations without νᶜ), weighted coefficients tiled per generation, and three logical rows (one per generation).

| stabilizer rows | triorthogonality violations | smallest logical weight |
|---|---|---|
| universal s₁…s₄ only (4) | 0 / 81 | **2** |
| **universal + family-weighted s_a·f (8)** | **0 / 283** | **3** |
| block-diagonal direct sum (12) | 0 / 677 | 3 |

- **Verdict:** adding family-weighted rows (the Z₃ family charge f = 0, 1, 2 times the sign bits) gives a **triorthogonal [[45,3,3]]₃ code that couples the generations**. It needs 8 stabilizer rows against 12 for the direct sum, so the family symmetry buys distance 3 with fewer checks.

## 4. Link bit-error rates (1-tap ISI, swing [0, 1], 2×10⁵ symbols)

| α, σ | plain-slicer SER: NRZ / PAM3 / no-jump | ideal-DFE SER: NRZ / PAM3 / no-jump |
|---|---|---|
| 0.2, 0.05 | 0 / 3.6e-2 / 7.8e-4 | 0 / 5e-5 / 7e-5 |
| 0.3, 0.03 | 0 / **2.1e-1** / **3.1e-4** | 0 / 0 / 0 |
| 0.3, 0.05 | 2.5e-5 / 2.0e-1 / 1.3e-2 | 0 / 4e-4 / 5e-4 |
| 0.3, 0.09 | 6.5e-3 / 2.2e-1 / 7.9e-2 | 3e-5 / 4.4e-2 / 4.9e-2 |

- **Without equalisation:** the no-jump code turns an unusable PAM3 link into a working one, cutting SER by up to about 700×.
- **With an ideal DFE:** the ISI is removed and the two PAM3 variants are equivalent; no-jump keeps only its energy saving.
- **Verdict:** no-jump coding replaces equalisation hardware in simple, energy-limited links.

## 5. Essay published
- **Doc:** the essay now lives at the URL above, with four sections: where ternary does not win, where it does, the pattern, and sources.
- **Sharing:** it is private until shared from its Share menu.
