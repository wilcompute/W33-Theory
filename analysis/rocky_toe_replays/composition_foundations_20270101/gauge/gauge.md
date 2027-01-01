# A multivalent SU(2) exchange relay with dynamically selected auxiliary sector

This extends the previous causal-holonomy packet's arbitrary Peter–Weyl tower and degree-two relay to actual shared-link and four-valent spin networks. It also extends its integer-U(1) CAR parity encoding to non-Abelian center parity. Latest parallel moving-blank commit 02f92615 studies a distinct, supplied wave-coin domain wall, not a reciprocal multivalent gauge field. The existing no-extra-fermion branch and B−L parity issue from Pass13197–199 remain relevant; the present SU(2) proof applies only to matter odd under the chosen gauge center.

## 1. Actual local recouplings, not independent scalar loops

On a bipartite graph orient each edge from one sublattice to the other. In normalized Peter–Weyl basis sqrt(d_j)D^j_mn(U), multiplication by the fundamental matrix element D^(1/2)_ab has coefficients

    sqrt(d_j/d_l) CG(j m,1/2 a;l m') CG(j n,1/2 b;l n'),

where l=j±1/2. Thus define a half-edge spinor A^(l,j)_a=(d_j/d_l)^(1/4) CG. Cutoffs retain only allowed input/output spins. Each vertex carries the ordinary tensor product of its half-edge spins; allowing source dual representations or using self-duality yields the same singlet subspaces in this bipartite convention.

At a plaquette vertex, one incident edge is traversed along its orientation and one against. For ordered corners (forward,backward) define

    C_v = sum_(a=±1/2) epsilon_a A_forward,a A_backward,-a, epsilon_+=1, epsilon_-=-1.

The epsilon factors come from the exact SU(2) pseudoreality relation conjugate(U_ab)=epsilon_a epsilon_b U_-a,-b. Therefore C preserves local spin singlets, even at multivalent sites. Compress the product over all corners onto matched half-edge labels; by the matrix multiplication and CG identities this is exactly the truncated Wilson **trace** W_p=Tr prod U along the plaquette (not the half-trace). This works simultaneously on multiple plaquettes, including shared links and nontrivial intertwiner multiplicity. Hermiticity and ||W_p||≤2 follow from SU(2) trace reality and compression.

We independently evaluated normalized spin network polynomials at twelve random configurations of actual SU(2) link matrices, comparing products by the trace with the CG corner result at incoming j≤1/2, outgoing cutoff j≤1 (no omitted output). Shared-link square pair: eleven spin-network states, four fundamental-cutoff inputs. Shared four-valent vertex: fourteen states, five fundamental-cutoff inputs, maximum singlet multiplicity three and sixteen intertwiner-changing matrix entries. Agreement ≤4.89e−15. This is not treating plaquettes as independent flux rotors.

### A subtle obstruction

Let s,t=±1 denote shifts of 2j on the two half edges. CG reciprocity implies (C_{s,t})†=s t C_{-s,-t}. Thus a naive Hermitian corner using the same real coefficient for all shifts cannot implement the whole Wilson operator: mixed up/down shifts need an extra phase. One possible Hermitian corner weights mixed shifts by i and equal shifts by one. But their products then acquire (-1)^(number of mixed corners/2), changing actual Wilson signs. In the shared-link example sixteen nonzero entries change sign; Frobenius discrepancy 2.748737 on each W. This phase problem was invisible on the old degree-two uniform-label square. A factorized per-half-edge phase repair cancelling at matched link endpoints cannot meet the required corner hermiticity for all four sign combinations: the corner cross ratio of the Hermiticity factors is −1, whereas factorized phases require +1. This last statement is restricted to phase-only local repairs on all sign combinations, not a no-go for arbitrary enlarged Hamiltonians.

## 2. Hermitian relay and a local selector

