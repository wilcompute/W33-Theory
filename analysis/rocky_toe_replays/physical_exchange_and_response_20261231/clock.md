# Physical records, volume time, and pentagram refinement

## Scope and sources

Parallel 0a88749323e68aeaf6abccff9ddece1d4cbf8bca ("Test pentagram
record eligibility, E6 spread lift, reversible entropy rate and
all-momentum tensor filter") constructs the three-qubit pentagram on K5
from 432 W(3,3) double pentads. Its `auto.py`, `pressure.py`, and
`arrow.py` implement the strict blocked-slot scheduler, derive the
half-bit/tick capacity of complete excursions, and a reversible walk
on marked histories. Its README expressly distinguishes ordered
history entropy from stored entropy, says the walk parameter is
external, and supplies the quorum and initial geometry. This packet
extends that particular scheduler to *physical Euclidean geometry*,
then constructs a covariant spacetime clock and a statistical record
law which are invariant under refinement. The full cited report also
contains E6 lifts, graph transport and tensor constraints that are
separate from this clock.

Our previous actual flat Csaszar x circle result (Life v0.133 and
gravity.md of previous packet) exhibited 236 forward ticks and
+236 periodic rigidity self-stresses at unchanged flat metric and
volume. Its inductive proof kept the same opposite base face while
varying the number of flips. Here the retained slot rotates according
to the actual pentagram policy; the earlier fixed-face induction does
not in itself prove this more general case.

External established comparators:
- [Henneaux and Teitelboim, The cosmological constant and general covariance (1989)](https://doi.org/10.1016/0370-2693(89)91251-3): covariant four-volume clock, one global additional canonical pair. This is an established construction, not a discovery by the project.
- [Bombelli, Henson and Sorkin, Discreteness without symmetry breaking (2009)](https://arxiv.org/abs/gr-qc/0605006): Lorentz-invariant Poisson sprinkling; an intrinsic, invariant finite-valency graph cannot follow simply from sprinkling.
- [Dittrich and Hoehn, Canonical simplicial gravity](https://arxiv.org/abs/1108.1974): changing triangulations and phase spaces, distinct from merely counting Pachner moves.
- [Buchmuller and Dragon, The cosmological constant as a boundary term](https://doi.org/10.1007/JHEP08(2022)167): covariant unimodular time and its semiclassical interpretation. We make only classical and explicit finite statistical/channel claims.

## 1. Full strict pentagram branching can be metric-neutral

Let B be the blocked subset of four active slots, with |B|<=2. Choose
a retained slot i only if |B symmetric_difference {i}|<=2; execute
the insertion and every enabled flip j not in B and not i. The
new blocked set is B symmetric_difference {i}. This is exactly the
parallel strict policy, with the same branching counts and elementary
costs.

For an interior barycentric insertion alpha, geometric realizability
of each prescribed flip across face i with opposite vector l^(i) is

    alpha_j > (-l_j / -l_i) alpha_i whenever j != i and l_j < 0.

All alpha are strictly positive. Let r_ij=l_j/l_i on these directed
constraints. Feasibility is equivalent to every directed cycle having
product <1. Necessity follows by multiplying the strict inequalities
around the cycle. For sufficiency, choose a positive rational epsilon
so that all simple cycle products remain <1 after replacing each ratio
r by (1+epsilon)r. Define alpha_j as the maximal product along any
directed path ending at j, permitting empty paths of weight one.
Cycles decrease product and can be removed, so paths of length at most
three suffice on four slots. This gives alpha_j >= (1+epsilon)r_ij
alpha_i > r_ij alpha_i; normalization does not affect comparisons.
The exact algorithm either certifies inconsistency via a simple cycle
or constructs positive rational insertion coordinates.

On the native 126-tetrahedron periodic flat seed, independently
enumerating the strict tree from the selected marked starting tetra
gives:

| Depth | Metric-realized marked histories | Failed extensions | Raw ticks range |
|---:|---:|---:|---:|
|1|4|0|4|
|2|16|0|7-8|
|3|40|0|10-12|
|4|160|0|13-16|
|5|400|0|16-20|

All 620 local extensions pass strict bipyramid convexity, positive
volume, and exact determinant conservation. All 400 final meshes
retain coordinate volume 21, physical volume 21 sqrt(3)/2 and the
same three spatial periods. This proves a finite-depth compatibility
of all parallel marked histories with unchanged physical metric; not
an infinite-depth claim for arbitrary rotating policies. The earlier
fixed-face family does admit indefinite refinement. Consequently,
even preserving the full local pentagram label extension and the
history capacity does not automatically turn an exchange into a
nonzero amount of universal physical proper time.

## 2. A constructive nonlinear gravitational clock: use spacetime volume

In units 8 pi G=1, take the standard covariant
Henneaux-Teitelboim action including matter,

    S = (1/2) integral R vol_g + integral P (dA - vol_g) + S_m,

where A is a real 3-form and P a scalar. Variations with fixed suitable
boundary data give dP=0, dA=vol_g, and G+P g=T. Thus P is a conserved
cosmological constant rather than a separately propagating clock
density; A shifts by an exact form without changing its field strength.
The classical geometric/matter dynamics is the genuine nonlinear
Einstein dynamics with this constant. It is supplied, not derived by
the pentagram exchange.

On a compact oriented spatial slice, define V=integral A. The time
derivative term P dot V yields the global canonical pair {V,P}=1.
The normal constraint and momentum constraint become

    H[N]=H_GR0[N]+P integral N sqrt(h),
    D[v]=D_GR[v].

After eliminating the spatial constraints dP=0 and the local 3-form
gauge redundancy, P is spatially constant. Its cross-brackets with the
pure GR Hamiltonian vanish after antisymmetrizing the lapses: the only
momentum derivative of H_GR0 is ultralocal in N; the volume term is
ultralocal in h. The volume term has zero self-bracket. The usual
Einstein hypersurface-deformation algebra persists, with the normal
bracket D[h^{-1}(N dM-M dN)]. Under a spatial diffeomorphism sqrt(h) is
a density, so the usual mixed bracket persists as well. The global
clock equation is dot V=integral N sqrt(h), positive for a positive
lapse. Hence a choice V as time fixes the integrated lapse
normalization, not the entire local slicing. All local refoliation
constraints still must be solved; no unique preferred lapse emerges.

For two specified oriented boundary Cauchy slices with no side flux,
Stokes gives

    V(Sigma_2)-V(Sigma_1) = integral_between vol_g.

This is invariant under diffeomorphism and interior subdivision. It
is elapsed spacetime four-volume, not spatial volume or a universal
worldline proper time. It is not the prior scalar copying an existing
area field. It does not add an independent dynamical local clock
field or a rest frame. Unlike the scalar copy, the global canonical
conjugate P changes the gravitational solution.

### Exact cochain incarnation on the actual changing torus

Use coordinate time t on the intrinsic flat stationary torus,
with physical volume scale sqrt(3)/2. In lattice units set
A=t dx wedge dy wedge dz, so dA=dt wedge dx wedge dy wedge dz.
For each oriented 3-simplex f, assign the exact flux

    A_f = mean(t at the four vertices) times signed spatial
          projected determinant / 6.

On each oriented 4-simplex s,

    (delta A)_s = sum_i (-1)^i A_{face without i}
                = signed coordinate four-volume of s.

The formula is simply the integral of a linear function over a simplex;
in any interior sum the face fluxes cancel with opposite orientation.
It supplies an exact local cochain realization of Stokes, not just a
global count. We split each actual spatial tetrahedron prism into four
4-simplices between t=0 and t=1, and separately split the same slab
across tilted intermediate piecewise-linear slices t_i=1/4+(17i mod 19)/40.
The inner slice can depend on the triangulation. Both pieces remain
positive in elapsed t (no claim that every coordinate tilted cut is
spacelike for an arbitrary metric; use milder tilt or larger temporal
unit / spatial scale when required to make a spacelike slice). The
Stokes identity itself needs only oriented nonsingular cells. To avoid
claims about slicing outside the constraints, the two common endpoint
slices are spacelike in the supplied stationary metric.

Five actual mesh snapshots, at raw ticks 0,4,14,27,54, contain
126,132,148,169,212 tetrahedra. The verifier independently computes
9,444 oriented simplex Stokes identities, including a second
triangulation split at the tilted interior boundary. Every final
4-volume in lattice units is exactly 21; the physical four-volume is
21 sqrt(3)/2 in every case. The individual tilted subslab volumes differ
and sum exactly to the same total. This is a geometric cochain clock
unchanged by a growing combinatorial register. The actual volume form,
which must be obtained from the physical metric, is essential.

### Reduced dynamics, not just a volume statistic

For a spatially flat homogeneous Einstein-scalar torus with unit
coordinate spatial volume, scale factor a, scalar phi, momenta
p_a,p_phi, the normal constraint is

    H = -p_a^2/(12a) + p_phi^2/(2a^3) + P a^3 = 0.

The gauge V=t requires N=a^{-3}. Solving the constraint for P gives
the physical Hamiltonian

    H_V = -p_a^2/(12a^4)+p_phi^2/(2a^6) = -P.

This is conserved and generates nontrivial a,phi motion. Write u=a^3.
On the expanding branch,

    du/dV = sqrt(3P u^2+3p_phi^2/2)/u,
    u(V)^2=u0^2+2 sqrt(3P u0^2+3p_phi^2/2) V+3P V^2.

Different cosmological constants give different volume-clock
relational trajectories. Nine independent numerical canonical
Hamiltonian integrations agree with the closed form to maximum
1.39e-10 and preserve H_V+P within 2.64e-11. These checks are in
the homogeneous subspace only. The preceding action and classical
constraint argument establish the continuum comparator generally;
they do not establish an autonomous discrete Hamiltonian or quantum
unimodular physical Hamiltonian.

## 3. Integer physical records: a refinement obstruction and stochastic repair

Suppose an additive deterministic local integer count on regions is
invariant under metric isometries, finite on compact slabs, and assigns
the same count to equivalent congruent cells. On a flat rectangular
box, split a coordinate interval into n equal pieces. All pieces are
isometric. Additivity requires N(region) to be divisible by n for
arbitrarily large n. Hence N(region)=0. Nonzero integer record counts
cannot be both deterministic functions solely of the smooth metric
region and invariant under arbitrarily fine subdivision in this
local/additive sense. Discrete physical events are extra structure,
not deterministic counts of all allowed refinement moves.

A stochastic constructive comparator is a point-event process of
intensity rho vol_g, conditional on a supplied spacetime metric.
Disjoint regions have independent counts; small-volume probability
of one event is rho dV+o(dV), of multiple events o(dV). Multiplying
probability generating functions for subdivisions, in the limit,

    E[z^{N(R)}]=exp(rho V(R)(z-1)).

Thus N(R) is Poisson(rho V(R)) under the stated independent simple
increment assumptions. The count on a fixed realization is exactly
additive by using the same event set through every refinement,
and its law is invariant under metric-preserving changes of
coordinates. The estimator N/rho is unbiased with variance V/rho.
The continuum has no canonical nonzero density rho supplied by
this theorem; we have not derived that scale or backreaction.

### Marking physical events by actual pentagram records

At each point-event attach one of the ten complete pair excursions of
0a8874, conditional on the starting blocked slot. There are six short
histories of cost 6, probability 1/8 each, and four long histories of
cost 8, probability 1/16 each. This is the capacity-achieving
prefix law already derived in the parallel report. Since costs and
probabilities are independent of the starting slot, the cost marks
are identically distributed and can be sampled independently across
events in this control. Their exact moments are

    E[C]=13/2, E[C^2]=43, E[mark information]=13/4 bits.

For total cost S over a region, compound-Poisson moments obey

    E[S]=(13/2) rho V, Var(S)=43 rho V,
    E[conditional mark information]=(13/4) rho V bits.

The last excludes information of event positions and count; it is not
thermodynamic entropy. The half-bit bookkeeping ratio does not fix
the physical event density, nor does it impose a physical clock rate.
This construction realizes invariant mean/variance of discrete
records *when physical events, rather than all potential refinement
moves, are selected*. No unique microscopic selection is claimed.

### A subdivision-consistent quantum update and its limits

Let each physical event apply a supplied unitary U to its local
register and store the count/history. On a single register, event
averaging gives the completely positive channel

    E_V = exp[rho V (Ad_U - I)].

For U a diagonal qubit phase of theta, the off-diagonal multiplier
(up to conjugating the choice of offdiagonal entry) is

    exp[rho V (exp(i theta)-1)].

The semigroup composes exactly under volume subdivision. The explicit
Poisson convolution agrees with the unsplit law to 1.2e-16 and phase
channel composition to 1.4e-16. At rho=1, V=3.2 and theta=.41 the
offdiagonal magnitude is .76704227. Thus erasing the timing record
causes dephasing, even if each conditioned event is perfectly
unitary. Keeping a coherent orthogonal register of event counts and
marks gives the usual isometric dilation: conditional on all
records, inverse event operations undo the update; no global
irreversible arrow follows from this construction.

Separate spacelike registers admit order-independent updates (tested
commutator norm zero), whereas generic overlapping-register updates
need not commute (explicit norm .59960737). In a full field theory
microcausality must be imposed or derived; this toy model is not a
local interacting relativistic QFT. Nor does external metric
conditional point generation yet derive an autonomous spacetime or
a distribution of its initial state.

## Reproduction and limitations

Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python clock.py > replay.json`.
Python 3.11+, NumPy, SciPy, SymPy. The actual torus construction and
rational geometry are included in this standalone script; no other
repo files are needed. The geometry and cochain tests are exact rational
arithmetic; homogeneous ODE and channel residuals are numerical.
The finite rotating-tree census corroborates, but does not replace
the earlier indefinite fixed-face proof. The covariant action, Poisson
intensity, causal event placement, local Hilbert-space factorization
and unitary event action are supplied. No derivation of the real
cosmological constant, new fundamental constants, quantum gravity
or a full TOE is claimed.
