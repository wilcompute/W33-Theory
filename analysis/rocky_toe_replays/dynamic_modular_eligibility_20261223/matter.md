# Physical family holonomy: the actual stable HYM family extends across algebraic transposition branch points

## Context / parallel update
Master 19a975c99f6272481f7f6b74bf33fdd1c3007f6c at start. Read Pass13109: one net-three-family candidate on (2,2,3) is not mirror-free and stability not proven; only 1 of 62 positive quintic monads has equal family and rank-drop-point counts; numerical refined bundle metrics still give largest coupling ~23.8 with HYM residual order one; six searches failed simultaneously to obtain near-orthogonality and perturbative couplings. Up-type flux partners classically massless. Prior packet native causal exchange_.../matter.md derived the actual degree-three orbit-cover permutation monodromy S3 and full Fermat group 162 after independent cubic-root phases. Here we test the physical metric holonomy.

## 1. Main exact result: all four algebraic orbit branch points have nonsingular stable bundles on the actual fixed Fermat quintic

Use the prior exact actual family varying the coefficient lambda=B_3 in the map F: O(1)^6→O(2)^3, with remaining coefficients A=[7,2,6,8,9,7], B=[1,3,2,lambda,6,6], C=[8,9,5,5,5,4], source/target weights [0,1,2,3,4,0]/[0,1,4]. On rank-drop locus put x0=1, psi0=1, psi=(1,a,b), P=x1x4, and

    U=a x4=-7/11, V=b x1=-35/44,
    X=(88P−84)/315, Y=(396P−175)/168,
    L=6X−14/11, k=175/44,
    Q=x2x3=X Y, c=x2/x1²=X/P, Z=x1^5=k Y P²/L.

As proved earlier, orbit labels solve R(P)−lambda D(P)=0 with ascending coefficients
    R=[0,226453500,-479008992,202397184],
    D=[4501875,-14903350,10672200].
The degree-four simple branch discriminant Delta(lambda) is
    [953416560387470400,6746928470954784,2287026817788244,8494969490700,1374345905625].
Its constant term is nonzero.

At a rank-drop point the Fermat defining polynomial equals
    f_F=1+Z+c^5 Z²+(P Y)^5/Z²+P^5/Z
       =1+k Y P²/L + k² X^5 Y²/(P L²) + P Y³ L²/k² + P³ L/(k Y).
Multiply by k² P L² Y. The numerator is the degree-ten polynomial
    N=k² P L² Y + k³ Y² P³ L + k⁴ X^5 Y³ + P² Y⁴ L⁴ + k P⁴ L³.
For each modular prime p=31,101,103,107, form G=N P L X Y (degree14) to include all possible poles and chart zeros. Compute the exact resultant in P, Res(G,R−lambda D), by interpolation from direct finite-field resultant evaluations (degree bound14), then check it at all remaining lambda values in Fp. In all four fields, gcd(Res,Delta)=1. Delta has unchanged leading degree and denominators invertible, so coprimality proves this over Q as well. This excludes both Fermat intersections and vanishing P,L,X,Y at *every* root P of *every* branch polynomial lambda_c.

No hidden chart exceptions: write psi=(s,a,b). The b_i=0 columns imply a x4=−(7/11)s x0 and b x1=−(35/44)s x0. If s=0, either a,b both nonzero force x4=x1=0 and remaining columns force x3,x0,x2=0; if only a or b nonzero all coordinates similarly vanish for lambda≠0. If x0=0 with s≠0, cases a,b both nonzero, only one nonzero or both zero again force all coordinates zero by columns 1–4. Thus s,x0,a,b,x1,x4 nonzero and chart is valid. If x2=0 then P=21/22 from column1, column3 demands 8Y+5V=0, but actual Y=29/24 does not satisfy this. If x3=0 then Y=0 and column2 forces L=0, impossible (their roots distinct). Remaining column2 gives L≠0. Therefore all rank-drop points for lambda≠0 are covered by the cubic reconstruction (even at collisions). Since lambda_c≠0, the resultant proves F is surjective on the actual Fermat threefold at all four lambda_c.

## 2. Stability and true HYM extension, not just a supplied proxy

