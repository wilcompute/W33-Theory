# Physical discriminators: dynamic vacuum, real-time curvature, shared photon tests

30 December 2026. Baseline 136acf3f (Life 0.69, parallel Passes 13148–13151).
Preserved 154fa910 (reservation 13152). Reviewed the parallel rounds and
Life sections waves/blocks/sum/rest; 13151's substantive report is its
Life rest section. Its variational gravity, molecular, round-block,
and area results remain credited and scoped.

Nine standalone verifiers, proofs and JSON:
- [vacuum](vacuum.md): exact local supersymmetric parent for paired
  vacuum, full-frequency lattice response, inertial frame control.
- [observers](observers.md): nontrivial moving-source boosted area
  tomography, held-out speed, signed trace, coherent-state entropy
  obstruction and Gaussian relative entropy.
- [records](records.md): Heawood free-group basis, matrix tags,
  orientation-sensitive trace probes and genuine cube Bianchi test.
- [onephoton](onephoton.md): calibrated shared collision law and
  coherent-versus-stochastic phase control motivated by Ilya's question.
- [onephoton_hankel](onephoton_hankel.md): fully counted homogeneous
  memory dimension witness via actual Singer difference sets.
- [sphere](sphere.md): exact Hopf quadrature McKay continuum ladder,
  ultraviolet pathology and a rigorously converging shrinking-range
  doubled Wilson remedy.
- [photon](photon.md): positive-transfer spectral sharpness criterion,
  compact removable neutral dressing and noncompact reciprocal
  dielectric polariton.
- [photon_heavy](photon_heavy.md): non-removable full compact heavy
  polarization bridge with exact Schur level bounds.
- [chiral](chiral.md): directly interacting blocked high-pass kernels,
  actual five-charge local atoms, volume-uniform finite-coupling
  spectral relocation bounds and derivative-composite resolvent.

Replay in this directory:
```sh
for t in vacuum observers records onephoton onephoton_hankel sphere photon photon_heavy chiral; do
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python "$t.py"
done
```
All nine standalone entrypoints executed. JSON files record the
numerical comparisons; analytical proofs and primary literature are
in the Markdown reports. Tested a local comparator where appropriate,
not a completed physical theory. Whole-repository CI, optical hardware,
a fixed-finite-matter-mass compact Coulomb pole, full coupled chiral
gauge continuum, and autonomous Einstein dynamics remain open. No
claim that the one-photon-universe interpretation itself has a unique
empirical prediction; the restricted exchange and memory models do.
