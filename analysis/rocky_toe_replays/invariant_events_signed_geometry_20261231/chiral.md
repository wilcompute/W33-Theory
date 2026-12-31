# Odd-cylinder projective obstruction with true pair charge transfer, and a uniform collective topological escape

Previous work found an exact translation/PH obstruction for the one-dimensional pure-quartic five-charge density chain, whose single-cell neutral singlet is a projective Kramers representation. That exact singlet reduction relied on conserving each cell's local charge. Here we introduce genuine charge transfer while preserving the requisite local parity and spin. We also construct an independent, explicitly engineered two-dimensional topological-order model on the same physical mirror doublets, which accommodates odd geometry without dimerization. Neither construction yet couples successfully to the full interacting three-dimensional Wilson wall.

## 1. Local pair hopping preserves canonical PH on odd cylinders

Use the five complex anomaly-free charges q=(-9,-5,-1,7,8), each spinful. Onsite pure-quartic Hamiltonian is H_Q=H4+40(Q²+S²), with exact neutral even singlet ground doublet of energy −2 and gap d0=3−√3 to the other neutral even singlets. Canonical antiunitary PH c→c† on ten complex modes has square −I; all pure Majorana-grade-four Hamiltonians preserve it. The earlier density pair term is J[X_x X_y+4Y_x Y_y], X=n_0−1, Y=n_1−1−X/2.

Single-fermion hopping between two cells changes local fermion parity and requires staggered PH phases to preserve an ordinary real quadratic hopping term. Such a staggered sign assignment conflicts with an odd periodic circumference if all nearest-neighbor links are present. Instead take the genuinely charge-transferring interaction

 H_pair = t Σ_{<x,y>,f} (p_xf† p_yf + p_yf† p_xf),
 p_xf†=c_xf↑† c_xf↓†.

Every term is pure Majorana grade four (distinct modes), conserves global charge, and transfers charge ±2q_f between sites. It is a local spin singlet and preserves **each cell's parity and spin**, though it does not preserve each local charge. Under canonical PH, p_f†→−p_f, and the two minus signs in the intercell term cancel; no staggered sign or bipartite lattice is required. This works on odd periodic geometry. Each channel has norm one, so a bond has norm ≤5|t|; combined density/pair bond ≤10|J|+5|t|.

## 2. Exact physical-sector reduction with charge transfer

Because every onsite and intercell interaction commutes with each site's spin Casimir and parity, local even spin-singlet sectors remain invariant. They no longer have fixed local Q. Their dimension can be counted exactly: choose m=0,2,4 singly occupied flavors, with the others either empty or doubly occupied, and take the spin-singlet multiplicity in m spin-half factors, Catalan(m/2). Thus

 dim H_even,S=0 = Σ_{m even} binomial(5,m) 2^(5−m) Catalan(m/2)
                =32+80+20=132.

The verifier independently diagonalizes the local spin Casimir on all 512 even states and obtains exactly 132 zero eigenvectors. Canonical PH preserves this entire even-singlet space and still squares to −I. Every site outside this sector has odd parity or nonzero spin, hence S²≥3/4 and H_Q≥40·3/4−20=10. The ground inside is at most −2. On a lattice of maximal coordination z, remove all bonds touching an outsider site and compare to replacing that site by the neutral-singlet atom ground with the same rest state. As in the prior exact 1D reduction, its outsider-sector energy is at least the global ground plus

  12−2z(10|J|+5|t|).

For the degree-six cubic tangent graph this is positive whenever 10|J|+5|t|<1. Therefore the actual full fermionic ground lies in the exact tensor product of local 132-dimensional even spin-singlet spaces throughout this range, without freezing local charge. This proof uses exact invariant sectors and bond norms, not perturbative band projection.

### Odd transverse cylinders: exact fixed-coupling LSM conclusion with genuine hopping

