# Exact exceptional Yukawa algebra from the chiral monad: three geometric orbits, one residue, and the kinetic-mixing requirement

[Pass13191](https://github.com/wilcompute/W33-Theory/commit/3cf0473ff44e7801568ee1eec965a05283944d20) finds anomaly-free supplied family clocks but Z5 and Z7 random mass-table coefficients do not simultaneously match the benchmark mixings. Here we compute the actual holomorphic cubic on the previous explicit stable monad, without random Yukawa entries. The rank-three monad type on the free Z5 quintic quotient is established in Braun [Three Generations on the Quintic Quotient](https://arxiv.org/abs/0909.5682). The prior native chiral certificate established the equivariant map, stability and three chiral E6 27s. The calculation below does not claim the unknown physical Kähler metric or Higgs vacuum.

## 1. The actual invariant cubic cup product

Use the smooth Fermat quintic Q=sum z_i^5, the free Z5 diagonal action, and the bundle 0→V→B→C→0 with B=6O(1), C=3O(2). Fiber character lists are b=(0,1,2,3,4,0), c=(0,1,4), and f_ij=A_ij z_(c_i-b_j mod5) with

    A=[[7,7,1,5,9,8],
       [7,5,8,6,4,9],
       [3,5,3,2,5,9]].

The three family modes are H^1(V)^Z5, the invariant coker of H^0(B)→H^0(C). A basis of representatives is in the third C component y2:

    r0=y2 z2², r1=y2 z1 z3, r2=y2 z0 z4.

A cubic superpotential uses the symmetric product of these H^1 modes (cohomological anti-symmetry cancels the exterior anti-symmetry) into H^3(det V)=H^3(O). The exact exterior-power resolution of V ends in

    B⊗Sym² C → Sym³ C.

All these positive bundles have vanishing higher cohomology on the quintic. Thus the final cokernel of the global-section map gives the one-dimensional H^3(det V). In polynomial notation its relations are multiplication by F_j=sum_i f_ij(z)y_i, together with Q, in bidegree (z=6,y=3). This is the standard polynomial Yukawa procedure for monad compactifications (see e.g. [Yukawa Couplings in Heterotic Compactification](https://arxiv.org/abs/0904.2186), group and bundle conventions in that literature may differ).

The invariant target has dimension410; there are 900 relation columns. Sparse Gaussian elimination over exact rational numbers gives rank409, leaving a unique residue functional L up to scale. All 900 relations are exactly annihilated. The verifier separately checks that multiplying each of the six invariant H^0(B) relations by any unordered pair of the nine invariant H^0(C) representatives gives zero in L (270 checks): the cubic genuinely descends to the cohomology quotient.

The resulting normalized symmetric tensor, fixing Y000=1, is:

| indices | Y |
|---|---:|
|000|1|
|001|0.319666...|
|002|0.09249...|
|011|0.09866...|
|012|0.02809...|
|022|0.009271...|
|111|1.8170...|
|112|0.28929...|
|122|0.04695...|
|222|0.00790...|

The integer/fraction values are stored in the JSON. No entry is forbidden by the bare Z5 deck action: every physical family mode is invariant on the quotient. The phases of the cover characters are not independent family charges of these three quotient families.

More importantly, the three matrices Y_i with (Y_i)_{jk}=Y_ijk satisfy

    [Y0^(-1) Y1, Y0^(-1) Y2] = 0

exactly over Q. Y0 is nonsingular, and the characteristic polynomial of Y0^(-1)Y1 is

    (2877660 lambda³+1193395028 lambda²−831104079 lambda+142703262)/2877660.

It has three distinct real eigenvalues approximately -415.405767, .308184460, .387356781. The coefficient map from the six degree-two monomials in h to the six symmetric entries of adjugate Y(h) has rank3, not6. The simultaneous commuting structure is exact, not a near-diagonal numerical approximation.

Choose common eigenvectors under the symmetric nonsingular pairing Y0. They are mutually Y0-orthogonal, so all three matrices, indeed every Y(h), are simultaneously diagonal by congruence. Since the full tensor is symmetric, transforming its three slots by the same invertible eigenvector change of basis leaves only the three diagonal cubic entries. Each is nonzero (otherwise the pencil would have a common null vector). The geometric cubic is therefore GL(3,C)-equivalent to a sum of three cubes. A Higgs direction can choose arbitrary three diagonal entries; three projective directions give rank-one mass matrices exactly. This is a real geometry-derived flavor algebra, but not yet physical masses or mixings.

## 2. What produces the three cubes: the actual ambient determinantal scheme

The monad map is surjective on the quintic, but its 3×6 linear matrix drops rank at a determinantal scheme in ambient P4. A generic such matrix has degree15 rank-drop dimension zero, consistent with the Porteous formula applied to its rank-three dual source. For this specific constrained monad the verifier computes the exact rational Groebner basis of all 20 maximal minors. All four affine charts on z4=0 are empty. On z4=1 the lexicographic basis has shape

    z0=z3^4 P0(t), z1=z3^3 P1(t), z2=z3² P2(t), t=z3^5,
    P(t)=t³ + (6444770854547/94539375)t²
         − (205653393387511916976128/331025682421875)t
         + 980318264425378954039263232/3546703740234375 = 0.

The three P_i are explicitly recovered from the basis. P is squarefree with nonzero constant, and the 15 lifted points are reduced. They form exactly three free Z5 orbits. The Fermat equation is nonzero at every point (coprime univariate certificate), and the first two rows of the matrix have rank2 everywhere there, so the one-dimensional cokernel of the ambient map has a representative with y2 nonzero. These are auxiliary ambient points, not particle locations inside the compactification!

Define the finite three-dimensional commutative algebra K=Q[t]/P(t). Evaluate ratios of the three family representatives against r2 in the z4=1 chart. One gets

    v0=P2(t)^2/P0(t), v1=P1(t)/P0(t), v2=1.

They form a basis of K by an exact determinant test. In this basis the independently computed two mass-pencil operators are exactly

    Y0^(-1)Y1 = Mult(v1/v0),
    Y0^(-1)Y2 = Mult(v2/v0).

All 18 entries of these two identities are exact rational equalities. This establishes a direct geometric explanation of the commuting operators: they really are multiplication by ratios of family wavefunction representatives in the three-orbit algebra, not merely commuting matrices found by chance.

The symmetric trilinear functional is consequently pointwise multiplication followed by one residue weighting. Indeed put B(u,v)=Y0 in this algebra basis. The equality with multiplication matrices means B is invariant under multiplication by generators and hence by every K element; dividing out v0 defines a linear functional ell with Y(a,b,c)=ell(abc). Over C, K splits into the three orthogonal primitive idempotents at the three roots of P. The cubic becomes the corresponding sum of cubes. This is a mathematically specific sense in which three family directions correspond to three auxiliary geometric orbits. It does not establish a physical direct-sum kinetic inner product.

The verifier also tests invariant hypersurface deformations and randomized equivariant coefficient changes. Each accepted test certifies the hypersurface smoothness and map surjectivity over GF101 in every projective chart, then exactly recomputes the commuting pencils. The resulting finite tests support robustness within this monad type; they are not a proof for every stable bundle or every degeneration in moduli space.

## 3. Flavor mixing is a kinetic-geometry problem rather than another charge table

In the three idempotent coordinates, write the cubic mass pencil as D(h)=diag(d1(h),d2(h),d3(h)). The coefficients d_i can be adjusted independently by a Higgs direction. Let the common positive family Kähler metric be G, and canonical fields be related by T†GT=I. The physical symmetric matrices would be

    Y_u=T^T D(h_u) T,   Y_d=T^T D(h_d) T.

If G is diagonal in the point algebra, these matrices are simultaneously diagonal by unitary transformations and CKM mixing is identically zero. A positive diagonal weighted point-evaluation metric, though very natural algebraically, cannot explain physical flavor mixing. Conversely a sufficiently general off-diagonal G and freely supplied Higgs vectors can reproduce generic symmetric mass pairs: if U is nonsingular and U^-1D has distinct eigenvalues, its eigenvectors P simultaneously diagonalize U,D by congruence. Choose T=P^-1 and G=P†P to realize both.

This also provides a basis- and scaling-invariant geometric diagnostic: the normalized Gram magnitudes between the distinct generalized eigenvectors of Y_u^-1 Y_d must equal the normalized Gram magnitudes of G in the idempotent basis, up to permutations. Since the invariant under diagonal rescaling of a positive 2×2 submatrix with normalized correlation r has condition-number lower bound (1+r)/(1-r), these measured-matrix correlations constrain the necessary kinetic metric.

For the illustrative dimensionless ratios and CKM angle benchmarks in Pass13191, take U=diag(6.3e-6,.0028,1), D=V diag(.0009,.018,1) V^T, where V is the standard unitary CKM parametrization with supplied s12=.225,s23=.042,s13=.0037 and phase delta=1.2 rad. The normalized eigenvector Gram magnitudes of U^-1D are approximately

    (.90909936, .89730121, .99199714).

They force condition number ≥248.91 on any realizing common metric in the algebra basis for this chosen symmetric benchmark and phase convention. An explicit positive metric with normalized diagonal and condition671.05 reconstructs both complete matrices and the canonical normalization with residual below 2e-14. This is a proof of underdetermination if G and Higgs directions are free, not a fit or prediction. The actual harmonic Kähler metric of the stable bundle has not been computed.

Four arbitrary row/column phase-redefinition parameters (irrelevant overall phases omitted) were also explored numerically. 5,000 random choices plus differential evolution gave smallest found maximum correlation .9813764, corresponding to a bound106.39 for that convention. This is not a global lower bound over phase choices. It illustrates that a highly correlated kinetic geometry, rather than a generic uncorrelated clock texture, is the concrete next mathematical target.

The distinction between algebraic ability to suppress two masses by aligning Higgs directions and dynamically predicting their values is critical. Three independently adjustable Higgs coordinates and an arbitrary positive G can fit a two-sector pair generically; predictions require calculating G and Higgs selection from the compactification. A third sector with independent benchmark matrices would have the exact simultaneous congruence constraint: relative operators Y_u^-1Y_d and Y_u^-1Y_l must commute if all arise from this single common cubic and metric. In realistic E6 models different effective Higgs components, renormalization and thresholds may modify that condition; they have not been derived here.

Replay: python flavor.py (NumPy, SciPy, SymPy). The exact certificate covers cup-product rank, exact multiplication, finite orbit geometry, and validated finite deformations. The metric witness and phase search are numerical and expressly conditional. No physical Higgs vacuum, loop mass normalization, harmonic metric, or full TOE is claimed.
