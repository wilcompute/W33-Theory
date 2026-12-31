# The geometry-stiffness route to neutral matter conversion, and an exact Kramers transport obstruction

The preceding full fourth-order calculation falsified near-perfect neutral quartet conversion at g=10,K=1 once the accompanying diagonal interactions were restored. Rather than insert a compensating arbitrary diagonal term, this pass asks whether the **physical Wen stiffness** K and actual Gauss-linked electric energy can themselves change the competition. The full coefficient is recalculated, not tuned entry by entry. There are two independent results: a narrow physical avoided crossing and a broad strong-geometry branch where strong conversion returns. A symmetry theorem separately rules out direct PH-partner transport at any coupling.

## 1. Exact Kramers partner no-transfer theorem

Let Theta be an antiunitary with Theta²=-I and let a time-independent Hermitian H commute with Theta. For every spectral projection P_E, Theta P_E=P_E Theta, and

 <Theta psi|P_E psi> = <Theta P_E psi|P_E psi> = 0.

The final equality is the Kramers antisymmetry of an arbitrary vector with its own antiunitary image, not just of a Hamiltonian eigenvector. Expanding the unitary in these projectors therefore proves

 <Theta psi|exp(-itH)|psi> = 0

for every t, even if psi is not an energy eigenvector. More generally every spectral function f(H) has this zero matrix element (the function need not be Hermitian). This is a direct consequence of the usual Kramers theorem, rather than an imported rule about particle number. The fixed-H hypothesis matters: a sequence of independently PH-symmetric but noncommuting controls need not obey the same transition theorem.

In our actual projected exterior neutral sector the antiunitary PH has square -1, inherited from the full local Wen environment and opposite atom/exterior PH signs. It exchanges empty and fully occupied exterior configurations, both gauge neutral. Although their exact energy expectations are symmetry-degenerate, that degeneracy cannot be used for a coherent vacuum-to-full transition under the static PH-even Hamiltonian. The apparent simple resonant route is strictly forbidden. Each calculated complete fourth-order matrix is checked for PH covariance; the largest numerical vacuum-to-full probability in the time scan is roundoff. Four-particle and six-particle states are PH partners of each other, not of the vacuum, so neutral quartet creation is not forbidden. This distinguishes conserved charge, Kramers orientation and admissible matter transport.

## 2. Only physical parameters are changed

We use the exact previously derived local full physical Wen Schmidt neighborhood plus ten exterior CAR modes. In the neutral one-link Gauss sector the normal exchange shifts electric flux E by the flavor charge and the electric energy is k_e Q_atom². The positive local bare Hamiltonian is

 H0=g(H_Q+2)+4K I-2K(A tensor A_e+B tensor B_e)+k_e Q_atom².

A,B are the actual physical projected atom axes, not arbitrary independently selected hopping controls. The zero-energy subspace W is the Bell atom/environment ground times exterior neutral Sz=0 states. R is the reduced inverse on positive energies; for all g>=0, K>0, k_e>=0 its complement has gap >=4K. In the complete physical CAR basis the same exchange V induces

 H_eff = -h² D + h⁴ H4 + O(h⁶),
 D=W† V R V W,
 H4= -W† V R V R V R V W+(D C+C D)/2,
 C=W† V R² V W.

D is scalar, so its relative phase cancels from the probabilities. No independently selected counterterm, chemical-potential fit or removal of detunings occurs. The model is still a single active-site Wen neighborhood, static bare exterior modes and one electric link, not a full moving chiral lattice.

For every parameter set, construct the actual ten-dimensional neutral Sz=0 fourth-order matrix and evolve from exterior vacuum. Define the scaled time tau=h⁴ t max_{j != vacuum}|H4_(j,vacuum)|. Sample 601 times tau=0..30; record maximum neutral four-particle probability, all diagonal detunings relative to direct conversion, and full PH state probability. The previous 301-sample test is extended to a parameter survey. To distinguish finite-window observation from all-time feasibility, use spectral projectors P_E of H4 and projector P4 onto all neutral four-particle states:

 ||P4 exp(-itH4) v|| <= sum_E ||P4 P_E v||.

Square and cap at one. This follows directly from the triangle inequality and yields an all-time ceiling for the exact effective matrix. Numerical evaluation either groups degenerate Kramers eigenvectors or sums individual eigenvectors (a weaker ceiling). Exact eigenvalues/projections are not interval-certified, so numerical ceilings are diagnostics rather than rigorous numerical interval bounds. The analytic inequality and Kramers rule are exact. Related spectral transfer formalism: https://arxiv.org/abs/1102.4898; SW expansion https://arxiv.org/abs/1105.0675; Wen plaquette https://doi.org/10.1103/PhysRevLett.90.016803.

## 3. A narrow low-stiffness avoided crossing

