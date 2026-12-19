# Pass 12988 — The minimal sphere model makes a sharp prediction for |V_ub| and misses; R-flux 3 is impossible in 6D gauged supergravity

Claude track. Script: `analysis/toe_pass12988_points.py`. Data: `data/toe_pass12988_points.json`. Test: `tests/test_toe_pass12988.py`.

## 1. A two-angle test of the quark sector (items 2 and 3)

With parity kept, the three mass points of Pass 12987 lie on a mirror circle. The six quark mass ratios and scales fix the six point masses. **Only two angles remain, and there are three mixing angles.** Fitting |V_us| = 0.225 and |V_cb| = 0.0435 predicts |V_ub|.

- Scan: all 16 relative sign choices of the point masses, 24 starts each; 12 distinct solutions.
- **Predicted |V_ub| = 0.0064 at the lowest, up to 0.030. Measured: about 0.0039.**
- In the best solution (points at 0°, 37° and 93°) |V_td| = 0.0036 against about 0.0086 measured.

**The minimal model fails**, by a factor 1.6 in |V_ub| and 2.4 in |V_td|. Mass ratios were held at central values and the search is numerical, not exhaustive. The broad probability fits of earlier passes allowed a factor 3 in each angle and so did not show this.

**CP violation.** The only local CP-odd term at a mirror point is iη(w w′ᵀ − w′wᵀ). It can produce a large enough CP invariant (up to 1.2·10⁻⁴ against 3.3·10⁻⁵), but none of the 58 converged trials matched |V_ub| and CP violation together within 35%.

**What is excluded:** three points, shared by up and down quarks, on one mirror circle, with universal couplings. Not excluded: more points, separate points for up and down, or corrections to universality (Pass 12985 showed ~10% is compatible with the EDM).

## 2. No flux-3 background in gauged supergravity (item 1)

On a sphere the dilaton and Einstein equations fix the total flux energy. Normalised to the Salam–Sezgin solution this reads n_R²/g_R² + Σ n_i²/g_i² = 1/g_R², so **|n_R| ≤ 1 whatever other fluxes are added.** The relation is taken from the known solution and was not re-derived here.

**The gaugino sketch of Pass 12987 (§4) therefore fails in this theory.** Non-supersymmetric 6D theories allow any flux (a 6D cosmological constant is then tuned), but there the coupling is no longer fixed by the gauge coupling. The families can still sit in flux 3 of another U(1), if its coupling is three times g_R.

## 3. Higgs on the sphere (item 4)

| scalar flux | lowest m²R² (tree level) | states |
|---|---|---|
| 0 | 0 | 1 |
| 3 | 3/2 | 4 |
| 6 | 3 | 7 |

- A flux-0 scalar is massless at tree level and a family singlet. Nothing protects it from loops of order 1/R, so **the hierarchy problem is untouched.**
- Its coloured partners are equally light. Splitting them with flux along B−L gives Q, Q^c, L, L^c unequal family numbers (4, 2, 0, 6 for one unit), so that route is closed. The sphere has no Wilson lines. Splitting would have to come from the points.

## 4. Decoupling rate (item 5)

Direct integration of the parity-odd two-loop function: the local power of its dependence on a heavy partner mass goes −1.46, −1.59, −1.67, −1.73, −1.77 between 10 and 320 v′. **This is consistent with M⁻² times a logarithm**, as the argument of Pass 12987 requires, and it removes the doubt recorded there. The three-loop integral itself was not computed.

## 5. Status

| | |
|---|---|
| confirmed | decoupling, hence the small neutron EDM estimate |
| excluded | minimal three-point quark sector; gaugino partners with R-flux 3 in gauged supergravity; colour splitting by B−L flux |
| standing | parity ⇒ SO(3) families ⇒ universal coupling (Passes 12984–85), which do not depend on the sphere |
| open | which arrangement gives the mixing; origin of the partners; light Higgs; gravity; cosmological constant |

No new parallel commits. The ledger is unchanged. Not a theory of everything.
