# Hermitian Dirac–McKay regulator across the affine ADE families

## Intake and sources

Read the preceding Rocky packet `analysis/rocky_toe_replays/constrained_geometry_20261230/extra.md` (master da71677f6) and incoming parallel `analysis/PASS13147_ROUND.md` (cd7c9645e). The prior exact 600-cell construction has scalar and spin-twisted adjacency commuting and a doubled Hermitian singular-value comparator. Parallel 13147 develops variable lengths, curvature, clocks and imperfect round-world recovery, using supplied Einstein equations. The present packet asks whether the exact finite subgroup construction extends and whether the doubling can be avoided on the original spinor Hilbert space. The classical McKay correspondence is not a new theorem here. Background: J. McKay, *Graphs, singularities, and finite groups* (1980), https://www-users.cse.umn.edu/~reiner/ReadingSeminars/McKaySeminar2016/McKaysOriginalPaper.pdf; Barnes, Benkart and Halverson, *McKay centralizer algebras*, https://doi.org/10.1112/plms/pdv075 (also https://arxiv.org/abs/1312.5254); Wulf Rossmann, *McKay's correspondence and characters of finite subgroups of SU(2)*, https://arxiv.org/abs/math/0307121; Bär, *The Dirac operator on space forms of positive curvature*, https://www.jstage.jst.go.jp/article/jmath1948/48/1/48_1_69/_article/-char/en.

## 1. The general joint spectrum, including degenerate scalar characters

For any finite subgroup G of SU(2), take an inverse-symmetric real central convolution A with coefficients w(g). Let K=A tensor I2 and B=U†KU, where U is multiplication by the defining representation S(g) on each site. A acts by scalar λ_i on irrep V_i of dimension d_i:
$
\lambda_i=d_i^{-1}\sum_{g\in G} w(g)\chi_i(g).
$
For each pair of irreducible sectors, the simultaneous central projections P_i tensor I and U†(P_j tensor I)U commute, with overlap rank
$
\dim E_{ij}=d_i N_{ij}d_j,\qquad N_{ij}=[V_i\otimes S:V_j].
$
To see this, identify functions on G tensored with S with the regular representation whose one regular action acts on V_i and other action couples it with S. Centrality gives the commuting projectors in these two decompositions. In V_i tensor S the V_j sector has dimension N_ij d_j and the spectator regular-factor multiplicity is d_i. Equivalently evaluate joint projector traces by character orthogonality. Thus D=(B-K)/s is a signed directed McKay-edge operator with eigenvalue (λ_j−λ_i)/s. Self-duality of S makes N symmetric. This argument resolves individual irreps even when λ_i=λ_j. Using only scalar eigenvalues in such cases can lose the McKay graph.

The verifier constructs each subgroup from its quaternion coordinates, independently multiplies every pair, partitions conjugacy classes, diagonalizes one generic Hermitian element of the *entire* class algebra (including i(C−C†) to resolve conjugate irreps), extracts characters and N, and compares every full joint projection overlap with d_i N_ij d_j. It then verifies commutation of all pairs of projected central components. Fourteen controls are C5, C6, C9, C10, C20, Dic2, Dic3, Dic4, Dic5, Dic8, Dic12, 2T, 2O and 2I. They reproduce affine A, D, E6, E7, E8. Maximum joint-overlap discrepancy 3.197442310920451e-13. Character calculations are floating-point with integrality and projection-residual assertions, not an exact arithmetic census.

## 2. An exact shell-dependent obstruction and repair

A nearest shell is defined by the largest quaternion scalar component below 1. The closest neighbors of Dic_n, n>2, are in its cyclic subgroup, hence its nearest-neighbor graph has **two disconnected components**. The two great circles do not communicate under that rule. Adding the trace-zero shell (weight 1/8 in the tested controls) connects them. This may incur coordination growth; it is not a bounded-local-degree spatial refinement.

If G=C_n with odd n, any real inverse-symmetric convolution satisfies λ_j=λ_{−j} for the one-dimensional character labels. The irreps (n−1)/2 and (n+1)/2 are consecutive and mutually conjugate, so their directed McKay edges have D=0. Thus the two exact zero modes cannot be removed by changing *any symmetric central weights* on odd cyclic groups while keeping the D difference construction. Five cyclic tests give two zero modes for odd orders 5 and 9, none for even 6, 10 and 20.

The exceptional 2O nearest graph has **16 exact zero modes** from the equal-eigenvalue edge joining the four-dimensional spin-3/2 representation to the two-dimensional representation pulled back from S4/V4=S3. On the nearest π/4 shell both characters vanish: the former is sin(4θ)/sin θ, the latter is a transposition character of the standard S3 doublet. Their tensor edge is the short arm of affine E7 and contributes 2*4=8 in each direction. The 8-element π/3 shell gives characters −1 on both irreps, hence central eigenvalue contributions −2 and −4, respectively. With its weight 1/8 the previously degenerate pair becomes (−1/4,−1/2).