For any of these lambda_c the locally free rank-three bundle V has c1=0 by the monad. H0(V)=kernel of degree-one source to degree-two target global sections on X, a 45×30 matrix independent of the defining equation in these degrees. Construct an explicit 30×30 minor by pivot-row elimination at lambda=8 mod101; its polynomial in lambda has degree ≤5 (only one monad column varies; it acts on five source monomials). Interpolate and verify at all 101 residue classes. The minor is exactly 96 lambda³ mod101, coprime to Delta. Thus H0(V)=0 at every lambda_c. Dual sequence gives H0(V*)=0 by vanishing of H0(O(-1)), H1(O(-2)). Smooth quintic Picard rank1 and det V trivial: if a rank-one or rank-two subsheaf destabilized V, its determinant O(k) with k≥0 would produce a section of V(-k) or wedge² V(-k); multiply by a nonzero O(k) section to contradict H0(V)=H0(V*)=0. This is the elementary Hoppe argument. So V is stable upstairs and downstairs (destabilizer downstairs pulls back).

Every lambda_c has a genuine unique determinant-normalized HYM solution by DUY. The fixed smooth Fermat base allows a smooth local family of connections/metrics through lambda_c: in suitable smooth bundle trivializations, the HYM metric equation's linearized operator on tracefree endomorphisms is elliptic and invertible at a stable solution, since a kernel would be a parallel tracefree holomorphic endomorphism. Implicit function theorem yields smooth dependence. Cohomology H1(V) dimension 15 upstairs, 3 invariant downstairs, persists nearby by global-section rank; hence harmonic projection and matter Gram also vary smoothly and are nondegenerate (isolated nonzero Laplace spectrum on compact smooth space with fixed kernel dimension). Reference for the numerical HYM setting: [Cui, Numerical Hermitian Yang-Mills Connection for Bundles on Quotient Manifold](https://arxiv.org/abs/2302.09622); that paper treats a different monad and is not a replay of these coefficients.

Consequently the physical matter-metric Chern connection (and any smooth adiabatic zero-mode Berry connection defined by compatible choices) is regular across each algebraic transposition branch point. The holonomy of arbitrarily small circles tends identity, with O(radius²) in regular gauge/curvature. But the cubic-normalizing frames still exchange two orbit labels for each such circle. Thus the algebraic transposition is not forced physical Berry holonomy even on the actual HYM-compatible monad family. A loop at finite distance could have nontrivial transport, requiring actual Berry calculation; the connection cannot be identified with the discrete monodromy.

At a simple branch tau=lambda−lambda_c, P±=P_c±a sqrt(tau)+O(tau); the residue Jacobian is the derivative of the cubic orbit equation times nonvanishing factors (local elimination is regular there). Thus weights of the two coalescing residues are asymptotic to nonzero ±const/sqrt(tau). The evaluation vectors l(P)=[Q(P),P,1] up to the nonzero chart factor, with Q=X Y genuinely quadratic. The three functions l(P_c), l'(P_c), l(P3) are independent by confluent Vandermonde since the third root P3 differs from P_c. Therefore the cubic-normalized target Gram has eigenvalue scales |tau|^(-1/3), 1, |tau|^(2/3), or condition Theta(|tau|^-1). Indeed weighted coalescing rows have dominant common direction and suppressed difference of order |tau|^(1/3), while the third row stays finite. No overall rescaling can match it with the smooth positive physical HYM Gram near lambda_c. This is a stronger version of the earlier metric gate, now with an actual stable physical family rather than a candidate numerical metric.

## 3. Phase-divisor comparator: exact local harmonic minimization with vanishing Berry phase

