# Finite gauge-field counterexample: center-symmetric holonomy is not confinement

**Context and correction to Pass 12783.** The Pass 12783 report observes that the traceless diagonal SU(3) matrix H=diag(1,omega,omega^2) is exactly the center-symmetric holonomy and that Haar averaging projects out non-singlet colour characters. Both are correct algebraic statements. But the stronger phrase "QCD confinement performs colour filtering by itself" is NOT established by that finite character calculation. A vanishing fundamental trace of *one holonomy* is not equivalent to confinement, and full QCD with dynamical fundamental quarks does not have exact center symmetry.

## Explicit exact counterexample

On an LxM periodic square lattice, let all y-links and all interior x-links carry I_3; place H on the x boundary seam for every row j. The matrices commute, so each plaquette Wilson product equals I_3 and every contractible rectangular Wilson loop is I_3. Consequently each contractible fundamental Wilson trace is 3, independent of loop area: there is **zero Wilson area-law string tension** in this flat background. But the fundamental Wilson loop wrapping the x-cycle is H and has trace 1+omega+omega^2=0. H lies in SU(3) because det H=omega^3=1. The model has **a center-symmetric global Polyakov-like trace without local confinement**. The finite exact ring computation in analysis/toe_20261203_holonomy_not_confinement.py verifies 20 trivial plaquettes for an example 4x5 torus and the noncontractible trace.

**What remains valid.** Algebraically, Haar integration of an irreducible nontrivial character over its compact group vanishes. This projects onto trivial representations when applied to the appropriate gauge-invariant operator and measure. That identity is a representation-theoretic projection, not by itself a dynamically determined measure, a spectral gap, an area law, or a calculation of a QCD hadron observable. In pure Yang-Mills theory at finite temperature, center symmetry is an order parameter for deconfinement. With dynamical fundamental quarks, center symmetry is explicitly broken and the Polyakov loop ceases to be exact; see https://academic.oup.com/ptep/article/2024/4/043B02/7616923 and https://journals.aps.org/prd/abstract/10.1103/PhysRevD.103.014513 .

**Required physical test for the Pass 12783 hopping proposal:** insert colour hopping into an explicitly gauge-invariant lattice Hamiltonian or gauge-field ensemble, measure the gauge-dressed correlation, Wilson-loop or string-breaking response, gauge coupling and volume scaling. Do not replace that with a single fixed traceless link or a Haar group integral while claiming nonperturbative QCD confinement.

## A separate S3 branch diagnostic

The same script enumerates conjugacy classes of commuting pairs in distinct *pure-gauge* finite-group quantum doubles, giving torus ground-state dimensions D(S3): 8; D(C3): 9; D(C2): 4; D({e}): 1. This is a warning against assuming ground-state degeneracy must decrease under a subgroup transition: S3 to C3 produces 8 to 9 while squared total quantum dimension drops 36 to 9. A matter field that freezes one colour has stabilizer C2, and two different fixed colours have trivial stabilizer; therefore **a gauge theory coupled to that matter is not automatically pure D(S3)**. These are conditional subgroup comparator counts, not proof of a Higgs/condensation transition in the proposed rainbow model.

## Replay

Run python analysis/toe_20261203_holonomy_not_confinement.py. Exact modular exponents of omega and explicit permutations are used; no floating-point approximations or external dependencies. No claim is made about a full finite-temperature QCD path integral.
