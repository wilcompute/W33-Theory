# Gaussian Pascal mass chains and native symplectic spatial charts

## 1. Replace subset selection by actual subspace extension

The previous tetrahedral count model selected a pair of two-label subsets and reduced the ordinary Pascal row to one chain each of lengths 1,3,5. Here the raw states are all subspaces of F_q^(2m). Fix an m-plane L, and let U|S> sum the one-dimensional extensions of S, each with the SAME unit matrix element. Its transpose is downward incidence. On rank k,

    U^T U - U U^T = ([2m-k]_q - [k]_q) I.

Off-diagonal entries cancel because two k-planes with intersection k-1 have exactly one common extension and one common predecessor. Diagonal entries count the possible extension and contraction lines. The standard orthogonal symmetric Jordan chain construction follows by raising primitive vectors in ker U^T, and the squared step weights in a chain starting at rank r are

    w_i^2 = q^r [i+1]_q [2m-2r-i]_q,  i=0,...,2m-2r-1.

Established lattice result: M.K. Srinivasan, https://arxiv.org/abs/1104.1481 . Our application is the exact finite chiral mass comparator and its simultaneous relation to the spatial chart.

The stabilizer of L in GL(2m,q) acts on k-planes with orbit invariant r=dim(S intersect L). Orbit size is q^((m-r)(k-r)) [m choose r]_q [m choose k-r]_q. Transitivity follows from extending bases of S intersect L and its projection in V/L; upper off-diagonal shears change graph maps arbitrarily. The rank profile is 1,2,...,m+1,...,2,1. There is consequently exactly ONE chain of each length 1,3,...,2m+1 in the orbit-uniform subspace (m+1)^2 dimensions. Proof: for k<=m the previous rank has dimension k, U injective there by positive commutator, and each new primitive kernel contributes one unit direction. This elementary dimension proof does not require enumerating the enormous full lattice. Upgoing r+1 extension count [m-r]_q; remaining [2m-k]_q-[m-r]_q extensions preserve r. tower.py verifies the exact integer weighted up/down commutators for 24 cases, m=1..6, q=2,3,5,7.

Take a bipartite chiral Hamiltonian with off-diagonal block h I + lambda U. The eigenvalue magnitudes are singular values. In a chain of length 2j+1 its least positive gap at small h/lambda is h^(2j+1)/(lambda^(2j) q^(rj) [2j]_q!), with r=m-j. This follows directly from the highest power in the finite inverse geometric series. For m=2 the ratio of smallest times largest to intermediate squared tends to q^2/[4 choose 2]_q. Ordinary Boolean yields 1/6, binary subspace yields 4/35, ternary 9/130, quinary 25/806. It is NOT constrained by the earlier ordinary positive Pascal bound. All amplitudes in the incidence graph are positive before forming the chiral block; no phase frustration is necessary for this particular escape.

qpasc.py explicitly enumerates 67,212,1120 subspaces for q=2,3,5, testing exact commutators and selected subspace compression. Full raw singular spectra checked q=2,3. At q=3 and h=lambda=1 (unit direct matching and unit extension edges; no fitted parameter), the selected gaps largest to smallest are (1,0.0765072663771,0.00046881893036). Their ratio 0.08009396065 is below 1/6, close to but not equal to charged-lepton ratio 0.081335936. In particular measured mu/tau is about 0.05946, e/tau about 0.0002876, neither matches the unit model. We reject an identification with measured masses. PDG 2026 https://pdg.lbl.gov/2026/download/db2024.pdf . This is an algebraically distinct mass-hierarchy mechanism, not a fit or a claimed prediction.

## 2. Spatial dimension and number of chains arise from the same rank

Equip the same ambient F_q^(2m) with the standard alternating symplectic form. Choose Lagrangian complements. A transverse Lagrangian is the graph of a symmetric m by m matrix X. Translation X -> X+M is an actual symplectic shear. The additive chart rank is m(m+1)/2; its elementary adjacency differences rank one are precisely the graph Lagrangians meeting in dimension m-1. Symmetric rank-one generators span: e_i e_i^T and (e_i+e_j)(e_i+e_j)^T minus the two diagonals give every off-diagonal. The displayed integral coordinate basis is unimodular. Thus under this common finite-rank *construction*

    F = m+1,   d = m(m+1)/2 = F(F-1)/2.

The first rank with three chains really has three chart coordinates; rank 1 has two chains/one chart coordinate and rank 3 has four chains/six coordinates. This is a simultaneous algebraic relation, not an energetic selection of m=2, physical 3+1 Lorentz signature or extended volume. The finite chart and any global refinement, symplectic form, marked Lagrangian and Hamiltonian remain supplied.

For m=2, q odd, rank-one directions (a,b,c) satisfy ac-b^2=0 and nonzero; their number q^2-1. Fourier eigenvalue is q Z-(q+1), where Z counts projective roots of the dual binary quadratic form (0,1,2 unless zero). Nonzero rank-one dual forms have Z=1 and eigenvalue -1; split/non-split nondegenerate forms yield q-1,-q-1. q=3 orbit 27, degree 8, adjacency spectrum (8^1,2^12,-1^8,-4^6), direct pair/determinant checks q=2,3,5,7. The four integral lifts for q=3 are (1,0,0),(0,0,1),(1,1,1),(1,-1,1); their sum of outer products is [[3,0,2],[0,2,0],[2,0,3]], determinant 10. These lifts are choices for an extended periodic cover, not derived macroscopic propagation.

