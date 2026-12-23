# Native full Fermat family-frame monodromy and the local metric obstruction

## Context and parallel reconciliation

Current master daf701e121430647c74fe49c3719522864a9acd1. Read the latest Pass13108 and prior Pass13106–07 reports; no newer parallel commit at start. Pass13108 proves generic three-family cubic equals a sum of residues over three free C5 orbits of the rank-drop locus; its numerical HYM proxies remain order-one residuals. The prior Rocky packet proves H27/order81 cannot arise from fixed geometric symmetries of the actual monad; all 2,499 nonidentity base candidates fail exact matrix intertwining. We now find a different, exact origin of the full group as monodromy in actual compactification parameter space, and distinguish this from physical Berry action.

## 1. Explicit rank-drop orbit equation in a one-parameter actual monad family

Use the actual monad coefficients A=[7,2,6,8,9,7], B=[1,3,2,8,6,6], C=[8,9,5,5,5,4]; target weights (0,1,4), source weights (0,1,2,3,4,0). Vary ONLY B[3]=lambda, holding every other coefficient fixed (native lambda=8). Rank drop means there exists nonzero left null vector psi annihilating F(x). Work on open chart x0=1, psi0=1. Let psi=(1,a,b), and P=x1 x4, Q=x2 x3, c=x2/x1². All expressions below are in the quotient by C5 (P,Q,x1^5 invariant). The two b_i=0 columns yield

    U=a x4=-7/11, V=b x1=-35/44.

The b_i=1 and 4 columns respectively give

    X=cP=-(A1 P+B1 U)/(C1 V)=(88P−84)/315,
    Y=- (A4 P+C4 V)/(B4 U)=(396P−175)/168,
    Q=c P Y.

The b_i=2,3 columns give two expressions for x1^5; their equality reduces to

    P(A2 X+B2 U)(A3 Y+C3 V)−lambda C2 V U X Y=0.

Outside finitely many excluded coordinates/denominators, each root yields Q, c, x1^5 and then x2,x3,x4,a,b uniquely up to the five C5 choices of x1. At the actual supplied lambda=8 the three roots agree with earlier trace-field evaluations P=M_i/N_i to rounding. Thus all 15 points and their three orbit labels arise by a single cubic with coefficients in Q(lambda).

Clearing denominators and common gcd gives the exact polynomial R(P)−lambda D(P), ascending integer coefficients:

    R = [0,226453500,-479008992,202397184]
    D = [4501875,-14903350,10672200].

The degree-three numerator and degree-two denominator have distinct roots and no overlap (also verified modulo primes). The rational function R/D therefore has degree three. Its inverse defines a connected degree-three branched cover of the lambda sphere. Its discriminant as a polynomial in lambda, primitive ascending coefficients, is

    [953416560387470400,6746928470954784,2287026817788244,8494969490700,1374345905625].

It is squarefree: gcd(discriminant, derivative)=1 checked exactly modulo 31,101,103,107 without leading-coefficient loss. The two finite poles and the pole at infinity of R/D are simple, so no branching occurs over infinity. The four distinct finite discriminant roots give simple transpositions by local square-root continuation. The connected cover has transitive monodromy; a transitive subgroup of S3 containing a transposition is S3. Thus the actual rank-drop orbit labels have full S3 monodromy as this single supplied monad entry varies, not merely an arithmetic Galois group for one fixed rational tensor.

There can be finitely many additional forbidden lambda values where a denominator vanishes, the family representatives lose rank or a rank-drop point meets the fixed Fermat hypersurface. These are algebraic conditions not identically true (the original example is regular), and can be deleted from the base without reducing the monodromy group: paths and small puncture loops can avoid this finite set. This proves algebraic orbit-cover monodromy on the locally-free regular family, not a proof all the monads on every loop are HYM stable.

## 2. Full cubic-frame monodromy, including phase factors

Pass13108 residue theorem states that in orbit evaluation coordinates l_a(q) the holomorphic family cubic is a sum

    Y_f(q)=sum_a c_a l_a(q)^3 / f(p_a),

up to a common normalization, where c_a includes the nonzero local Jacobian factor of the simple degeneration. Keep F fixed at a regular member. The three independent invariant quintic deformations delta f=x0 q0(c0 q0+c1 q1+c2 q2), q0=x2x3, q1=x1x4, q2=x0² have invertible three-orbit evaluation by the previous cubic-field certificate (W invertible, x0 q0² nonzero at every orbit). Therefore f(p_a) provide independently adjustable complex local coordinates on the deformation space. Loops winding around f(p_a)=0 for one orbit, and winding zero times around the two others, exist in the regular moduli chart complement: choose generic points of the corresponding hyperplane away from the other evaluation hyperplanes; additional algebraic bad loci can be avoided by sufficiently small loops and connecting paths. The loop is not allowed to cross the rank-deficient divisor.

The corresponding cubic-normalized covectors are

    u_a=(c_a/f(p_a))^(1/3) l_a.

A simple loop around f(p_a)=0 multiplies that one normalized covector by exp(−2pi i/3), holding the others fixed. Hence the diagonal phase subgroup (mu3)^3 is generated. The monad-coefficient loops from section 1 act by permutations up to those same cube-root phases (after transport the normalized cubic itself returns). The generated group surjects to S3 and contains all 27 diagonal phases, so it has order 162 and equals the full monomial stabilizer (mu3)^3 ⋊ S3 of the Fermat cubic. The determinant-one subgroup has order 27 (H27) and the even-permutation subgroup order 81, matching prior EFT symmetry candidates exactly. Standalone replay enumerates the full group from three phase generators and two transpositions.

