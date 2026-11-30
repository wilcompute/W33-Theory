# Pass 12738: the referee pass finds prior art for the circulant (Strumia 2610.10696), for 2/9 (Brannen–Rosen, Żenczykowski) and for the 9.83×10⁻⁶ residual (Shulga 2605.10245). What remains is the single rule Φ = Q, its neutrino prediction, the no-go and the blind tests. The rule fails all 13 pre-registered trios, so it is lepton-specific. DESI ΛCDM penalises its Σ = 70.5 meV by Δχ² = 2.1. The flux-action toy needs an unnatural stiffness of 1.7×10⁹.

Claude track. **Not a theory of everything.**
- Script: `explore_pass12738_round.py`.
- Note updated with a prior-art section.
- Tests: `tests/test_toe_pass12738.py`, 4 tests passing.
- Page: version 16.

## (5) Referee pass: prior art (corrects Passes 12734–12737)

| claim in our notes | status |
|---|---|
| circulant with equal diagonal and off-diagonal trace ("equipartition") | **known**: Strumia 2610.10696 (Oct 2026), texture K₁ with φ ≈ 2/9 |
| δ = 2/9 | **known**: Brannen–Rosen; Żenczykowski 1301.4143 (also δ_L = 3δ_D/2 = 3δ_U) |
| 9.83×10⁻⁶ residual in m_e/m_μ | **known**: Shulga 2605.10245 (Oct 2026), stated as a required matching correction |
| Φ = 3δ = Q as one rule; Q = 2/3 to 10⁻⁷ from m_e/m_μ | not found in the literature searched |
| zero-parameter neutrino prediction Σ = 70.5 meV | not found |
| no-go for extremum origin; Dirac-sea flux independence | not found |
| pre-registered blind tests and prior-sensitivity look-elsewhere | not found |

- **Prior sensitivity:** P(Q within 5.1×10⁻⁶ of p/q) is 1.6–4.0×10⁻⁴ across ratio priors (10–1000, 3–3000, 30–300, 100–10⁴). That moves z by ±0.2.

## (1) A flux action with a fermion loop
- **No Dirac-sea pull:** the Dirac-sea energy Σ|λ_n| = 3A does not depend on Φ while all eigenvalues are positive (true at Φ = 2/3).
- **Coleman–Weinberg toy:** V = (κ/2)(Φ − Q)² − c Σ m⁴(ln m² − 3/2) has V′_CW(Q) = +886. The residual (ΔΦ = −5.3×10⁻⁷) needs **κ/c = 1.7×10⁹**. The closest natural candidate, (m_τ/m_e)², is still 140× too small.
- **The toy does not explain the residual.**

## (2) DESI likelihood (Kıbrıs–Elbers ΛCDM: m_eff = −0.075 +0.039/−0.053 eV; w₀w_a half-Gaussian with 95% at 163 meV)

| neutrino rule | Σ (meV) | χ² ΛCDM | Δχ² vs normal-ordering minimum | Δχ² w₀w_a |
|---|---|---|---|---|
| normal-ordering minimum / Alikhanov | 58.9 / 59.0 | 11.8 | 0 / 0.01 | 0 |
| Koide Q = 2/3 | 59.3 | 11.9 | 0.08 | 0.01 |
| **flux = Q** | 70.5 | 13.9 | **2.1** | 0.22 |

- **Reading:** all normal-ordering spectra sit at about 3.4σ in ΛCDM (DESI's known preference for negative effective mass). On top of that, flux = Q costs Δχ² = 2.1 (about 1.5σ). In w₀w_a it is fine.

## (3) The Φ = Q rule on the 13 pre-registered trios
- **Method:** fit (A, Q) with δ = Q/3 to the two lighter masses and predict the heaviest.
- **Result:** **0/13 within 1σ.** Misses range from −18% to +780% (500 to 2.5×10⁵σ). The rule is not a generic property of hierarchical or near-degenerate spectra.
- **Leptons:** two roots, the physical one (Q = 0.6666666, m_τ = 1776.967) and a spurious one (Q = 0.712, m_τ = 1947) that the data exclude.

## (4) Rival neutrino relations head to head
- **Alikhanov against Koide-2/3:** ΔΣ = 0.37 meV, Δm_β = 0.07 meV. **Not separable** by any planned experiment.
- **Koide or Alikhanov against flux = Q:** ΔΣ ≈ 11 meV, which needs σ(Σ) ≈ 3.7 meV for 3σ, beyond 2030s forecasts of 12–20 meV. But the ΛCDM likelihood already gives Δχ² = 2.1. A 0νββ signal at 5–10 meV would favour flux = Q, since only it reaches above 4 meV.
- **Common killers:** JUNO inverted ordering; Σ < 58.9 meV at high significance.

## Also
- **Tau watcher:** the weekly scheduled task's first run is due 2026-11-30 14:04 UTC. No run has been recorded yet.

## Status
- **What survives:** "flux = Koide ratio" is a lepton-specific, precise, a posteriori regularity. Its genuinely new content is the single-rule form, the neutrino prediction and the statistics.
- **Pressure on it:**
  - its neutrino version is about 1.5σ disfavoured by DESI ΛCDM on top of the general normal-ordering tension;
  - no natural flux action produces the residual.