Prior repo comparisons: analysis/TOE_20261204_PASCAL_INCIDENCE_QUTRIT.md (different coefficient field, d^2=0 mod divisibility), analysis/2026-11-18_W33_dual_parabolics_H27_E6_gamma_GS_Hodge_BF_memory.md (symmetric-matrix parabolic radical), papers/life/sections/08u_pascal_exchange.tex (Pascal exchange and toroidal polyhedra), and our earlier Klein/twistor packet. The new connection is through the actual UP OPERATOR, not matching counts.

## 3. A purely symplectic selection repair (m=2)

The marked Lagrangian stabilizer in Sp4 differs from the GL parabolic. Its orbit sizes yield rank orbit counts (1,2,5,2,1): 11 dimensions, one length-five, one length-three and three singleton chains. parent.py verifies all orbit components from six native elementary symplectic generators and the direct positive orbit Hamiltonian sum(I-(P+P^T)/2). Adding one independent shear of the complementary two-plane changes the orbit profile to (1,2,3,2,1), but breaks the symplectic form. This motivates a repair retaining the form.

Let F be the full point/line incidence matrix of PG(3,q), and I its columns of isotropic lines. We use F F^T=(q^2+q)I+J. Central primitive subspace K=ker F has dimension q^2(q^2+1), which equals the number of NONisotropic lines. This does NOT identify their vector spaces. The projector P_K=I-F^T(FF^T)^(-1)F compressed to the 40 isotropic coordinates of q=3 has eigenvalues 9/13 (one), 1/2 (24), 1 (15). On the 90 nonisotropic coordinates the compression has eigenvalues 0 (15), 4/13 (one), 1/2 (24), 1 (50). Thus projection of nonisotropic line basis into K misses fifteen dimensions. Proof: the isotropic point incidence I I^T=(q+1)I+A, with A the generalized-quadrangle point adjacency, eigenvalues q(q+1),q-1,-q-1; diagonalize simultaneously with FF^T. General projected polar spectrum on K is q^2/(q^2+q+1) (one), (q-1)/(q+1) (multiplicity of q-1), 1 (isotropic null incidence multiplicity), and zero on the remaining primitive directions. These nontrivial eigenvalues are obtained by the nonzero spectra of X^T X and X X^T. The unique contrast state is P_K times the isotropic indicator vector. It is fully Sp4-invariant.

Add the positive central selector, only on rank-two states,

    [P_K D_iso P_K - q^2/(q^2+q+1) P_K]^2

where D_iso indicates actual isotropic lines. It commutes exactly with the incidence U and U^T: both kill K at middle rank (norm equality from commutator), and Sp4 commutes with both F and D_iso. Combined with the symplectic parabolic parent, its kernel is exactly one chain each 1,3,5. No symmetry-breaking extra shear is required. symplectic.py directly verifies for q=2,3,5, including q3 positive parent gap (9/13-1/2)^2=25/676=0.03698225 and complete selected mass spectrum. The central projector is high-support; microscopic low-degree generation remains open.

## 4. Transport test prevents identifying chart rank with common light cone

For each chart location L define its selected fiber. The actual symplectic shear carries both L and S. Covariantly moving both is an exact unitary identification of the fibers and preserves every incidence edge. Bare moving of the L label while leaving S fixed instead gives compressed overlaps. On the original GL orbit fibers, by irreducibility of the chain algebra these are scalars on lengths 5,3,1. For adjacent L,L' they are (1,(q-1)/(q(q+1)),-1/(q(q+1))); for disjoint they are (1,-1/q^2,1/q^3). These follow from normalized spherical functions of the Grassmann graph on 2-planes (adjacency degree q(q+1)^2, eigenvalues q^2-1 and -(q+1)); opposition functions use sum A0+A1+A2=J. See C. Godsil, https://www.math.uwaterloo.ca/~cgodsil/pdfs/AssocNotes3.pdf . transport.py verifies these matrices, plus explicit permutations transporting U exactly on each raw state.

In the improved symplectic-selected fibers the singleton is now the global invariant contrast, hence bare overlap 1 on lengths 1 and 5 while the length-three middle remains suppressed by the exact same scalar. This is a sharp dynamical distinction: bare geodesic exchange does not yield a shared propagation normalization, despite the common three-coordinate geometry and same parent masses. Co-moving transport repairs it at the operator level, but why it is uniquely selected (and supplies a Dirac rather than scalar band) is not solved. A finite chart or nine-state internal space is not a spacetime continuum, and no physical chiral fermions or actual particle mass have been established.

## Replay
All scripts standalone within directory, Python numpy/scipy. qpasc.py, tower.py, transport.py, parent.py, symplectic.py each emit same-named JSON; group wrapper compares frozen certificates.
