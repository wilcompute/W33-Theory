# Operator-protected graded exchange and its curvature obstruction

The preceding gradedheat packet (ddf8eb6c, Life v0.161) showed that identical flat bosonic/fermionic spectra cancel the signed heat-exchange vacuum determinant, but assigning equal masses by hand offers no protection. It also found different curvature responses by using standard scalar/Weyl/vector Laplacians on S4. Here we ask whether the same elementary exchange operator itself can prevent mass-by-mass tuning and retain a gravitational response. The result provides exact operator pairing, a sharp no-go if it holds at all geometries, and a controlled curvature-only breaking mechanism (which yields a squared curvature, not an Einstein term).

## 1. A common incidence supercharge

Use the native K5 edge/triangle incidence complex, and actual periodic triangular tori of sizes 3,4,6. Put complex cochains on vertices, edges and triangles. A weighted local exchange A maps 0→1 cochains, B maps 1→2. For oriented edges i<j, U_ij is unit complex transport from j to i; define A phi on ij as U_ij phi_j-phi_i. The triangle comparator on i<j<k is B a=a_ij+U_ij a_jk-a_ik. Weighted metrics multiply by the square roots of positive diagonal cochain weights on the output and their inverse on input. Exactly

    BA phi = (U_ij U_jk-U_ik) phi_k

