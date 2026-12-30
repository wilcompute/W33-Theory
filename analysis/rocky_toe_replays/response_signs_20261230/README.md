# Response signs, compact scale closure, and active records — 30 December 2026

Baseline cd7c9645 (parallel Pass13147, Life 0.64); preserve reservation
eb2a2bbe (Pass13148). The latest parallel pass recovers linear static
Newton and equal length/clock variation on a supplied Regge action,
finds the opposite conformal-gradient sign in the electron sea, and
estimates hydrogen molecule binding on A15 with a calibrated nuclear
cloud. These are valuable comparators, not a derivation of gravity or
the proton. This packet focuses on independent more discriminating tests.

Eight standalone scripts:
- [sea](sea.md): exact all-amplitude conformal filled-sea sign and
  matched local oscillator opposite sign; 120 random matrices, native A15.
- [gravity](gravity.md): compact scale Ward identity, factor-two nonlinear
  obstruction and radiation-like compensator necessary condition.
- [mckay](mckay.md): 14 actual finite SU(2) groups, original-space Hermitian
  regulator, obstruction to dense group refinement.
- [mckay_orbits](mckay_orbits.md): multi-orbit central blocks and exact
  commuting criterion.
- [photon](photon.md): finite-coupling compact Higgs counterexample to
  rare-monopole/perimeter photon diagnostics; visible spectral gap.
- [chiral](chiral.md): arbitrary fixed-rank chiral freeze no-go, Fibonacci
  census and matrix Lehmann bound; actual two-layer interacting atom.
- [engine](engine.md): all-orders equitable-depth observational equivalence
  versus local geometric/phase identification by intervention.
- [extra](extra.md): passive orientation blindness versus active coherent
  record tomography of all Abelian Heawood cycles.

Replays use Python, NumPy/SciPy, and where indicated SymPy. Run each
script in this directory with OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1.
JSONs contain the frozen numerical evidence; gravity_independent.json
is a separate direct-deficit numerical control, not another Python script.
All eight standalone entrypoints executed successfully in the current
research pass. The source reports give primary references, analytic
proofs and each experiment's limitations. No full repository CI or
hardware test, no claim of a completed physical TOE.
