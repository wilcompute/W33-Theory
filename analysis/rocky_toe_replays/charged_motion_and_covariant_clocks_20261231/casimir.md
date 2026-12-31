# A cutoff-independent obstruction to bosonic flat-vacuum shape selection

Previous native scalar vacuum calculations showed that counting every
new interior oscillator changes bare zero point energy, stress and
information even at constant volume. Prior repository searches for
"Casimir Csaszar torus", "Casimir shape moduli stabilisation",
"Casimir holonomy scalar torus" and "Epstein zeta toroidal energy"
found native finite-band holonomy, dart facial vacuum, toroidal
oscillator and Casimir archaeology, as well as earlier continuum
spectral curvature estimates (e.g. analysis/toe_20261213_induced_harmonic_curvature.py).
Here we use a different observable: the finite continuum Casimir energy
on the flat Csaszar×circle period lattice, after subtracting the infinite
space volume term. Standard torus spectral sums are established;
see the static T³ treatment [hep-th/0003158](https://arxiv.org/abs/hep-th/0003158)
and toroidal shape potential [hep-ph/0307379](https://arxiv.org/abs/hep-ph/0307379).
No claim of a new generic Casimir regularization or physical prediction.

## 1. Finite shape-dependent energy

The actual earlier flat torus has in-plane unit step labels
(x,y)→x+2y mod7. Its integral period basis is (-2,1),(1,3),
and the third period is 3. With native metric
G=[[1,-1/2,0],[-1/2,1,0],[0,0,1]], the period Gram is
[[7,3.5,0],[3.5,7,0],[0,0,9]] and volume V=21sqrt(3)/2.
Let B be the Euclidean physical period matrix.

Consider a free massive real scalar periodic on this supplied flat
spatial torus (a complex charged scalar has twice the real degree
count, with a supplied U(1) twist). In units c=hbar=1,
proper-time representation of (1/2)Tr sqrt(−Δ+m²) followed by
Poisson summation separates the zero-winding infinite-space term.
For holonomy character exp(2π i θ·n), the remaining finite energy
per real oscillator degree is exactly

    E(B,θ)=−V/(4π²) sum_(n≠0) cos(2π θ·n) f_m(|Bn|²),
    f_m(x)=m² K_2(m sqrt(x))/x.

All local flat-space volume counterterms are the same at fixed V,
so this finite shape comparison is unaffected by adding those terms.
This calculation is a continuum limit on a supplied metric, not a
derivation from raw lattice refinement or a cosmological renormalization
prescription. Four independent proper-time integrals reproduce the
Bessel coefficients. At positive mass the winding sum is exponentially
convergent; the verifier bounds the tails using
K_nu(z) ≤ exp(−z+nu²/(2z)) sqrt(π/(2z)), obtained directly from
the integral K_nu=∫exp(−z cosh t)cosh(nu t)dt and cosh t≥1+t²/2.
For ||n||∞=j, there are 24j²+2 vectors, r≥sigma_min(B)j;
a monotone envelope bounds omitted energy and five-direction Hessian.

## 2. Exact no-go for periodic scalar equilibrium in all five shape modes

Vary any physical shape at fixed volume by B(s)=exp(sH)B with H
traceless real symmetric. Let H_a (a=1..5) be an orthonormal basis
in the Frobenius pairing. For x=|Bn|², along these directions

    sum_a (x'_a)²=(8/3)x²,
    sum_a x''_a=(20/3)x.

The completeness identities are
sum_a (w^T H_a w)²=2|w|⁴/3 and sum_a H_a²=5I/3.
The Bessel derivative identities give
f'_m=−m³K_3/(2r³), f''_m=m⁴K_4/(4r⁴).
Using K_4=K_2+6K_3/(mr), the trace of the five shape
Hessians of one positive winding kernel is

    (8/3)x² f''+(20/3)x f'
      =(2/3)[m⁴ K_2(mr)+m³ K_3(mr)/r] > 0.

The bosonic energy has a negative sign for θ=0; consequently
its full shape Hessian trace is **strictly negative at EVERY
positive flat shape of fixed volume**, for every positive mass.
At a stationary shape at least one direction is unstable. A
positive sum of periodic bosonic oscillator species inherits
this exact no-go. No UV regulator or curvature counterterm
enters the conclusion. A stationary point is not a stable vacuum.

At the actual period Gram and its axial volume-preserving
deformations, triangular symmetry eliminates the other
four gradients. For mass .7 the axial stationary parameter is
−.14988036 (in diag(-1,-1,2)/sqrt6 strain units); vacuum energy
−.09058251 and five Hessian eigenvalues
−.48444367, −.19202388 twice, +.10171180 twice. It is a saddle.
Mass 1 and 2 also give two positive and three negative directions.
Twelve shape controls and five independent finite-difference
Hessian checks pass. The analytical sign theorem holds
irrespective of these finite computations.

## 3. Ternary holonomies cannot remove the collapse

If a bosonic Wilson holonomy is free to minimize energy, every
term is most negative at trivial holonomy; no nontrivial twist
wins in this scalar vacuum. All 27 ternary sectors at the actual
metric are enumerated, with minimum θ=(0,0,0).

Even if a single ternary holonomy is held fixed, choose a primitive
integer vector n with θ·n integer. It always exists: a unit
vector if some coordinate vanishes; otherwise choose a pair
with opposite signed components modulo three. Extend to an
integral unimodular basis. At fixed volume collapse the physical
direction Bn by ell and stretch perpendicular directions by
ell^(-1/2). The character of the parallel windings is one.
Their massless-limit leading energy is

    −V ζ(4)/(π² ell^4 |Bn|^4),

and dominates: every nonparallel vector has transverse component
bounded below by a positive constant times ell^(-1/2) on the
projected lattice, giving exponentially suppressed contributions
at m>0. The longitudinal winding density grows only polynomially.
Thus every fixed single ternary scalar sector has an unbounded
negative-energy degeneration. 81 finite anisotropic winding
controls at ell=.5,.25,.125 check the approach; at .125 ratio of
actual energy to the leading parallel expression is .93370–.96228
across all sectors. The finite sums in this anisotropic test are
comparators, not used to prove the asymptotic result.

This does not show that every mixed-character species set has the
same instability, nor that every twisted sector lacks a metastable
minimum. It rules out global stable shape selection by one such
bosonic Casimir energy alone.

## 4. Opposite statistics and the physical selection problem

A periodic fermionic vacuum degree with the same spectrum has
opposite sign. Its energy is positive; degeneration (shortest
lattice vector tending to zero) sends at least one positive
summand to infinity. Mahler compactness at fixed covolume modulo
integer basis changes implies a global shape minimizer exists.
This is an existence statement, not a proof of a unique
Bravais lattice. Even an equal-count boson/fermion mixture,
with a *lighter periodic fermion* and heavier periodic boson,
has positive summands because f_m decreases strictly with m
(d f_m/dm = -m² K_1(mr)/r). As r→0,
f_m=2/r⁴−m²/(2r²)+O(log r); the leading terms cancel
but the same degeneration still diverges positively. In
the reversed mass ordering the sign is reversed. Exactly
matched periodic degrees/masses give zero shape force.

The code compares periodic fermion signs at equal physical
volume on cubic, FCC and BCC period lattices, and the matched
light-fermion/heavy-boson comparator. This shows how actual
statistics, spectrum, twists and occupancy can turn a shape
instability into energetic stabilization. The matter law
selecting those inputs is not derived, and the finite
Casimir energy does not produce a spacetime gravitational
constraint or observed dark energy.

This connects to the previous frame-lift selection result:
occupancy can reverse a loop-energy preference. Here a
regulator-independent topological shape force likewise depends
on which physical matter spectrum is supplied, not simply on
the amount of exchange or on a scalar entropy count.

Replay OPENBLAS_NUM_THREADS=1 python casimir.py.

Numerical constructive check: at equal native volume, periodic
fermion mass .7 gives cubic energy .09458781 with three
negative shape curvatures, FCC .08589791 with all five
curvatures positive (minimum .03626153), BCC .08607350 with
all positive (minimum .01214323). The FCC and BCC omitted
Hessian operator-norm bounds are 1.61e−7 and 2.78e−5,
respectively, much smaller than their smallest eigenvalues.
The supplied matched lighter fermion (.7), heavier boson (2)
also has a strictly positive FCC Hessian (minimum .02597273)
and BCC Hessian (.01180848). The cubic shape remains a saddle.
Results for masses 1 and 2 are recorded too; FCC has lower
energy than BCC among these three tested families, not a global
lattice-minimality proof. The actual triagonal-prismatic
native torus saddle has both positive/negative curvatures
even under statistics reversal. Thus a finite matter-induced
shape response can dynamically prefer competing cubic-root
geometry without hand-inserted elastic stiffness in this
supplied continuum model. It does not select spatial dimension
or a specific physical matter content.

## 5. Volume stress and the complete ternary cover

Under isotropic scaling B→aB, the finite energy exactly scales as
E(aB,m)=E(B,am)/a. The average volume pressure is
p=(E−m∂_m E)/(3V); for a periodic scalar E<0, ∂_m E>0
so p/ρ>1/3 at any positive m (massless equality), with
the same w for the opposite statistics sign. A positive
periodic fermion Casimir term is not vacuum-like dark energy:
its w is at least radiation-like. For masses .3,.7,1,2 four
pressure comparisons give w=.50442,.76666,.98077,1.75851;
independent scale finite differences check pressures on the
same finite winding controls. The sign and inequality are
exact for the convergent infinite sums, even if finite numerical
w has cutoff error. Negative scalar energy is not positive
dark energy; no FRW solution is asserted.

For the complete 27 ternary holonomy sectors, the exact
character sum is ∑_θ cos(2π θ·n)=27 if n is divisible
by 3 in each coordinate and zero otherwise. Hence

    Σ_(θ∈F3³) E(B,θ) = E(3B,0).

This is the expected Bloch cover identity, not a new
spectral theorem, but it is a precise physical relation
between the ternary sector organization and enlarged
toroidal periods. At mass .7 the sum and cover value
agree to 1.8e−16 on matched finite winding cutoffs:
−.0018763171 compared to trivial-sector −.0957436384,
despite cover volume 27 times larger. In the massless
limit the cover energy is one third of the original
trivial-sector value. More physical winding registers
need not mean larger residual vacuum energy; an exact
volume-count identity is not an absolute energy equation.
