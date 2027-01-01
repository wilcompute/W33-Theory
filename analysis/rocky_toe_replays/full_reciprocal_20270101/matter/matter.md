# A concrete chiral bundle with its own conjugate height sector

The preceding [Pass13193](https://github.com/wilcompute/W33-Theory/blob/8e40f55/analysis/PASS13193_ORBITS.md) and monad replays found that the original three-family rank-three bundle on the free Z5 quintic quotient has no conjugate27s: SM-preserving singlet heights from its 27s alone are not gauge D-flat, and its cubic tied the electroweak doublet to a color triplet. This pass changes the actual bundle rather than inventing an elementary extra representation. It retains exactly three net chiral E6 families and derives a vectorlike sector. The new cubic and metric of this changed bundle are not inherited from the previous one.

## 1. Why no two-term line monad can fix this

On a smooth quintic, H^1(O(k))=H^2(O(k))=0 for every integer k, by the defining ambient Koszul sequence and intermediate cohomology vanishing for projective space. Thus for any locally free two-term line-bundle monad 0→V→B→C→0, the dual sequence forces H^1(V*)=0. Changing the polynomial coefficients, changing the complex structure or allowing nonpositive summands in that same two-term construction does not produce the conjugate27 sector. This is a structural obstruction, not a finite search.

Moreover on the previous 27-only singlet branch the exact D bound is V_D≥g²||h||^4/48, and the cubic F vanishes. If the only negative-energy correction is a soft quadratic potential bounded below by -m_soft²||h||², radial stationarity implies

    ||h|| ≤ sqrt(24) m_soft/g.

Even m_soft=3e5 GeV and g=.7 give a height at most 2.1e6 GeV, far below the GUT-scale heights of the earlier coupling comparisons. Thus low-scale soft breaking alone cannot fix the old bundle's missing D-flat directions.

## 2. Explicit new three-term monad

Take Fermat Q=sum z_i^5 with the same free Z5 diagonal action. Construct the middle cohomology of

    O(-1) --g--> 2 O ⊕ 5 O(1) --f--> 3 O(2).

Fiber characters in units modulo five are A=(0), B=(1,2;0,1,2,3,4), C=(0,1,2). Their determinant character vanishes. The actual explicit integer polynomial maps are in extra.json and extra.py, obtained by solving the equivariant polynomial syzygy fg=0, not postulating an index. All three component compositions are identically zero over Q. All five affine charts over GF101 give the unit ideal for {g components,Q}, and independently the unit ideal for {35 maximal minors of f,Q}. Proper projective specialization then certifies injectivity/surjectivity on the complex quintic. Thus the middle cohomology V is an honest rank-three bundle, with trivial equivariant determinant.

The global section map of B→C has exact rank27; the two O0 dual sections map to the independent z1,z2 linear forms, rank2. Intermediate line-bundle cohomology vanishing and the monad exact sequences imply H^0(V)=H^0(V*)=0. The rank-three Hoppe criterion on the Picard-rank-one quintic proves slope stability, inherited by the free quotient (a destabilizing subsheaf would pull back). This supplies a nonflat SU3 structure bundle and HYM existence by Donaldson-Uhlenbeck-Yau. It is a generalization of the polynomial monad techniques in [Braun's quintic quotient analysis](https://arxiv.org/abs/0909.5682); the explicit maps and certificates above are the new project-specific construction.

The Chern character is 2+5e^H−3e^{2H}−e^{−H}. Thus c1=0, c2=4H², c3=−6H³; index −15 on the quintic and −3 on the free quotient. Bianchi residual is 6H², still requiring effective five-branes or a suitable hidden bundle, not supplied here. The two cohomology character multiplicities are exact:

| character 0,1,2,3,4 | multiplicities |
|---|---|
| H¹(V) | 4,3,3,4,4 |
| H¹(V*) | 1,1,1,0,0 |

In particular the untwisted free quotient has 4×27+1×bar27: three net families **plus one actual vectorlike conjugate family**. This is a new stable bundle, not a deformation that mysteriously adds elementary conjugate fields to the previous two-term monad.

## 3. Native E6 order-five height search with the new conjugate content

Use all 26 true simply connected E6 classes of order dividing five, requiring cocharacter integrality on 27 as before. Each visible weight with Wilson phase t/5 has H¹(V) multiplicity h_+(-t), and its conjugate has h_-(t); these differ by three for every t. Thus the anti27 component is available precisely for phases 0,1,2.

Enumerate the 432 ordered S,N weight pairs with inner product1/3 corresponding to the common A4 singlet alignment. For all 26 classes, retain the roots simultaneously unturned by the Wilson line and neutral under both heights. Require eight surviving roots with components A2+A1, plus the four-dimensional Cartan orthogonal to the two independent weight heights. This is exactly twelve visible gauge generators. There are 22 holonomy classes and 1,896 successful aligned pairs; **848 pairs** have both conjugate-singlet components present. A nontrivial order-five example has alcove labels (1,0,1,0,0,1), S,N weight indices (0,1), phases (0,1). The complete class-wise counts and witnesses are in heightpairs.json.

Matched particle-conjugate singlet VEVs can cancel the ordinary visible gauge D moment exactly after positive kinetic normalization. The 27³ and conjugate27³ cubic terms are independently F-flat on such singlet pairs by the preceding actual E6 weight proof. This is a concrete *candidate* remedy for the missing conjugate-height sector, with actual index and possible twelve-force alignment. It is not yet a full supersymmetric vacuum: four-dimensional bundle moduli and other fields can produce F constraints, the new mixed/cubic Yukawa tensors and triplet masses must be derived, and dynamical selection of the height amplitudes is open. Within the open locus of these explicit three-term monad morphisms the cohomology dimensions remain constant, so a holomorphic bilinear lifting the vectorlike family cannot occur just by varying those parameters; non-monad deformations and other interactions remain open. There is no independent commuting family-SU3 order-five Wilson line; the SU3 is the bundle's structure group, as in the prior Schur obstruction.

The new vectorlike sector is only a necessary bridge toward independent symmetric mass matrices. We do not assert that it automatically splits doublets/triplets or that the prior two-term residue cubic (and its Kähler metric) survives this bundle change.

## 4. Independent quadrature convergence control for the previous bundle

Repeat the prior induced-metric Dolbeault/Galerkin benchmark on the original two-term monad with 1024 Sobol samples per each of 20 projective charts instead of 512. Independent accepted samples increase from 2774/2808 to 5535/5585. The full 96-trial heldout idempotent Gram correlations and normalized condition become:

| model | correlations | condition |
|---|---|---:|
| induced FS / FS | .54055,.45294,.88668 | 21.268 |
| induced FS / Ω | .51050,.41334,.88806 | 21.382 |
| fitted diagonal / FS | .57860,.50110,.90011 | 24.678 |
| fitted diagonal / Ω | .56275,.47908,.90585 | 26.236 |

The induced FS norm condition at the smaller quadrature was20.625 and Ω result21.590; this is useful reproducibility of the conditional finite variational metric rather than a physical HYM limit. Previous determinant-normalized V(3), V(4) T-operator estimates had conditions15.18 and15.06; no new higher-degree HYM claim. The new three-term bundle requires its own numerical Hermitian and harmonic metric, not transplantation of old values.

Replay extra.py, heightpairs.py (imports rootdata.py), and metric.py (tensor.json input). All portable NumPy/SciPy/SymPy. The algebraic bundle, character, height-root and D-flat structural certificates are exact; the metric refinement is numerical and conditional. No physical vacuum, physical triplet mass splitting or complete TOE has been derived.
