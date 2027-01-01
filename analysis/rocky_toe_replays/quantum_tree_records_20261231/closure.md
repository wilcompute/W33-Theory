# Finite normal-commutator test on overlapping quantum tree parents

The tree record of d2a78136a/a8bc8fff is the filled negative band of the tetrahedral one-body Hamiltonian `-D^T D`. For tetrahedral displacement matrix D (vertices ±1 of positive product), write B for oriented vertex-edge incidence. D^T D=4 B^T B. Embed each tetrahedron in the edge Fock space of its union, with common edge modes identified, and use h_c=B_c^T B_c (common factor and sign removed). This is an actual local number-conserving fermionic comparator, not a proposal to identify the positive parent energies with full generally covariant Hamiltonian constraints. For quadratic generators dΓ(h), [dΓ(h),dΓ(k)]=dΓ([h,k]) exactly by the CAR. On the one-particle sector dΓ is faithful. Thus commutator nonclosure is not an artefact of Grassmann truncation. The analysis assumes independent lapse controls multiplying these local parents; it does not assume their controls implement gravitational normal deformations.

## Face-shared tetrahedra
For n cells c_i=(i,i+1,i+2,i+3), there are 3n+3 distinct edge modes. The first pair has two equal nontrivial principal-angle squared cosines 9/16; P=h_0/4 and Q=h_1/4 are projectors, and spec(PQP)={9/16 twice,0 seven times}. These are exact rational eigenvalues. The common dark space has dimension three for n=2..6 (exact stacked rational rank). Bracketing the two lapse generators gives an antisymmetric operator, but the next commutator [h_0,[h_0,h_1]] is independent of both original generators and that bracket (exact integer rank from 3 to 4). Therefore identifying only the first commutator as a shift cannot close even this minimal example.

Iterate brackets with the original generators, retaining independent matrix directions modulo 257 and 509 (both primes allowing sqrt(-1), though the integer commutators suffice). This yields certified lower bounds on the real compact Lie ranks of i h_c via complexification, not rational upper bounds:

| Cells | Edge modes | Lie rank lower bound at both primes |
|---|---:|---:|
|2|9|5|
|3|12|26|
|4|15|102|
|5|18|171|
|6|21|258|

The matrices share nontrivial common kernels; no claim of full controllability. For each chain of 2..8 face-shared tetrahedra, the left-nested bracket of all local generators has nonzero matrix entries linking edges touching the first exclusive vertex to edges touching the last exclusive vertex, nine nonzero entries in that block. Thus the initial lapse/first-shift ansatz fails, and adding arbitrary such Lie directions destroys a bounded-range local description in these examples.

## Exact all-length obstruction even on single-edge overlap chains
Take first cell (0,1,2,3), second (2,3,4,5); thereafter take (previous[1],previous[2],new_0,new_1). Consecutive tetrahedra overlap on exactly one edge; non-neighbors have at most one common vertex, hence no common modes. The two overlapping edges of every intermediate tetrahedron are adjacent, so their offdiagonal incidence Gram entry is ±1. Let a=(0,2), an edge exclusive to the first cell, and b=(last[0],last[3]), an edge exclusive to the final cell. The chain of nested commutators C_1=h_1, C_j=[h_j,C_{j-1}] has exact endpoint element

    (C_n)_ab = (-1)^(n-1) product of n incident-edge Gram entries = ±1.

Proof: the row indexed a of h_j vanishes for j>1. Only the ordered product h_1...h_j survives at that row; consecutive matrices have exactly one shared edge, so the endpoint product has exactly one nonzero path and no cancellations. This argument is independent of n; direct integer certificates ran through n=20. On a fermion Fock space the endpoint operator is nonzero in every nontrivial occupation sector, and on the single-particle sector the nonzero matrix element is already conclusive. Any fixed spatial-support radius and finite list of uniformly bounded-support operator generators cannot exactly span these commutators. The proof excludes the specified bare local-parent constraint architecture, not a projected/physical-subspace algebra, an algebra of constraints with noncentral operator-valued structure functions, enlarged link fields, or a different microscopic constraint.

## Route forward
The continuum normal deformation bracket generates a shift with field-dependent coefficients, not arbitrary edge-exchange matrices. A viable repair must produce a redundant frame with genuine gauge variables or a dressed nonlocal/perfect action, and show which long strings vanish as constraints on its physical subspace. Replacing commutators by a formal local difference algebra cannot by itself guarantee closure (finite pointwise algebras have no nonzero derivations: D(e)=D(e²)=2eD(e) for every primitive idempotent e forces D(e)=0). Relevant precedents: Dittrich/Bahr on [broken gauge symmetry in Regge calculus](https://arxiv.org/abs/0905.1670), [improved/perfect actions](https://doi.org/10.1103/PhysRevD.80.124030), Kato–Sakamoto–So on [lattice Leibniz obstruction](https://arxiv.org/abs/0810.2360). Repo search found the prior distinct SD matrix-vector-field closure in analysis/2026-12-02b_fourD_quotient_refinement_path_gauge_constraint_closure.md, plus earlier finite ADM nested-bracket obstructions; this work acts instead on the actual newly proposed quantum tree parents.

Replay: python closure.py; numpy, sympy. JSON exact integers/rationals except modular lower-bound ranks (which are exact finite-field ranks). This is an obstruction and a concrete operator family, not a new physical gravity derivation.