With g=10, k_e=0, at K=.3 the full neutral quartet probability reaches .5152764 (spectral ceiling .6811606). K=.301 gives .5443299, whereas K=.299 gives .2053899 and K=.303 only .0986292. At k_e=1, K=.301 the probability is .5858590, ceiling .9932125, while K=.299 and .303 give .15131 and .12531. At k_e=10 the response shifts toward K=.303, with .4858365; K=.3 gives .0435978. The minimum direct diagonal detuning ratio falls to about one near resonance, in contrast to approximately 79 at the original K=1, k_e=0. This is an actual avoided-crossing region produced by changing a physical microscopic interaction scale, not an exterior energy offset fitted directly to a transition. It is nevertheless narrow and no symmetry enforces its location. It is a candidate for dynamical stiffness feedback/tuning, not a derived unique fundamental number.

## 4. A broader strong-geometry regime without entrywise tuning

The larger effect is on the strong-Wen-stiffness side. At g=10:

 K=1, k_e=0: .00130007;
 K=30, k_e=0: .10280667;
 K=100, k_e=0: .39680568;
 K=300, k_e=0: .70008711;
 K=1000, k_e=0: .84500471.

At K=1000 the substantial probability survives genuine positive reciprocal electric energy:

 k_e=10: .84387735 (spectral ceiling .90821);
 k_e=100: .83541320 (ceiling .89692);
 k_e=1000: .72865196 (ceiling .76976).

Thus the previous detuning is **not** an unavoidable consequence of all diagonal symmetry-completing terms. Strong physical geometry penalties can reshape the *whole* virtual response, enabling substantial coherent neutral quartet probability despite the electric field penalty. This range is much broader than the narrow K=.3 crossing. All coefficients are recomputed, and only ratios g/K and k_e/K determine the rescaled fourth-order matrix. Absolute amplitudes shrink as K grows; at g10,K1000,k_e=1000 the strongest vacuum conversion coefficient is 9.33747e-13 before multiplying h^4. The effective clock therefore slows dramatically if primitive h is held fixed.

There is also an analytically simple endpoint. At g/K=k_e/K=0 the dimensionless bare Hamiltonian is exactly 4I-2(A tensor A_e+B tensor B_e). Its spectrum on the local atom/environment space is zero on Bell, 4 on the outside-doublet states and the two single-Pauli excited Bell states, 8 on the double-Pauli Bell excitation. Hence its reduced inverse is explicit:

 K R = (I-P_Bell)/4 - P_(8)/8.

No large atomic eigensystem is needed in that limiting formula. The dimensionless complement remains gapped even when g→0 since the supplied physical projector coupling still selects the doublet. The complete K³ H4 converges to the corresponding polynomial in CAR V and these fixed projectors, with finite neutral exterior dimension. At this endpoint sampled quartet probability is .80067984 and grouped spectral ceiling .80229629. The two dimensionless nearby controls g/K=.01 and .1 give .84500471 and .39680568. By continuity of the gapped reduced inverse and finite-dimensional exponential there is an open region with substantial quartet response around the endpoint at a fixed dimensionless time; no quantitative universal width is claimed. This clarifies that the strong branch does not require fine tuning to equality of any two selected matrix entries.

Important boundary: the physical Wen projector and bare K remain supplied microscopic interactions. Letting g vanish while retaining its eigenprojected P is a formal limit of the supplied projector model, not a claim that the original primitive quartic atom autonomously creates a Wen interaction of arbitrary strength. The observed local four-particle transition also does not derive a charged gap, chiral propagation, gravitational interaction, or a uniform many-site recovery theorem. It is a real improvement to the reciprocal local conversion comparator and explains why different physical geometries can permit or suppress the same microscopic transport law.

## 5. Recovery interpretation and the speed/protection tradeoff

Excursions of the active atom out of its protected doublet necessarily cost the geometry energy 4K, and the matter conversion must return through that sector. The same geometric constraint that suppresses those excursions modifies the relative energies and denominators of all charge-transfer histories. At high K the dimensionless amplitude to return as a gauge-neutral quartet is large even as the absolute exchange rate becomes small. This is a concrete scoped version of the broader idea that a geometrically protected information system can govern reciprocal matter-response rates without independently assigning every transition. It does not identify that recovery penalty with a physical gravitational mass or derive a force law.

The exact spectral transfer obstruction adds a complementary constraint: equal energies do not imply accessible transport; antiunitary orientation can forbid an apparently resonant transformation at every time. The next extension needs many-site coherent neutral composite transport, gapless matter response and actual local topological interactions, not another isolated tuned transfer.

## 6. Replay

OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python chiral.py. Standalone atomic CAR construction, exact gauge shift checks, physical local Schmidt partner, full fourth-order operator, 86 positive-parameter configurations plus 3 dimensionless endpoint/near-endpoint controls, 53,489 sampled times. Each constituent scan executed successfully; the combined script concatenates those exact parameter lists and was syntax checked. All amplitudes are generated, no fixed hand-chosen conversion entries. Numerical eigenvalue and symmetry tolerances are in the code; no interval certificates or full many-site Wilson continuum simulation claimed.
