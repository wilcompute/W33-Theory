# Binary exchange and radial response force a dichotomy

16 December 2026. Extends [carrier selection](TOE_20261216_EXCHANGE_CARRIER.md) and [angular selection](TOE_20261216_GAP_SELECTION.md). Context for equiangular lines and tight designs in [Gillespie](https://arxiv.org/abs/1809.05739).

## Assumptions and claim

Take n labels V in a binary symplectic vector space of size v=2^m, 1<n<v-1. Require V+V to cover the space. Assume distinct real unit lines spanning dimension d at least three, with a common nonzero absolute overlap alpha less than one. After choosing signs, their off-diagonal inner products are s alpha H_xy with H_xy=(-1)^B(x,y), B the nondegenerate alternating pairing and s either sign. Finally require radial fourth response, that is, the sum of fourth powers of inner products with a probe depends only on its length. The previous four-dimensional angular determinant motivates this last condition.

The only possibilities for (m,n,d,alpha) are

* (4,6,3,1/sqrt(5)), the icosahedral lines.
* (6,28,7,1/3), with s negative. Here V is a translated odd quadratic support polarized by B.

Both occur. Even triple overlaps of affine functions exclude the first and hold automatically in the second. In particular the previous Euclidean lift scale, equal difference multiplicities and the seven-dimensional representation are outputs in the higher branch. Equal absolute overlap and the commutation sign rule remain inputs. Reversibility alone only gives symmetry of an exchange, not those inputs.

## Proof

The projectors of the n unit lines have Gram matrix (1-alpha²)I+alpha²J and hence are independent. The fourth response, polarized, is the uniform spherical moment. In particular the sum of squares of their contractions against a real symmetric matrix A is n times ((tr A)²+2 tr(A²))/(d(d+2)). Thus they span all symmetric matrices. Consequently n=d(d+1)/2. Contracting the fourth tensor gives the tight second moment. Taking the second moment at any line gives alpha²=1/(d+2).

Let G denote the unit Gram. Its eigenvalues are n/d and zero. Then H=I+s sqrt(d+2)(G-I) has two eigenvalues, so H² is a linear combination of H and I. But for x unequal to y,

\[
 (H^2)_{xy}=\sum_{z\in V}(-1)^{B(x+y,z)}.
\]

Every nonzero displacement occurs by coverage. All these nonconstant Fourier coefficients have the same magnitude. Fourier inversion of their squares gives uniform ordered differences. This recovers the first condition of the preceding carrier theorem from coverage alone under the response model.

For completeness let w be that common magnitude. It is an integer, nonzero by proper support. Inversion inside and outside V gives w dividing n and v. Parseval gives n(v-n)=w²(v-1). Thus n/w and (v-n)/w have product v-1 and sum 2^h=v/w. The first solves u²=1 modulo 2^h. The residues ±1 would force a singleton or its complement. The only others are 2^(h-1)±1 by factoring u²-1. Hence n=r(2r±1), r=2^(m/2-1). Thus d=2r or 2r-1.

For d>3 the two eigenvalues of H have unequal multiplicities. Irrational sqrt(d+2) would require equal multiplicities of conjugates in an integer characteristic polynomial, so d+2 is square. The even d branch gives 2 modulo 4. For odd d the square minus one equals 2r, a power of two. Two consecutive even factors differing by two must be 2 and 4. Hence d=7. Here s positive would give eigenvalue 10, impossible since the full character matrix has norm 8. Thus H has eigenvalues 4 and -8 and 3G=4I-H.

Translate a site to zero, a diagonal sign switch on H. From H²=32I-4H each nonzero displacement u has Fourier coefficient ±4. All 12 sites x for which x+u is a site lie in the same sign class of B(x,u), the class with character opposite to the coefficient. Exactly (28-4)/2=12 sites occupy that class. Thus for the indicator f of the translated support and any x in the support,

\[
 f(x+u)=1+f(u)+B(x,u)\pmod2 .
\]

This holds also for u=0. As the support spans, composing translations extends the polarization rule for 1+f to every x. Undoing the translation gives the odd support up to affine equivalence by a symplectic basis, completion of the linear term and weight 28. Products of three affine functions sum to zero on it since multiplying by the quadratic indicator has degree below six. The earlier binary reflection algorithm now applies and generates all 240 E8 roots.

For d=3 one obtains n=6 and v=16. [Small case script](toe_20261216_binary_dichotomy.py) exhibits a six-site support covering all displacements and twelve alternating pairings on that fixed support with (H-I)²=5I. Either sign gives a rank-three Gram of equal-angle lines. Tightness plus n=6 implies the fourth moment by the projector Gram spectrum (scalar eigenvalue 2 and traceless eigenvalue 4/5). Triple-even affine evaluation would force an indicator of degree at most zero in four binary variables, impossible. [Results](toe_20261216_binary_dichotomy.json) include 114,688 checks of the polarization identity on the large example.

## What neighboring bond information measures

[Frame check](toe_20261216_frame_fisher.py) independently matches the binary Gram by permutation and orientation to the 28 pairs of eight indices. Use unit vectors (4 times the pair indicator minus the all-ones vector)/sqrt(24). Embed a chosen three-space isometrically in the sum-zero subspace of the first four coordinates. Let v_i be the projected vectors, without renormalization. For each bond prepare sqrt(p_i)|00> + sqrt(1-p_i)|11>, with p_i=(1+v_i^T h v_i)/2 for a small symmetric spatial perturbation h. This specifies the states rather than deriving their preparation. The Schmidt measurements attain the pure-state Fisher metric on these real amplitudes. At the reference point,

\[
 F(h,h)=\sum_i(v_i^T h v_i)^2
 =\frac49((\mathrm{tr}\,h)^2+2\,\mathrm{tr}(h^2)).
\]

The [data](toe_20261216_frame_fisher.json) show all six directions measurable. If spatial reference displacements count as unknowns, profile over k u^T+u k^T at nonzero momentum k. Three directions survive, including a scalar. If in addition absolute spatial dilation is unobserved, profile over multiples of I. The orthogonal complement then has trace zero and h k=0 by the formula above. Its two eigenvalues are both 8/9 in Frobenius units. Under rotations about k they transform with twice the angle.

Taking Fisher distances of neighboring perturbations and using a temporal kinetic term with the same normalization would give the previous staggered two-polarization dispersion after these identifications. The profiling is momentum dependent, hence generally nonlocal. Neither the gauge identifications nor the kinetic term follows from the entropy. Compare the [earlier local obstruction](TOE_20261213_FISHER_EXCEPTIONAL_DYNAMICS.md). These bond pairs do not implement the CFT vacuum hypotheses of [Lashkari et al.](https://arxiv.org/abs/1308.3716).