This complementary calculation treats an actual local normal form, not the global HYM solution. Near a simple rank drop meeting the quintic, use the reduced row F=(z1,z2,z3,epsilon) over a smooth flat ball in C³ with squared radius T, and determinant-normalized induced kernel metric (multiplier (rho²+|epsilon|²)^(-1/3)). Fix the boundary lift to the canonical pseudoinverse of F, and minimize the Dolbeault norm over smooth lifts S with FS=1 and this boundary. The energy is convex; U(3) averaging gives a radial minimizer, uniquely modulo holomorphic differences vanishing on the boundary (which are zero). Write t=rho², e=|epsilon|, S=(bar z_i a(t), (1−t a(t))/epsilon). Derivative Frobenius norm² is 2a²+(1+t/e²)(a+t a')². For y=t a and u=t/e² the energy up to a positive universal angular constant C is

    E=C e^(4/3) int_0^U [2(u+1)^(-1/3)y²+u²(u+1)^(2/3)(y')²]du,
    U=T/e², y(U)=U/(U+1), y(0)=0.

The Euler equation (u²(u+1)^(2/3)y')'=2(u+1)^(-1/3)y has regular solution y_raw=u 2F1(8/3,1;4;−u); integral form 3 int_0^u(1−s/u)²(1+s)^(-8/3)ds. Normalize by y(U)/y_raw(U). Integration by parts gives exact minimum E/(C T^(2/3))=U^(10/3)(U+1)^(-4/3)y_raw'(U)/y_raw(U). Let Jn=int_0^U s^n(1+s)^(-8/3) ds. They are elementary for n=0,1,2, and y_raw=3(J0−2J1/U+J2/U²), y_raw'=6(J1/U²−J2/U³). As U→∞, y_raw→9/5 and y_raw'=27/(5U²)−27 U^(-8/3)+..., so E/(C T^(2/3))=3−15 U^(-2/3)+O(U^-1). Unlike the residue coefficient 1/epsilon, this metric tends a positive finite value.

For a radial Hermitian line metric h(e)=E(e) in a holomorphic basis, the parallel Chern phase around epsilon circle is exp(−i pi d log E/d log e)=exp(i 2pi d log E/d log U). Its phase angle tends zero as (20pi/3)U^(-2/3). Exact closed-form replay evaluates the Euler residual and phase over 1,000 values. At T=1 and e=.1,.01,.001,.0001 numerical phase angles in radians are .658318,.040755,.00204725,.0000967337. Thus even exact local matter minimization with supplied determinant-normalized induced metric does not reproduce the algebraic cubic-root phase −2pi/3. True global HYM may degenerate, boundary conditions may change; this does not exclude such physical effects. It provides a calibrated local baseline.

## 4. Additional exact constraints on physical inference from family metrics

On the actual Picard-rank-one compactification, changing only the overall Kähler modulus g_t=t g_* leaves the determinant-normalized HYM fibre metric fixed by uniqueness (equation contraction scales uniformly), and the Dolbeault Laplacian scales by t^-1. Harmonic forms are unchanged; their integrated (0,1)-form metric scales t², or t^-1 with volume-normalized integration. Family angles and relative Yukawa norms are independent of this overall scale, and projective Chern connection along this scale-only family is zero. Varying the overall volume cannot fix the missing target or generate projective family holonomy.

Even full Gram measurements ON a loop do not determine Chern transport. On a trivial holomorphic vector space take H(r)=U diag(exp(f_j(r))) U† for fixed U unitary, with f_j(r0)=0 and r0 f'_j(r0)=alpha_j. Smooth narrow annular bumps allow arbitrary alpha_j and arbitrarily small sup norm of H-I, with H=I exactly on the entire circle. Yet Chern parallel holonomy is U diag(exp(−i pi alpha_j)) U†, arbitrary. Thus physical Berry claims require derivative information/curvature, not merely pointwise canonical normalization or a fixed algebraic cubic tensor. If in normalized cubic frames the physical metric were scalar on a whole neighborhood, its projective Chern connection would be trivial there and transitions would implement the monomial frame holonomy; the actual stable branch points contradict that premise locally.

## 5. Replay and remaining targets

Standalone Node matter.js evaluates:
- exact modular polynomial resultant via interpolation plus testing all unused residues at four primes, proving no Fermat monad singularities at algebraic transpositions;
- exact global-section minor polynomial using modular rank and interpolation checked at all residues;
- radial Euler equation and quantitative phase-suppression model.

No full global HYM numerical solve, no measured physical Berry holonomy, mass spectrum or TOE claim. The branch-point result is analytic stability/regularity of the actual monad; the phase-divisor model is illustrative local metric minimization only. Future physically meaningful monodromy searches need *genuine* HYM/zero-mode singular loci or finite moduli loops, and actual metric/connection derivatives, with adiabatic gap control.