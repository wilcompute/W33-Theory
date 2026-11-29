# Pass 12735: lepton-triangle follow-ups. A pre-registered blind test of 13 natural trios finds no simple-number hits (the lepton coincidence stays unique). The electron is a small detuning from the triangle's zero mode at total flux π/4. Sumino's cancellation needs α_F = 2α and is only TeV-constrained by lepton data. Neutrino Koide gives m_ββ = 1.3–4.0 meV, below ton-scale reach. A 10 keV m_τ settles Koide.

Claude track. **Not a theory of everything.**
- Script: `explore_pass12735_round.py`.
- Pre-registration: `data/blind_trios_pass12735.json`, committed in e6b3e9f13 **before** the computation.
- Tests: `tests/test_toe_pass12735.py`, 5 tests passing.
- Page: version 13.

## (2) Blind calibration (pre-registered)
- **Design:** 13 trios chosen by the rule "three members of a natural flavour or radial family" (mesons, baryons, quarkonia, bosons). Fixed in advance: a frozen simple set (p/q with q ≤ 10; pπ/q with q ≤ 12) and a 1σ tolerance propagated from PDG errors.
- **Result:** **0 hits for Q** (chance expectation 0.00) and **0 hits for δ** (expectation 0.47). The nearest misses are 50–600σ away. The lepton Q = 2/3 at 0.4σ remains unique.
- **Caveats:**
  - Most hadron trios are nearly degenerate (Q ≈ 1/3), so they are not hierarchical like the leptons.
  - With 13 trios the test only shows that such hits are rare (rate < 21% at 95%). It cannot probe the 10⁻³–10⁻⁴ level.
  - The lepton look-elsewhere numbers of Pass 12734 stand.

## (4) The zero mode (the Z3/ternary reading)
- **Zero mode:** with B² = 2 the triangle has an exact zero mode at δ = π/12, a total flux of π/4.
- **The electron:** the lepton flux δ = 2/9 sits 0.0396 below it, and √m_e/A = 0.0404 (98% of the offset). **The electron is the small detuning from a massless corner state:** m_e ≈ A²(π/12 − δ)².
- **No ternary phase:** the total flux 2/3 rad is neither a Z3 flux (2π/3) nor a qutrit-T phase (2π/9); it misses each by a factor of π. So the qutrit-code link is negative.
- **The zero mode alone is not enough:** at the zero mode m_τ/m_μ = 13.9, against the observed 16.8.

## (1)+(3) Sumino-type cancellation and limits
- **Requirement:** the non-universal QED pole term is −(3α/2π) ln m_i. A family gauge boson with M_ii² ∝ m_i cancels it if **α_F·c = 2α = 0.0146**, with L and R in conjugate representations. That choice brings ΔN_family = 2 processes.
- **Today's limits on the e–μ boson** (lepton data only):
  - MACS muonium–antimuonium: **1.0 TeV**;
  - MACE goal: **5.3 TeV**;
  - LEP contact interactions: **1.8 TeV**.
- **Hierarchy:** M_ee/M_ττ = √(m_e/m_τ) = 0.017, so M_ττ ≳ 100 TeV.
- **Where the 10²–10³ TeV scale comes from:** Sumino's scale is set by quarks (K–K̄ mixing), not by leptons.
- **No link to μ₀ ≈ 2.5×10¹⁰ GeV** (negative result).

## (5) Neutrino Koide (normal ordering, m₁ = 0.363 meV) against upcoming experiments
- **Majorana mass:** m_ββ = **1.25–3.95 meV** over the Majorana phases, below LEGEND-1000 (9–21) and nEXO (4.7–20). **Any 0νββ signal at ton scale kills it.**
- **JUNO:** an inverted-ordering result (3σ around 2031–32) kills it.
- **Cosmology:** it is killed by Σ < 58.9 meV at high significance, or by Σ ≳ 0.1 eV.
- **Project 8:** m_β = 8.85 meV is out of reach.

## (6) Rivero's inverse down-quark ratio
- At M_Z (Huang–Zhou masses) it is 0.6676 (+0.0010). This is dominated by m_d (10% error), so it is not a precision relation.

## (7) The m_τ measurement that decides Koide
- **If the PDG central value (1776.93) holds:** a 20 keV error gives 1.9σ, **10 keV gives 3.9σ** and 5 keV gives 7.8σ against Koide's 1776.969 MeV.
- **Who can reach it:** BESIII's 50 keV goal gives 0.8σ, so an STCF-class 5–10 keV measurement is needed.

## Status
- **Leptons:** the coincidence is unique among 13 pre-registered natural trios.
- **Electron:** best understood as the detuning from a zero mode at total flux π/4.
- **Theory:** the radiative obstacle needs α_F = 2α family bosons, not excluded by lepton data.
- **Decisive tests:** STCF m_τ at 10 keV; for neutrinos, JUNO ordering, any ton-scale 0νββ signal, and cosmology at Σ ≈ 59 meV.
