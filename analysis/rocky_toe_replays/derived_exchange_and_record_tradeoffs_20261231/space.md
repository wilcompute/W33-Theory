# Central frame lift, charged Dirac occupancy and the Casimir metric: a coupled selection theorem

This builds on the periodic-fermion/FCC Casimir comparison and the 3J shared-face cooperative correction in [Life v0.140](https://github.com/wilcompute/W33-Theory/tree/10da6748a74b7dc4c3259d8ae5ce4d50064ca90b/analysis/rocky_toe_replays). The newly published [Pass 13167](https://github.com/wilcompute/W33-Theory/blob/2458d2e6898a96241fe77c813a6cf5274da905dc/analysis/PASS13167_ALIVE.md) studies repair by growth, atom-compatible exceptional gauge groups and family counts; those are distinct from the finite-volume fermionic frame selector below. In particular the present model does not select the E6 root subalgebra. Run `OPENBLAS_NUM_THREADS=1 python space.py` (NumPy, SciPy, mpmath).

## 1. The physical comparator and a sharp global obstruction

Put an eight-color Dirac multiplet on a flat spatial three-torus of volume V=21 sqrt(3)/2. Let B be its physical period matrix, m>0 the common mass, and theta its spatial spin/central frame-holonomy structure. Only **central** sectors theta in {0,1/2}³ are considered (each Wilson boundary sign in the eight-dimensional reference space is ±I). Identify the ordinary three disjoint Coxeter relator signs with the three periodic boundary choices, and the projective signs with the antiperiodic ones. This identification is explicitly supplied: a projective internal relation loop is not automatically a noncontractible spatial cycle, and the noncentral 4096 gate assignments are not all described by these eight flat commuting boundary conditions.

The fermion sea finite Casimir energy for each complex Dirac color is +4 times the positive kernel

    F(B,theta) = V/(4 pi²) sum_(n != 0) cos(2 pi theta.n) f_m(|Bn|²)
    f_m(x)=m² K_2(m sqrt(x))/x.

The sign is opposite to the real boson zero point energy and the factor 4 comes from the two positive-energy spin states and their negative-sea counterpart relative to one real scalar degree. This is the same proper-time subtraction of the infinite-space volume term as the preceding Casimir packet, not a new regularization or a cosmological vacuum prescription. Add N positive-energy fermions of the same frame-sensitive multiplet, 0<=N<=16. At theta=0 they all occupy zero momentum at energy Nm (two spin states × eight colors). At any theta!=0 their excess energy is at least N(sqrt(m²+p²)-m), where

    p=min_(q∈Z³) |2 pi B^-T(q+theta)|.

Thus this comparator combines the sea shape response with real fermion occupancy of the same spatial Dirac field, rather than unrelated phenomenological metrics.

Without another periodic carrier there is a severe global obstruction: collapse a primitive antiperiodic period to physical length ell at fixed volume. Parallel windings produce negative energy of order -ell^-4 because cos(pi j)=(-1)^j and sum_j>=1 (-1)^j/j^4=-7 zeta(4)/8. A finite number of charged particles can be placed in modes with energies of order ell^-1, so their finite occupation cannot prevent collapse. Nonparallel windings are exponentially suppressed at positive m. An ordinary locally stable FCC point is not globally selected if antiperiodic sectors may use this arbitrary degeneration.

### Minimal number of companion colors in this comparator

Supply n_0 frame-neutral, periodic Dirac colors of the same mass, with no added positive-energy occupation. Write alpha=n_0/8. The combined finite vacuum term is

    32 V/(4 pi²) sum_(n!=0) [alpha+cos(2 pi theta.n)] f_m(|Bn|²).

On a collapsed antiperiodic primitive cycle, its leading parallel contribution is

    (128 V/(4 pi²)) zeta(4) (alpha-7/8) ell^-4.

At alpha=7/8 the leading term cancels. The next term is

    -(32 V/(4 pi²)) m² zeta(2) (alpha-1/2) ell^-2,

which is still negative and outruns the finite occupation charge. To justify this second-order asymptotic under the sum, use f_m(x)=2/x²−m²/(2x)+O(log x) as x→0 and d f_m/dm=−m² K_1(mr)/r, r=sqrt(x). The exact bound z K_1(z)≤1 (its derivative is −z K_0(z), limit 1 at zero) implies 0<=f_0-f_m<=m²/(2x), giving dominated convergence for the residual in the parallel sum. For positive mass every integer n_0<=7 therefore leaves an unbounded negative degeneration. The finite parallel sums illustrate it: at ell=1/32 the alpha=7/8 residual vacuum is -4419.18 and after 11 charged particles still -3321.01 in the model units.

For n_0=8 the combined kernel 1+cos is nonnegative termwise. Even multiples of the shortest primal lattice vector have character 1 in *every* central sector and their positive contribution diverges as that shortest length tends to zero. Mahler compactness at fixed covolume (up to integral basis changes and finitely many spin structures) then gives a minimum of each sector, also with nonnegative charge kinetic energy. In this equal-mass integer-color comparator, **eight periodic companion colors are minimal for avoiding this obstruction**. This derives a minimal required companion count from stability within the specified species set, not an origin of the companion fields or a general bound for interacting QFT. Standard toroidal Casimir background: [hep-th/0003158](https://arxiv.org/abs/hep-th/0003158), [hep-ph/0307379](https://arxiv.org/abs/hep-ph/0307379).

## 2. Global ordinary-sector selection across every flat shape

For the equal eight-color periodic partner there is a uniform lower bound on every twisted sector. Let k0 attain the minimum shifted momentum p. The nonzero integral dual lattice covector B^-T z with z=2(q+theta) has length p/pi. Its primitive division has length <=p/pi. The rank-two primal period sublattice annihilated by z has area A<=Vp/pi (area of a primitive covector kernel equals covolume times reciprocal-vector norm). The 2D Hermite inequality gives a nonzero lattice period v in this plane with

    r²=|Bv|² <= 2 A/sqrt(3) <= 2Vp/(pi sqrt(3)).

For completeness, this constant follows from a reduced 2D basis a,b with |a| shortest, |b|>=|a| and projected |a.b|<=|a|²/2, so area>=sqrt(3)|a|²/2. Because (q+theta).v=0, this period has theta.v integral and character 1. Its two signed windings and the two matched Dirac multiplets give the lower vacuum term 128 V/(4pi²) f_m(r²). Using monotonicity in r yields, for any θ!=0 and any positive B,

    E_twisted(B)-Nm >=
       128 V/(4pi²) f_m(2Vp/(pi sqrt(3)))
       + N(sqrt(m²+p²)-m).

This is a bound on all flat shapes, not just a discrete lattice comparison. It grows at small and large p and can be bounded rigorously by simple interval arithmetic.

Use Bessel order convexity and log-convexity from K_nu(z)=integral exp(-z cosh t) cosh(nu t) dt. The closed half-integer expressions give

    K_2(z) >= 2K_(3/2)(z)-K_1(z)
            >= 2K_(3/2)(z)-sqrt(K_(1/2)(z) K_(3/2)(z)),
    K_2(z) <= sqrt(K_(3/2)(z) K_(5/2)(z)).

The lower expression is positive and decreasing in z: factor K_(1/2)(z) times [2(1+1/z)-sqrt(1+1/z)], a positive increasing function of 1/z. Enclose p in [0.05,2] by 1950 width-.001 intervals. On each, evaluate the decreasing vacuum lower bound at the upper endpoint and the increasing kinetic term at the lower endpoint, using 45-digit interval arithmetic. Monotonicity bounds the two exterior regions. For the FCC ordinary candidate, sum the elementary upper Bessel bound in the integer cube [-10,10]³, grouping its 286 squared norm shells by q=(n_1+n_2)²+(n_1+n_3)²+(n_2+n_3)². Its singular minimum is s=(V/2)^(1/3), and the omitted shells (<=26 j² points for shell max coordinate j) have a decreasing polynomial prefactor times exp(-msj); this gives an explicit geometric-series upper tail.

**Certified numbers:**

| Quantity | Bound over rest energy Nm |
|---|---:|
| FCC ordinary upper (finite upper 5.719583706 + tail <.000004405) | <5.720000 |
| Any twisted flat shape, N=11 | >5.972901 |
| Any twisted flat shape, N=12 | >6.278218 |
| Any twisted flat shape, N=16 | >7.393941 |

At fixed V and m=.7, 11 through 16 particles therefore select the ordinary central sector globally over all twisted central flat shapes with margin >.25. The periodic sector's Casimir term has a global minimizer by coercivity. This theorem does not establish the smallest selecting N, nor the global Bravais lattice type, nor derive why the physical charge is 11–16. It does establish that an actual same-carrier charge term and sea term can overcome their competing holonomy tendencies over the *entire noncompact space of shapes*, not merely at a prescribed metric. The frame-neutral companion fields are an explicit necessary/sufficient stabilization choice in this matched-mass model.

## 3. Local FCC shape stability and coupling to the primitive exchanges

The prior positive periodic-fermion shape result is reproduced with the factor 64 appropriate to the two matched eight-color species. The rest charge Nm has no shape derivative in the ordinary sector. For the three reference shapes, numerical winding sums at cutoff15 plus the analytic tail bounds give:

| Shape | Ordinary metric-dependent energy | Five shape-Hessian eigenvalues |
|---|---:|---|
| FCC | 5.4974664003 | 2.320738 twice, 12.265066 thrice |
| BCC | 5.5087041678 | 0.777167 twice, 13.305150 thrice |
| Cubic | 6.0536198360 | -7.158324 thrice, 32.498546 twice |

The FCC omitted operator-norm Hessian bound is <1.04e-5, and BCC's <.00178. Cubic symmetry forces exact stationarity, so FCC and BCC are genuine local minima with these numerical margins. FCC is lowest of these supplied candidates, not proved globally optimal. Shape stationarity and positive Hessian are on the five volume-preserving symmetric strain directions; no absolute volume law is assumed. With no additional scale term the positive periodic Casimir and constant rest charge do not stabilize the overall volume, as the earlier pressure test showed.

To make the frame selection and physical metric interact also in local hopping, supply the same positive local relator-pocket carriers used in the previous zero-temperature lift selector, with eight fermions per loop. For any positive gate amplitudes, their ordinary strict-positive lift saturates the Perron lower bound for all loop energies; a projective nonidentity square increases energy at the same hopping magnitudes. In each of 24 cubic rotations of a local four-generator arrangement, tie each primitive gate amplitude to one of the 12 FCC root directions ±e_i±e_j normalized. The rotation average has eight appearances of each direction and yields the ordinary local energy

    E_loc(g) = −A sum_(12 directions n) exp[−kappa n^T(g-I)n],

where A=192h is the common amplitude factor of the rotated relator sets, and g is the metric relative to undeformed FCC. This is an actual low-band hopping energy in the supplied local clock array, not an arbitrary quadratic elastic insertion. A_j or physical h is still an input, and the root directions and wavefunction channels are supplied. Every nontrivial square phase has strictly higher energy at the same metric if the links stay positive. Because g>0, the worst adverse change of this local term at any shape relative to FCC is bounded by 12A(e^kappa−1).

At A=.005, kappa=1 this adverse difference is .10309691, less than the proven .25 central-sector gap. Thus ordinary wins globally even with this nonzero metric-dependent local interaction (remaining strict gap >.14). The added local strain Hessian can be computed exactly by the second and fourth root moments. For any traceless symmetric strain H in B(s)=exp(sH)B_FCC,

    E_loc''(0) = 4A kappa sum_n n^T H² n − 4A kappa² sum_n(n^T H n)².

The cubic root shell gives two diagonal-strain eigenvalues 16A kappa−4A kappa² and three off-diagonal eigenvalues 16A kappa−8A kappa². The supplied positive coupling at kappa=1 adds .06 twice and .04 thrice. Combined local FCC eigenvalues are 2.380738 twice and 12.305066 thrice. The ordinary frame and local crystalline response are now robust under an explicit nonzero shared-metric hopping interaction. This is not a derivation of a fixed density of the local pockets or of the FCC benchmark from pre-geometric dynamics.

## 4. Relation to repair and to the parallel matter-selection programs

The physical volume and metric in the preceding [3J cooperative shared-face path](https://github.com/wilcompute/W33-Theory/tree/10da6748a74b7dc4c3259d8ae5ce4d50064ca90b/analysis/rocky_toe_replays) remained intrinsically flat while all 504 frame defects were removed. This packet does not equate those local defect holonomies (often transpositions) to the central spatial spin structures compared here. The 3J barrier is exact for the earlier shared-face sequential flux-energy model; if actual fermion spectra depend on every local face defect, intermediate energies and quantum tunneling amplitudes may change. No all-orders tunnel rate or physical defect-to-stress response has been claimed.

This is nevertheless a controlled step toward a reciprocal matter/geometry selection rule rather than a standalone symmetry: the central lift changes the Dirac boundary spectrum, occupancy changes the competition, and that spectrum has a metric Hessian. The eight companion color threshold and the ordinary-sector inequality are derived, rather than numerical group counts. The resulting shape preference is local FCC stability under nonzero interaction; the global metric-type question, central-boundary realization from the microscopic record, why the neutral fields and real charge density exist, and nonlinear gravitational dynamics still remain open. The parallel atom/family results place different constraints on supplied exceptional matter; they do not imply this frame-neutral companion or the chosen occupation constraint.