This is a concrete actual origin of the previously formal family-cubic group beyond fixed geometric automorphisms: it is algebraic monodromy of normalized cubic frames over complex-structure/bundle moduli. It does NOT establish physical family symmetry. In degree one the cohomology H1(V) is the cokernel of the global-section map H0(B)→H0(C), since H1(B)=0. These low-degree polynomial spaces are independent of the quintic equation. For fixed F this cokernel is canonically constant in f (on the regular locus). Even when lambda varies, a chosen rational polynomial representative basis gives a single-valued trivialization away from exceptional basis values. Thus the phase monodromies are multivalued normalization of cubic frames, not a forced nontrivial flat monodromy of the cohomology bundle. A Hermitian metric and physical Berry connection are needed. In particular if the physical metric were proportional to the unique cubic-invariant target, the normalized frame would be orthogonal and its Chern connection scalar locally; projective holonomy would match the monomial group. This is a sufficient conditional target, not the true metric.

## 3. Approaching phase-loop singularities cannot safely create a physical equal-coupling metric from bounded induced HYM proxies

One can construct a genuinely smooth free quintic f* passing through exactly one rank-drop C5 orbit while avoiding the other two. Consider the linear system of invariant homogeneous degree-five polynomials vanishing at p. For every x outside C5 p choose a linear form ell vanishing at p but nonzero at each g x. Its norm product over g∈C5 of ell(g ·) is invariant degree five and vanishes at p, yet is nonzero at x. Therefore the base locus of this system is precisely C5 p. For ell vanishing at p but not at the four other orbit points, its norm has a nonzero first derivative at p; generic sections are smooth there. Bertini away from the finite base locus gives a smooth generic quintic, and by avoiding the coordinate points it is free under C5. The remaining rank-drop orbits are avoided generically. Let f_epsilon=f*+epsilon h, with h(p)≠0, and restrict small nonzero epsilon. Smoothness persists, V is a bundle there, and its residue coefficient in the selected orbit grows as 1/epsilon.

At a simple rank-drop point in the ambient P4, the rank-two part of the 3×6 matrix can be eliminated holomorphically by an invertible 2×2 minor. The remaining Schur row consists of four local functions whose derivative is nonsingular because the rank-drop zero is simple. In ambient local complex coordinates centered at p, its smallest singular value is comparable to r=|x|, with the other two bounded away from zero. Use a supplied smooth uniformly positive ambient Hermitian metric and smooth base metric with uniformly controlled local volume; these need not be actual HYM solutions. The metric pseudoinverse lift L=F†(FF†)^(-1) then satisfies ||L||≤C/r. Its antiholomorphic derivative obeys ||dbar L||≤C/r² (for constant ambient metric, dbar L=Pker dbar(F†)(FF†)^(-1); bounded metric derivatives preserve this bound). For a bounded holomorphic representative q, the Dolbeault cohomology representative dbar(Lq) lies in ker F. The determinant-line metric in the exact-sequence trivialization is proportional to det(FF†)≈r²; determinant normalization multiplies the induced rank-three Hermitian metric by a factor comparable to r^(-2/3). Hence squared trial norm ≤C r^(-14/3).

On f_epsilon=0 near p choose three complex tangent coordinates t and solve the fourth by the implicit function theorem. For small epsilon and t one has r≥c(|t|²+|epsilon|²)^(1/2), since f*(0)=0, its gradient is nonzero and h(0)≠0. Thus the local trial norm integral is bounded uniformly:

    integral_0^R rho^5/(rho²+|epsilon|²)^(7/3) d rho
      ≤ integral_0^R rho^(1/3) d rho = 3 R^(4/3)/4.

The same bound holds at all five orbit points; outside their neighborhoods the map stays nonsingular. The finite trial Gram is uniformly bounded; harmonic projection for these supplied induced metrics only decreases it in PSD order. Any fixed covector l_a therefore has norm bounded below in the inverse harmonic metric (assuming nonzero l_a), while its residue coefficient grows as |epsilon|^(-1). Thus the physical-normalization comparator amplitude diverges at least proportionally to |epsilon|^(-1). Equivalently, a symmetry metric with bounded common amplitude would have to grow at least as |epsilon|^(-2/3) in some normalized family direction, impossible for this bounded Gram.

This estimate is not a uniform HYM theorem. The true bundle HYM metric could degenerate unboundedly, and resolving that is precisely necessary for a physical Berry-phase or perturbative equal-coupling interpretation. HYM degeneration is a subtle PDE problem; see e.g. [Singular Donaldson–Uhlenbeck–Yau theorem and degeneration](https://www.math.umd.edu/~raw/papers/degeneration.pdf). The statement above is rigorous for the smooth uniformly controlled induced comparators (and for true metrics uniformly bounded relative to them), not a claim of actual curvature control or supersymmetric vacuum.

## 4. Conclusion

The full 162-member family-cubic group is now obtained from two independently verifiable native mechanisms, monad rank-orbit permutation and cube-root residue phases. The earlier geometric no-go is not contradicted: this is monodromy across moduli, not a fixed compactification automorphism. To turn it into a physical symmetry or compute family mixing requires a true stable HYM family, a metric connection, and a controlled transport path. The new local estimate shows why the obvious phase-divisor approach cannot simply be treated as weakly coupled equal amplitudes. Next tests: convergence of kinetic metrics along nondegenerate loops away from the divisor, projective Berry holonomy versus algebraic monodromy, and actual HYM degeneration asymptotics. No physical particle spectrum, vacuum or TOE claimed.

Replay: standalone Node matter.js. Exact polynomial coefficients, four modular squarefreeness/coprimality tests, numerical old-root comparison, and exact 162-element group generation. No repository-wide CI or physical HYM solve.