# Pass 12749 (Claude track): late coupling, falsifier curve, μ0, four quantum-gravity tests, and qudit tinkering

Scripts:
- `analysis/explore_pass12749_joint.py`, `_round.py`, `_floor.py`, `_floorfit.py`, `_holo.py`, `_qudit.py` → `data/explore_pass12749_*.json`;
- tests: `tests/test_toe_pass12749.py` (8 pass).

## 1–2. Making B′'s crossing stronger
- **Initial field velocity:** catastrophic. Any |φ'_i| ≥ 0.5 at z ≈ 2000 costs Δχ² > 2000, because the kinetic energy acts as early dark energy.
- **Late switch-on coupling,** β(a) = β·S(a), with a logistic switch-on at z_t (joint likelihood with lensing, 4000 steps):
  - best χ² = 1397.07, at (f, β, λ, z_t) = (0.84, 0.37, 1.31, 4.0);
  - lensing cost 0.006, against 3.1 for the always-on B′;
  - Δχ² vs ΛCDM = −7.6 with 4 extra parameters (ΔAIC −0.4), against w₀w_a's −8.8 with 2.
- **Caveats:** z_t sits at the prior edge, and the chain is not converged (τ ≈ 235–300, R̂ 1.15–1.28).
- **Verdict:** a late-acting coupling removes the lensing penalty, so the mechanism can be made lensing-safe. It still doesn't beat w₀w_a per parameter.

## 3. Falsifier curve (80 MC samples per mass: M_t ± 0.26, α_s ± 0.0009, threshold ± 10%)

| M_VL | median y′_floor | 95% |
|---|---|---|
| 1.74 TeV | 0.420 ± 0.004 | 0.341–0.465 |
| 3.0 TeV | 0.386 ± 0.005 | 0.308–0.438 |
| 4.5 TeV | 0.365 ± 0.006 | 0.277–0.430 |
| 6.5 TeV | 0.349 ± 0.008 | 0.215–0.427 |

- **Fits:**
  - median y′ = 0.447 − 0.054 ln(M/TeV), which equals 0.35 at 6.1 TeV;
  - lower 2.5% edge 0.401 − 0.092 ln(M/TeV);
  - upper edge 0.477 − 0.029 ln(M/TeV).

## 4. What sets μ0
- **SM inputs set it:** the SM quartic zero is 2.48×10¹⁰ GeV. M_t ± 0.26 moves it to 1.1–6.0×10¹⁰; M_t ± 1 GeV to 1.8×10⁹–1.9×10¹²; α_s ± 0.0009 to 0.95–7.7×10¹⁰.
- **Numerology:** 10 of 1354 simple monomials M_Pl^a Λ^{b/4} v^c fall inside the 1σ band, and all of them have absurd exponents. Nothing explains μ0, and the dark dimension doesn't set it.

## Quantum gravity
- **QG1, asymptotic safety vs μ0 criticality.**
  - Our floor turns out to be a *tangency*: λ touches 0 with β_λ = 0 at μ0, a multiple-point/criticality condition.
  - The Shaposhnikov–Wetterich condition λ(M_Pl) = 0 needs y′_AS = 0.464 (1.74 TeV), 0.442 (3 TeV) or 0.431 (4 TeV). That is 0.05–0.06 above the central floor, with λ dipping to −0.006 in between (metastable) and β_λ(M_Pl) ≈ +9×10⁻⁴.
  - At today's M_t precision y′_AS sits at the top of the floor band. With FCC-ee M_t (±0.04 GeV) and y′ measured to ±0.02, it would **discriminate the two UV boundary conditions**.
- **QG2, trits in black holes.**
  - Method: Leaver continued fraction (n-th inversion, Nollert remainder, Schwarzschild s = 2, l = 2). It reproduces n = 0 = 0.747343 − 0.177925i.
  - High overtones: Re ω/(T_H ln 3) = 1.43, 1.31, 1.22, 1.15 at n = 160, 320, 640, 1280. Extrapolating a + b/√n gives **a = 0.08767**, against ln 3/(4π) = 0.08742 (+0.28%).
  - A bug in the lower continued fraction (γ/T instead of γ·T) was found and fixed during the pass.
  - Result: the "trit" area quantum 4 ln 3 l_P² is a robust GR fact.
- **QG3, bits vs trits in LQG.** The ln 3 value implies γ = 0.1236. State counting gives 0.2375 (DL/Meissner) or 0.2741 (ABCK), and j = 1/2 alone gives 0.1274. Black-hole microstates counted in LQG are bit-like (j = 1/2-dominated), so the QNM trit does not fix γ.
- **QG4, the smallest holographic perfect tensor is ternary.**
  - AME(4,3) = Σ|i, j, i+j, i+2j⟩/3 is maximally entangled across every 2|2 cut (2 log₂3 bits) and is unitary for every pairing.
  - The best 4-qubit state found reaches a minimum 2|2 entropy of only 1.785 of the required 2 bits; AME(4,2) is known not to exist.
  - In a two-level tree of AME(4,3) tensors with 12 boundary qutrits, contiguous-interval entropies come out as exactly 1, 2, 1, 2, 3, 2 × log₂3. That is Ryu–Takayanagi min-cut counting with trit bonds.
  - **This is the one place where ternary is genuinely special:** the most economical holographic tiling block is a 4-leg qutrit tensor.

## 5. Qudits, tinkered with
- **(A) Hashing thresholds rise with d:** depolarizing code-capacity thresholds are 0.189 (d = 2), 0.255 (3), 0.290 (4), 0.311 (5) and 0.338 (7).
- **(B) "Radix economy" in oscillators.**
  - With an outer code, GKP rates rise monotonically with d toward the capacity log₂(1/(eσ²)), so there is no optimum.
  - **Uncoded, at 1% logical error**, the largest usable d is 2 at 8 dB, **3 at 10 dB**, 6 at 12 dB, 10 at 14 dB and 25 at 18 dB.
  - At about 10 dB, the current experimental frontier, the qutrit is exactly the largest single-mode memory. That fits Brock et al. (Nature 2025) choosing qutrits and ququarts, with gains of 1.82 and 1.87.
  - Ternary is again optimal only in a noise window: the quantum analogue of the classical SNR window.
- **(C) RT with trits:** see QG4.
- **Literature:** qudit GKP beyond break-even (Brock et al. 2025, 2409.15065); low-overhead qutrit magic-state distillation (2403.06228). No 2025–26 qutrit surface-code threshold experiment was found.

Sources: Shaposhnikov–Wetterich 0912.0208; Nollert/Motl (gr-qc/0212096, hep-th/0301173), hep-th/0308168, gr-qc/0309112; Higuchi–Sudbery (AME(4,2) nonexistence); Brock et al. Nature 641 612 (2025); 2403.06228; 2507.15955; Bjerrum et al. PRA 2025; Renault et al. 2511.14737.
