# A genuine regular-bundle family hierarchy (dec23aj)

Master 00227a859efce9a4d6a2ce387b44a8cc0f76c089 includes previous compact HYM limit. Parallel Pass13111 finds a geometric parity construction with first logarithmic mass step bounded by 0.17 versus target 6.27; approaching actual singular quintic monads gives divergent normalized coupling, not small steps. Here is a distinct route: tune one *regular* coefficient of the already verified mirror-free stable SU3 monad, while holding a specified rational Higgs direction fixed. At that point the mass contraction drops to rank one and turns on at three different powers of the regular parameter. The exponents survive exact physical kinetic normalization without calculating its unknown entries.

## Native regular point

Actual C5-equivariant monad O(1)^6 -> O(2)^3 on Fermat quintic, source weights [0,1,2,3,4,0], target [0,1,4]. Coefficient rows [7,2,6,8,9,7],[1,3,2,lambda,6,6],[8,9,5,5,5,4]. Entry ij multiplies x_(b_i-c_j mod5). Prior exact rank-drop classification shows lambda=0 is regular, stable, with H1 dimension3 and H2=0: the only extra ambient rank-drop support is coordinate x2 (off Fermat); the one generic orbit also misses Fermat. None of the ten genuine singularities lies at zero. Thus all fields and determinant-normalized actual HYM metric vary smoothly in a neighborhood of zero by stable HYM elliptic implicit function theorem. The cubic is finite and holomorphic there.

Use fixed regular basis q0=(x2*x3,0,0), q1=(x1*x4,0,0), q3=(0,x2²,0). Unlike the prior generic q0,q1,q2 basis (q2=(x0²,0,0)), it is a basis at lambda=0 by exact modular full rank. The six source-section images plus q0,q1,q3 have rank9 mod101, proving rank9 characteristic zero. The cubic slice M(q3) is invertible mod101, hence over C. Its explicit modular matrix is [[50,9,88],[9,40,57],[88,57,43]]. The replay derives these from the independent 409-rank symmetric-power monad quotient, not an assumed residue form. Eight of nine natural invariant monomial slices have mod101 rank2 at zero, while all nine have rank3 at lambda=1 and 8 (modular rank lower bounds until analytic rank upper proof).

## Degeneration of residue covectors, not of the physical bundle

Use earlier exact rank-drop orbit parametrization. R(P)-lambda D(P)=0 with ascending R=[0,226453500,-479008992,202397184], D=[4501875,-14903350,10672200]. X=(88P-84)/315, Y=(396P-175)/168, L=6X-14/11, k=175/44, U=-7/11, Q=XY. At lambda=0 its three distinct roots are P_a=0, P_b solving L=0, P_c=11375/17424. Each root P_i(lambda) is analytic and P'_i(0)=D(P_i)/R'(P_i). At nonzero lambda small, away the true singularities, the previously proved native residue theorem writes cubic as a sum of three nonzero weighted cubes of evaluation covectors. In the regular q0,q1,q3 basis these covectors before arbitrary scaling are (Q,P,A), with A=U k X² Y/(L P). This last expression follows from q3 evaluation psi1*x2²=U*x2²/x4, x2=(X/P)x1² and x1^5=k Y P²/L.

The first two covectors have A~a_i/lambda with a_i nonzero, while the third remains finite. Rescale the first two by A:
  l_a=(lambda u_a,lambda v_a,1)+O(lambda²);
  l_b=(lambda u_b,lambda v_b,1)+O(lambda²);
  l_c=(Q(P_c(lambda)),P_c(lambda),A(P_c(lambda))).