Attach a local flag qubit to each plaquette corner (distinct flags for distinct plaquettes even at shared vertices). Let H0 charge J_link per mismatched spin label at the two ends of a link and J_flag per neighboring flag mismatch around each plaquette. The ground space has matched spins and each plaquette flag uniformly zero or one. Gauge generators act only on matter/spin DOFs, so these penalties and every corner commute with Gauss exactly.

A local Hermitian perturbation is

    -h sum_(p,v) [ C_pv tau_pv^+ + C_pv† tau_pv^- + lambda X_pv ].

Every term flips one flag. At fourth order an off-diagonal logical flag change must flip all four corners of one plaquette, with no mixed plaquettes. If at a corner the C or C† action is chosen it shifts the two incident representation labels by ±1 in 2j; the lambda action changes no spin. In a matched final state, an edge cannot have only one side changed. Connectedness around the plaquette then forces all four corners to use the C action or all four to use lambda. There are no mixed histories. For accepted C histories, both endpoints of each changed link shift by the same sign, so all intermediate energy denominators depend only on the boundary of the already-flipped vertices, not on the spins or additional intertwiners. There are sixteen histories with boundary sizes 2,2,2 and eight with 2,4,2. The same counting applies to pure-flag histories.

Consequently the fourth-order off-diagonal logical operator is exactly

    -h^4 sum_p ( a I + b W_p ) X_p,
    a=(5/2)lambda^4/J_flag^3,
    b=(5/2)/(J_flag+J_link)^3,

where X_p flips the uniform plaquette flag. Without pure flag flips (a=0), the flag sector is not selected by the desired sign of the Wilson interaction. With a>2b, however, each a I+b W_p >=(a−2b)I. The X_p commute with each other and physical W_p. Even when W_p do not commute due to finite spin cutoff, the effective Hamiltonian in any other flag-X sector exceeds the all-X+ sector by at least 2h^4(a−2b) per negative flag, in operator order on the common physical spin Hilbert space. The resulting lowest **flag sector** is therefore selected energetically at leading order, not by externally choosing a cat-state eigenvector. This is a fixed-finite-graph perturbative statement; higher orders can mix these effective flag sectors but perturbation bounds ensure it is approached at small h after counterterms. Not an exact microscopic X symmetry or a uniform-in-volume limit.

## 3. Local counterterms

Lower-order self-energies are generally not constants. From a matched uniform-flag state, a single C flip costs Delta_C=2(J_flag+J_link), a single pure flip Delta_X=2J_flag. A local second-order counterterm is lambda²/Delta_X plus the label-preserving projection of C†C/Delta_C or CC†/Delta_C according to its flag. This leaves half labels and flags unchanged, hence commutes with H0, and exactly cancels P V R V P with R=Q H0^-1 Q. With second order canceled and no odd logical flag return, the fourth-order Schur operator before its counterterm is

    P V R D2 R V P − P V R V R V R V P.

All zero-logical-flag-change return histories use at most two corners (each individual flag toggles an even number of times). For disjoint nonadjacent corners their denominators add. The four irreducible interleavings have summed denominator
    (1/Delta_a + 1/Delta_b)^2/(Delta_a+Delta_b)
      =1/(Delta_a^2 Delta_b)+1/(Delta_b^2 Delta_a),
precisely canceled by the D2 insertion on the other corner. Therefore only single-corner and adjacent/same-vertex pairs survive. Their negative is a finite-range fourth-order correction on that local cluster, with projectors onto the unchanged boundary label data. This yields a constructive local counterterm recipe, not spontaneous suppression. It includes possible physical intertwiner matrices, not only energies. On the half-cutoff trivalent ladder the return blocks are diagonal. The unflag-biased ED below uses zero arbitrary extension of D4 off the ground space (only leading coefficient matters), not a compiled all-cluster local simulation.

## 4. Numerical tests

