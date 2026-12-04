# Pass 12795 round (Claude track)

Baseline 64a2f6de6 (Pass 12794). Literature: Hanada, Ohata, Shimada and Watanabe, arXiv:2310.01940 (higher-representation Polyakov loops; regimes T < 174 MeV Haar, 174-348 MeV fundamental-only, > 348 MeV all representations).

## 1. The photon frequency, measured directly (`explore_pass12795_omega.py`)
- **Method:** imaginary-time correlators along GFMC ancestry. Each walker carries its complex transverse amplitudes O(q) through resampling, and C(n) = <Re O*(TF) O(TF + n)>, with TF = 100 forward-walking generations at spacing 0.01, is the pure correlator <0|O^dag e^{-tau(H - E0)} O|0> (the importance factors cancel between the two ends).
- **The small-lag decay rate equals the f-sum value M1/S_T exactly in principle,** which is a built-in check.

| S | q | S_T | g^2 | omega (fit, 50 lags) | omega_SMA | c = omega/|k| |
|---|---|---|---|---|---|---|
| 1 | pi/3 | 0.285 | 1.75 | 5.51 | 5.28 | **5.5** |
| 1 | 2pi/3 | 0.457 | 1.90 | 9.71 | 9.89 | **5.6** |
| 2 | pi/3 | 0.514 | 0.97 | 4.19 | 4.24 | **4.2** |
| 2 | 2pi/3 | 0.833 | 1.04 | 7.80 | 7.86 | **4.5** |

- **One sharp photon saturates the f-sum rule:** the local decay rate stays flat (S = 1: 5.0-5.6 out to tau = 0.3), so the single-mode value is essentially exact.
- **The dispersion is linear, measured directly:** omega/|k| is the same at both momenta (S = 1: 5.5 and 5.6).
- **Electric coefficients:** U_eff = g^2 c = 9.6 (S = 1) and 4.1 (S = 2), in units with J = 4. The bare U is 0.5.

## 2. Static charges at L = 8: the Coulomb tension was finite size
S = 1, U/J = 0.125, photon-Jastrow guide, two independent seeds per separation (`explore_pass12794_coulomb.py`):

| r | E(r) - E(0) | 2[G(0) - G(r)] | U_eff = 2 dE / x |
|---|---|---|---|
| 2 | 1.74 +- 0.47 | 0.417 | 8.3 +- 2.2 |
| 4 | 1.68 +- 0.56 | 0.450 | 7.5 +- 2.5 |

- **Combined: U_eff^static = 8.0 +- 1.7,** consistent with the dynamic g^2 c = 1.75 x 5.5 = 9.6 (section 1).
- **The L = 6 value (12.3 +- 0.7, Pass 12794) was a finite-size effect** of a lattice with r <= L/2 = 3. The Pass 12794 tension is resolved.
- **Static and dynamic couplings agree:** alpha_static = U_eff/(4 pi c) = 0.116 +- 0.025, against alpha_dyn = g^2/4pi = 0.139.

## 3. The approach to the RK point: a guide re-check
S = 1, U = 0, L = 8. At each V/J, the energy-optimal guide decides.

| V/J | local Kg = 0: E0, g^2(q_min ... pi) | best Jastrow: E0, g^2 | adopted g^2(q_min) | 1.8 sqrt(1 - V/J) |
|---|---|---|---|---|
| 0 | -2.811 (biased) | -3.018: 1.76-1.87, flat | 1.8 | 1.8 |
| 0.5 | -1.3405: 0.61, 1.16, 1.23, 1.30 | **-1.3745 (b 1.0): 1.43, 1.17, 1.56, 1.49** | 1.45 +- 0.1 | 1.27 |
| 0.8 | **-0.5198: 0.73, 1.10, 1.23, 1.42** | -0.519 (b 0.6): 1.02, 1.17, 1.38, 1.44 | 0.87 +- 0.15 | 0.80 |
| 0.9 | **-0.2550: 0.74, 0.91, 1.13, 1.19** | -0.2503 (b 0.5): 0.89, 1.00, 1.13, 1.58 | 0.74 (L = 10: 0.60) | 0.57 |

- **At V/J = 0.5 the local guide's small-q drop was an artefact;** the Jastrow guide wins there.
- **Near the RK point the two guide families tie or the local one wins,** and both show the coupling falling at small q.
- **Net:** the infrared coupling decreases toward the RK point, roughly as sqrt(1 - V/J) (within ~15%), as in quantum spin ice.
- **Near V = J, g^2(q) rises with q,** because the RK-flat regime takes over above the crossover k* ~ c.

## 4. Spin 32 at bare coupling 0.09: alpha = 1/112
S = 32 (65 electric states per link), U = 0.0648, J = 4 (bare g^2 = 0.090, alpha_bare = 1/140), L = 6, 1500 generations, b = 0.12:
- **g^2 = 0.114, 0.111, 0.112 (+-0.003),** with a linear shape (0.49, 0.87, 1) and mixed estimates within 5%.
- **alpha = 1/112, a 24% truncation excess over the bare value.**
- **A QED-weak emergent photon is reachable** with links of order 10^2 states at bare coupling ~0.07-0.09, a measured point rather than an extrapolation. A 600-generation run gave a noisier, non-linear shape; the long run supersedes it.
- **Ternary arithmetic, a curiosity only:** 3^4 = 81 states (four-qutrit composite links, S = 40) would sit in this range.

## 5. Thermometer and the QCD partial-deconfinement window
Hanada et al. (arXiv:2310.01940, WHOT-QCD 2+1 flavours, bare loops) report:
- Haar-random holonomies below T1 ~ 174 MeV;
- a window T1 < T < T2 ~ 348 MeV where the fundamental loop is non-zero but higher-representation loops vanish;
- all loops non-zero above T2.

In that window, <chi_6> = 0 and <chi_3> = <chi_3bar> > 0 (real), so the Pass 12794 formula gives

**C_J^ann = A0 - A1 <chi_3> < A0.**

- **The partially deconfined window is where the code sector is better than filtered,** heading toward caging.
- **Exact annealed caging would need <chi_3> = A0/A1 = 1.008** (normalised <P_3> = 0.336) with <chi_6> = 0.
- **Not evaluated:** the paper gives no loop values in its text (figures only), and its loops are bare.
- **The prediction is falsifiable** as soon as the sextet and fundamental loops are tabulated.

## 6. Winding number around defects (`explore_pass12794_disclination.py`, winding table)
A path winding n times around a defect picks up U^n, so the loop amplitude is |A0 + A1 tr U^{2n}|.
- **90 degrees** (square lattice, odd degree): odd windings cage (1/120) and even windings are free (4.09). This is a colour Aharonov-Bohm half-flux: logical excitations circle the defect only in pairs of turns.
- **60 and 120 degrees** (triangular): windings n != 0 mod 3 filter, and n = 0 mod 3 are free.
- **45 degrees** (octagonal): partial (2.05) for odd n, caging for n = 2 mod 4, free for n = 0 mod 4.
