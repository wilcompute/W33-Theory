# From optimal protected memory to the signed E6 cubic

16 December 2026. Builds on [cubic memory](TOE_20261216_CUBIC_MEMORY.md), [angular selection](TOE_20261216_GAP_SELECTION.md) and the error-transparent construction in [clock tests](TOE_20261216_CLOCK_TESTS.md). The logical plane and the angular order parameter are different objects. The following connects them by explicit coordinates without identifying information with physical matter.

## 1. Optimization reconstructs trinification

Use the 28 odd three-qubit labels V, the 315 zero-XOR tetrads T and the seven-dimensional binary affine evaluation space C of the previous memory. A word u labels the uniform superposition on u+C. Work in C-perp/C and take a two-dimensional plane L there, giving four logical basis states. For unit signs s define the diagonal score

\[
 F(u)=\sum_{T}s_T(-1)^{|u\cap T|}.
\]

Require each of its 28 formal quartic derivatives (using variables before substituting signs) to give a cubic N with grad N(grad N(x))=N(x)x. The base Pauli signing satisfies this by the previous exact coefficient check.

**Theorem, finite computation.** The largest possible minimum score on L is 135. Up to the affine symplectic action and coordinate sign changes there is one maximizing pair. Its four states are precisely the top-score cosets, with gap 38 on the whole quotient by C. This is also the largest possible gap for four exactly degenerate top cosets forming such a plane.

* [Sign solver](toe_20261216_signs.py) expands the identities. Each of 64,260 monomial comparisons has exactly two signed contributions, giving a homogeneous binary equation on sign changes from the base. Each local rank is 24, joint rank 252. The solution dimension is 63. Coordinate flips have rank 21, Pauli difference rephasings rank 56 and together span all 63. Hence there are 2^42 classes modulo coordinates. Imposing equivalence under all 63 affine symplectic transvections, with separate coordinate flips for each, is inconsistent. Optimization selects an orbit, with symmetry breaking.
* Write U(x) for the unsigned score. The average on L is bounded by the number of neutral tetrads, exactly (315+U(x)+U(y)+U(x+y))/4 for a basis x,y. Enumeration of all 16,383 nonzero classes gives maximum 75, reached 336 times. This bounds the minimum by 135 even without the cubic equations. All three nonzero classes must attain 75. The resulting 1,120 planes form one orbit by explicit breadth-first traversal. The permutations preserve C and T.
* For the reference plane equality forces all 135 neutral signs positive. The remaining binary solution dimension is two. Translation by L already supplies these four signings, since T spans C-perp. The [full Walsh enumeration](toe_20261216_cubic_memory.json) has just four scores of 135 and runner-up 97. Translation by L preserves the plane. For any top word with score f the sum of 28 one-site flip costs is 8f, by counting each block four times. All flips leave the plane and each cost is even. Thus the gap is at most the largest even integer below or equal to 8 times 135 divided by 28, namely 38. The gap refers to minus F. To select the uniform superpositions add commuting X checks, for example a penalty of at least 38 per violated independent check. The diagonal score alone leaves the C translations degenerate.
* Each of the 336 classes has three disjoint weight-six representatives. For each of the three nonzero logical classes, omit the 18 sites in its representatives. The three complements intersect in one site. Removing it gives three disjoint nines. The 1,120 partitions are distinct, 40 per site. At the reference plane the special site is 8 (zero-based). Index each nine by its intersections with the other two classes' triples of supports, in cyclic order. This yields the tables A,B,C' in the [certificate](toe_20261216_signs.json). For example A has rows (19,6,7), (20,4,5), (3,21,22). After coordinate flips given by mask 146685088 the derivative at site 8 is exactly

\[
 \det A+\det B+\det C'-\mathrm{tr}(ABC').
\]

