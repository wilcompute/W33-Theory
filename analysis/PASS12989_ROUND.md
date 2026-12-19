# Pass 12989 — Three shared points on the flux-3 sphere are excluded even when they may lie anywhere

Claude track. Script: `analysis/toe_pass12989_triangle.py`. Data: `data/toe_pass12989_triangle.json`. Test: `tests/test_toe_pass12989.py`.

**Idea.** If left and right families come from 6D fermions of opposite chirality with equal flux, parity reflects ordinary space only, not the sphere. The points are then free and the mass matrices complex Hermitian. Three angles remain for |V_us|, |V_cb|, |V_ub| and the CP phase. The phase of three spin-1 modes equals the **area of the triangle** (checked to 10⁻⁹). The price: this version loses the null-vector protection against a universal mass (Pass 12987).

**Result.** Inputs |V_us| = 0.225, |V_cb| = 0.0435, |V_ub| = 0.0039, six mass ratios at central values.
- **No solution** in 128 starts (16 sign choices × 8).
- Control: the same solver recovers 10 of 10 known configurations.
- Closest approach: with |V_us| and |V_cb| within 5%, **|V_ub| ≥ 0.0061** (16 configurations), again near angles 37° and 93°. There |V_td| = 0.003 against 0.009, and the CP phase is small.

**So the failure of Pass 12988 is not caused by the mirror circle.** It belongs to three points shared by up and down quarks with universal couplings. Numerical search; input errors were not propagated, but they are far below the factor 1.6 needed.

**Not done in this pass:** four points, separate up and down points, ~10% non-universality, an origin for the partners, the light Higgs. Four points or separate points have at least as many free angles as mixings, so they fit without predicting.

**Standing:** the theorems of Passes 12984 (family group in O(3)) and 12985 (universal coupling, vanishing leading θ̄), which do not use the sphere. Not a theory of everything.
