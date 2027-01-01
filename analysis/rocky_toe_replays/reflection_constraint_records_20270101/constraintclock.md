# A finite lapse-constraint mechanism from history matching, and arithmetic/closure obstructions

Builds on the previous signed Weyl history comparator (action.py), quantum forest volume phase-space (metricclock.py), and the positive passive vacuum inertia obstruction (metricinfluence.py). Parallel Pass13179 (`toe_pass13179_realtime.py`, 252d01c7, PDF follow-up c1abe035) analytically continues the metric alone and reports the familiar relative Einstein sign. Its numerical metric angles are 0,30,60,75 degrees, not the actual Lorentzian endpoint pi: the real heat damping of temporal eigenvalues changes sign after pi/2. It is a distinct contour/local-coefficient route, not a demonstration of an actual Lorentzian heat sum, lapse constraint or unitary relational clock. Established clock and canonical context: [relational quadratic clock constraints](https://arxiv.org/abs/2007.00580), [periodic clock limitations](https://arxiv.org/abs/2409.06479), [Bianchi canonical variables](https://arxiv.org/abs/gr-qc/9308001). The contribution here is a finite native exchange realization of a single Dirac constraint, plus precise limitations of compact rate clocks and spatially coupled lapse closure.

## 1. From the same primitive closed exchange to one true Dirac constraint

Use integer momenta p_alpha,p_+,p_- (and a fixed nonnegative matter parameter m) stored in finite quantum registers. For a Weyl bus of dimension Q, the chronological sequence

    X^p, Z^p, X^(-p), Z^(-p)

returns every bus basis state and acquires phase exp(2 pi i p²/Q). The reversed exact loop uses the same gate count and gives its inverse. These are actual closed exchange amplitudes, not assigned quadratic energy coefficients. Compare the volume-clock loop reversed against two shear loops forward and an optional matter loop forward. The total operator on momentum labels is

    U = exp(2 pi i C/Q), C = -p_alpha²+p_+²+p_-²+m².

It follows that the common phase-matching subspace U=1 is *exactly* ker C provided Q exceeds the largest absolute integer C. No negative physical energy Hamiltonian is needed to enforce the phase-matching test: the single autonomous positive repair Hamiltonian

    H_rep = J(2 I-U-U^dagger)

has precisely this ground sector, with gap lower bound 4J sin²(pi/Q), attained if C=±1 occurs. Alternatively the exact finite gauge group average P=(1/Q) sum_(n=0)^(Q-1) U^n projects onto it. At the matched sector C=0, all continuous lapse histories exp[-i integral N(t)dt C] act as identity; this is a genuine *single* first-class Dirac constraint. The physical Hamiltonian H_rep enforcing it is different from its gauge generator C: repair-world external evolution is not automatically the relational clock, and the finite group check only works because alias sectors are excluded. The common orientation reversal of all loops conjugates U and leaves H_rep unchanged. Reversing one loop relative to another is supplied; no autonomous selection of that relative sign has been proved.

Why this particular quadratic form matters: in standard homogeneous Bianchi-I coordinates

    g=e^(2 alpha) diag(e^(2 beta_+ +2 sqrt(3) beta_-),
                     e^(2 beta_+ -2 sqrt(3) beta_-), e^(-4 beta_+)),

the Einstein kinetic term has velocity factor 6[-dot(alpha)^2+dot(beta_+)^2+dot(beta_-)^2]/N². Its Legendre constraint is proportional to e^(-3 alpha)[-p_alpha²+p_+²+p_-²] (positive scale and lapse choice supplied). Thus C matches the flat homogeneous ADM minisuperspace kinetic form, with an additional fixed positive conserved contribution labelled m² in this comparator, not a derived particle mass or curvature potential. The relative minus now has a concrete *interference-history* meaning. It does not contradict the earlier positive spectral adiabatic inertia result because this compares two constrained histories rather than integrating out a passive vacuum under velocity-independent strain.

The replay verifies all 11³ momentum assignments and three m labels, Q=97: 11,979 exact modular bus history checks, 3,993 group averages, 85 physical basis states. The actual H_rep gap in these units is 0.00419434752 J. For a superposition of 28 exact massless modes in the negative p_alpha branch, conditioning on compact clock phase alpha gives precisely

    psi(alpha)=sum_k c_k exp(-i alpha sqrt(p_+²+p_-²)) |k>,

with zero numerical conditional evolution error at five times and constant norm. Arbitrary lapse schedule acts as identity on this full entangled constrained state. Choosing the sign branch is necessary to obtain the usual forward Schrödinger relational evolution; the repair parent itself preserves both. This construction has no spatial curvature, interaction, local Einstein action or multi-lapse algebra.

## 2. The exact compact clock constraint almost empties the relational system

For commensurate equally spaced compact momenta and positive frequency, shear pair (p_+,p_-) survives exactly only when p_+²+p_-²+m² is a nonzero perfect square. Increasing the clock grid to 1/M does NOT repair an irrational square root of an integer: any rational square root of an integer is integer. We verified denominators 2,3,8 across all 32 ranges/offset settings up to |p_i|=1024. For m=0 the count of integer Pythagorean pairs in the box is at most O(R log R): classify primitive triples by two integer parameters of norm² O(R), and sum allowed integer multiples; the resulting O(R log R) upper bound over all scales gives fraction O(log R/R). At R=1024 there are 12,632 exact positive-frequency modes of 4,198,401 shear pairs, fraction .00300876. The fixed offsets m=1,2,3 give 1121,2945,1921 respectively. These finite counts alone do not assert a massive asymptotic theorem.

To prevent aliases at increasing R one may choose Q=4R²+2m²+3; the simple bounded-strength H_rep gap is then exactly 4J sin²(pi/Q) for the accessible C=±1 sector and falls as R^-4. At R1024,m0 it is 2.2441e-12 J. Thus exact phase matching at a large register and robust bounded-energy repair are in tension; increasing repetition/time resources or changing the repair design is necessary.

A controlled approximate comparator rounds p_alpha=-sqrt(p_+²+p_-²+m²) to a clock grid 1/M. Every mode is then represented, but it is NOT generally physical under C=0. For maximum positive frequency Emax, residual |C|<=Emax/M+1/(4M²); normalized conditional state norm error <=min(2,|alpha|/(2M)). On a fixed 441-mode m1 state the M256 run at alpha=10 has error .0105313 (bound .01953125) and maximum residual .047226. This is a finite time approximation, not true lapse gauge invariance or a conserved exact Dirac subspace. Alternatively tailor the clock spectrum to the actual system energies, which restores exact matching but supplies a different spectral clock rather than deriving it from a common integer exchange. Continuous proper time/clock extensions are another possible escape.

## 3. Actual forest-volume clock has local, not global, canonical momentum

The earlier exact collective forest chart has occupied edge activity N in rate z; use directly 16z=N/(3R-N)=exp(-2 alpha), since the isotropic spatial metric is g=(16z)^-1 I and alpha is its log scale. Thus N=3R/(1+exp(2 alpha)), for R identical coherent cells. In the coherent chart the Berry potential may be taken as N dtheta, up to the overall orientation convention and a total derivative. Integrating by parts and changing coordinate gives p_alpha=-theta dN/dalpha with canonical two-form dp_alpha wedge dalpha. Explicitly,

    p_alpha = (3R/2) theta sech²(alpha).

For principal compact phase |theta|<=pi this single-chart local momentum is bounded by (3R pi/2) sech²(alpha), decaying to zero at both extreme scales. At any finite R this cannot represent an unrestricted Misner canonical momentum throughout the unbounded log-scale axis. Even the apparent bound is chart-dependent since theta wraps; no globally continuous self-adjoint angle satisfies the ordinary canonical relation with finite number spectrum. The basic finite-dimensional obstruction is tr([alpha,p])=0 whereas tr(iI) is nonzero. These are coherent chart and finite register facts, not an exclusion of all approximate or extended canonical clocks. The arithmetic constraint experiment uses supplied rotor momenta, not a completed quantization of this forest momentum. Connecting them dynamically is still missing.

## 4. Independent local lapse constraints fail a natural curvature-coupling test

For uncoupled cells C_i commute, giving only abelian independent time constraints. A genuine gravitational local deformation algebra needs spatial gradients and a noncommuting bracket. Test the simplest potential interaction in two cells,

    C_i=-p_alpha_i²+p_i²+(k/2)(beta_1-beta_2)².

Exact canonical Poisson brackets give

    {C_1,C_2}=-2k (beta_1-beta_2)(p_1+p_2).

On the simultaneous constraint shell the bracket need not vanish: k=1/2, beta1-beta2=2, shear p1=3/4,p2=0 and volume momenta 5/4,1 give both C=0 but bracket=-3/2. Thus arbitrary independent local lapses do not preserve this shell. Adding the natural candidate discrete shift D=(beta1-beta2)(p1+p2) still fails:

    {D,C1}=2p1(p1+p2).

At beta1=beta2, p1=1,p2=2 and corresponding positive volume momenta, C1=C2=D=0 but this nested bracket equals 6. These exact symbolic witnesses expose why adding a potential to independent compact lapse cells cannot simply be called a closed ADM system. They are not a universal no-go for every discrete shift/gradient coupling or perfect-action formulation. A single global lapse for C1+C2 is a different, weaker gauge principle.

## Scope and replay

Run OPENBLAS_NUM_THREADS=1 python constraintclock.py. All calculations are finite Weyl/constraint and coherent minisuperspace comparators. The sign of the relative loop ordering, physical clock realization, spatial curvature coupling, continuum cutoff, Newton/cosmological constants and local deformation algebra remain unselected. Nevertheless a single positive repair parent now prepares a mathematically exact one-cell lapse constraint with indefinite homogeneous kinetic expression, and the exact compact-clock and multi-cell obstructions delimit what a successful extension must change.

## 6. Cross-packet repair: independently allocated spectral spinor clock

An independent clock register carrying the same supplied spinor generator on every integer momentum label avoids the irrational rotor obstruction without choosing each clock eigenvalue separately:

    H_C(k)=k_x sigma_x+k_y sigma_y+m sigma_z,
    H_C(k)²=(k_x²+k_y²+m²) I.

Select its positive spectral branch. The phase-matching constraint C=H_S²-H_C² now matches every shear mode exactly, using the same squared-integer Weyl loop comparison; the negative part consists of the clock's two momentum loops (matter terms cancel for equal m). This is a fixed spectral construction from one spinor Hamiltonian, not a list tailored after fitting the system energies. However, the comparison variable is no longer a single conjugate volume momentum p_alpha: the independent clock contains two momentum labels and spinor direction, and its physical readout must be reinterpreted.

At R=8,m=1 the 289 positive spinor eigenstates all match the square-root energies to 1.8e-15 (numerical diagonalization). In a label-paired history sum_k c_k |k,+>_C|k>_S, project onto the single normalized clock time ray D^-1/2 sum_k exp(+i E_k t)|k,+>, D=289. Conditional system state is exactly sum c_k exp(-i E_k t)|k>, with state-independent event probability 1/D; six times through t=13 reproduce the target within 1.3e-14. This is a heralded time-ray measurement at a specified reading, not a normalized joint time POVM over the real line. Irrational gaps are not a defect here; they prevent an exact common clock period (already E=1,sqrt2,sqrt3 occur).

There is a concrete degeneracy issue. If energy E has multiplicity g_E on the clock and system, the equality-constraint rank is sum_E g_E², so energy matching alone permits many unconstrained relative labels. The long-time mean of D times the rank-one time projector is the direct sum of all-ones g_E x g_E blocks, not identity: rank = number of distinct energies and largest eigenvalue max g_E. At R8, these are 42 and 16, respectively; equality-constraint rank is 2,305, much larger than the label-paired 289 modes. At R256 the positive clock dimension is 263,169, distinct energies 22,026, largest degeneracy 64, and equality-constraint dimension 4,094,977. The fixed spinor spectrum solves matching but does not select the label-pair isometry or erase/store its clock resources.

One may select one normalized reference clock vector per energy and encode the whole system degeneracy on the system side. A covariant time POVM then exists on a multi-phase compactification: write E=a sqrt(d) with squarefree d and integer a; assign independent angular coordinate phi_d and phase exp(i a phi_d). Haar average kills distinct energy characters, giving completeness on the chosen energy-reference sector. Physical real time runs along phi_d=sqrt(d) t. It is not an ordinary periodic rotor; among the tested labels, squarefree phase class count grows from 33 at R8 to 18,913 at R256. This gives a route for nonperiodic relational phases, but selection of clock multiplicity vectors, operational readout, local physical spinor update and mapping back to the forest log-volume clock remain supplied. In particular a linear principal lattice momentum operator need not be a strict finite-range real-space update; this test pertains to the specified spectral generator. It does not infer a single universal physical time or resolve the two-cell lapse anomaly.
