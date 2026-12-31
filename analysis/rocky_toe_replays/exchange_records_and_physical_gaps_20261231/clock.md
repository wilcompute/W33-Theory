# Physical exchange intensity, the whole-constraint clock, and gravitational backreaction

## Relation to the repository

The parallel commit a135d4b62ce4cbe6ddc607e822ba4f56aa4e9961
("Does the exchange entropy gravitate?", entropy_constraint_20261231)
was read in its full 137-line report. Its local curvature ansatz
h=Q-f(R) fails a smooth on-shell refoliation test. The repaired
vacuum h=-f(R-Q) is a function of the *whole* Einstein constraint;
its regular roots have the GR vacuum trajectories up to a lapse
rescaling. Its two roots and derivative normalization come from
counting pentagram histories in the equilateral comparator. This
packet extends that result to a global canonical clock, and gives
a constructive marked-record intensity potential along with a
covariant positivity obstruction for curvature-sensitive rates.
The earlier 0a887493 pentagram report supplies the six short
and four long excursion histories, their prefix probabilities and
costs. Our immediately preceding clock packet establishes that 620
marked refinement extensions can be strictly metric-neutral and
gives the HT covariant volume-clock and Poisson-record comparator.
The present result does not repeat those mesh tests.

Primary literature comparators:
- [Henneaux and Teitelboim (1989)](https://doi.org/10.1016/0370-2693(89)91251-3), one global time conjugate to the cosmological constant and no extra local graviton modes.
- [Mukohyama and Noui (2019)](https://arxiv.org/abs/1905.02000), whole-Hamiltonian-constraint modifications and the difficulty of coupling matter.
- [Kaloper and Padilla (2016)](https://arxiv.org/abs/1505.01492), covariant four-form mechanisms promoting Planck and vacuum parameters to integration constants. No claim that our specific clock realizes vacuum-energy sequestering.
- [Bombelli, Henson, Sorkin](https://arxiv.org/abs/gr-qc/0605006), statistical Lorentz-invariant sprinkling; the elementary point intensity is an assumption of that construction.
- [Buchmuller and Dragon](https://doi.org/10.1007/JHEP08(2022)167), subtleties of quantum interpretation of the covariant unimodular clock. All action statements below are classical; the statistical generating function is a separate finite probabilistic construction.

## 1. Exact regular-branch clock theorem

Use the standard Einstein canonical variables and fixed couplings,
the ordinary spatial constraint D, and write C=Q-R (or a
compatible matter-inclusive Einstein scalar). Include a global
canonical pair (A,P), {A,P}=1, independent of the metric/matter
phase space. P is spatially constant, as in the reduced HT
three-form sector, and no Hamiltonian depends on A. Consider

    H_F[N] = integral N sqrt(g) F(C,P).

On an isolated regular branch F(c(P),P)=0 with F_C not zero, the
implicit function theorem gives

    c'(P) = -F_P/F_C.

The normal flow of every metric/matter variable on the constraint
surface equals the GR flow with scalar constraint C-c(P)=0 and
physical lapse N_phys=N F_C. This follows from varying H_F:
terms proportional to F vanish on shell, and the variations of C
come with F_C, held as a coefficient when computing the first
variation. The lapse depends on phase space off shell; this
assertion only identifies the Hamiltonian vector fields on the
regular surface, not arbitrary off-shell histories. P is constant.
For the special case F=F(C,P) with no other derivatives and
compatible matter, the usual whole-constraint bracket has
structure coefficient F_C^2 (in the normalization used for C);
the A,P contribution vanishes since A is absent.

The new clock equation is

    dot A = {A,H_F[N]} = integral N sqrt(g) F_P
          = -c'(P) integral N_phys sqrt(g).

Consequently,

    Delta A = -c'(P) V4

between specified Cauchy slices, with physical lapse orientation
chosen positive. The actual event-density candidate in physical
four-volume units is -c'(P), independently of how nonlinear the
function F is and independently of the local spatial curvature.
Rescaling the entire constraint cannot manufacture a nonuniform
clock rate. In particular, if the entropy-based root c(P) is
constant because the clock momentum does not enter it, the clock
has zero rate. If the two regular roots merge, F_C=0 and the
normal-flow and rate normalization fail. A change of lapse sign
at a root does not alter this conclusion.

Five symbolic families were tested, including nonpolynomial
functions and P-dependent constraint rescalings. An illustrative
quadratic F=C+C^2+P gives the two opposite clock rates
+/- 1/sqrt(1-4P), diverging toward the fold P=1/4.
The quadratic is a comparator, not the parallel entropy f
itself; the theorem applies equally to its regular completion.
A mere one-dimensional gravitational scalar and its whole-constraint
nonlinear reparameterization cannot derive the local schedule of
physical exchanges. A genuine local curvature-dependent rate
requires extra independent invariants in the action or changing
physical couplings.

### Compact phase versus strictly monotonic global record

Suppose A is interpreted as an actual integer-valued clock
record, with an angular conjugate phase P modulo 2pi. This is
the usual Fourier number/phase setting, not a claim of a globally
self-adjoint canonical phase operator. A regular single-valued
root c(P) on the entire phase circle is periodic. Since

    integral_0^(2pi) -c'(P) dP = 0,

its smooth rate cannot be strictly positive everywhere; if
nonnegative everywhere it is identically zero. A global,
smooth, strictly monotonic clock on such a branch is impossible.
Noncompact momentum, restricted angular branch, multivalued
root monodromy with retained branch information, or a different
record dynamics remains possible. This is a scoped obstruction,
not a no-go for all discrete quantum clocks.

## 2. A statistical record potential generating both energy and intensity

Use the native pentagram complete-pair excursion probabilities
from 0a887493: six marks of cost 6 each have probability 1/8,
and four marks of cost 8 each probability 1/16. The earlier
Poisson model introduced physical event intensity lambda per
four-volume. Let physical events be a compound Poisson process
on the metric volume, with aggregate costs S and fugacity P
per elementary recorded exchange. Then, exactly,

    M(P) = (3/4) exp(-6P) + (1/4) exp(-8P),
    E_0[exp(-P S)] = exp[lambda V4 (M(P)-1)].

The per-volume negative log partition is

    W(P) = lambda [1-M(P)].

Under the normalized exponential tilt, events of the two
classes are independent Poisson variables of respective
intensities (3/4)lambda exp(-6P), (1/4)lambda exp(-8P). Therefore

    event density              = lambda-W(P),
    mean elementary tick rate  = W'(P)
        = lambda[(9/2)exp(-6P)+2exp(-8P)],
    tick variance per volume   = -W''(P)
        = lambda[27exp(-6P)+16exp(-8P)].

This is exact for arbitrary finite volume; the point intensity
law and little mark distribution are supplied inputs. It is
not the fixed-tetrahedron ensemble of the parallel report,
because spacetime volume is now the independently defined
physical region and all pure refinement moves have been
excluded.

Introduce the classical HT-type action

    S = integral [(R/2-Lambda_bare-W(P)) vol_g + P dA] + S_m.

Here units 8piG=hbar=1 are used, and A is a 3-form; its integral
on a spatial slice is the canonical A in section 1. This
choice identifies a Euclidean statistical free-energy density
with the Lorentzian action potential, an additional physical
modeling assumption. Variation yields

    dP=0, dA=W'(P) vol_g,
    G + [Lambda_bare+W(P)]g = T.

Thus the *same* supplied marked-event partition determines
vacuum backreaction, mean physical recorded tick density and
its susceptibility. The HT rate is the mean tick count per
physical volume, not the fluctuating realized count. The two
explicit sharp bounds are

    6(lambda-W) <= W' <= 8(lambda-W).

Their nonnegative slacks are lambda exp(-8P)/2 and
3lambda exp(-6P)/2. These are not numerical predictions for
Newton's constant, but a falsifiable internal relation for this
particular exchange gas. Six finite Poisson sums on volume 2
at fugacities from -.15 to 1 verify partition, first and second
moments together within 5.7e-14.

At P=0 there is exactly zero W, while W'=6.5lambda and
-W''=43lambda. Thus this model permits positive physical
recording with zero *relative* vacuum energy. The bare
vacuum-energy counterterm remains arbitrary; changing it
preserves the count statistics and shifts the geometry.
There is also no derivation of lambda, and adding a constant
to W does not change the clock but changes gravity. This
exposes the absolute gravitational normalization problem, not
a solution of the cosmological constant problem. The clock
pair can describe the noncompact real fugacity; identifying
its variable globally with the compact phase in section 1
would violate the monotonicity theorem.

## 3. Exact positivity obstruction for a local curvature-sensitive clock

One might let the constant P control the gravitational and
matter couplings. Consider the covariant action, with real
positive kinetic factors B,Z,Wg,

    S = integral [ (B(P)/2) R - V(P)
                  - (Z(P)/2)(grad phi)^2 - U(P,phi)
                  - (Wg(P)/4) F_mu nu F^mu nu ] vol_g
          + integral P dA.

A is a real 3-form. Its variation gives dP=0. Thus the metric
equation is B G+V g=T with constant B, and the matter
equations have their ordinary scalar/Maxwell kinetic signs.
The P variation gives a local covariant rate dA=rho vol_g,

    rho = V'+U' + Z' X/2 + Wg' I/4 - B'R/2,

where X=(grad phi)^2 and I=F_mu nu F^mu nu, in Lorentzian
signature (-,+,+,+); primes differentiate P at fixed fields.
The trace equation is

    B R = 4(V+U) + Z X,

since Maxwell stress has zero trace in four dimensions. Hence

    rho = (V+U)' - 2B'(V+U)/B
          + (Z'-B'Z/B) X/2 + Wg' I/4.

Demand rho>=0 for every local scalar and electromagnetic
field configuration satisfying ordinary dominant energy
conditions, with arbitrarily large allowed local fields.
Both X and I have either sign at positive energy:
a homogeneous timelike scalar gradient and a spacelike
gradient of the same norm give opposite X; pure electric and
pure magnetic fields of the same strength give opposite I.
For a canonical scalar without a negative potential their
principal stresses obey |p_i|<=energy density. A pure Maxwell
field is likewise DEC. Such local amplitudes can source
different curvatures through the Einstein trace; universal
positivity cannot use an assumption that the trace has one sign.
This is a local arbitrary-jet test on the class of matter
configurations, not a construction of every global solution.

A nonnegative affine function of two independently unbounded
signed invariants must have zero coefficients of both.
The necessary and sufficient conditions in this specified
all-field domain are therefore

    Z'/Z = B'/B,
    Wg'  = 0,
    (V+U)' - 2 B'(V+U)/B >= 0   for every allowed phi.

Equivalently the last inequality is B^2 d[(V+U)/B^2]/dP>=0.
No direct response to kinetic curvature or Maxwell invariant
survives. A scalar potential response can remain, but is
supplied separately. Weyl curvature was absent already.
An arbitrarily small nonzero slope defeats the condition
if unrestricted field magnitudes are permitted. A physical
UV cutoff on the fields weakens the conclusion; this is an
explicit limitation, not an exclusion of finite-range effective
theories.

The verifier enumerates 27 exact rational slope choices
B',Z',Wg' in {-1,0,1}, with B=Z=Wg=1, V+U=1/10 and
(V+U)'=1. Exactly 3 pass the coefficient test, and the other
24 have an explicit negative-rate signed-invariant witness
of magnitude 100 in X or I. Independent principal-pressure
checks for representative normalized pure gradients/fields
respect the dominant energy condition. This tests values
and not the existence of full initial-value evolutions on
each witness; the analytical affine positivity statement does
not require a global solution.

## 4. Positive curvature-sensitive repair and its genuine cost

A supplied higher-curvature action can escape the restricted
affine-energy theorem. For example choose

    S = integral [(R/2 + alpha(P) R^2 - P) vol_g + P dA],
    alpha(P) = exp(-P)/10 > 0.

Here P remains constant, and

    dA = (1+alpha(P) R^2) vol_g

is strictly positive for all real Ricci scalars, including
both curvature signs. The metric theory is now genuinely
modified. In standard metric-f(R) notation
f(R)=R+2alpha R^2-2P, the vacuum constant-curvature trace
is f_R R-2 f=4P-R=0. Around this background, the scalaron
mass squared is

    m_s^2 = (f_R-R f_RR)/(3 f_RR) = 1/(12 alpha)>0.

For five nonnegative P values (0,.1,.5,1,2),
the effective gravitational coefficient f_R at R=4P is
positive, and mass squared ranges from .833333 to 6.15755.
The nonnegative curvature-sensitive rate is realized in a
generally covariant model but includes the extra scalar mode,
so it does not derive pure massless spin-two Einstein
gravity. Stability of every background, UV completion and
coupling to all physical matter are not established. The
R^2 coefficient is selected by hand, distinct from the
negative curvature-squared coefficient of the parallel
entropy fit.

Finally there is a strong identification ambiguity even if
the measured geometry is exactly Einstein. Add
P[dA-I(g,matter)vol_g] to an arbitrary baseline Einstein
action, for any supplied nonnegative local scalar I. The
A-variation sets P constant. On the selected P=0 branch,
the metric/matter variations of this entire addition vanish,
but the clock equation is still dA=I vol_g. Thus even
*identical* Einstein dynamics on one branch cannot determine
a unique counting density. An explicit example I=1+R^2
is tested symbolically. Choosing P=0 is extra initial data;
nearby branches can have extra modes or instabilities,
so this is an ambiguity example rather than a healthy
all-branch gravity proposal.

## Reproduction

Run OPENBLAS_NUM_THREADS=1 python clock.py > replay.json.
Dependencies: Python 3.11+, NumPy, SciPy, SymPy. Exact symbolic
and rational identities; numerical truncated Poisson sums
verify the analytic formulas. The 27 couplings are a
representative census, not a search over all physical models.
No repository CI or hardware test. No numerical gravitational
constant, physical event intensity or cosmological constant
has been derived without modeling input.
