# Native local nonmultiplicative soft response

This is a conditional radiative mechanism, not a fit, a derivation of supersymmetry breaking, or a global smooth HYM solution. It builds on the exact prior fat-tear supported rational fixture and Pass13208, which used independently sampled soft mixing matrices. The same rational reference fixture is repeated here so the verifier is standalone. All loop masses squared are positive in the scan. The geometry metric is a supplied Euclidean metric on the explicit local standard monomial bases; it is **not** the physical HYM inner product.

## Exact kernel and its rank

At first order in the chirality-changing scalar insertion, with all flavor dependence in positive LL/RR scalar-propagator blocks L,R, the Euclidean one-loop zero-momentum kernel (omitting common gauge/gluino/insertion prefactors) is

```
F(Y;L,R,g) = integral_0^infty [s/(s+g)] (s+L)^(-1) Y (s+R)^(-T) ds .
```

Here Y is the *existing* tree coupling, g>0 is the squared gluino mass, transpose is used for two left-handed Weyl legs, and the expression resums LL/RR propagation but is linear in LR. In the respective LL/RR eigenbases the kernel is the entrywise multiplier K(l_i,r_j)=∫ds s/[(s+g)(s+l_i)(s+r_j)]. Even a rank-one Y=u v^T is mapped to diag(u) K diag(v) and therefore to rank three if all eigenbasis components of u,v are nonzero and both spectra are simple. In fact K is strictly totally positive for equally sorted, strictly increasing arguments: by Andreief's integral identity every ordered minor is 1/n! times the integral of the product of two Cauchy determinants times the positive measure. Both Cauchy determinants have identical signs on each ordering of the integration variables, and are strictly nonzero at distinct variables. This applies to all finite rank, not just 3. The verifier checks every ordered minor of a 3x3 example and reports the minimum. This is a mathematical observation independent of the native tear.

In the common Hermitian congruence comparator (replace transpose by adjoint and assume Y>=0, L=R), the integral is positive semidefinite and its kernel is exactly the largest L-invariant subspace in ker Y. Proof: its quadratic form is an integral of nonnegative ||Y^(1/2)(s+L)^(-1) x||². Vanishing implies each term vanishes for all s>0, hence each coefficient in the large-s resolvent series vanishes; conversely the invariant subspace is annihilated. One-sided propagation, in contrast, always factors through the original Y and cannot lift rank.

Expanding around equal unit heavy masses L=I+epsilon A, R=I+epsilon B, g=1 gives F=Y/2-epsilon(AY+Y B^T)/6+epsilon²(A²Y+AYB^T+Y(B^T)²)/12+O(epsilon³). For left and right null vectors only AYB^T can contribute at order two. Thus nonmultiplicative mixing on both sides is necessary at this leading order; the loop can inherit its LR source directly from the old Y, rather than insert a brand new Yukawa tensor.

## Local operator construction

The native chart at e4 has length 2 and e5 has length 7. Their deck decomposition yields three ten modes in every character. In the exact local standard-monomial orthonormal comparator the active up matrix is

```
Y = [[1,0,0],[0,1,0],[0,5,0]].
```

For coordinate multiplication matrices M(x) one may form positive degree-neutral response M M^dagger+M^dagger M. The ordinary balanced sum over coordinates preserves the up socle nulls and the exact loop fails to lift rank. A coherent channel combines z3 and z4² on the e5 chart: these have the same deck weight, so K=M(z3)+M(z4²) is permissible and its positive squared response is deck invariant. A second channel M(z4) gives the other chirality's necessary rotation. This is a minimal example (both chosen channels necessary for nonzero degree-two null-to-null coefficient; not an exhaustive minimization over all possible operators). Neither changes the monad polynomials or the inherited holomorphic scalar trace. Their sum gives l^T H_L Y H_R^T r=-5 on the canonical exact null vectors. Replacing K with M(z3)+i M(z4²) gives -5i and generates an oriented channel without independently random soft matrices.

All blocks are computed by Groebner reduction, graph-chart coordinate transforms and exact matrix products. The positive masses L=I+epsilon H_L/100 and R=I+epsilon H_R/100 have no chosen spectral eigenvectors. The normalization 100 and loop prefactor lambda are illustrative choices; neither derives physical SUSY parameters.

The exact determinant coefficient of Y+lambda F at order epsilon² is

* balanced: 0 (rank always remains two);
* minimal real channel: -lambda(lambda+2)(lambda+6)/288000;
* oriented channel: -i lambda(lambda+2)(lambda+6)/288000.

For positive lambda these coefficients certify rank three for sufficiently small nonzero epsilon. The down comparator is a supplied real rank-two matrix (not a native derived down mass tensor). Under the same left response and the chart-derived char0 right response it gives rank three; the weak-basis CP trace Im Tr([H_u,H_d]^3) has exact first derivative 155 lambda(lambda+2)^11/64 for the oriented channel, zero for real controls. Thus an oriented allowed local response can generate complex flavor interference, but a prediction of the observed CKM matrix still requires the actual down coupling, smooth Hermitian metric, and dynamical phase selection. Exact quadrature at lambda=.1, epsilon=.1 gives up minimum singular value 5.65233e-9, down-comparator value 3.64251e-5, J=2.94903e-5; these are dimensionless control values, not a mass/CKM fit. The numerical smallest singular value scales as epsilon².

## Protection and price

All response matrices commute with the deck character action, and no monad equations are altered. The existing holomorphic tree/selection-rule protection is consequently not removed by this algebraic construction. This is not a proof of all-orders proton stability: a neutral soft term cannot introduce baryon violation in a theory with exact baryon symmetry, but it can dress preexisting allowed colored exchanges, and holomorphic zero alone is not enough to exclude nonholomorphic operators. A full heavy-sector vertex census, soft-term origin, and proton-decay amplitudes are still needed. Pass13208's wrapped-sphere vanishing argument is logically separate.

Pass13208's approximate light-gluino insertion and historical kaon bounds were replayed algebraically as a scale comparator, not updated experimental limits. Eliminating the two insertions gives d10*d5=MD/(L*tanbeta); hence the quoted real/imaginary kaon coefficient limits C4 imply m_scalar >= alpha_s sqrt[MD/(9 L tanbeta C4)], before cancellations/RG. This explains why merely deriving a native nonzero off-diagonal response does not automatically resolve the heavy-partner/force-mismatch price. See JSON for examples.

Replay: `python radiative.py`. Requires Python, NumPy, SciPy and SymPy.

Sources: prior rational fixture and cup/tear proof (Jan02y); Pass13208 commit 97210e61f9a61588abd9491b9e02c21771047af0, especially analysis/toe_pass13208_loops.py and papers/life/sections/08zzzz_zzzz_unloop.tex; Altmannshofer, Harnik & Zupan, arXiv:1308.3653 (radiative fermion masses in a heavy-sfermion regime); Crivellin, Hofer & Rosiek, [arXiv:1103.4272](https://arxiv.org/abs/1103.4272) (chirally enhanced self-energies and effective vertices); Ferrandis and Haba, [hep-ph/0404068](https://arxiv.org/abs/hep-ph/0404068) (radiative masses and supersymmetric flavor violation). No external formula is claimed to derive this native scalar mass operator.
