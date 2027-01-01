# Protected tree/cotree local constraints: overlap obstruction and dynamical repair

This extends the recent treecode, repairphase and closure modules in tree_record_collision_20261231 and the subsequent tree packet. Repo search "overlapping tree cotree code" yielded no direct matching results; no claim of exhaustive priority. Relevant established general context: [frustration-free Hamiltonians](https://pmc.ncbi.nlm.nih.gov/articles/PMC4988605/), [continuous symmetry constraints on quantum error correction](https://doi.org/10.1103/PhysRevX.10.041018). The following is a specific finite-model result, not the general Eastin–Knill theorem or a gravitational constraint derivation.

## Exact obstruction for partially identified edge modes

The six-mode code C consists of filled three-particle cut and cycle subspaces. Embed two copies on physically identified shared modes, retaining local constraints that select exactly three particles and that local code. Let P_A and P_B be the corresponding local code projectors, lifted using actual fermionic exterior signs. For any nonempty proper overlap subset S of the first cell, N_S counts its occupied modes. The leakage Gram matrix

    C† N_S (I-CC†) N_S C = Var_tree(N_S) I

holds at uniform weights. Indeed, first and second moments are operators of at most two-body order, so offdiagonal between the filled complementary Slaters vanishes; both branch means equal |S|/2 and counting covariance is the same, with diagonal 1/4, adjacent entries -1/16, opposite entries zero. The covariance kernel consists only of uniform vectors, so this leakage is strictly positive for every proper nonempty S. Explicit signed integer certificate tests all 62 subsets, including the leakage operator itself.

Suppose a composite state Psi is in both local code spaces. It must satisfy (N_B-3)Psi=0. But N_B=N_S+N_exterior, and N_exterior commutes with P_A. Applying I-P_A gives (I-P_A)N_S Psi=0, impossible by the strictly positive leakage Gram. This holds for entangled states with arbitrary exterior modes or auxiliary registers. It extends to arbitrary positive unequal rates, including diagonally phased weighted Slaters: each branch has full tree/cotree support and N_S is nonconstant on each (as certified at uniform weights); the offdiagonal first two moments still vanish in the complementary single-particle basis. Thus the leakage matrix is then diagonal with two strictly positive branch variances. This proof applies to any nonempty proper identification of the local edge modes; it does not exclude gluing via extra distinct modes, local number-changing codes, or subsystem constraints.

There is even a uniform quantitative lower bound in the unweighted code: all subset variances are at least 1/4. For any unit vector Psi in P_A, the orthogonal leakage of (N_B-3)Psi has norm at least 1/2. Because ||N_B-3||=3 and P_B annihilates N_B-3, ||(I-P_B)Psi|| >=1/6. Therefore ||P_BP_A|| <= sqrt(35/36)<1 independent of external state and the detailed second-cell code, as long as its particle count is exactly three. For the parent (I-P_A)+(I-P_B) this yields positive lower energy 1-sqrt(35/36). If an overlap graph has bounded degree d, summing pair inequalities gives an extensive lower energy at least number_of_overlap_pairs times this constant divided by d; thus large uniform glued networks cannot achieve a frustration-free limit simply by increasing size. 

## Exact joint parent spectra

Construct explicit fermionic isometries over every compatible total number sector. Unnormalized local occupation amplitudes are integers divided by four. The cross-Gram between lifted code spaces therefore has denominator 16. SymPy exact spectra of the squared singular values and exact kernels give the following minima over total number sectors:

| Shared modes | Squared largest principal cosine | Joint kernel dimension | Lowest sum of two defect projectors |
|---|---:|---:|---:|
| none | 1 | 4 (six particles only) | 0 |
| one edge | 1/4 | 0 | 1/2 |
| one face (three edges) | 81/256 | 0 | 7/16 |
| two opposite edges (comparator) | 1/16 | 0 | 3/4 |
| identical | 1 | 2 | 0 |

The joint parent gap to zero follows from the principal-angle spectrum of two orthogonal projectors. Face-sharing sector N=4 or 5 has squared cosines 81/256 once, 9/256 twice, 0 thrice. This is not a failure of code overlap arising from a missed fermionic sign. The absolute energy unit per projector is supplied.

## A nontrivial protected interaction without physically identifying modes

Retain separate six-mode cells A,B with parent H0=Delta[(I-P_A)+(I-P_B)], zero on their four-dimensional tensor product. Allow actual physical matched-edge hopping 

    V=-t sum_e (a_e† b_e + b_e† a_e).

The same matched transfer is diagonal under equal unitary cut/cycle basis rotations on both cells; this is not an operation obtained by compressing a logical Hamiltonian onto endpoints. Four-dimensional first-order compression vanishes because a hop changes local particle counts. Equal logical branches are exactly Pauli blocked, while opposite branches allow six transfers. A single transfer breaks both local constraints and costs 2 Delta. Thus second order gives diagonal energies (0,-3t²/Delta,-3t²/Delta,0). This is an actual emergent Ising entangling interaction, although it is not a gravitational constraint.

In the opposite logical sector each of six matched cut/cycle rails has exactly one particle, so the dynamics is the 64-vertex six-dimensional binary cube. Two opposite vertices are the exact unperturbed encoded configurations. All intermediate vertices violate both constraints, energy 2 Delta. The first offdiagonal logical transition occurs after six transfers. The 6! shortest histories and five denominators -2 Delta yield tunneling magnitude

    |J_eff| = (45/2) t^6 / Delta^5 + O(t^8/Delta^7).

Use actual full 64-state diagonalization independently checked against the seven-shell tridiagonal representation; at Delta=1,t=.025, mean energy/t²=-3.0018788, half splitting/t^6=22.5281314, encoded endpoint weight .99906072. For t=.05 it is 22.6125923; t=.1 gives 22.9507747. The two aligned codewords outside that cube are exact zero-energy eigenstates. The supplied parent is a projector over all six local modes; no low-body or microscopic constraint derivation is claimed, no global spectral gap or error transparency follows, and a six-hop logical exchange is not a substitute for a field-dependent gravitational shift. The result identifies a way to mediate nontrivial dynamics through distinct carriers rather than an impossible literal overlap. A proper finite gravity repair must replace these supplied interactions by constraints with auxiliary transport and verify closure on the enlarged physical spaces.

Replay: python projected.py; NumPy/SciPy/SymPy. All 62 subset Gram identities, 23 fixed-total-number projective overlap spectra (all exact rational) and five complete 64-state virtual-hopping comparisons independently checked.