All 45 monomials match, including signs. Transitivity and coordinate equivalence transport this test to every optimum. The 40 triples of grids and qutrit descriptions are known, see [Lévay et al., sections 2 and 4](https://arxiv.org/abs/0903.0541). The result here is the reconstruction from score optimization and minimum logical supports. The numerical coincidence with 1,120 A2 subsystems of E8 supplies no equivariant identification by itself.

## 2. What the cubic can and cannot split

Take the symmetric tensor T of third derivatives of this cubic (use the equivalent root gauge from the previous memory), a complex background z and the trial mass matrix H = T z. This is a separate Yukawa model. It assumes a compatible scalar charge and a symmetric spin-contracted flavor coupling. It does not follow simply by adding a mass to the 56. The contraction T_ikl conjugate(T_jkl) summed over k,l is exactly 10 times the identity. A common-propagator self-energy with this contraction gives no splitting.

**Global reduction.** Let G be the compact unitary stabilizer of N up to phase. At the real vector v with entries 1,2,3 on one support triple and zero elsewhere, the [exact infinitesimal test](toe_20261216_orbit.py) solves dN(z)[Kz]=0 coefficientwise. The 36 real skew generators give rank 24 at v, spanning the off-triple real directions. The 42 imaginary symmetric generators together with the scalar phase give rank 27 in the imaginary directions. For any z maximize the real inner product of v with gz over G. Stationarity and skew-adjointness make gz perpendicular to all Kv. Thus every z is equivalent to a real triple (x,y,w). The Hessian transforms by unitary congruence up to phase, preserving its singular values. This argument includes singular orbits.

Put a,b,c equal to the three squared entries, S their sum, Q their pair sum and P their product. Equivalently these are squared norms of z, grad N and N respectively. On any of the 45 triples the other 24 coordinates form three groups of four disjoint pairs. Their singular values are the three absolute entries each repeated eight times. The remaining zero-diagonal symmetric 3 by 3 matrix has off-diagonals x,y,w up to signs. Consequently

\[
 \det(tI+H^\dagger H)=(t^3+St^2+Qt+P)^8\,[t(t+S)^2+4P].
\]

At fixed S and every positive t both Q and P are maximized at a=b=c. The negative log determinant with positive weight and finite cutoff therefore favors 26 equal singular values and one twice as large for S positive. At the other extreme a rank-one background gives ten nonzero equal singular values. Forty complex tests at three momenta supplement the rank proof.

**Ultraviolet obstruction.** The first two power sums of squared masses are 10S and 10S² minus 16Q. The latter varies, so this second sector reintroduces an angular logarithmic divergence in four dimensions. Even adding an arbitrary function of S,Q to the regulated potential cannot create a stationary point with three distinct positive a,b,c. At fixed S these give local coordinates Q,P by the nonzero Vandermonde determinant, and the derivative of minus log determinant in P is strictly negative. That derivative remains convergent in the four-dimensional ultraviolet. This excludes a fully split interior extremum for this ansatz. Boundary solutions, additional P-dependent interactions and other fields are open. These three parameters are not identified with measured generations.

## 3. Dimension and induced response

Return to the first, 28-line determinant of [angular selection](TOE_20261216_GAP_SELECTION.md). For Euclidean spacetime dimension D the radial measure in squared momentum is proportional to t^(D/2-1) dt. Finite angular differences require isotropic moments of squared gaps up to and including floor(D/2), by the large-t log expansion. The E8 frame has first two moments 36 and 108. An axis gives third moment 756. Orient two axes with overlap 1/3 and normalize their difference. All squared gaps there are 0 or 3, so exactly 12 are 3 and the third moment is 324. Therefore D must be below six. If one independently requires complex Weyl chirality (even D) and local propagating massless Einstein gravitons (D at least four), D=4 alone remains. The latter condition uses the standard transverse traceless polarizations in flat Lorentzian spacetime. Relativistic causal propagation alone permits other dimensions. This is a conditional compatibility test. Section 2 prevents extending the same bare finiteness claim to both sectors.

Take one minimally coupled vectorlike Dirac species per line and a common Abelian charge q. Use Euclidean positive scalar curvature on the sphere, unit reference mass, F² = F_mu_nu F^mu_nu and proper time s. Dropping the common 2/(4 pi)^2, the parity-even effective action density to the displayed orders is

\[
 \int ds\,s^{-3}K(s)(1-s R/12+s^2 q^2 F^2/6+\cdots),\quad K(s)=\sum_i e^{-s m_i^2}.
\]

This follows from E + R/6 with curvature endomorphism -R/4, and the spin-averaged gauge terms E²/2 and connection curvature squared/12 contributing 1/4 and -1/12, respectively. See [Vassilevich](https://arxiv.org/abs/hep-th/0306138). The absolute Einstein and Maxwell signs are conventional for this regulator, with quadratic and logarithmic divergences. A background metric, continuum kinetic operator and equal charges were supplied. The residual charge assignment with magnitudes 1 and 3 is a different calculation.

At an axis, the second derivative of K along any unit tangent is
\(18s(e^{-9s}-e^{-s})+144s^2e^{-s}\).
The Laplace transform of this divided by s is
\(\Pi(t)=1152/((t+1)^2(t+9))\).
The angular stiffness to these orders is therefore

\[
 \int_0^\infty t\Pi(t)dt-\frac{R}{12}\int_0^\infty\Pi(t)dt
 +\frac{q^2 F^2}{6}\Pi(0)
 =162\log9-144-\frac{144-18\log9}{12}R+\frac{128}{6}q^2 F^2 .
\]

This predicts a finite relative response in model units for weak, slowly varying backgrounds. The [orbit data](toe_20261216_orbit.json) also compare the axis and difference direction with a common infrared squared-mass shift because the latter has zero modes. These coefficients do not fix Newton's constant or the fine structure constant.

As a discrete check put Wilson hops (1 minus or plus gamma) times link phases on a single square, with hopping strength h. The oriented spin trace is -8. The [symbolic test](toe_20261216_response.py) verifies at four fluxes that the determinant is (1+8 cos(flux) h^4+16 h^8)^2. Hence minus log determinant costs 16 h^4 (1-cos(flux)) at leading order relative to flat links. This supplies a microscopic positive flux stiffness under the Wilson choice. A dynamical metric still needs a separate construction. [Data](toe_20261216_response.json).

## 4. Universal operations in the ideal single-error model

The selected [[28,2,4]] code has X checks C and Z checks perpendicular to C+L. Use the 135 neutral tetrads as redundant Z checks. For a logical Pauli choose like-type physical representatives P_w and set H=sum a_w P_w. Normalization requires sum a_w=1. A single anticommuting site error reverses the terms through that site. Thus transparency is equivalent to zero signed marginal at each site. This specializes [error-transparent evolution](https://arxiv.org/abs/1210.8007) to the actual logical supports.

| Generator | Least maximum weight within this ansatz | Minimum sum of absolute coefficients there | Terms in witness |
|---|---:|---:|---:|
| Z1 | 6 | 5 | 16 |
| Z2 | 6 | 5 | 17 |
| Z1 Z2 | 6 | 5 | 28 |
| X1 | 10 | 6 | 19 |
| X2 | 10 | 6 | 19 |

[Generator code](toe_20261216_gate.py) excludes smaller weights by exact augmented rank, uses linear programming for candidate supports, then verifies rational primal and dual solutions. [Term masks and coefficients](toe_20261216_gate.json) use bit i for site i and numerator divided by den. The dual inequality is absolute column pairing at most one. Each of the five sums acts on all 85 sectors as H E = E H on code inputs. The passive score costs 38 for 27 sites and 54 at site 8, independent of logical state. Z errors leave it unchanged. A stabilizer penalty adds only syndrome-dependent phases.

Arbitrary X and Z rotations plus exp(-i pi ZZ/4) suffice for two-qubit universality, including T up to phase via exp(-i pi Z/8). Products of Z generators on separate blocks extend entangling control to multiple blocks with weight at most 12. During any sequence a single Pauli at any time can be moved to the end on the code, up to a syndrome phase for the passive terms. Measure the checks ideally, invert the unique matched single error or flag an unknown syndrome, then resume. All 84 nonidentity single errors are distinguished. All 3,402 two-site Pauli patterns flag in a static syndrome test. This last test makes no assertion about two faults during noncommuting dynamics.

With independent site faults of probability p per ideal correction interval and at most one Pauli per affected site, the probability outside the guarantee is at most 1-(1-p)^28-28p(1-p)^27, bounded by 378p². This is a data-only bound. Simultaneous signed interactions, reliable checks and clean recovery are assumed. Serializing the terms can destroy mid-gate transparency. There is no noisy syndrome circuit threshold here.

## Reproduction

Run the previous switch cubic and cubic memory scripts first if their tracked JSON inputs are absent. Run the four linked Python scripts with NumPy, SciPy and SymPy and assertions enabled. On the server and Windows the four result files agreed by SHA-256 after line ending normalization. The LP support can vary with solver version. The rational certificate is the check.
