# Reciprocal vacuum, compact exchange, twisted frames, and temporal capacity
Research pass 2027-01-02 UTC; baseline includes Passes 13206 and 13207. The following investigations use the repository's prior results and primary literature. They are mathematical models with explicit assumptions and finite numerical controls, not experimental verification of the TOE.

|Front|Main result|
|---|---|
|mass|Physical supersymmetric dimer vacuum; bounded nonlinear gap comparison; quantitative soft-boson and reciprocal electric obstructions|
|gauge|Microscopically generated fourth-order Wilson kinetics, sixth-order scalar diagonal, eighth-order configuration dependence, charge vs dressed neutral spectral moments|
|gravity|Exact coframe jump decomposition and nonlinear graph twist; shared-metric and natural shift closure obstructions; curvature versus Regge action|
|clock|Holonomy-resolved matrix-log obstructions, dimension-independent interaction-time bound, paired clock orientation|
|flavor|Algebraic audit of line-instanton cancellation and ambient deformation obstructions|
|outside|Exact simultaneously optimal hybrid memory scheduling and resource frontier; closed purification record cost|

Each directory has its own report, derivations and references, Python replay scripts and frozen JSON. Run `python verify.py` or supply a directory or script name to replay a subset. Uses Python, NumPy, SciPy, SymPy, mpmath and standard library. All copied reference routines are credited in the respective reports. The previous scalar clock graph and generic paired quadratic vacuum are acknowledged as prior repo results, not claimed new.

No claim is made of observed mass predictions, a completed gauge-supercharge field theory, a massless interacting 3D photon pole, nonlinear gravitational closure, or a validated TOE.

Cross-platform numerical replay: the derived low-spectrum error subtracts near-degenerate Ritz eigenvalues and divides by t⁴ (smallest t=0.0125); only that diagnostic has a 2e−7 absolute comparison tolerance, while all other floating values retain the 2e−8 default and exact ranks/integers are unchanged. The cyclic clock uses the exact norm 2 at zero scale for even cycle length, avoiding an arcsine endpoint roundoff.
