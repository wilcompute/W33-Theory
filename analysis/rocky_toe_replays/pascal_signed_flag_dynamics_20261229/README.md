# Signed Pascal flag geometry, finite quantum dynamics and compact high-flux clusters
Research pass, 29 December 2026. Base Life v0.34 / 415247b2; concurrent reservation 6ef0081c preserved. Earlier parallel physics and record-cloud reports cross-checked in repo and relevant primary literature; not a full repository history replay.

## Key new structure
A maximal real rank-one frame of N=C(d+1,2) directions produces N+1 coherent probe flags. All 21 bonds in the d=3 K7 graph can have equal coupling magnitude, and the signed kinetic polynomial is exactly the DeWitt quadratic at the isotropic metric when the central spokes are negative. The same construction gives K4, K29 and K277 using planar, icosahedral, 28-line and Golay/Witt frames. It matches actual complete adjacency, not a proof of a toroidal oscillator or geometry selection. Phase periodicity and boundary analyticity forbid a fixed finite-copy observable from reproducing the full nonlinear target even at the momentum Hessian level on an open metric chart. A trimmed chart admits controlled finite polynomial approximation. Actual bounded pair dynamics creates quantum excitations from a mean-field stationary geometry; supplied Fierz–Pauli curvature and constraints have two TT poles, not an autonomous nonlinear derivation.

Other fronts: conditional Gaussian patch calibration and scale holonomy; fully correlated high-flux-cell clusters in compact U(1) via local Ginibre comparison plus crossing bound, exact Wilson flat/curl separation; protected seven-flag four-qutrit actuator; repaired intermediate clock erasures with shared work ladder and common-phase echo; mutable decoder and checking strategy under symmetric reversible resource exchange.

## Replays
All 11 entry points executed independently in the integration environment. Dependencies Python NumPy, SciPy, SymPy and Node.js.
```sh
OPENBLAS_NUM_THREADS=1 python pascal_flag_geometry.py
python flag_exchange_kinetic.py
node gravity.mjs
node frame.mjs
OPENBLAS_NUM_THREADS=1 python photon.py
OPENBLAS_NUM_THREADS=1 python photon_winding.py
node control.mjs
node control_echo.mjs
node temporal.mjs
node temporal_tangent.mjs
node ecology.mjs > ecology.replay.txt
```
Each has frozen JSON and a derivation report (temporal_tangent uses temporal.md); the full ecology log is compressed and hashed. No physical hardware or full repository CI tested. The proposed Hamiltonians, probe calibration, energy reference and ecology resource preparation remain conditional. The compact high-flux cluster theorem does not imply a Wilson perimeter law, no physical Newton scale or particle spectrum derived.

## Next independent research targets
1. Derive centre sign selection and native coupling geometry of the equal-magnitude Pascal signed exchange. Test whether tetrahedral/Heawood opposition, exceptional rank-one frames and protected flag actuator generate the actual Hamiltonian rather than merely allow it.
2. Develop a face-to-face local relational evolution of gluable metric charts, controlling finite-copy quantum fluctuations, boundary obstruction, lapse/shift constraints and nonlinear spin-two Ward identities. Compare conformal volume and shear modes and derive curvature instead of supplying Fierz–Pauli.
3. Convert normalized high-flux cluster suppression and flat/curl Wilson factorization into an actual positive lower bound on the curl-sector characteristic function; then establish fixed-coupling charge thresholds/dispersion.
4. Compile protected signed seven-flag exchange using physical pair and three-body controls with shared finite work ledger; verify circuit-level fault flags and recovery, including midpoint mediator and common control.
5. Develop a closed local reversible population with heritable decoding/checking, finite resource preparation and work storage, allowing environmental variation; test selection beyond supplied open ecology.
