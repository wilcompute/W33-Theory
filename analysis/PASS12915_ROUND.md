# Pass 12915: no cross-track reply yet; ledger change policy adopted; a one-page concept for the 200–330 μeV haloscope gap; a μ₀-input watcher (arXiv query + recompute); B′'s dark-dimension radion must weigh ≥ 5–7 meV, which needs a ≥ 3.5–4 TeV stabiliser and costs B′ its explanation of the dark-energy scale (differential ledger factor 1)

Claude track. Follows Pass 12914. **Not a theory of everything.** Web search was unavailable this pass, so inputs quoted from memory are flagged.
- Script: `analysis/toe_pass12915_round.py`.
- Certificate: `data/toe_pass12915_round.json`.
- Tests: `tests/test_toe_pass12915.py`, 4 tests passing.
- New files:
  - `scripts/watch_mu0_inputs.py`;
  - `analysis/NOTE_HALOSCOPE_200_330_UEV.md`;
  - the change policy in `toe_ledger.py` and `TOE_LEDGER.md`.

## (1) Cross-track replies
No file from the other track answers the requests of Passes 12902, 12905, 12908 or 12914: the 3+2 vacuum's ρ, the 650 couplings, the DW-theorem review, and the write-up and Belle II review. All request files were last touched by Claude-track passes.

The other track's most recent related work, `analysis/2026-12-10_toe_soft_threshold_rg_audit/`, audits the SU(5)-Cartan soft-mass comparator for its exceptional vacuum. It does not supply ρ. The requests stand.

## (2) Ledger change policy
A factor may change only for:
1. a new measurement or published limit;
2. an outside objection (cross-track review or literature);
3. a demonstrated inconsistency, meaning the same observable charged differently between models.

Each change must be stated in the pass that makes it.

**Why.** Five bookkeeping corrections (Passes 12908–12914) moved A : B′ between 0.18 and 1.5 without new data. The policy is written into `toe_ledger.py` and the header of `TOE_LEDGER.md`.

**Current numbers, unchanged in this pass:** A : B′ = 1.10 at default priors; the sweep median is 2.2 (68%: 0.95–5.4).

## (3) The 200–330 μeV haloscope concept
`NOTE_HALOSCOPE_200_330_UEV.md` covers the window no planned search reaches, which holds 11–17% of A's axion band. Two concepts:
- **A V-band CADEx-type dielectric stack.** A field of 15 T and ×1.5 more boost give the needed ×2.2–2.5. That covers pre-inflation A in 6–7 years, or about 1 year with a 2 m² stack.
- **The same stack with single-photon counting.** This is the route to the post-inflation ×5–6.

## (4) A watcher for the inputs that move μ₀
`scripts/watch_mu0_inputs.py` has two modes:
- **`--since DATE`** queries the arXiv API for new top-mass, α_s and FCC-ee top-threshold papers.
- **`--mt/--as`** recomputes μ₀, its spread, A's axion-mass band and its haloscope coverage.

**Test run:**
- **Recompute** at M_t = 172.80 ± 0.26 and α_s = 0.1181 ± 0.0007 gives μ₀ = 2.78×10¹⁰ GeV and m_a = 205 μeV (62–676 μeV), reproducing Pass 12913 (control).
- **arXiv since 2026-11-15** found three papers, including 2611.22421 ("Top-Quark Physics after Evidence for Toponium") and 2611.40436 (colour reconnection vs M_t). They are listed only and not yet assessed. **Assessing them is the next input check.**

## (5) Pricing B′'s static radius: the radion
**The fifth-force requirement.** The dark dimension's radion couples to Tᵘᵤ with gravitational strength (Yukawa α ≈ 1/3). Torsion-balance tests exclude such a force beyond about 30–40 μm (Eöt-Wash; quoted from memory and not re-fetched this pass). So **m_r ≥ 5–7 meV**.

**A Casimir-scale stabiliser fails.** With μ_s ~ m_KK = 1–22 eV, m_r ~ μ_s²/M_Pl ≈ 10⁻²⁸–10⁻²⁵ eV. That is a gravitational-strength scalar with a range of 10¹⁸–10²⁰ m, **excluded** by solar-system and lunar-ranging tests. This is the same physics as Pass 12719's lunar-ranging bound on a rolling radius.

**A heavy stabiliser is needed.** m_r ≥ 5–7 meV needs **μ_s ≥ 3.5–4 TeV**.

| R | m_KK | premise tuning (m_KK/μ_s)⁴ |
|---|---|---|
| 0.009 μm | 22 eV | 10⁻⁴⁵ |
| 0.088 μm | 2.2 eV | 10⁻⁴⁹ |
| 0.2 μm | 1.0 eV | 10⁻⁵¹ |

**The consequence:** a TeV-scale stabiliser contributes vacuum energy of order μ_s⁴. The dark-dimension premise links Λ to the tower scale (Λ ~ m_KK⁴), so that link now needs a cancellation of 10⁻⁴⁵–10⁻⁵¹.

**Pricing:**
- **Ledger factor: 1.** The ledger charges no model for the cosmological constant, and the SM and A carry the ordinary CC tuning.
- **What B′ loses:** its claimed explanation of the dark-energy scale. B′ then inherits the CC problem like everyone else. The dark dimension survives only as a phenomenological size R fixed by the quartic zero and mesogenesis, not as an explanation of Λ.
- **Status:** this closes the "static radius" open item as priced. It does not enter the ledger, consistent with the change policy, because it is not a differential charge on an observable.

## Status (unchanged, `TOE_LEDGER.md`)
- **Evidence:** A 0.026–0.041 ≈ B′ 0.013–0.048; hybrid 0.002–0.004 (closed).
- **Next inputs to check:** the three new top-mass papers flagged by the watcher, and any reply from the other track.

## Prior art
- **Rolling-radius bound:** Pass 12719.
- **Dark-dimension premise:** Pass 12707 (Montero–Vafa–Valenzuela).
- **Haloscope scaling:** Pass 12914 and CADEx 2206.02980.
- **μ₀ machinery:** Passes 12685, 12703 and 12913.
