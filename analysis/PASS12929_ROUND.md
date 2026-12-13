# Pass 12929 — Does dark-energy data rule on how gravity regularises the SM? Not yet.

Claude track. Script `analysis/toe_pass12929_hd_fit.py`. Data `data/toe_pass12929_hd_fit.json`. Test `tests/test_toe_pass12929.py`.

**Likelihood:** Planck 2018 distance priors (Chen–Huang–Wang), DESI DR2 BAO (13 points with full covariance), and Pantheon+ with STAT+SYS covariance and M marginalised. Same construction as Pass 12746.

**Models:**
- ΛCDM;
- CPL (w₀, w_a free);
- Higgs-dilaton thawing dark energy, the worked prescription-II cosmology of Pass 12928 ([1712.04956](https://arxiv.org/abs/1712.04956) Eqs. 39–42). Run with 1+w₀ free, and with its inflation bound 1+w₀ ≤ 0.007.

| model | χ² | Δχ² vs ΛCDM | best fit |
|---|---|---|---|
| ΛCDM | 1402.89 | 0 | h = 0.684 |
| CPL | 1395.93 | −6.96 (2.2σ, 2 dof) | w₀ = −0.857, w_a = −0.497 |
| Higgs-dilaton, 1+w₀ free | 1400.11 | −2.78 | 1+w₀ = 0.062 |
| Higgs-dilaton, 1+w₀ ≤ 0.007 | 1402.30 | −0.59 | — |
| control: CPL with w ≥ −1 everywhere | 1400.90 | −1.99 | w₀ = −0.955, w_a = −0.045 |

**Evidence** (Laplace, flat priors w₀ ∈ [−2, 0], w_a ∈ [−3, 2]):
- ln B(CPL : ΛCDM) = −2.16, with an Occam penalty of 5.64;
- **ln B(CPL : bounded Higgs-dilaton) = −2.45.**

**Verdict: the data do not yet discriminate.** The scale-invariant prescription's cosmology fits as well as ΛCDM, and Occam favours it over free evolving dark energy.
- A decisive ruling, ln B ≥ 2.3 against Higgs-dilaton, needs **Δχ²(CPL vs ΛCDM) ≥ 15.9**, with the gain coming from the phantom side. That is a DR3/Euclid-era target.
- Internal tension: Higgs-dilaton's dark energy alone prefers 1+w₀ = 0.06. Its inflation sector caps 1+w₀ at 0.007. The cost of the cap is Δχ² = 2.2, which is weak.
- Higgs-dilaton's larger problem is still n_s: it sits 2–3σ low against CMB-SPA+DESI (Pass 12928).

**Bug caught and fixed before any result was recorded.** The first run had the sign of the Higgs-dilaton dark-energy density integral flipped, so it fitted w < −1 behaviour. The non-phantom CPL control disagreed with it, which exposed the error. The fix passes a unit check: constant 1+w = 0.1 reproduces a^(−0.3) to 10⁻⁶.

**Relative to Pass 12746:** in-sample Laplace evidence with broad priors does not favour CPL. This is a different metric from the out-of-sample preference for evolving dark energy found in Passes 12593–12628, and the two do not contradict each other.

**Pantheon+ inputs:** fetched from the public release (PantheonPlusSH0ES/DataRelease, `Pantheon+SH0ES.dat` and `_STAT+SYS.cov`). Not committed.
