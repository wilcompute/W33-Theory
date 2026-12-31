# Autonomous geometry and charge transport — 31 December 2026

Eight independently executed research fronts. Baseline Life 0.118, then incorporated both parallel commits e4aea651 and 830c2cda (Life v0.119: gauge-link erasure, color tilings, trine route recovery and nonlinear flux readout). The Pass13162 reservation is retained. The new paper section records separate model results, not established physical laws.

| Investigation | Result |
|---|---|
| [geometry](geometry.md) | Conserved graph tokens and native port recoupling; all-neighbor vacancy content spectrum and conditional finite coordination |
| [graph_anneal](graph_anneal.md) | Exact maximal-matching phase bound; exhaustive 2–6-cell orbits and finite dimer–complete-graph transition; actual quantum graph tunnelling |
| [gauge](gauge.md) | Dynamical gauge-invariant fusion rotor, reciprocal Casimir force and center-protected residual slopes |
| [photon](photon.md) | Error-transparent compact flux repetition block, quadratic suppression of noise-induced line broadening |
| [process](process.md) | Occupation, Gauss law and finite energy ledger select legal routes; nonmonotonic shell topology |
| [chiral](chiral.md) | Moving gauge-coupled three-site matter, controlled four-hop composite band including generated onsite detunings |
| [gravity](gravity.md) | Mixed TT/radiation lapse ambiguity and nonlinear uniqueness with oriented shear |
| [force_moments](force_moments.md) | Matrix susceptibility certificates and exact matched-moment infrared counterexamples |

All eight standalone bodies were rerun in a fresh directory; seven yielded exact parsed JSON and one (geometry) agreed within numeric tolerance. `python -B verify.py` repeats every entry point using NumPy, SciPy and SymPy with one BLAS thread per job. Full CI and hardware are outside this pass. Major limitations: edge availability, native contact selectors, local self energies, electric energy and matter representations supplied; no all-dimensional spacetime derivation, no fixed-resource gapless interacting photon proof, no completed anomaly-free chiral interface.