before weight factors. This is discrete holonomy curvature, gauge covariant; weighted BA is independent of the intermediate edge metric. General DEC precedent: [Hirani](https://thesis.caltech.edu/1885/), [discrete exterior calculus](https://arxiv.org/abs/math/0508341).

Declare the even record space C0⊕C2 and odd space C1; use the same local rectangular exchange Q=[A, B†]. The Hermitian odd exchange supercharge has offdiagonals Q,Q† and square with even E=Q†Q and odd O=QQ† blocks. Every nonzero eigenvalue is identical with equal multiplicities by the singular value decomposition. This remains true with arbitrary metric weights and curved unitary transport, regardless of nilpotency BA=0. It is the finite McKean–Singer supertrace identity. For every positive common mass shift m² and arbitrary f defined on the spectrum,

    Tr f(E+m²) - Tr f(O+m²) = (dim E-dim O) f(m²) = chi f(m²).

K5 truncated at triangles has chi=5; periodic triangulated tori have chi=0. If one instead primes out zero modes before the common mass shift, the strictly positive exchange spectra cancel exactly, even at nonlinear weights. The zero-mode/index contribution with unprimed massive trace is topological here, not a volume density selected by masses. It does not vanish in general topology.

This pairing is automatic for *every* eigenvalue and no individual equality fitting is needed. More strongly introduce a common arbitrary family mass matrix M (positive Hermitian, not necessarily diagonal in the supplied family basis), as E⊗I+I⊗M and O⊗I+I⊗M. The identity then gives chi Tr_fam f(M) independent of all connection and metric data. The replay uses twelve independently generated three-family matrices. Any local perturbation implemented by replacing Q itself respects the pairing automatically. A perturbation that merely preserves the Z2 grading but changes E and O independently does not; tested curvature-independent boson mass shifts reintroduce a nonzero determinant contrast linear at small splitting.

This is a finite graded one-particle comparator, not the physical spin-statistics content of a spacetime supersymmetric field theory. The signed determinant is the functional used in the previous gradedheat report, not a claim that thermal boson and fermion free energies cancel with ordinary antiperiodic boundary conditions. Bounded positive Euclidean operators are used throughout.

## 2. Strong no-go for perfect curvature-independent protection

For f_t(x)=log(1-e^{-tx}), the same identity makes the signed determinant independent of metric/connection variations as long as the two operators remain paired by Q and mass operator lies on the common independent factor. Thus its metric derivative, Hessian, induced stress tensor and Einstein coefficient all vanish (apart from possible topology changes or explicit metric dependence of the common mass regulator/index term). Exact cancellation at all geometries cannot be the source of nonzero gravity. This rules out the simplest proposal that full protected spectral pairing alone generates the desired Einstein term. It does not contradict the previous scalar/Weyl a0-only cancellation, whose different curvature couplings explicitly break pairing at nonflat geometry.

## 3. Curvature-induced breaking without mass mismatch

The actual even square is

    E=[[A†A,(BA)†],[BA,BB†]],    O=AA†+B†B.

The offdiagonal block is exactly holonomy curvature! If the two even record species cannot coherently interconvert, the natural *different* choice is the block diagonal parent D0=diag(A†A,BB†) (projection or pinching of E). This deletes the curvature mixing while retaining identical flat operators and arbitrary mass spectra without fitting. On every flat connection BA=0 and pairing exact, even under arbitrary metric weights. In curved connection the first two trace contrasts are exact:

    Tr D0 - Tr O = 0,
    Tr D0² - Tr O² = -2 ||BA||_F².

Consequently the unshifted heat supertrace begins chi - t²||BA||² + O(t³) at fixed finite geometry. The leading curvature-dependent term is QUADRATIC in holonomy, not linear curvature. The trace cancellation of the first moment holds at all geometries and does not rely on a small-curvature approximation.

For the log heat-exchange action there is an all-curvature inequality. With mass regulator m²>0 let g(x)=log(1-e^{-t(x+m²)}), and let L bound the spectra of E,D0. The pinching makes eigenvalues of D0 majorized by E; g is strictly concave. Therefore

    J = Tr g(D0)-Tr g(O)-chi g(0) = Tr g(D0)-Tr g(E) >= 0.

In fact let kappa(x)=-g''(x)=t² exp[-t(x+m²)]/(1-exp[-t(x+m²)])², positive decreasing. Since g+kappa(L) x²/2 is concave and g+kappa(0)x²/2 convex, the same majorization inequality on these functions yields the exact sandwich

    kappa(L) ||BA||² <= J <= kappa(0) ||BA||².

This is a nonperturbative finite positive curvature penalty, zero iff BA=0. It cannot supply a local scalar term linear in weak holonomy curvature, but may fit a gauge-field energy quadratic in field strength. For an Abelian connection with actual edge holonomy the squared entries are proportional to 2-2 cos(triangle flux) times supplied weights; this is a Wilson-type response generated from a *common* spectral parent by omitting precisely its curvature mixing, not a separately prescribed arbitrary mass splitting. If a spin connection is used, a comparable defect is curvature squared at fixed finite regulator, not automatically the Einstein scalar. Whether the omitted mixing is forbidden dynamically is unresolved. In continuum limits a uniform coefficient bound, renormalization and the relation between lattice connection and physical geometry still need proof.

An alternative escape is a genuinely curvature-sensitive, representation-dependent Q that pairs flat spectra but whose curved kinetic operators are not both squares of the common exchange. For example scalar versus spinor Lichnerowicz operators differ by R/4 plus connection terms and yield linear scalar curvature in a1 (standard identity, reviewed [here](https://math.mit.edu/~rbm/Loops2024/Isaac1.pdf) and [Vassilevich](https://arxiv.org/abs/hep-th/0306138)). That requires deriving the physical spin connection and ensuring flat pairing is protected against interactions; neither follows from the degree-graded incidence comparator. Exact flat cancellation with curved spectral mismatch is mathematically coherent; exact ALL-curvature spectral pairing and gravity from that same determinant are not.

## Replay

python gradedprotect.py tests K5 and periodic triangulations at 9,16,36 vertices; 3 metric weights each, 5 flux strengths, 16 heat/mass choices (960 determinant tests). Gauge transformations and weighted curvature identity checked in every case. All exact pairing, moment identity, positivity and two-sided trace bounds passed. Twelve arbitrary common three-family matrices also checked; 36 unequal-mass controls validate a positive splitting response. Example K5 curvature amplitude .001 yields ||BA||²~1.8041e-5 and trace contrast J~7.7184e-6 at t=.03,m²=.2; amplitude .01 yields quadratic growth ~.00077167, while all exact paired contrasts are zero within floating residual. No physical mass partners, gravitational coupling, cosmological constant, real-time continuation or full TOE are derived.
