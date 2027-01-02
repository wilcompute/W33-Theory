# Reciprocal dimer matter, autonomous clocks, charged geometry and minimal temporal history
Research pass 2027-01-02 UTC. Baseline f5bffe631, including completed Pass 13205 (171911000). The parallel results are reviewed in flavor/README.md; no existing code or evidence was removed. The following independent investigations are reproducible using Python (NumPy, SciPy, SymPy) and the supplied frozen JSON. No hardware test.

|Front|Files|Main result|
|---|---|---|
|Autonomous clock|clock/autonomous.py|Exact graph criterion for selecting an interior Dicke count, autonomous five-branch selector, correlated SU(2) clock and infrared spectral constraints|
|Mass and reciprocal source|mass/dimer_vacuum.py, quantum_dimer.py|Physical filled dimer reference, cubic low energy with exact zero-node inertia, local lapse and actual quantum Z3 control|
|Compact gauge|gauge/mobile.py, charged_rk.py, activation.py|Charge-assisted connectivity and real local activation, loop history coefficients, RK neutral-weight bound|
|Finite gravity|gravity/shift_flux.py, shift_pullback.py|Actual geometry shift obstruction and exact reciprocal spatial relabeling with retained physical stress|
|Flavor|flavor/full_balance.py, q_limit.py, rank_hierarchy.py, phase_tree.py|Full joint kinetic ruler, complex covariance, exact inverse-q rank hierarchy and isolated phase obstruction|
|Temporal process|outside/cut_memory.py, cut_census.py|Exact optimal coherent memory at every cut, fixed-cut classical cost and joint two-slot census|

Replay: `python verify.py` or `python verify.py mass gravity`, using deterministic seeds and single-thread linear algebra. Numerical tolerances are used only where floating computation is appropriate. See each README for explicit assumptions, proofs, comparisons to earlier repository research and primary literature. The copy of upstream_size.py is from the parallel repository code and used as an import in the flavor controls; its standalone historical runner has been omitted.

No claim is made of observed Standard Model mass prediction, a physical cosmological constant, an interacting 3D photon pole, nonlinear finite gravitational constraint closure, or a complete TOE.