The four invariant sectors of the un-biased shared-link relay each have 256 states, four matched ground states. Fourth-order projected off-diagonal errors ≤2.23e−15. All 192 nonadjacent-pair controls cancel within 7e−18. Low eigenvalue scaled error at h=.02 ≤.003627. These use J_flag=J_link=.5. The biased shared-link model has 65,536 ambient states (independent flag and half-label parity patterns) and 16 ground states. Direct enumeration of paths contributing to the complete fourth order matrix gives 768 accepted all-CG flag histories and 768 pure-flag histories, zero mixed or wrong plaquette histories, residual 2.23e−15. Its disconnected return cancellation in 192 tests is ≤3.06e−16. At lambda=.8, a=8.192, b=2.5. The actual flag sector energy gap is 16.384 in h^4 units, rigorous lower bound 6.384. The two truncated shared-plaquette Wilson operators have commutator Frobenius norm 1.06066; the selector does not assume independent commuting fluxes.

## 5. Non-Abelian center parity can carry fermionic signs

For fundamental hard-core SU(2) matter at each vertex, Gauss invariance under the central element -I gives the exact identity (-1)^n_v=prod_e at v (-1)^(2j_e) (times a background parity if present). This applies also to virtual matching violations using local half-edge parity, and on the matched band each link has just one center parity bit. Multiplication by a fundamental link matrix flips that bit, even with simultaneous multiple representation channels and local recoupling. Hence the parity encoding from the previous Abelian packet extends using the already present non-Abelian electric labels.

Algebraic proof: write the fermionic edge Majorana bilinear as A_ij=-i gamma_i gamma_j. Together with an edge-bit toggle it maps between the occupancy sectors prescribed by center Gauss. The local parity-string toggle X_e prod_(earlier k sharing endpoint) Z_k has the same involution and (anti)commutation relations: distinct edge operators anticommute iff sharing one vertex. Any closed bit-configuration word toggles every bit an even number of times, so reduces with those relations to the same scalar in both algebras. A diagonal phase intertwiner exists on every connected parity-configuration component; its phase depends only on edge parities, not on spin magnitude or intertwiner labels. Occupancy-changing hopping includes its ordinary source/target projections and local spin matrix elements, and a magnetic loop needs the corresponding ordered Majorana-product phase. Because this relation holds on parity edges, arbitrary internal color/recoupling matrix amplitudes multiplying those edges retain the intertwiner. No extra parity link qubits required. The proof assumes one hard-core occupied mode per resolved site and appropriate center-odd matter; not all Standard Model fermions are odd under the weak SU(2) center, so a larger B−L or Spin(10) parity marker is still required.

Square, ladder and cube (16,128,4096 parity configurations) have no inconsistent phase words. The actual j≤1/2 two-particle shared-link SU(2) ladder has 71 gauge-invariant spin-matter states, 139 nonzero hopping and 76 magnetic entries, including 49 intertwiner-label-changing entries. Hopping is built from the same CG half-edge spinor contracted with a local fundamental creation/annihilator (matter factor normalized to unit ladder amplitude). The full site-major CAR and local-string Hamiltonians intertwine exactly (numerical residual zero), Gauss projection residual <5e−16, spectrum discrepancy <6e−15. Gauge group, hard-core statistics and proximity remain supplied. This is an exact encoding of interacting finite matrix elements, not a derivation of CAR from spinless bosons, realistic chiral matter, deconfinement, or a propagating photon.

## Replay and references

Run from this directory (NumPy, SciPy):
- OPENBLAS_NUM_THREADS=1 python multivalent.py
- OPENBLAS_NUM_THREADS=1 python center_car.py

Both write corresponding JSON and assert operator identities and perturbative coefficients. Relevant prior mathematics: [Raychowdhury, local electric flux-loop recoupling](https://doi.org/10.1103/PhysRevD.90.114503); [Raychowdhury–Stryker, loop-string-hadron dynamics](https://arxiv.org/abs/1912.06133); [Jordan–Farhi, arbitrary-order perturbative gadgets](https://doi.org/10.1103/PhysRevA.77.062329). The new construction is the directed flag + pure flag selector with its exact coefficient and shared-link/local-counterterm certificate, and the identified center parity reuse. It is not a priority claim for the known spin-network factorization or generic perturbative gadget technique.
