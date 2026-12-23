# Common helicity exchange: curvature locality, coherent tensor response, native compact patches

Additive TOE pass 2026-12-23. Baseline 6898190.

- [All-spin exchange and locality](HELICITY_LOCALITY.md): minimum local
  helicity bracket order, potential-vs-curvature normalization and source
  obstruction, exact primitive integer filter and F3 rank theorem.
- [Coherent native orientation](clock.md): 139944-node carrier/clock
  model, isotropic quadratic acoustic energy, supplied face completion.
- [Gravitational tensor](grav.md): metric-matched free ADM constraints,
  reciprocal stress-bath pole and causal-front tradeoff, conditional
  universal-source locking and continuous Vlasov closure.
- [57-cell autonomous sector dynamics](prop.md): section-free CRT Weyl
  hopping, connected finite physical graph and exact dark-state obstruction.
- [Localized family](matter.md): actual singular HYM comparison,
  global reduced maximal L2 family cohomology and boundary-domain gate.
- [Block compactification](compact.md): three symmetry-related native
  matter patches, blockwise activation barrier and reservoir alternative.

Nine new executable entry points run: helicity_exchange.py,
curvature_energy_response.py, qutrit_spin_penalty.py,
arithmetic_helicity_filter.py, clock.js, prop.js, matter.js,
grav.py, compact.py (NumPy/SciPy/SymPy, OPENBLAS_NUM_THREADS=1).
compact.py reconstructs the actual earlier augmented polar fibre via
the sibling polar_fugacity_arithmetic_20261222/augmented_hodge.py;
FIBRE_SOURCE optionally selects its prior copy. All JSON outputs supplied.
No full CI/hardware or complete physical TOE claimed.

Parallel reconciliation: master advanced to b25e26f (reservation for
Pass13111, no changed files in GitHub compare). Preserved reservation
as the parent; no unpublished Pass13111 results claimed.
