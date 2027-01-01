# An actual chiral exceptional compactification, and why its family Wilson phase is not an independent degree of freedom

The parallel [Pass13190](https://github.com/wilcompute/W33-Theory/commit/b686802645efda89271730b1d265c2f0140794c6) improves the conditional coupling comparison with fixed phase .4, but agrees that this phase is not dynamically selected and closes rotated-plane ten-dimensional matter in the supplied model. [Pass13191 reservation](https://github.com/wilcompute/W33-Theory/commit/d5b7365c1e65f2a88f8532ba0b4f172f65182701) considers a point five-step clock and folds; its substantive output was unavailable when this replay began. We investigate an independent nonflat source of chirality, actual topology, and the conflict between a nonflat family bundle and an autonomous family Wilson phase. The two compactification comparators below have different assumptions; do not combine their spectra.

## 1. Exact factorized magnetic-flux chirality from the native E8 root set

Use the actual 240 E8 roots in doubled integer coordinates and the E6×SU3 family grading. On a product of three flat 2-tori take family Cartan magnetic fluxes m_i with three integer entries summing to zero, in the SU3 cocharacter lattice. For each E8 root r, the physical integer flux charge on torus i is

    q_i(r) = (r_1 m_i1 + r_2 m_i2 + r_3 m_i3)/2.

The Dirac index is the product of the three flux charges. For the grade-plus (27,3), every E6 weight in family label a sees q_i=m_ia. The signed family multiplicities are therefore g_a=product_i m_ia. This is the usual product line-bundle Dirac index, independently evaluated on all native roots rather than assigning arbitrary family multiplicities.

An explicit small-flux comparator is

    (-1,-1,2), (-1,1,0), (2,-1,-1).

Their positive reciprocal-area weights (1,3,2) sum the three flux vectors to zero, so the primitive Hermitian-Yang-Mills equation is satisfied at the specified area ratio. The family index vector is (2,1,0), with exactly three net 27s. All 72 E6 roots have zero magnetic charges; no additional root is neutral under all three fluxes. The unbroken gauge Lie algebra before other constraints is E6 plus two diagonal family U(1)s.

The finite charge census shows no net-three configuration with entries bounded by one, 60 unordered triples with entries bounded by two and net index three, of which six have nonnegative family indices and admit positive HYM reciprocal areas. The six are permutations of the family index vector (2,1,0). More generally *three net chiral families with one per family label and no opposing indices* would require (1,1,1). This requires every integer flux entry to be ±1, impossible in any three-entry traceless row. This arithmetic obstruction is all-depth, not just a scan.

On a single torus with nonzero flux degree q, there are |q| Dirac zero modes of sign(q) and none of the opposite chirality. For q=0 with periodic spin condition, the zero modes consist of one per chirality if the flat holonomy is trivial, and none if it is nontrivial. Product chirality is the product of factors. The actual grade-plus roots of the chosen comparator give:

| family flat phase numerator, denominator 5, on all three tori | grade-plus positive / negative zero modes |
|---|---:|
| (0,0,0) | 135 / 54 |
| (2,-2,0) | 135 / 54 |
| (2,0,-2) | 81 / 0 |
| (0,2,-2) | 81 / 0 |

The opposite sign permutations behave identically. Here the sign convention is positive internal index corresponding to the selected 4D chirality. Counts are on complex root components; the opposite grade gives conjugate indices, not redundant independent 10D Majorana-Weyl particles. Thus **a suitable supplied Wilson phase removes all vectorlike grade-plus zero modes without changing the chiral 2+1 multiplicities**. It must twist the zero-flux family label, unlike choosing that label to be quiet. This is a concrete spectral mechanism, not a complete physical compactification. The 72 neutral E6 roots and internal Cartans have their ordinary periodic spin modes; they are not counted as grade-plus matter.

## 2. Why these chiral fluxes cannot autonomously lock the family angles

For prior analytic work on protected flux Wilson-line shifts, see [Flux compactifications and naturalness](https://arxiv.org/abs/1804.07497) and [Wilson-line scalar as a Nambu–Goldstone boson](https://arxiv.org/abs/1912.04581); for an explicit fixed-point mechanism that evades translation protection, see [Wilson-line scalar mass on an orbifold](https://arxiv.org/abs/2303.01747). The specific E8 label/rank calculation below is independent.

The magnetic translation of a flat torus sends a fixed constant-curvature Cartan connection to a gauge-equivalent constant-curvature connection with its flat Wilson parameter shifted along the flux vector. In standard torus coordinates, a translation in the direction perpendicular to a cycle shifts the corresponding phase by s m_i for continuously varying s. In a translation-invariant theory with no pinned defects this is an exact symmetry of the full action, not just a one-loop approximation (in gravity the translation can be a diffeomorphism redundancy). Either way a Wilson parameter on that orbit cannot be selected as an isolated physical angle.

At one-loop the stronger familiar Landau-mode statement holds: if its charge on a given torus is nonzero, its entire spectrum is independent of the flat Wilson parameters there, via magnetic translation of its guiding center. Only fields with zero magnetic charge on that torus can generate family Wilson phase dependence. For any nonzero traceless 3-entry family flux, the E8 grade-plus labels have at most one zero entry. The family-adjoint roots have zero charge only when two entries are equal, at most one opposite root pair. These two possibilities are mutually exclusive (otherwise the flux is zero). Thus the family charges of the neutral sectors have rank at most one, giving at least one exact continuous flat direction. All nonzero integer rows with entries bounded by five are checked in the verifier; the simple tracelessness proof is unconditional.

In particular the minimal chiral comparator includes the flux (-1,1,0). The desired opposite family turn (x,-x,0) is precisely along its translation-shift direction! No translation-invariant dynamics of this flux model can determine x=2/5 as a physical modulus. A point-localized field or geometry capable of breaking the translation symmetry could do so, but must supply its own cost and compatibility with the gauge connection. The flat boundary phase used above is a kinematic supplied field, not a derived minimum.

## 3. Anomaly and Bianchi consistency are nonoptional

The root census has nine chiral family singlets from the positive-index root e1−e3, with charges (1,1) under family generators h1=(1,-1,0), h2=(0,1,-1). In the E6 normalization T(27)=3, the net E6²-U(1) mixed anomaly vector is (3,3). The mixed gravitational charge trace is (36,36), and the cubic family anomaly tensor is

    [[[36,36],[36,-18]], [[36,-18],[-18,36]]].

Every coefficient is computed directly from the positive-index root content. The family-root singlets cannot cancel the E6² anomaly; the mixed vector vanishes iff g1=g2=g3. This is incompatible with the three-one-per-label target of the integer toroidal flux comparator. Thus additional E6 matter or a consistent Green-Schwarz/Stückelberg completion is necessary. A rank-two family flux can have rank-two coupling to B-field axions in a heterotic reduction, but this does not establish anomaly cancellation without the full ten-dimensional action and Bianchi constraint.

For a smooth supersymmetric heterotic compactification on flat T^6 the usual Bianchi identity with only effective five-brane sources is stronger still: c2(T)=0 and the HYM primitive (1,1) gauge field has nonnegative integrated c2 against the Kähler form (strictly positive for nonzero field). Hidden HYM bundles and effective sources are also nonnegative. Consequently a nonzero HYM gauge flux cannot satisfy that identity on flat T^6. This uses the positive Yang-Mills norm/primitive Hodge identity; it does not forbid nonsupersymmetric, curved, singular, or nonstandard-source compactifications. The explicit magnetic-flux spectrum above is an externally supplied comparator, not a fully consistent heterotic vacuum.

## 4. Constructive curved compactification: an independently certified three-generation monad

There is a mathematically and physically much better nonflat target. Braun, [Three Generations on the Quintic Quotient](https://arxiv.org/abs/0909.5682), identifies the rank-three positive monad with B=6O(1), C=3O(2) on a quintic, whose quotient by a free Z5 action gives three E6 27s and no anti-generations. We independently construct an explicit equivariant map and exact algebraic verification for this known monad type.

Take the smooth Fermat quintic Q=0 in P4, with Q=sum z_i^5. The projective action diag(1,zeta,zeta²,zeta³,zeta⁴) of order five is free on Q: each nonidentity element has distinct eigenvalues and the only fixed projective points are coordinate axes, excluded from Q. Choose fiber character labels b=(0,1,2,3,4,0), c=(0,1,4); define f_ij=A_ij z_(c_i-b_j mod5), with

    A=[[7,7,1,5,9,8],
       [7,5,8,6,4,9],
       [3,5,3,2,5,9]].

This is an equivariant map 6O(1)→3O(2); character sums agree modulo five, so its kernel has equivariantly trivial determinant. All 20 maximal minors together with Q have ideal equal to the unit ideal over GF(101) in all five affine projective charts (exact Gröbner calculations). Since the projective rank-drop locus is proper over the integers, absence of special-fiber points implies absence of generic-fiber points. Thus the map is surjective over C on the whole quintic, and its kernel V is an honest rank-three bundle.

The global section map 30→45 has rank30 exactly over GF(101), hence over C. In each of five character sectors the map is 6→9 and rank6. The resulting H^0(V)=0; H^0(V*)=0 follows from the dual exact sequence and the vanishing H^1(O(-2)) on the quintic by Kodaira/Serre. As h11=1, the rank-three normalized Hoppe criterion gives slope stability (the two required exterior powers are V and V*). Therefore the smooth quotient bundle admits an irreducible SU3 Hermitian Yang-Mills connection using the Donaldson-Uhlenbeck-Yau theorem.

The characteristic data follow from ch(V)=6e^H−3e^{2H}. In particular:

    c1=0, c2=3H², c3=−6H³,
    integral_Q H³=5,
    index_Q(V)=−15, index_Y(V)=−3, Y=Q/Z5.

The tangent c2=10H², leaving effective Bianchi residual 7H² (still requires five-branes or a suitable hidden bundle; not a completed heterotic background). All higher cohomologies of the positive line bundles vanish; the kernel sequence gives H^1(V)=15 and H^2(V)=H^3(V)=0 on Q. Because H^0(O(1)) contains each Z5 character once and H^0(O(2)) each three times, the actual character-wise rank certificate gives H^1(V) exactly three copies of the Z5 regular representation. The quotient therefore has precisely three 27s and no conjugate 27s, up to orientation convention. This reconstructs a concrete curved chiral source rather than abstractly assuming an index. It is an established class of heterotic model with independently verified map, not novel derivation of the TOE.

## 5. This genuine chiral source makes the original family-Wilson assumption inconsistent

In this compactification the SU3 used by E8→E6×SU3 is the *structure group of the nonflat bundle*. It is not a separate unbroken internal gauge group. An independent flat family Wilson turn must commute with the background connection. For the irreducible SU3 HYM connection, every parallel endomorphism is scalar (equivalently by stability and Schur's lemma). The only parallel SU3 transformations lie in Z3. There is no nontrivial independent order-five family turn.

More generally any parallel SU3 transformation with three distinct eigenvalues such as diag(1,zeta²,zeta^-²) splits the bundle globally into three parallel line bundles. In a slope-zero polystable SU3 bundle on a Calabi-Yau with h11=1, each line has rational c1=0, since vanishing slope implies vanishing coefficient along the unique Kähler direction. Their total rational Chern character is then just the rank and the six-dimensional Dirac index vanishes. Thus the conflict survives dropping irreducibility: one cannot obtain a chiral E6 spectrum from such a bundle while imposing the desired commuting opposite-family turn. A deck transformation moving the base with its equivariant lift is not an independent parallel transformation and can evade the premise; the explicit equivariant monad already uses this mechanism. A localized clock or defect also evades the premise, but is an additional field with its own dynamics, not a holomorphic tracefree section of End(V) (there is no such global section in the stable bundle).

There is an independent E6 gauge Wilson line available, but the exact simply connected E6 order-dividing-five conjugacy census through the actual root coordinates and the 27 cocharacter integrality test gives 26 classes. Their centralizer-dimension multiplicities are:

    dimension 16:2;18:1;20:6;26:4;28:4;30:2;36:2;46:4;78:1.

The two smallest are A2+A1+A1 with two abelian generators (root components of sizes 2,2,6). No dimension-14 centralizer exists, so a single order-five E6 Wilson line alone cannot have exactly the SM Lie algebra plus two U1s. Additional Higgs breaking remains available. Since H^1(V) is three copies of the regular Z5 representation, twisting by any E6 Wilson weight phase selects precisely three compensating-character modes for every weight. All 26 holonomy classes consequently retain 81 chiral 27-component states. This is not the single-light-nine spectrum of the older shifted circle; the vectorlike charged exotic contributions within a 27 require an additional genuine mass-generation mechanism, rather than a flat Wilson phase on this free quotient.

Replay: rootdata.py contains the root and alcove utilities; run chiral.py using NumPy/SymPy. It regenerates chiral.json and verifies all arithmetic, five projective charts, section-map ranks and 26 E6 conjugacy classes. No physical compactification metric, full hidden-sector bundle, realistic mass matrix, phase-stabilizing defect or TOE has been derived.