Full affine E7 chain, with irreducible dimensions (1,2,3,4,3,2,1), has nearest scalar eigenvalues (6,3√2,2,0,−2,−3√2,−6); branch dimension 2 at central dimension 4 has λ=0. Added π/3 shell contributes (8,4,0,−2,0,4,8), branch −4, in central eigenvalue units before weighting. Therefore every edge difference is nonzero at weight 1/8. These exact values follow from finite group characters (or tensor product recursions from the spin/fundamental character), and agree with direct numerical reconstruction. The nearest 2I and 2T already have no zero modes.

## 3. Truly Hermitian finite-range regulator without doubling

Define the trivial central eigenvalue k and the irreducible defining eigenvalue f, and set s=(k−f)/(3/2) for the intended lowest dimensionless energy. The calibrated scale is a supplied choice, not an independently derived physical energy scale. Let
$
W=((k+f)I-K-B)/s, \qquad H_r=D(I+rW).
$
The invariant W is symmetric under interchanging K,B. Since they commute, H_r is Hermitian on the *original* complex dimension 2|G|, not a singular-value operator that requires doubling. H_r has exactly signed energies
$
E_{ij}=\frac{\lambda_j-\lambda_i}{s}\left(1+r\frac{k+f-\lambda_i-\lambda_j}{s}\right).
$
On the trivial/defining directed edge pair W=0 and H_r has +3/2 and −3/2, each multiplicity 2, exactly. Symmetry N_ij=N_ji preserves the overall signed spectral symmetry. If W>0 on every other joint sector and none has D=0, then for
$
r>\max_{(i,j)\text{ not target}}\max\left(0,\frac{(3/2)/|D_{ij}|-1}{W_{ij}}\right)
$
all other absolute energies exceed 3/2. Operator range is at most two steps of the supplied (possibly repaired) graph. In each tested nonabelian control this affine W passes the required positivity and exact-kernel tests numerically. The exact E7 table above and the earlier exact E8 table make those two cases algebraic; for 2T the exact table is the trivalent affine E6 tree with central λ=0, defining arm (4,8), others (−2,−4) and (−2,−4).

|group|original nearest zero modes|post-repair spurious nonzero levels below 3/2|Hermitian threshold|
|---|---:|---:|---:|
|Dic2|0|12|1.000000000|
|Dic3|0|12|4.666666667|
|Dic4|0|28|6.228983708|
|Dic5|0|36|0.419564406|
|Dic8|0|60|3.893772180|
|Dic12|0|92|24.731526485|
|2T|0|32|0.190476190|
|2O|16|80|0.967253463|
|2I|0|160|0.224922359|

For 2I, r=0.24492236 gives first absolute distinct energies 1.5, 1.6059017, 2.57500332, 3.45673797. At r above threshold no other levels occur below the intended quartet, but this does not match all continuum S3 Dirac multiplets. Exact kernel dimension of W is 4 in these examples, not a blanket claim for all central shell choices. If affine positivity fails for other weights, a range-four nonnegative product of squared distances to (k,f) and (f,k) in the joint plane supplies an alternative W, and D(I+rW) has range five. That fallback fails if unwanted joint sectors share the target spectral pair or have D=0. The code includes this conditional option but all the listed successful cases use the simpler range-two regulator.

## 4. Why larger finite subgroups cannot give a continuum S3

A fundamental geometric limit emerges independently of the spectral regulator. The classification of finite subgroups of SU(2) permits cyclic groups, binary dihedral groups, and the three exceptional groups of orders 24, 48, 120. An unbounded sequence of finite subgroups therefore has an unbounded cyclic/dihedral subsequence. A cyclic subgroup lies on one great circle in the unit quaternion S3. There exists a point orthogonal to its entire two-plane, hence its nearest sampled point is at distance π/2 or more. A binary dihedral subgroup is contained in two orthogonal great circles. A point equally split between the two orthogonal planes has maximum scalar product at most 1/√2 with either circle, and no subgroup point is within π/4. These bounds are invariant under conjugation and rigid motion. Thus any sequence of finite SU(2) subgroups with increasing cardinality fails to have covering radius tending to zero. This rules out a direct geometric refinement strategy, not arbitrary graph approximations of S3. The grown spherical worlds in parallel 13140–13147 remain relevant precisely because they are not simply larger finite subgroup vertex sets. A strong next target is a refined group-equivariant mesh with full equivariant spectral decomposition (rather than group regularity), preserving McKay representation labels while allowing spatial refinement.

## 5. Replay

Run `OPENBLAS_NUM_THREADS=1 python mckay.py` (NumPy and SciPy). All assertions passed; frozen mckay.json contains the full 14-control McKay adjacency tables and all numerical values. Maximum signed-spectrum residual 7.37188088351104e-14. This is a finite-dimensional algebraic/spectral result. No autonomous geometry growth, interacting photon, chirality, exact continuum Dirac tower, or measured particle mass claimed. The scale and central shell weights remain supplied choices.
