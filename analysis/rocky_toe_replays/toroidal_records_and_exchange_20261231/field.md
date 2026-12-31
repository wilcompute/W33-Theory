# Reciprocal field and causal-memory tests of the finite Klein chart

## Context and boundaries

This pass builds on the actual split and Hermitian finite-chart switch in
Life v0.132, `klein_arithmetic_and_exchange_20261231/twistor.md`, and the prior
compact U(1) graph electrostatic sandwich and shared matter path sums in the
v0.128 packet `tetrahedral_winding_and_exchange_20261231/photon.md`. These
already distinguish finite chart incidence from a physical Lorentzian real
structure and finite static Coulomb energies from a photon spectral pole.
The previous fixed-coupling infrared criterion and vacuum Fisher obstruction
are in `record_waves_20261230/photon.md` and `hodge_clock_20261230/photon.md`.
Repository searches in Clebsch/null chart, tight frame/odd directions,
triangular bipyramid/clock, resistance/Klein quadric and compact photon/Fisher
recover earlier native W(D5)/Clebsch dictionaries, Hermitian finite null conics,
4D Lorentzian Regge bipyramids, and Fisher diagnostics. They do not establish
priority for the results here. No genuine 3+1 continuous real signature,
anomaly-free chiral field or fixed-coupling acoustic pole is claimed.

