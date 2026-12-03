# Pass 12786 round (Claude track)

Baseline bd87e2a64 plus the other track's 6ff608b98. They have taken up spin-1 quantum links: complete W = 0, 1, 2 sectors on L = 2, with a near-four winding-energy ratio at weak electric coupling that does not yet pass their three-observable Maxwell identity, and nearly Gaussian flux histograms with zero RK flux energy for L = 4-12, consistent with our soft RK photon.

## 1. The double-counting question: the X-photon is Higgsed at v_R (`explore_pass12786_su2v.py`)
Is the emergent X = T3_L + T3_R photon the Cartan of a custodial SU(2)_V (no extra boson)? Under the SU(2)_V Weyl reflection (T3_L, T3_R) -> (-T3_L, -T3_R) at fixed colour and B-L:
- **The logical charge flips correctly** (c -> -c on all 14 paired sites; e^c's partner nu^c is not a site).
- **The check space is not invariant**, for the original and balanced codes, restricted to the paired sites and with a nu^c site added. The checks are built from individual spinor sign bits and single out an electroweak bit.

The code carries U(1)_X but not SU(2)_V, so the X-photon is **not** an emergent SU(2)_V Cartan. The resolution comes from physics instead:
- **A massless X-photon is excluded at low energies:** neutrinos carry X = +-1/2 with Q = 0.
- **In the left-right completion <Delta_R> breaks it.** Delta_R^0 has X = -1 and (B-L)/2 = +1, so U(1)_X is broken and exactly Q = X + (B-L)/2 survives.
- **No double counting.** The code's Coulomb (X-photon) window can only describe physics above v_R ~ 1e10 GeV; below v_R the X-photon is Higgsed and the SM photon is the unbroken X + (B-L)/2.
- **Consistency condition:** at low energies the code sector must be gapped, which is what its deconfined (topological) Z3 phase is. Coulomb-phase code physics and the TeV-scale world cannot coexist.

## 2. Proton decay with GUT thresholds (`explore_pass12786_checks.py`, A)
Starting from two-loop-SM / one-loop-LR unification (v_R = 2.75e10 GeV, central tau ~ 5e33 yr), we added generic thresholds delta_i ~ N(0, sigma) to 1/alpha_L and 1/alpha_3 at M_U:

| sigma | median tau (yr) | P(tau > 2.4e34, Super-K) | P(tau > 1e35) |
|---|---|---|---|
| 0.5 | 5.0e33 | 0.34 | 0.21 |
| 1.0 | 4.6e33 | 0.41 | 0.35 |
| 1.5 | 5.4e33 | 0.45 | 0.40 |

The minimal parity-symmetric model is not excluded, but its proton-decay prediction is broad: roughly 40% of generic threshold choices survive Super-K, and a sizeable fraction lies beyond Hyper-K. Pinning it needs the actual SO(10)-breaking spectrum.

## 3. The QCD-locked GW hook mostly closes (part B)
With the 3D 3-state Potts latent heat (0.16 per vertex) and a sound-wave estimate:

| emergent scale / T* | alpha | Omega h^2 (beta/H = 1) | Omega h^2 (beta/H = 10) |
|---|---|---|---|
| 0.5 | 0.002 | 9e-17 | 9e-18 |
| 1.0 | 0.029 | 5e-12 | 5e-13 |
| 2.0 | 0.46 | 6e-8 | 6e-9 |

NANOGrav needs ~1e-8. A weakly first-order emergent transition at the QCD scale falls short by 1e3-1e4 unless the emergent energy scale is about twice T* (a genuinely strong transition). As a PTA explanation the hook is closed for the weak case.

## 4. LRSM quartic positivity benchmark (part C)
A tree-level benchmark (lambda_1 = 0.13, lambda_3 = 0.5, rho_1 = 0.1, rho_2 = 0.05, rho_3 = 0.5, alpha_1 = 0.1, alpha_3 = 1, others 0) is bounded below: min V4/|fields|^4 = 0.081 over 400 random-start minimisations. This is a numerical check of one point, not the analytic conditions of arXiv:1907.07153.

## 5. The stochastic-matrix-form mapping is exact (part D)
On the L = 2 spin-1 zero-flux sector (146,327 states), H_SMF has ground energy -5e-15 (K = 0.5) and -6e-15 (K = 1.0), with ground-state overlap with sqrt(pi) equal to 1.00000000. The classical Monte Carlo results of Passes 12784-12785 (Coulomb window K_c ~ 1.45, soft RK photon, gap above K_c) are therefore exact statements about this quantum Hamiltonian's ground state.

## 6. Still open
- **Beyond the RK point (linear photon):** needs quantum Monte Carlo; the other track's flippability-biased L = 4 projection is the closest existing tool.
- **The code sector above v_R:** which phase it is in between v_R and M_U (Coulomb or deconfined), and whether that matters for unification.

> Corrected in Pass 12787: Delta_R^0 has Z3 charge c = 2X mod 3 = 1, so its condensation is charge condensation: the low-energy code sector is in the Higgs phase (gapped, trivial, no light anyons), not the deconfined Z3 phase. The no-double-counting conclusion is unchanged.
