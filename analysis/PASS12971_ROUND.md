# Pass 12971 — The alternative-hypercharge flag solutions pass the consistency checks: effective five-branes, anomaly-free massless U(1)′s (against a known-negative control), and 16 of 24 with exactly one Higgs pair and a renormalizable top Yukawa. ACT DR6 lensing charges B′'s ULA branch, so A : B′ moves from 1.41 to 1.53

Claude track. Scripts:
- `analysis/toe_pass12971_flag_alt_checks.py`
- `analysis/toe_pass12971_controls.py`
- `analysis/toe_pass12971_act_lensing.py`

They write `data/toe_pass12971_*.json`. Ledger row updated (rule a). Test: `tests/test_toe_pass12971.py`. Parallel 9032f0a5c (fractal Clifford RG, gauge cones, noisy teleportation) is quantum information, so there is nothing to cross-test.

## 1. Item 1: anomaly class and U(1)′ anomalies (24 solutions of Pass 12970)

- **Embedding index:** SU(6) ⊂ E₈ has index 1 (Dynkin indices over 248 sum to 6 + 6 + 12 + 6 = 30). So the E₈ class is c₂(V) = −½Σc₁(L_a)².
- **Five-branes:** with c₂(TX) = 0 (nearly-Kähler) and a trivial hidden bundle, W = −c₂(V) pairs with (ω₁, ω₂) as **(0, 5) or (5, 0)**. **Effective in all 24.**
- **Massless U(1)′ anomalies** (two U(1)′s; SU(3)², SU(2)², Y², gravitational and cubic) **vanish in all 24** (maximum residual 1.4·10⁻¹⁴). That is the consistency required of a massless heterotic U(1).
- **The check is non-trivial:** flipping the antitriplet charge convention gives anomalies up to 13.8, and using a random U(1) direction not orthogonal to the flux gives up to 342. So the bookkeeping of Pass 12970 is independently confirmed.

## 2. Item 2: Higgs and top

Line-bundle cohomology on G/T sits in one degree (Bott–Borel–Weil), so each component's zero modes have one chirality and there are no vectorlike pairs. The Higgs content is therefore fixed by the index:
- **16 of 24 solutions have exactly one H_u**, with L + H_d = 4: one Higgs pair. The other 8 have no H_u.
- **All 16 contain a renormalizable top operator** Q_a u^c_{bc} H_u,{def}. Here {a}, {b,c}, {d,e,f} partition {0, …, 5}, so it is T²- and U(1)′-neutral automatically.
- **This removes the ε² top suppression** of the one-bundle sums (Pass 12967).

## 3. Item 4: U(1)′ breaking and doublet lifting

- All 24 solutions have charged SM-singlet zero modes (the (1,1,0) components of the 35) that can break U(1)′. D-flatness was not solved.
- The six Y = 0 doublets come from **one** component (index 6) in each solution. **No renormalizable singlet mass term exists:** it would need a singlet of charge −2q_D. Lifting requires higher-order operators after U(1)′ breaking. Open.

## 4. Item 3: ACT DR6 lensing applied (rule a: a published measurement, previously only forecast)

- **Measurement:** A_lens = 1.013 ± 0.023 (vs Planck 2018 ΛCDM) and 1.005 ± 0.023 (vs ACT DR4 + WMAP) ([Qu et al., arXiv:2304.05202](https://arxiv.org/abs/2304.05202)).
- **Likelihood ratio:** B′'s ULA second-DM branch predicts 0.965–0.985 (Pass 12912); A and the generic-axion branch predict 1.0. The ratio is **0.13–0.70**.
- **Ledger change:** the ULA end of B′'s second-DM row is multiplied by it, so the row goes from (0.0775, 0.155) to (0.0101, 0.155).

**Ledger:**
- B′ 0.0045–0.0454 → **0.0006–0.0454**;
- **A : B′ 1.41 → 1.53**;
- pinned test controls updated with provenance (all 64 ledger tests pass).

Simons Observatory at 1% (~2027–28) would test the ULA branch at 1.5–3.5σ.

## Status

- **Ledger:** A : B′ = **1.53**.
- **Flag route:** three chiral families; one Higgs pair with a tree-level top (16 of 24); anomaly-free massless U(1)′s; effective five-branes.
- **Open:** Y = 0 doublet lifting, D-flat U(1)′ breaking, flavour structure, and the E₆/SM threshold spectrum.
