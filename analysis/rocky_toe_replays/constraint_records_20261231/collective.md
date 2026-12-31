# True orientation alignment and emergent bond frustration

This develops the Spin(4) parent of the dynamical_comparison_20261230 orientation packet, rather than duplicating the parallel 13155 falling-body and shared-light results (reviewed master e9f6437). The prior calculation certified aligned *block-average* energy, but left the true low-energy equilibrium undetermined because each sign has a two-fold multiplicity. Here all projected fourth-order eigenvalues, sign eigenspaces, and the unique bond ground's Schmidt spectrum are certified by rational arithmetic. The links remain supplied, matched two-pointer Spin(4)- and common-reflection-invariant interactions.

## Exact low-energy bond

On each cell take four Dirac pointers; use H_cell/J=C+D, with C the squared total six bivector generators, D=16-(sum K_i)^2, K_i pointer chirality. The dimension-four ground space splits into two uniform chirality sectors, each the two-spin-singlet multiplicity of four spin halves. As before O=P A P/(8 sqrt(3)), where A is the antisymmetric four-gamma determinant and P the cell ground projection. O^2=P. Each O eigenvalue is an orientation sign.

Couple cells with V=sum_i,a Gamma_a^(i,A) Gamma_a^(i,B), coupling energy g. Write dimensionless t=g/J. Ground H0=0, excited inverse R zero on the ground projection P_AB. Perturbative Feshbach reduction yields E_eff/J=t² T2+t⁴ T4+O(t6). All odd ground-to-ground words vanish by pointer chirality. The folded correction is required:
T2=-P V R V P=-I/3,
T4=-P V R V R V R V P - E2 P V R² V P,
where E2=-1/3. To see T2 observe a single pointer flip acting on a singlet creates a vector of energy 24J in each cell, and P Gamma_a Gamma_b P=delta_ab P by Spin(4) invariance; there are 16 terms with denominator 48. Thus the second-order term is scalar and cannot choose a lower multiplicity or sign.

The 16 ground states split by same/opposite uniform chirality-product r=0,15 (8 states each), invariant to all orders. Exact T4 commutes with O_A O_B, and its complete spectrum follows:

| r | eigenvalue | aligned multiplicity | anti multiplicity |
|---|---:|---:|---:|
| 0 | -1/54 | 1 | 0 |
| 0 | -11/1728 | 0 | 1 |
| 0 | -19/3456 | 0 | 2 |
| 0 | -1/216 | 2 | 0 |
| 0 | 1/432 | 1 | 1 |
| 15 | -1/216 | 0 | 1 |
| 15 | -13/3456 | 2 | 0 |
| 15 | -5/1728 | 1 | 0 |
| 15 | 1/432 | 1 | 3 |

The true lowest eigenstate is therefore aligned, unique in the effective bond, and its gap to the first excitation is precisely 7g⁴/(576 J³)+O(g⁶/J⁵). The lowest anti-aligned state lies at that gap, not merely a difference in uniform sign-block averages. The full finite Hamiltonian ground is adiabatically connected to the unique effective ground for sufficiently small nonzero g/J. No absolute orientation field appears. This is a relational sign, and not a statement that the dressed sign is strictly private.

The rational verifier builds integer spectral projections for local mask blocks, exact reduced resolvents for both cells, and independent rational ground columns spanning each chirality sector. Uses the Gram matrix rather than assuming orthogonal columns, checks T2, projects T4 and O, finds rational eigenspaces, computes sign multiplicities by traces of spectral projectors. Integer multiplication bounds prevent signed overflow. It independently checks the two full 4096-state invariant-sector Hamiltonians numerically at t=.2,.4,.8,1.2. At .4, the true minimum energy is -.05381109 J and <A_A A_B/192>=.99914041. At 1.2 the value is .99014317. The determinant observable is evaluated on the full physical state (on the ground subspace it coincides with O_A O_B). Opposite and non-uniform conserved chirality-product sectors are separated at weak t because they have no zero-energy states; the numerical finite-coupling scans compare only the two low-energy sectors. There is no volume-uniform remainder bound.

## Exact monogamy, and chain calculations

A surprise: the bond's unique fourth-order ground is a *maximally entangled pair of entire four-dimensional ground cells*, not a classical ferro Ising sign pair. Its single-cell reduced state is P/4, exact rational Schur trace in each chirality sector (off-diagonal uniform chirality terms vanish on tracing the other cell). Therefore the bond cannot be simultaneously minimized on two adjacent edges. For the bond ground projector Q, the adjacent two projectors satisfy Q_12 Q_23 Q_12 = (1/16) Q_12 on three cells and ||Q_12+Q_23||=5/4 (standard maximally entangled contraction, basis choices cancel from the norm). With E_min=-1/54 and gap Delta=7/576,
T4(12)+T4(23) >= 2E_min+Delta(2-5/4)=-193/6912.
This lower bound is strictly above twice the isolated-bond energy. Pairwise alignment is not automatically collective uniform ordering. O_1 O_2 and O_2 O_3 commute as observables, but their preferred maximal-entanglement ground projectors do not.

For a tree graph of cells with identical matched interfaces, up to an additive scalar the fourth-order low-energy Hamiltonian is sum_edges T4. The argument: cut any tree edge. For ground-to-ground words, crossing parity for each edge's four pointer positions must be all-even or all-odd (sum pointer chirality changes on either side is uniform). Thus fourth-order words are either a single edge four times, or two distinct edges twice each, at one fixed pointer on each edge. No odd total order survives. For two adjacent edges used twice, both outer cells return to their original chirality. Each outer cell remains in the energy-24 vector eigenspace between its two flips, allowing its gamma indices to contract to delta_ab times identity on its ground singlets. Thus the cross term acts only on the common central singlet multiplicity. Summing over pointers is invariant under S4 pointer permutations, which acts irreducibly on each 2D singlet (partition (2,2) by Schur-Weyl duality). The cross term leaves its chirality fixed and is scalar, with same scalar on both chirality blocks by common reflection. Disconnected edges similarly contribute only a scalar; folded terms are scalar since T2 and P V R² V P are sums of scalar edge terms. This proves the leading tree Hamiltonian for a fixed finite tree, not a uniform-in-volume perturbative estimate. Cyclic graphs may have different terms.

For path graphs n=2..7 the verifier diagonalizes this leading Hamiltonian on 4^n ground coordinates. Open chains show strong even-odd bond alternation. For n=6, the unique numerically isolated leading ground has alignment correlations
[0.903768,0.172872,0.828531,0.172872,0.903768].
For n=4 these are [0.919387,0.156509,0.919387]; n=3 has two equal .558148 correlations in a sampled ground vector. This is finite path evidence of dimer tendency, not a proof of spontaneous symmetry breaking or a thermodynamic phase. The exact frustration bound explains why an apparent ferro sign interaction in the block average cannot be directly interpreted as a simple spin Ising system. It also suggests a constructive next direction: encode larger orientation records in weakly coupled maximally entangled dimers rather than assume uniform orientation.

## References and scope

Bravyi, DiVincenzo and Loss, Schrieffer-Wolff transformation for quantum many-body systems, https://arxiv.org/abs/1105.0675 (degenerate perturbation theory and linked clusters); four-spin singlet subspace comparator https://doi.org/10.1103/PhysRevA.79.022309. Derivations and coefficients are for the supplied pointer parent; no independent spontaneous chirality in the universe, thermodynamic phase, exact dressed privacy, or full chiral gauge theory is claimed.
