# Plücker curvature, regular family hierarchy and interactive gauge controls

Continuation of master 00227a859efce9a4d6a2ce387b44a8cc0f76c089.
No new intervening parallel commits were present at initial check. Empty
Pass13112 reservation b263dc392836d759d3803994a6d4039ca0bacfd9 preserved.
All results are additive; the prior Pass13111 compact surface parity
bound and singular-quintic HYM analysis remain separate comparators.

Principal results:
- PLUCKER_CURVATURE.md: complementary minors repair the modular rank
  defect of spin3 curvature. Exact local CSS complex and a Pascal
  tetrahedral charge Hilbert polynomial. Both CSS distances scale at
  least linearly with odd refinement at fixed spin, by local exactness.
  The original missing local checks can act as bounded-support logicals.
- grav.md: scalar momentum carrier with actual reciprocal interactions,
  exact continuum ADM matter closure, fixed-lattice bent-frame defect.
- clock.md: short-cycle rank census and resonant ring dual stiffness
  with positive uniform lower bound; supplied massive ring mediator.
- prop.md: local electric/magnetic CRT dipole encoding in a mixed
  finite Villain spatial gauge patch and finite curvature stability.
- matter.md: genuinely regular stable mirror-free quintic bundle;
  fixed rational Higgs produces three exact singular-value exponents
  0,1,2 which survive positive HYM normalization.
- compact.md: native higher-form finite gauge sector with mobile
  point residues, uniform gap and restricted photon coexistence.

Replay from this directory (Python NumPy/SymPy/SciPy; Node.js):
```sh
python plucker_repair.py
python repaired_primary.py
python bounded_logicals.py
python missing_directions.py
python pascal_charge_hilbert.py
node grav.js
node clock.js
node prop.js
node matter.js
python compact.py
```
The helper files are finite_ternary_helicity.py (previous packet's
symbol and rank functions), primary_rank.py and bit_errors.py.
All ten entry points executed; numerical output tolerances may vary
with runtime. No repository-wide CI or hardware simulation was run.
Analytic theorem boundaries are documented in each report. The
stable Higgs direction/regular modulus, loop mediators, compact
gauge presentation and canonical actions are supplied, not selected by
a derived universal microscopic law. No observed mass prediction or
completed nonlinear physical TOE is claimed.
