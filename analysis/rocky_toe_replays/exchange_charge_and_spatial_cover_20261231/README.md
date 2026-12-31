# Charge and spatial cover — 31 December 2026

Eight independent research directions after Life v0.123. Reviewed and reconciled both new parallel packages: 2b0d938/eabe97f (Life v0.124 exchange selection, stiffness, flavor, internal/spin-two obstruction, occupation graph tests) and 8bcb7c74 (Life v0.125 Pass13162 repair universality/current, scalar gravity sign and geometry growth). New claims L1580–L1598 distinguish their static results from actual quantum evolution. All new scripts replayed independently with exact parsed JSON on the research environment.

| Report | Main result |
|---|---|
| [exchange_rank](exchange_rank.md) | More general centered-edge Lie closure and exact anomaly controls, n4 is one member of a family |
| [stiffness_strain](stiffness_strain.md) | Actual orbital Hessian splits under strain, no common affine integer charge; real projector holonomy |
| [charge](charge.md) | Harmonic actions, nonlinear failure/formal dressed recovery, momentum-shear Berry control |
| [internal](internal.md) | Actual shared spin constituents encode independent external rotation and 3+2 internal control; SU5 enlargement, 600-cell rotation and local syndrome |
| [gravity](gravity.md) | Exact local linear first-class TT lattice, two propagating pairs at every nonzero mode, conserved tensor source Ward test |
| [flavor](flavor.md) | Microscopic real virtual biquadratic and chirality coupling, energetic orientation preference with degenerate signs |
| [space](space.md) | Four matching species induce rank-three diamond cover via closed route energy; conditional prime quotient statistics and spectral distinction |
| [photon](photon.md) | Quadratic aggregation, exact compact RK completion with zero source energy, conditional spectral soft-mode bound |

Run `python -B verify.py` to independently reproduce all eight reference certificates (NumPy, SciPy and SymPy; one BLAS thread per job). Deep native physical locality, actual gauge couplings, nonlinear stress-energy gravity, actual chiral flavor masses and compact acoustic quantum vacuum are not established. No full CI or local Windows machine execution for this pass; parallel changes preserved intact.