Compactify y,z tangent directions to finite periodic odd lengths Ny,Nz, and keep x infinite (or take its length to infinity). A column contains odd NyNz mirror cells, so its onsite antiunitary PH product has square (−1)^(NyNz)=−1 on the exact local tensor space of dimension 132^(NyNz). This is a nontrivial projective antiunitary Z2 action on a column treated as one ordinary spin-site observable algebra; all individual parities are even, so the fermionic grading is inert in this reduction. Intercolumn interactions have finite longitudinal range and preserve one-column translation and onsite antiunitary PH. The generalized 1D projective-representation LSM theorem (Ogata, Tachikawa, Tasaki, https://arxiv.org/abs/2004.06458; related antiunitary theorem https://arxiv.org/abs/1808.08740) therefore forbids a unique fully symmetric gapped ground on the infinite longitudinal cylinder, for **every odd transverse cross-section** in the range above. This is an application of the established theorem to a microscopic model with genuine coherent local charge transfer, not a new proof of LSM. No restriction to a fixed charge per cylinder column is needed. On a finite periodic lattice with an odd total number of cells, canonical PH squares to −I on the full Fock space and all levels are exactly Kramers-degenerate. Even cross-sections remove the projective sign and are not covered by this specific obstruction.

The infinite-cylinder theorem holds for arbitrarily large but finite odd widths. It does not imply absence of a genuinely 3D gapped phase with topological order: topological sectors or symmetry breaking can accommodate this obstruction. It constrains a translation/PH symmetric unique gapped mirror-only construction on every such quasi-one-dimensional geometry. Coupling to Wilson bulk modes or single-fermion hopping changes the exact local-sector assumptions and is separate.

## 3. Actual collective pair transfer and zero elementary response

For two cells use the earlier density dimer, which has exact unique Bell-singlet ground with global gap >J/4 for 0<J≤.002. Adding all five pair-hopping channels preserves canonical PH and costs norm at most 5|t|; min-max therefore gives a unique spin-singlet neutral even ground with gap ≥J/4−10|t| whenever |t|<J/40. This is a pure-quartic Hamiltonian throughout, not a sextic or quadratic pairing construction.

At t=0 the ground has Q_A=Q_B=0. In the J→0^+ doublet-product Bell ground, the vacuum_A/full_B occupation component has amplitude −1/6 (as derived in previous exact Gram basis). Pair transfer of one chosen flavor from this component reaches a configuration with two equal-flavor particles on A and corresponding holes on B. No other neutral parent with an additional pair on A and missing pair on B can lead to that same final configuration: it would require two flavor charges to sum to zero. Thus the pair hopping acts nontrivially on the limiting Bell singlet and transfers charge. For sufficiently small positive J, the exact dimer ground is close to that singlet and the matrix element remains nonzero. At t=0 local sectors are conserved, so isolated-ground perturbation gives

 Var(Q_A)=t² ||Q_A R_J (H_pair/t)|ψ_J>||² + O(t³)>0

for sufficiently small nonzero t, where R_J is the positive reduced resolvent above the t=0 dimer ground. Global Q=0 implies <Q_A Q_B>=−Var(Q_A). The same perturbation gives a strictly negative second-order ground-energy shift and linear pair-hopping expectation via Hellmann–Feynman. This is real interacting charge transfer, not a change in arbitrary basis.

### Exact elementary-vs-pair spectral distinction

Independent local fermion parities commute with the full model, while a single c_x changes parity at x. Thus for a ground of definite local parity, offsite elementary Green functions G_xy(z) vanish identically at **all frequencies** for x≠y: their addition/removal intermediate vectors lie in disjoint parity sectors of a parity-preserving resolvent. At the same site, canonical antiunitary PH maps particle and hole Lehmann responses into one another; for a unique PH-invariant gapped ground, the zero-frequency normal matrix vanishes (the earlier staggered identity applies with all η=+1). By contrast pair operators preserve local parity, and their charged response is not forbidden across sites. The code computes the bosonic zero-frequency pair susceptibility matrix as the **sum** of addition and removal resolvent matrices, with charge ±2q. The nonzero cross-site response and nonzero local charge variance coexist with an elementary Green matrix that vanishes at zero frequency and is exactly site-diagonal at all frequencies. This gives a concrete selection-rule reason why elementary fermion invisibility does not imply no charge transport. It is not proof that the pair response is gapless or an electromagnetic current of a full gauge theory.

## 4. An explicit uniform higher-dimensional topological escape, independent of XX projection

The odd-cell obstruction need not be accommodated by explicit dimerization. A different supplied interaction on the same microscopic five-charge atom yields a translation-invariant topologically degenerate mirror layer. Let P_x be the exact local spectral projector of H_Q onto its neutral even ground doublet (finite-dimensional local operator). Define

 A_x=(3/√2)P_x X_x P_x,       B_x=(6/√2)P_x Y_x P_x.

From the exact projected density matrices, on the full local Fock space

 A_x²=B_x²=P_x,   A_x B_x=−B_x A_x,   [H_Q,A_x]=[H_Q,B_x]=0.

A_x,B_x are PH-odd, charge-neutral, spin scalar, parity even; each vanishes outside its doublet. They are explicitly supplied higher-order local operators (P_x is a finite spectral polynomial in the local atom); this is not claimed as a primitive quartic fermion term.

On each square tangent xy plane take the uniform projected Wen plaquette interaction

 H_Wen=Σ_x H_Q(x) − K Σ_{i,j} A_(i,j) B_(i+1,j) A_(i+1,j+1) B_(i,j+1), K>0.

Adjacent plaquettes have two anticommuting overlaps, diagonals same-axis overlaps, so all commute **on the full local Fock space**, including outside their doublets where these physical logical operators vanish. The four PH-odd factors make each plaquette PH even; gauge charge, spin and parity remain preserved. All plaquettes are locally supported, uniform under one-cell translations; they need not respect arbitrary spatial rotation, and choosing xy planes in 3D is anisotropic.

Inside the onsite doublet product, the plaquettes are exactly the ordinary spin-one-half Wen plaquette stabilizers. On a periodic Lx×Ly plane (Lx,Ly≥3), their relations over F2 correspond to coefficients c_(i,j) satisfying c_(i,j)=c_(i−1,j−1) and c_(i−1,j)=c_(i,j−1), because each site's X and Z parities must vanish. These shifts generate two parity classes if both circumferences are even, otherwise one class. The corresponding products are +I: each checkerboard class contains the same Pauli axis twice at every site; the all-plaquette product has Pauli phase (−1)^(2 Lx Ly)=+1, since each horizontal/vertical adjacency yields one ordering sign, whereas diagonal overlaps yield none. Therefore stabilizer rank is LxLy−2 for even-even and LxLy−1 otherwise. All plaquettes equal +1 simultaneously. Ground degeneracy is exactly 4 or 2, respectively.

Outside the doublet product at least one atom costs d0 and all plaquettes touching it vanish rather than lower the energy; all others are individually bounded below by −K. Inside the product each stabilizer violation costs 2K. Thus the exact physical ground space has the stabilizer degeneracy and full physical gap ≥min(d0,2K), uniform in system size. For even-even circumferences, a Hadamard rotation on one checkerboard sublattice maps plaquettes to alternating XXXX and ZZZZ, the checkerboard toric-code representation (sites correspond to edges of the rotated lattice). This is actual topological stabilizer order in the logical doublets, not just a ground-count coincidence. Odd circumferences give the familiar e/m-twisted version (twofold dimension). The enlarged topological ground degeneracy permits the projective symmetry obstruction to be accommodated without explicit dimerization.

For a cubic mirror-only model, stack identical xy planes uniformly along z with no interplane couplings. This produces a fully one-cell translation invariant but anisotropic layered stabilizer model; periodic Nz gives degeneracy 4^Nz or 2^Nz, with the same gap. It is not an isotropic 3D phase or a unique gapped state. The exact solvability uses engineered local projectors and no actual bulk Wilson coupling. Adding the real pair-transfer term to this model may perturb the gap, requiring a separate uniform stability argument; not done here. This provides a concrete higher-dimensional symmetry-preserving alternative to dimerization, without pretending to solve mirror decoupling by layered topological order alone.

## 5. Numerical and symbolic checks

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python chiral.py. Checks 132 even spin-singlet dimension, canonical PH square and exact atom covariance, full 20-mode (1,048,576 states) CAR pair transfer in the neutral even-even S_z=0 sector (2518 states). Six J,t controls: at J=.002,t=1e−5 analytic global gap ≥.0004, observed neutral even-sector gap .00088826285, variance3.11583e−15, pair expectation−4.99809e−8. Increasing t to .001 at fixed J gives variance3.11584e−11 (t² ratio agree2.1e−6). At J=.05,t=.5 numerical neutral even-sector gap .02185089, Bell overlap .9997417, variance7.77677e−6, pair expectation−.00249501. Fifteen pair charge-response matrices and three elementary normal responses (same-site diagonal magnitude ≤1.4e−13; crosssite identically forbidden); e.g. q=−1, J=.05,t=.1 cross pair susceptibility −3.87394e−6. Larger J,t are sector controls, not rigorous full-gap claims. Finally verifies exact local projected Pauli algebra and commutation with H_Q numerically against exact symbolic doublet identities, checks binary stabilizer rank and positive relations on 36 periodic Wen tori with sides 3..8. All assertions passed.

Primary references: projective LSM https://arxiv.org/abs/2004.06458 and https://arxiv.org/abs/1808.08740; lattice-homotopy higher-dimensional context https://doi.org/10.1103/PhysRevB.101.224437; Wen plaquette model https://doi.org/10.1103/PhysRevLett.90.016803; mirror anomaly matching https://arxiv.org/abs/0901.3402. The new results are the PH-compatible local pair-charge transfer route to odd-cylinder LSM and the explicit commuting physical-projector embedding of a topologically degenerate collective mirror layer. Neither is a full anomaly-free coupled gauge/Wilson chiral continuum.
