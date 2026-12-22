# Pass 13079: relaxation by the model's axions fails by 10^88-10^102 Planck excursions; no compactification in the K3 x T2 family (heterotic or its F-theory dual on K3 x K3, at most 10^75 flux vectors) can host a Bousso-Polchinski cancellation, while a Calabi-Yau threefold with h21 >= 101 can with sum n^2 <= 185; tan beta must lie in [0.84, 1.19] for mu0 to be the SUSY scale, which Higgs Parity supplies; Fibonacci braiding costs ~160-510 T gates per generator and the golden-chain ground state carries 0.11-0.16 bits of magic per qubit; experiment proposal written

Script: `analysis/toe_pass13079.py`, data `data/toe_pass13079.json`, test `tests/test_toe_pass13079.py`, proposal `analysis/PHOTONIC_FIBONACCI_PROPOSAL.md`.

## 1. Relaxation (Abbott-type) by the model's axions

V = V0 - g phi + Lambda^4 cos(phi/f). The final step 2 pi f g must be below Lambda_obs = 2.5e-47 GeV^4.

| field | f (GeV) | V0 (GeV^4) | excursion / M_P | windings |
|---|---|---|---|---|
| Delta-partner ALP | 5e8 | 5.9e56 | 3e94 | 2e103 |
| F4 axion (s = 20) | 1.9e16 | 5.9e56 | 1e102 | 2e103 |
| F4 axion, low-scale point | 8.2e15 | 2.9e43 | 2e88 | 1e90 |

The roll stays classical to the end (classical/quantum step 1e20-1e28). But the excursions exceed M_P by 88-102 orders, and Abbott's empty-universe problem remains: the roll ends after the de Sitter phase has diluted everything. **Neither axion relaxes the vacuum energy.**

## 2. Flux discretuum: where 10^120 vacua can come from

- **Calabi-Yau threefold** (2(h21+1) flux integers, exact theta-series count):

| h21 | flux integers | sum n^2 needed for 10^120 |
|---|---|---|
| 1 | 4 | 4.5e59 |
| 20 | 42 | 1.4e6 |
| 101 (quintic) | 204 | 185 |
| 149 | 300 | 113 |
| 272 | 546 | 79 |

- **Outside the box, the dual:** heterotic on K3 x T2 is dual to F-theory on K3 x K3. Self-dual G4 lies in the positive part of H2 x H2, of dimension 3 x 3 + 19 x 19 = 370, with tadpole G.G/2 <= chi/24 = 24.
  - The exact count is **10^75.3** flux vectors, an upper bound before primitivity and moduli constraints.
  - The count stays at most 10^44.8 for G.G <= 24.
- With Pass 13078 (10^60 from T2 fluxes), **the whole K3 x T2 family, in either duality frame, falls short of 10^120 by at least 45 orders.** The cosmological constant needs a Calabi-Yau threefold or fourfold with h ~ 100 or more. That is a concrete instruction for the next construction, not a solution.

## 3. tan beta at the matching points

Running uses the corpus's two-loop SM code. At M_t = 172.57 GeV and alpha_s = 0.1181:

- mu0 = 6.16e10 GeV, with beta_lambda = -1.62e-3 per e-fold and couplings gY = 0.406, g2 = 0.563, yt = 0.514.
- The MSSM tree boundary in the corpus normalisation is lambda(M_S) = (g^2 + g'^2) cos^2(2 beta)/8.
- M_S within x3 of mu0 needs |cos 2 beta| < 0.17, i.e. **tan beta in [0.84, 1.19]**. Within x10: [0.78, 1.29].

tan beta = 1 is the H_u <-> H_d* symmetric point. That is exactly what a Higgs Parity (the corpus's left-right frame, Pass 12975) enforces, so the window is a symmetry statement, not a tuning. Stop-mixing thresholds (X_t) must also be small. Their size is not computed.

## 4. Magic cost of Fibonacci braiding

- The braid block F R F is not a Clifford gate; R has relative phase 7 pi/5.
- Rough T-count per braid generator (2 Toffolis + 5 synthesised rotations, Ross-Selinger scaling): ~164 at eps = 1e-3, ~314 at 1e-6, ~514 at 1e-10.
- Stabiliser Renyi entropy M2 of the golden-chain ground state (H = -sum e_i at the Fibonacci point, path bits as qubits; a stabiliser control gives 0):

| strands | dim | M2 | per qubit | Haar per qubit |
|---|---|---|---|---|
| 6 | 13 | 0.64 | 0.107 | 0.67 |
| 8 | 34 | 1.03 | 0.129 | 0.75 |
| 10 | 89 | 1.44 | 0.144 | 0.80 |
| 12 | 233 | 1.86 | 0.155 | 0.83 |

**Magic per qubit grows with length (0.11 -> 0.16) but stays far below random.** Fibonacci ground states are a structured, moderate magic resource. That supports cost estimates for preparing string-net codes by distillation; it does not establish them.

## 5. Experiment proposal

`analysis/PHOTONIC_FIBONACCI_PROPOSAL.md` contains two experiments:

- **Experiment 1:** the four-strand Fibonacci/Jones register in one photon. It gives the mode map, the Mach-Zehnder layout with arccos(1/phi) splitters, Hadamard-test readout, exact targets, and the error budget.
- **Experiment 2:** the SU(3)_1 modular group on an OAM qutrit, with the R^3 = 1 test of the family rotation.

Its scope statement is explicit: no topological protection, and no computational advantage.

## Status

Not a theory of everything. The cosmological constant is now located: it needs a compactification with about 100 or more flux cycles, which the K3 x T2 construction (and its dual) does not have.