Here u_i=Q(P_i)/a_i, v_i=P_i/a_i. The exact rational values of a_i are a_a=U k X(P_a)^2 Y(P_a)/(L(P_a) P'_a), a_b=U k X(P_b)^2 Y(P_b)/(P_b L' P'_b). Write l=(0,0,1). The divided difference d=(l_a-l_b)/lambda has finite nonzero limit, independent of l and l_c(0). The mod101 check gives determinant of these three covectors (up to orientation sign) 60. It certifies each rational denominator used is invertible in that field and all nonvanishing claims lift to characteristic zero. 

Let cubic = c_a(lambda) l_a³ + c_b(lambda) l_b³ + c_c(lambda) l_c³. Because physical bundle is regular, the tensor in fixed basis is holomorphic (choose nonvanishing determinant/canonical volume trivialization). Re-express in the analytic independent basis l_b, d, l_c: coefficients are c_a+c_b, 3lambda c_a, 3lambda² c_a, lambda³ c_a, c_c. Thus c_a has at most a simple pole, c_b opposite pole, c_c finite. Invertibility of M(q3) at zero forces nonzero residues κ=lim lambda c_a and nonzero γ=c_c(0): contraction of limiting cubic has rank ≤2 without one or ≤2 without the other. Therefore
  c_a=κ/lambda+O(1), c_b=-κ/lambda+O(1), c_c=γ+O(lambda),
  κγ != 0.
The limiting cubic is the binary nonsemisimple Frobenius part plus an independent simple cube:
  C_0 = β l³ +3κ l² d +γ l_c³.
This is a line-plus-double-point algebra in the evaluation geometry despite an entirely smooth physical HYM bundle. No divergent physical cubic here; the two supplied pole weights cancel.

## Fixed rational Higgs with rank1 and two hierarchical light masses

Let H=P_c q0-Q(P_c) q1 with P_c evaluated exactly at zero; this is a constant rational family direction, not varying with lambda. It vanishes on l and on l_c(0), but not on d. The exact evaluation slopes are
  h_a=P_c u_a-Q(P_c)v_a,
  h_b=P_c u_b-Q(P_c)v_b,
  h_c=(P_c Q'(P_c)-Q(P_c)) P'_c.
Modulo101, P_c=42, Q(P_c)=65, a_a=11, a_b=23, (u_a,v_a)=(24,0), (u_b,v_b)=(46,40), (h_a,h_b,h_c)=(99,39,13), h_a-h_b !=0. All are nonzero (except v_a=0 expected). The exact finite-field cubic matrix of this Higgs contraction at zero is diag(0,0,92), ranking one. Analytically, M_H(0)=κ(h_a-h_b) l tensor l, hence characteristic-zero rank exactly one.

For small nonzero lambda, determinant of M_H is (det row matrix)^2 times product c_i times product l_i(H). The row determinant vanishes linearly, c_a c_b c_c has double pole, all three l_i(H) vanish linearly with nonzero slopes. Therefore det M_H=Theta(lambda³), no cancellations. On the leading null two-plane (annihilator of l), the first-order matrix is rank1, namely γ h_c times restriction of l_c tensor l_c. The a,b contributions through order1 contain l factors and vanish after restriction on both sides. Thus one small singular value is Theta(|lambda|) (Schur complement or first-order singular perturbation), and the other is Theta(|lambda|²) by determinant. The heavy singular value is finite nonzero. For the actual HYM matter kinetic Gram matrices and normalized Higgs direction, all transformations from holomorphic basis to orthonormal basis are smooth invertible in this regular neighborhood. Two-sided singular value bounds preserve each exponent exactly. Overall moduli/Kähler normalization is smooth finite and nonzero for fixed compactification data. The actual physical Yukawa singular masses, conditional on supplying this Higgs expectation value, obey
  (m_heavy,m_mid,m_light) = (Theta(1),Theta(|lambda|),Theta(|lambda|²)).
In particular both consecutive log steps diverge as -log|lambda| plus bounded constants, unlike the parity-theta first-step bound. This is not a claim to predicted numerical prefactors, nor a fit to measured masses. For any sufficiently small nonzero lambda both light masses are nonzero and the compact bundle is still regular, with no mirror or singular HYM defect. The powers are derived; tuning lambda and selecting the Higgs direction are supplied. The E6 gauge invariant cubic and actual HYM kinetic normalization apply, but generating realistic SM Higgs and a D-flat vacuum, stabilizing lambda, CKM and independently observed mass ratios remain unresolved. Loop/nonperturbative corrections can dominate sufficiently small perturbative masses.

## Independent check and literature

Replay JS builds all 410 invariant degree-six symmetric-cube target monomials and source relations, exact Gaussian elimination mod101 for lambda=0,1,8; computes the 9 cubic contraction matrices for each point; independently verifies rational derivative slope nonvanishings and H rank1. Analytic reasoning above supplies exact characteristic-zero ranks and power-law exponents. No actual numerical compact HYM metric is fabricated. This differs from known heterotic rank-jumping textures (e.g. https://arxiv.org/abs/1512.05322); the new result is the explicit 0,1,2 exponents for this actual previously constructed stable mirror-free monad under physical normalization. Polynomial monad Yukawas use established method https://arxiv.org/abs/0904.2186; stability wall route to hierarchy https://arxiv.org/abs/1001.2317 not needed, since this is regular stability interior. Latest Pass13111 theta hierarchy and previous singular metric pole are distinct supplied mechanisms.

No push; no observed physical mass or final TOE claim.