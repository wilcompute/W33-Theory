# Pass 13010 — The baryon asymmetry is harder than estimated, but it is now tied to the top mass

> **Correction (Pass 13012):** section 5 (partners in the 16) is excluded by the gauge running.

> **Correction (Pass 13011):** section 2 is wrong. The couplings were run with QCD only. With their own damping included the asymmetry allows M_t up to about 172.47 GeV, so there is no tension with the top mass.

Claude track. Scripts `analysis/toe_pass13010_*.py`, data `data/toe_pass13010_*.json`, test `tests/test_toe_pass13010.py`.

## 1. Correction to Pass 13009

Pass 13009 estimated 0.2 to 5 times the observed asymmetry for couplings x = 0.6 to 1. **That was too optimistic.** Three things were missing or wrong: lepton-number-violating scattering at high temperature; the logarithm, which was taken at the lightest N for all pairs; and the fate of the mirror side. With rate equations for each of the three lepton directions:

| x (neutrino type, ~10¹⁵ GeV) | best over masses and signs | median | m1 = 6 meV |
|---|---|---|---|
| 0.5 | 0.13 | 0.02 | 0.01 |
| 0.7 | 0.38 | 0.05 | 0.06 |
| 1.0 | **1.2** | 0.3 | 0.34 |
| 1.3 | 2.1 | 0.1 | 1.0 |
| 1.6 | 3.2 | 0.02 | 2.0 |

(units: observed asymmetry; start without N at 5·10¹⁵ GeV; delta_CP between 180° and 220°)

- **Mirror side.** Total B − L is zero: the mirror decays give the right-handed leptons the opposite number. What survives is the part sitting in the heavy right-handed neutrinos. Solving the chemical equilibrium gives 0.577 of the electron-flavour charge. The other flavours are erased, because their Yukawa couplings are in equilibrium.
- If sphalerons of both types act fully between 10¹² and 10¹¹ GeV, the result drops by another factor 2 to 10 (last column "with" in the data file).
- **Sign.** With the same sign of A for down quarks and charged leptons, as when quarks and leptons share a multiplet, the sign of the asymmetry is fixed by the quark CP phase and the signs of the neutrino masses. Positive solutions exist, so the sign does not exclude the mechanism, and it does not predict anything either, since the neutrino signs are free.
- **New danger: dilution.** The right-handed neutrinos (1.6·10⁶ to 1.4·10⁷ GeV) were in equilibrium. If they decay only through W_R, they decay late, at 7 to 1300 GeV, and dilute the asymmetry by **50 to 1200**. That would end this mechanism. An extra coupling of them to ordinary leptons between about 10⁻⁷ and 10⁻⁵ avoids it without washing out the asymmetry. It is allowed, but it has to be added.

## 2. A link with the top mass

If all partner couplings are equal at the unification scale, the QCD running makes the quark one larger at v′ by a factor 1.3. The same coupling fixes the top threshold:

| | needed x | x_u(v′) | predicted M_t (54 / 45) |
|---|---|---|---|
| no extra condition | 0.4 to 0.8 | 0.54 to 1.07 | 172.2 to 172.9 |
| baryon asymmetry, best neutrino masses | ≥ 0.95 | ≥ 1.25 | **≤ 172.13 / 172.07** |
| baryon asymmetry, m1 = 6 meV | ≥ 1.29 | ≥ 1.70 | **≤ 171.92 / 171.84** |

Errors ± 0.33 GeV from theory; measured 172.60 ± 0.27. So asymmetry and top mass together are in **1.1 to 1.8σ tension**. A top mass confirmed at 172.6 with an error of 0.1 and a better alpha_s would exclude the combination. This assumes equal couplings for all types; without it there is no link.

## 3. Is the direction of the vectors special?

With alpha, mu and the up masses fixed and the direction o3 random, the data sit at these percentiles: |J| 60, |sin delta| 63, entropy of the mixing matrix 17, product of the masses 50, smallest component 83. **No extremal principle visible.** The direction looks random. This is a null result for the seven quantities tried.

## 4. A complete set of mediators

- **Three family singlets with one 2 × 2 CP-violating mass block** (the simplest choice) change the weights of v1 and v2. Best quark χ² **991** with 5 numbers for 6: excluded. Adding leptons does not help.
- **Five singlets** (three with a common mass, one further pair with a purely off-diagonal mass) reproduce M_f = mu + c V Vᵀ + i alpha (v1 ∧ v2) exactly. All blocks are Hermitian, so theta stays zero at tree level. Up quarks need only the first three. This is an existence proof. Why up quarks lack the pair is not explained.

## 5. Factor 3 and the origin of the vector in SO(10)

Pass 13009 found that the E8 origin of A (partners in the 10) conflicts with the factor 3. With partners in the **16** the conflict disappears: S along B − L or hypercharge gives |3|, and A along 1/2 + T3R gives 0 for up and equal values for down and lepton. Two separate directions are needed. In B − L the up coupling must differ from the down coupling (x_u²/x_d² about 0.43), with hypercharge about 0.87. The combination 1/2 + T3R (a singlet and an adjoint with equal weight) is assumed, not derived.
