# Pass 12750 (Claude track): qutrit holographic tile, AS-vs-criticality forecast, the fully flexible coupling, charged black holes lose ln 3, qudit roadmap

Scripts: `analysis/explore_pass12750_round.py`, `_asfloor.py`, `_ascombine.py`, plus the `Blate2` model in `analysis/explore_pass12749_joint.py` → `data/explore_pass12750_*.json`, `data/explore_pass12749_joint_Blate2.json`; tests: `tests/test_toe_pass12750.py` (5 pass).

## 1. A 6-leg qutrit perfect tensor, i.e. a qutrit HaPPY tile
- **Search:** random qutrit graph states over GF(3), checked by the rank of every 3|3 cut. The 61st graph was AME(6,3), and all ten 3|3 cuts have entropy exactly 3 log₂3 = 4.7549 bits, verified on the 3⁶-amplitude state vector.
- **What it gives:** a qutrit HaPPY tile with one bulk leg, a [[5,1,3]]₃ encoding.
- **Erasure threshold:** greedy holographic reconstruction (a tile is recovered when ≥ 3 of its 6 legs are known) gives a tree threshold p* = 1 − (1+√13)/6 = **0.232**. It depends only on perfectness, so it is identical for qubit and qutrit tiles.
- **Verdict:** qutrit holographic codes carry log₂3 = 1.585 bits per leg at the same erasure tolerance, so 58% more holographic information per bond.

## 2. When do asymptotic safety and μ0 criticality separate?
- **Set-up:** 40 shared input draws per point; today means M_t ± 0.26, α_s ± 0.0009, threshold ± 10%; FCC-ee means ± 0.04, ± 0.0002, ± 3%.

| partner mass | scenario | floor | y′_AS | gap | y′ precision for 3σ |
|---|---|---|---|---|---|
| 1.74 TeV | today | 0.417 ± 0.025 | 0.467 ± 0.018 | 0.050 ± 0.008 | **impossible** |
| 1.74 TeV | FCC-ee | 0.413 ± 0.005 | 0.464 ± 0.004 | 0.051 ± 0.002 | **±0.016** |
| 4 TeV | today | 0.371 ± 0.041 | 0.432 ± 0.023 | 0.061 ± 0.018 | **impossible** |
| 4 TeV | FCC-ee | 0.372 ± 0.008 | 0.431 ± 0.005 | 0.059 ± 0.003 | **±0.018** |
- **Verdict:** the gap is stable at about 0.05–0.06 because both predictions move together with the inputs. Separating them needs the absolute predictions sharpened (FCC-ee M_t and α_s) *and* y′ measured to about ±0.017. This is a concrete quantum-gravity target for the FCC era.

## 3. Fully flexible late coupling (z_t ∈ [0.1, 20], width ∈ [0.05, 1], joint likelihood with lensing, 4500 steps)
- **Best fit:** χ² = 1396.16 (Δχ² −8.5 vs ΛCDM, 5 extra parameters) at f = 0.69, β = 0.80, λ = 1.35, z_t = 1.38 and width 0.78. The lensing cost is 0.11.
- **Convergence:** not converged (R̂ up to 1.63).
- **Comparison:** this matches w₀w_a (−8.8 with 2 parameters) but costs three more parameters: ΔAIC −1.5 against +4.8 for w₀w_a.
- **Verdict:** coupled dark matter *can* reproduce the DESI fit if it acts late and strongly, but Occam penalises it. **B′'s cosmological sector is closed:** it is allowed but not favoured, and the cosmology neither selects nor kills the completion.

## 4. Charged black holes lose the trit
- **Method:** the Motl–Neitzke condition e^{βω} + 2 + 3e^{−β_I ω} = 0, solved over overtones n = 1000–1200.
- **Small charge:** Q/M = 0.01–0.1 gives Re ω/T_H = **ln 5** = 1.609 exactly, not ln 3. That is the known discontinuity with Schwarzschild.
- **Larger charge:** Q/M = 0.3–0.9 gives values that wander with n (non-periodic), with means 0.66–1.14 for the physical sign.
- **Kerr:** the limit goes to multiples of the horizon angular velocity (Berti–Kokkotas).
- **Verdict:** the ln 3 "trit" is special to Schwarzschild and cannot be a universal horizon-area quantum. Together with Pass 12749's LQG counting, the "black holes are made of trits" idea is not supported.

## 5. Qudit memory roadmap (uncoded single-mode GKP, square lattice)

| d | squeezing at 1e-2 | squeezing at 1e-3 | year at 1e-2 (+0.5 dB/yr from 10.4 dB in 2023) |
|---|---|---|---|
| 2 | 7.00 dB | 8.87 dB | reached |
| 3 | 8.76 dB | 10.63 dB | reached |
| 4 | 10.01 dB | 11.88 dB | reached (marginal) |
| 6 | 11.77 dB | 13.64 dB | ~2026 |
| 8 | 13.02 dB | 14.89 dB | ~2028 |
| 16 | 16.03 dB | 17.90 dB | ~2034 |

- **Records:** effective GKP squeezing is 10.4 dB (trapped ion, Matsos et al. 2023); circuit QED reaches about 8–9.5 dB.
- **Dated prediction:** ququarts are the natural single-mode memory now. Single-mode memories of six levels become natural once about 12 dB is reached.

## Standing
- **Cosmology:** done. B′ is allowed, not favoured.
- **Particle physics:** the falsifier curve y′_floor(M), plus an FCC-era quantum-gravity discriminator (asymptotic safety vs μ0 criticality, Δy′ ≈ 0.05).
- **Ternary:** the only genuinely special roles found are in holography (AME(4,3) and AME(6,3) tiles) and in oscillator memories near 9–10 dB.

Sources: Motl–Neitzke hep-th/0301173; Berti–Kokkotas hep-th/0303029; Andersson–Howls gr-qc/0307020; Matsos et al. 2310.15546; 2602.08209; surface-GKP 2103.06994; Brock et al. Nature 2025; Pastawski–Yoshida–Harlow–Preskill (HaPPY).
