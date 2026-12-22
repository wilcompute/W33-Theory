# Pass 13078: the flux discretuum of the E6 x F4 vacuum falls 60 orders short of the cosmological constant; the U(2) bundle forces U(1)' charges 7 x (+1) + 2 x (-2), and the family construction survives with second flux -3; three natural de Sitter points have the gravitino near the quartic-zero scale; the one-photon Fibonacci register gets a Mach-Zehnder layout and error budget; across photons every braid generator is a 3-qubit gate

Script: `analysis/toe_pass13078.py` (reuses `toe_pass13077.py`), data `data/toe_pass13078.json`, test `tests/test_toe_pass13078.py`.

## 1. The cosmological constant: the discretuum is too small

- At all 18 natural de Sitter points, V = (0.16-8.2) m3/2^2 M_P^2 (median 2.1). The vacuum energy is generic, set by supersymmetry breaking.
- Reaching 1e-120 needs a cancellation (Bousso-Polchinski), i.e. about 1e120 flux vacua.
- The available fluxes are T2 gauge fluxes in the Cartan of E6 x F4, ten integers. K3 fluxes are the bundle, fixed by k = 24.
- With |n| below t (EFT control, t <= 1e6 at the dS points), N ~ 2.6e60. Reaching 1e120 needs |n| ~ 9e11.

**The vacuum count falls about 60 orders short. This vacuum does not solve the cosmological-constant problem, by counting or otherwise.** That is the sharpest form of the problem here, not a solution. A solution needs a larger flux lattice (for example the full heterotic lattice on a Calabi-Yau threefold) or a dynamical relaxation. Neither is built.

## 2. U(1)' charges from the U(2) bundle (13077 open item closed)

Bundle: V = (W x L) + L^-2, with c1(L)^2 = -2m (even K3 lattice) and c2(V) = c2(W) + 6m = 15. Riemann-Roch on K3 (chi = 2 rk + c1^2/2 - c2):

| c1(L)^2 | c2(W) | 27s with q' = +1 | 27s with q' = -2 |
|---|---|---|---|
| 0 | 15 | 11 | -2 (L trivial: no U(1)', invalid) |
| **-2** | **9** | **7** | **2** |

- **The charges are forced: 7 x (+1) + 2 x (-2). "All nine at +-1" (13060) is impossible.**
- 13060's mechanism survives. With E6-U(1) flux f1 = 1, the 16 index from the 27s cancels for **f2 = -3** (not -1). The 10 index is then -27, the same 27 chiral 10s as 13060.
- Per hyper the 10 index is -5 (charge 1) and +4 (charge -2), so at least six same-sign Delta pairs remain for the Z12.

## 3. Spectrum of the natural de Sitter points

Canonical masses use metric diag(1/2, 1/2) in log variables.

| s | t | m3/2 (GeV) | moduli (GeV) |
|---|---|---|---|
| 47.3 | 1110 | 2.2e3 | 1.4e4, 4.1e4 |
| 27.7 | 2.7 | 7.9e9 | 3.5e10, 2.0e11 |
| 24.5 | 24.5 | 1.3e10 | 7.2e10, 2.6e11 |
| 26.6 | 63.4 | 2.2e10 | 1.3e11, 3.3e11 |
| 10.4 | 8.8 | 4.9e14 | 9.7e14, 2.2e15 |

- Moduli are 2-10 times heavier than the gravitino at every point, so there is no cosmological moduli problem above about 30 TeV.
- **Three of 18 points have m3/2 within a factor 10 of mu0 = 4.9e10 GeV.** High-scale supersymmetry with tan beta = 1 gives lambda(M_S) = 0, so there the quartic zero can be the SUSY-breaking scale. This is consistency, not a prediction: tan beta = 1 is assumed, and the point is one of 18 sampled.

## 4. The one-photon register: layout and error budget

- The braid generators of the 4-strand Fibonacci register are decomposed into adjacent-mode Mach-Zehnder cells (Reck-type), with exact reconstruction.
- sigma1 is diagonal (phases only). sigma2 needs 7 cells, with splitting angles of 51.8 and 90 degrees. sigma3 needs 5 cells, one of them splitting at 51.8 degrees.
- 51.8 degrees = arccos(1/phi): **the golden ratio is the beam-splitter angle.**
- Bracket error for the knot (s1 s2 s3)^2 s1 under random cell errors (300 trials):

| cell error (rad) | 0.001 | 0.005 | 0.01 | 0.03 |
|---|---|---|---|---|
| relative error | 1.0% | 5.1% | 10.4% | 29.9% |

Integrated photonics at about 10 mrad gives about 10%. Calibration to about 1 mrad is needed for a percent-level Jones value.

## 5. Scaling: many photons

- In the path (golden-chain) basis each label is one bit. **Every braid generator flips only its own bit, controlled by its two neighbours: a 3-qubit gate** (verified at 7 strands, dimension 21 on 7 qubits).
- The fusion-space dimension grows as Fibonacci numbers (2, 3, 5, ..., 10946 at 20 strands), but the qubit count grows only linearly.
- One photon per qubit, with entangling gates (fusion-based or KLM), therefore simulates Fibonacci braiding efficiently. Jones evaluation at the fifth root is BQP-complete (Freedman-Kitaev-Wang; Aharonov-Jones-Landau), so this is universal quantum computing.
- **Precise limit:** it is a gate-model simulation, with protection only from ordinary error correction. Topological protection would need a physical Fibonacci phase, such as a Fibonacci string-net (Turaev-Viro) code, whose stabilisers are non-Pauli and cannot be prepared by Clifford fusion networks alone.

## Status

Not a theory of everything. This pass closes the U(1)' charges and gives the vacuum's mass spectrum, but it shows the cosmological constant is out of reach of this vacuum's discretuum by about 60 orders of magnitude.
