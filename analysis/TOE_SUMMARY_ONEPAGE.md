# Claude track — one-page summary (as of Pass 12755, 2026-11-30)

**What this is:** a programme built around the zero of the Higgs quartic, λ(μ₀) = 0 at μ₀ ≈ 2.5×10¹⁰ GeV, which the SM fixes from M_t and α_s. Each completion is tested against data, and the tests run into quantum-gravity and quantum-information questions. Everything below is reproducible from `analysis/explore_pass*.py`; the tests are in `tests/test_toe_pass*.py`.

## Settled
1. **Cosmology closed (Passes 12740–12750).** The dark-dimension completion's coupled dark matter was fitted to Planck distance priors, DESI DR2 (full covariance), Pantheon+ and ACT DR6 lensing.
   - It is *allowed but not favoured*. With a coupling that is always on, Δχ² = −5.8 with 3 parameters. A fully flexible late coupling gives −8.5 with 5. A plain w₀w_a fluid gives −8.8 with 2.
   - The model does make a DESI-shaped apparent phantom crossing, but at half the amplitude.
2. **Top-partner falsifier curve (Passes 12747–12754).** The minimum Yukawa of a vector-like top partner that zeroes λ at μ₀ is y′_floor = 0.450 − 0.057 ln(M/TeV) (median). The 2.5% edge is 0.403 − 0.095 ln M and the 97.5% edge 0.479 − 0.032 ln M.
   - The floor is a tangency, λ = β_λ = 0, so a multiple-point-type condition.
   - **The decisive window is 1.5–2.5 TeV.** It opens above the CMS Run 2 singlet limit of 1.48 TeV, and FCC-hh single production (Han et al. 2302.14642, 30 ab⁻¹, ≤ 8% systematics) measures y′ to ±0.017 there. From 3 to 10 TeV FCC-hh can only test existence.
3. **Asymptotic safety excluded for this completion (Passes 12752–12755).** A universal gravitational Yukawa term forces y′(M_Pl) = y_t(M_Pl). That needs a low-energy y′ of 0.59–0.85 and gives λ(M_Pl) of −0.08 to −0.20.
   - **Robust across:** hypercharge assignments, two loops, and portal rescues (which fail on vacuum stability).
   - **No gap:** a partner that mixes with the top escapes the lock (y′/y_t is RG-invariant) but cannot move the quartic zero.
4. **Ternary is special in two places only.**
   - **Holography.** AME(4,3) and AME(6,3) perfect tensors exist (no qubit AME(4,2)). Qutrit codes built with a GF(3) stabilizer engine (tree up to 106 legs, a {5,4} hyperbolic patch) reproduce exactly:
     - Ryu–Takayanagi;
     - FLM and JLMS;
     - wedge reconstruction from less than half the boundary;
     - a discrete Bekenstein–Hawking law S = (horizon bonds) × log 3.
   - **Oscillator memories.** The largest uncoded GKP qudit at 1% error is d = 3 at about 10 dB of squeezing.

   Elsewhere ternary is a noise-window optimum at best. Classical links: PAM3 only in a 2.7 dB SNR window. AI: ternary weights win ×2.5 from storage packing, not from ternary logic.
5. **Black-hole "trits" are Schwarzschild-only.** Highly damped QNMs → T_H ln 3, verified to 0.28% up to n = 1280. But Reissner–Nordström → ln 5 as Q → 0, Kerr → mΩ_H, and LQG state counting is bit-like (γ = 0.2375).

## Open
- the W33 benchmark scalars raise the floor by +0.01 (gauge running) plus +0.03 to +0.23 for portal κ = 0.05–0.3 (Pass 12761). Portal effects only raise the floor, so the base 2.5% edge stays a portal-proof exclusion line;
- a Run 3 vector-like-quark pair limit;
- the realistic FCC-hh single-production systematics (~8% needed).

## Notes ready for outside readers (not sent)
- `analysis/NOTE_DRAFT_AS_vs_criticality.md` (collider and asymptotic-safety theorists);
- `analysis/NOTE_DRAFT_Bprime_growth.md` (cosmologists);
- `analysis/NOTE_DRAFT_lepton_triangle.md` (flavour).

Live page: https://claude.ai/artifact/P7DdJZNBnjeSPJgFZ4Wnoc (private until shared).