Primary background: [Kogut and Susskind, canonical compact Hamiltonian](https://doi.org/10.1103/PhysRevD.11.395),
[finite-lattice weak coupling photon calculations](https://doi.org/10.1103/PhysRevD.48.4435),
[hep-lat Coulomb-phase static-charge tests](https://doi.org/10.1103/PhysRevD.56.3896),
[resistance matrices of strongly regular graphs](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v23i1p41).
The mathematics of Seidel switching and the compact model itself are familiar;
the project-specific results below are the explicit reciprocal chart selection,
local virtual gauge-flux order, uniform-twist finite bound and finite causal
memory obstruction on the Klein-derived event charts.

## 1. A chart switch conceals exactly two matter directions

Use the 4x4 split chart of the preceding packet: A_s has an edge when both row
and column differ. Let d be the balanced ±1 sign vector cutting two rows from
two rows, D=diag(d), and S=J-I-2A_s the Seidel matrix. Define elliptic A_e by
S_e=D S D. These are the (16,9,4,6) and (16,5,0,2) strongly regular graphs
already obtained from the actual eight torus tags and optical switches.

In the common frame, the exact branch difference is

    A'_e - A_s = D A_e D - A_s = (d d^T - 1 1^T)/2.

Thus the concealed difference has rank TWO; the only affected normalized
orthogonal eigenmodes are u=1/4 times the all-ones vector and v=d/4.
Their A_s eigenvalues are (9,-3), while the A'_e eigenvalues are (1,5).
All other fourteen directions have exactly identical operators. Both
Hamiltonians commute in the common frame. Their relative free tick at
tau=pi/4 is the identity because the two energy shifts are ±8. A uniformly
sampled integer tick cannot detect these two energy branches.

Instead couple a genuine dynamical two-state chart register:

    H = [[A_s, g D], [g D, A_e]].

Transport by D in the off-diagonal is a supplied coherent chart-change
rule, chosen to match the free-tick gauge identification; g is its supplied
strength. Changing into the common frame diag(I,D) makes the offdiagonal gI.
Each of the sixteen matter eigenmodes now drives a two-level geometric
system. For either exceptional mode the diagonal energy difference is ±8.
Its chart transition probability at time t is

    P_hidden(t) = g²/(16+g²) sin²(t sqrt(16+g²)),

while the ordinary fourteen modes have

    P_other(t) = sin²(gt).

The splitting is reciprocal: different prepared matter states change
geometrical transition probabilities; a geometric superposition feeds
different energy branches back into matter. At the nominal exchange tick
tau=pi/4 and small g, P_hidden ≈ pi² g⁶/16384, whereas P_other ≈ pi²g²/16.
A localized initial event has weight 1/16 in each exceptional mode and
14/16 in ordinary modes, independent of event label. Its total chart-flip
probability is (P_hidden+7 P_other)/8. A superposition of exceptional and
ordinary matter modes entangles with the chart register under the actual
simultaneous Hamiltonian.

All 32D exponents are independently calculated in the physical pre-D
frame, and checked against these channel formulas. At g=.3 and tau:
P_hidden=.00000043545283; P_other=.0544967379; localized=.0476847001.
At g=1 and tau the ordinary mode flips with probability .5, while the
hidden mode flips with probability .000548192. The geometric reduced-state
linear entropy of an equal coherent exceptional/ordinary input is
.2383479 in the common chart frame. A sequential protocol that first uses
the free tick and then externally switches charts would miss this exact
continuous-time response.

## 2. A model-scoped energetic geometry-selection theorem

For physical equal hopping H=-A, common-frame exceptional matter energies
are (-9,+3) for split and (-1,-5) for elliptic. The sum is the same (-6),
but the first pair is more separated. The fourteen other single-particle
levels coincide. For free spinless fermions at fixed total particle number
N, the contributions from occupations zero or two of the exceptional
pair are identical in the two charts. The one-particle exceptional
partition sum is strictly larger in the split chart for every positive
inverse temperature because the energy sum is fixed and the spread larger:

    exp(9 beta)+exp(-3 beta) > exp(beta)+exp(5 beta), beta>0.

For each 1<=N<=15 there is at least one canonical configuration occupying
exactly one exceptional state. Thus the free energy of the split chart
is strictly lower than the elliptic chart for all these particle numbers
and finite positive beta under the same hopping. All 15 canonical sectors
checked at beta=.1,.3,1 by exact finite polynomial expansion of the fermion
partition function. At N=0 and N=16 both are equal. A nonthermal prepared
exceptional mode can instead favor elliptic. This is evidence that geometry
selection depends on the matter state and energy normalization; it is
NOT a universal principle selecting physical split signature, nor a result
about real Lorentzian vacuum.

## 3. Actual compact U(1) field: an explicit finite-graph Coulomb limit

For a connected finite graph let B be the oriented vertex-edge incidence.
A spanning-tree integer cycle basis C has rank r. Electric flux in a fixed
integer source sector q can be written p+Cn, with Bp=q and n in Z^r.
Write p=E_L+Cα with E_L orthogonal to the cycle span. Its longitudinal
source energy is e||E_L||²/2=e q^T(BB^T)^+q/2. For standard electric
energy and one cosine magnetic term for each basis cycle, the remaining
rotor Hamiltonian on the compact r-torus is

    H_α = (e/2)(-i∇+α)^T M(-i∇+α) + K ∑_j (1-cos θ_j),
    M=C^T C.

The cosine terms are supplied closed Wilson operations. For general graphs
these can be fundamental cycles, not necessarily spatially local elementary
plaquettes. The preceding work proved the untruncated graph static-source
sandwich using the diamagnetic inequality:

    e||E_L||²/2 <= V_q <= e min_{Bp=q,p integer}||p||²/2.

Here we close the strong-magnetic finite-graph gap, obtaining a quantitative
bound uniform in the source-dependent twist α. Denote the neutral real
positive ground wavefunction ψ and neutral energy E0. A normalized trial
wavefunction is a product of the lowest Dirichlet cosine states on intervals
[-a_j,a_j], extended by zero, with a_j<=pi/2. The cross-derivative
expectations vanish. Since 1-cos θ<=θ²/2,

    E0 <= (e pi²/8)∑ M_jj/a_j² + (K/2)∑ a_j².

Choose a_j⁴=e pi² M_jj/(4K), giving

    E0/K <= s = (pi/2)∑_j sqrt(M_jj) sqrt(e/K),

provided a_j<=pi/2. Let χ be 1 when max_j|θ_j|<=pi/2, linearly decrease to
0 as that maximum reaches 3pi/4, and vanish beyond. It is a Lipschitz
cutoff. Where its gradient is nonzero, the magnetic potential is at least
K, and almost everywhere only one derivative component is nonzero, with
magnitude 4/pi. Hence ∫_{outside}ψ²<=s; ||χψ||²>=1-s.

The twisted trial state exp(-iα·θ)χψ is well-defined and periodic because
it has compact support in the angle patch. The neutral ground-state
equation tested against χ²ψ yields the exact localization identity

    <χψ,H_0 χψ> - E0||χψ||²
      = (e/2)∫ ψ² (∇χ)^T M (∇χ).

The local phase removes the covariant derivative exactly. This gives
the desired explicit upper bound, whenever s<1 and the widths are valid:

    0 <= E_α-E0 <= e B_const s/(1-s),
    B_const = (8/pi²) max_j M_jj.

The lower is the diamagnetic inequality (take the absolute value).
The upper does not depend on α, since the cutoff permits any local phase.
Thus at fixed graph, K/e→∞ gives the exact Coulomb energy uniformly
in the integer source sector after subtracting the longitudinal part,
with excess at most O(sqrt(e/K)) times e. This is a conservative bound,
not a claim about the asymptotically sharp exponential tunnelling rate.
The same argument extends to any nonnegative magnetic potential having
a unique minimum modulo 2pi, with its outside barrier and local
quadratic upper bound used in place of the explicit cosine constants.

**Crucial limitation:** r and cycle lengths grow with graph size.
This bound is not uniform in volume and does not give a fixed-coupling
Coulomb-phase proof or a photon pole. It addresses static source energy
in a fully dynamical compact field, not light propagation.

For the two Klein charts, exact strongly regular Laplacian inverse
gives resistances

| chart | adjacent pair | nonadjacent pair |
|---|---:|---:|
| Split | 5/24 | 11/48 |
| Elliptic | 3/8 | 7/16 |

These values were verified on all 120 unordered pairs in both charts.
For every distinct labeled source pair, elliptic resistance exceeds split
resistance even across the switching cut, with minimum gap 7/48.
By the twist upper bound the actual compact source potentials, measured
relative to each chart's own vacuum, satisfy V_e>V_s when K/e is large
enough. A conservative explicit sufficient threshold for our BFS cycle
bases is K/e>94,345,167, since e(7/48)/2 is the minimal Coulomb energy
difference and we only need to control the split's twist excess.
The actual crossover could be dramatically smaller; the bound is rigorous
only for the supplied finite cycle-potential model, and no full
57-cycle/25-cycle ED was attempted.

Independent compact flux-cutoff controls use cycles of lengths 3,4,6
and a 2x3 ladder with rank-two cycle space. Twenty-eight ground-energy
computations for K=0,1,4,16,64,256,1024 satisfy the ordinary source
sandwich and the new twist bound wherever valid. At K=64 source-energy
excess over Coulomb is approximately 7.9e-13, 3.2e-12, 1.39e-9 and
2.69e-12 for the four geometries, respectively. Flux cutoffs 60 for
rank 1 and 30 for rank 2; numerical values around 1e-12 are consistent
with zero at solver precision, not asserted physical exact zero.
This is a genuine gauge-observable distinction between otherwise
gauge-equivalent bare chart ticks.

## 4. Matter itself induces a local magnetic flux at different orders

Split chart has 18 triangles through each root; elliptic has no triangle
and 10 squares through each root. All counts directly enumerated for all
16 roots. In the same elementary gauge-preserving charge-hop model, a
pinned mobile charge circulating and returning to root changes bare
closed electric flux only after an oriented non-retracing cycle. For
the split graph this first occurs at order 3 in hopping, and in elliptic
at order 4. Earlier return paths cannot change flux; at minimal length,
each rooted orientation produces a distinct physical flux loop. Thus the
first induced magnetic exchange terms from the same matter rule differ
between the two geometries, regardless of their bare strobe ambiguity.

Test the exact finite dynamical Z3 gauge Hamiltonian on a single L-ring.
A static opposite charge at the root, mobile location x, and neutral
cycle flux n in Z3 uniquely specify the electric register

    E_j = n + 1_(j<x) mod3.

The local step changes the traversed register by one and advances x;
crossing the periodic cut shifts n. Every one of the 3L physical states
and elementary hops satisfies the actual Gauss relation. Root occupation
has no pin cost; displaced occupation costs Delta; electric link costs
e/2 if E_j≠0. No bare magnetic operator is inserted. A complete clockwise
root return takes x=0,n=0 to x=0,n=1. At energy z=0, the Schur complement
on the three root states gives the first offdiagonal term

    -h^L / ∏_{x=1}^{L-1}(Delta+e*x/2) + higher orders.

At Delta=2,e=1 the coefficients divided by h^L equal -2/15 for triangle,
-4/105 for square, -1/105 for pentagon, and -2/945 for hexagon. All
shorter exact matrix-power cross terms are zero, and the length-L
term is (-h)^L. The twelve exact finite Schur-complement calculations
for L=3,4,5,6 and h=.1,.05,.025 agree with leading order to worst
relative error .003567; full time-evolution probabilities are included.
With h=.1, triangle root-flux creation probability at t=.8 is
6.13e-9 versus 2.49e-12 for square. These are small controlled
real amplitudes; the ring examples are not full chart many-body
simulations. The first-order index on the full chart follows from
local cycle length and orthogonal flux strings.

## 5. Causal lift theorem: time count and three spatial coordinates cannot retain the whole finite chart

The previous packet proved every finite additive null translation cycles.
An unbounded exchange-count time coordinate seemed a natural way out.
There is a stronger obstruction to using **only** time count and three
ordinary discrete spatial coordinates.

Let m allowed null steps g_i generate the additive label group G of
the event chart. Let A:Z^m→Z^4 be any discrete 3+1 step lift whose first
row is (1,...,1), i.e. every elementary step advances time by one, and let
B:Z^m→G send step i to g_i. For two nonnegative histories giving the
same 3+1 coordinates to have identical finite event labels, it is
necessary and sufficient that ker A⊂ker B: any integer relation can
be split into its positive and negative histories. The image C=im A
is free abelian rank≤4. If G=F_p^4 is spanned by the null steps,
B then induces a surjection C/pC→G; ranks force an isomorphism.
Time-count mod p must therefore be a linear functional ℓ on G
satisfying ℓ(g_i)=1 for every allowed step.

This is impossible for both full split and elliptic 4D null-step sets
over any prime p:
* For odd p the set contains both g and -g; linearity gives opposite,
  not equal, nonzero times.
* For p=2 split geometry contains a null plane, so g,h,g+h are all
  allowed; the third has ℓ=0 if the first two have ℓ=1.
* For p=2 elliptic geometry has five generators summing to zero,
  but their five times sum to one.

For nonprime q=p^f, the full chart label group F_q^4 has F_p dimension
4f>4 if f>1, so the factorization is also impossible. Null steps
span the additive event group: the two hyperbolic axes and suitable
null increments containing any anisotropic-plane value suffice.
The analogous split span is immediate from hyperbolic basis vectors.

Direct exact finite-field ranks checked for q=2,3,5,7,11 in both types:
the null-direction row matrix has rank4 but appending the column
of ones gives rank5 in every case. For the binary elliptic five-step
case there is also an elementary proof: an integer 4x5 lift matrix
has a nonzero primitive kernel vector z. Since sum z_i=0 its parity
has even weight, but primitiveness makes the parity nonzero; it is
not the odd all-five relation of the chart. Thus two histories must
share lifted spacetime yet differ in chart label.

This result assumes additive discrete spatial coordinates, a fixed
lift, complete null-step eligibility and time counted per step. It
does not exclude irrational nondiscrete embeddings, more dimensions,
branch-dependent velocities, a nonadditive clock or additional
information registers. It precisely identifies which assumption
must change.

## 6. Five equal null directions cannot give a centered isotropic 3D cone; a minimal bit repair

In the binary elliptic chart the five null directions have full S5
permutation symmetry at an event. Assigning five distinct real
unit spatial vectors while preserving the full permutation symmetry
would make the pairwise dot products all equal, requiring a
four-dimensional regular simplex, not 3D. More strongly, even after
breaking full S5, five equal-weight unit directions in R^3 cannot be
both centered and isotropic. If their 3x5 matrix N satisfied N1=0 and
NN^T=5I/3, the Gram would be (5/3) times a rank-3 orthogonal projection
onto a subspace of 1^perp. Write that projection as I-J/5-vv^T with
v unit and v·1=0. The unit Gram diagonal implies v_i²=1/5 for every i.
Five equal absolute magnitudes cannot sum to zero with ± signs.
This is a direct tight-frame obstruction, not a numerical optimization.

A supplied weighted repair uses a triangular bipyramid: three unit
equatorial directions at 120 degrees, two antipodal poles. Equal
weights give covariance diag(.3,.3,.4), while weights 2/9 on each
equatorial direction and 1/6 on each pole make it isotropic I/3
and remain centered. This only repairs the second moment, not
the complete relativistic dispersion. In integer spatial basis
coordinates, use
   n1=(1,0,0), n2=(0,1,0), n3=(-1,-1,0),
   n4=(0,0,1), n5=(0,0,-1).
The first two basis vectors have real angle 120 degrees; the third
is orthogonal. With one tick each, the 4x5 lift has primitive
kernel (-2,-2,-2,3,3). Three traversals each of the two pole directions
and two each of the three equatorial directions reach the SAME
elapsed time 6 and spatial position 0, but their chart labels
differ, exactly as the theorem predicts.

One additional bit b=n4_count mod2 repairs all histories in this
specific lift. If the recorded spacetime is (t,x,y,z), the third
count parity is r3=t-x-y-z mod2, the fifth r5=b-z mod2; the first
and second are x+r3, y+r3 and fourth=b. Thus the five count
parities, hence the four-bit Clebsch chart, can be reconstructed.
All 6^5=7,776 bounded histories tested exactly; without the external
bit, 576 of 7,200 distinct spacetime records in this bounded census
have two chart labels. With the bit every history is recovered.
This is a concrete minimal memory resource (one binary label)
for the supplied isotropic-weighted 3D lift. It supplies neither a
physical light cone nor a derivation of the weights.

## Replay

OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python field.py > field.json
(NumPy, SciPy, SymPy). All finite exact graph, integer-lift and modulo-prime
identities are asserted in the source. Compact rotor and time evolution
use explicitly finite cutoff or finite Z3 sectors as stated. JSON freezes
the numerical results. No hardware, measured constant, real spacetime
signature, native local 3D compact Coulomb phase or fixed-coupling
infrared transverse Fisher lower bound is established. The constructive
results are reciprocal chart-sensitive dynamics and a rigorous fixed-size
compact Coulomb limit; the causal obstruction specifies why a memory-free
time-as-exchange-count interpretation is insufficient.
