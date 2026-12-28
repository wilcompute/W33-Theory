# Two curvature tests from the lattice spectrum

## Start with bonds

On a four-dimensional unit lattice choose transverse rates exp(2h) and
exp(±2h) in x,y where h=epsilon cos(qz). The minus choice is shear,
the plus choice is volume. Longitudinal directions are z,w. For volume
take site capacity mu=exp(-2 beta h), and for shear take mu=1. Choose
conductances equal to the local rate times mu in the transverse directions
and geometric means of endpoint capacities longitudinally. L is the
positive jump Laplacian. Conjugate by sqrt(mu) to ordinary counting measure.
For transverse momenta the operator reduces to

    L_z + a exp(2h) + b_y exp(±2h) + a_w + V,
    a_j=2-2 cos k_j, V=-(L_z sqrt(mu))/sqrt(mu).

Here L_z is the unit one-dimensional positive difference Laplacian.
This is exact. The beta=1 response is a test of the limiting return
prescription. At finite return time T the frozen beta is 2T m(T) to
first order. A quadratic change in log capacity contributes a telescoping
linear Laplacian to the second-order trace and does not change the result.

## Loop calculation

Use the heat trace per site Z(t). At zero h it equals
[exp(-2t) I0(2t)]^4. Such traces count weighted closed walks by expanding
exp(-t L) in powers of I-L/c for a uniformization rate c at least the
maximum outgoing rate. The scalar free energy is the integral of
-Z(t)/(2t) modulo field-independent terms, with zero mode omitted.
This spectral choice is an input. No Einstein action enters the calculation.

Let m,v be the mean and variance of a under weight exp(-t a).
Set b=I1(2t)/I0(2t), so m=2-2b and v=4-4b^2-2b/t.
Divide the epsilon squared coefficient of Z by Z at zero field.
Subtract its purely local value, equivalently the response to a
constant ±epsilon/sqrt(2) averaged over signs. Write Q=4 sin^2(q/2),

    J = integral_0^1 I0(2t sqrt(1-y(1-y) Q))/I0(2t) dy.

At second order the linear vertex 2(a±b_y)+beta Q transfers momentum
±q. The two heat segments have lengths yt and (1-y)t. Integrating the
shifted z momentum gives J. The mean quadratic contribution of V is
beta^2 Q/2. Thus the subtracted responses are

    shear   = 2 t^2 v (J-1),
    volume  = t^2 (2v+4m^2) (J-1)
              + t^2 (2 beta m Q + beta^2 Q^2/4) J - t beta^2 Q/2.

direct.py uses dense finite matrices on the 48-site z ring instead of
the vertex expansion. Nine relative errors are below 1.2e-5. A separate
40-site Windows calculation gave errors below 9e-6.

## What emerges at long distances

For t large in lattice units and t q^2 small, J approaches the integral
of exp(-t q^2 y(1-y)), m tends to 1/(2t), v to 1/(2t^2) at leading order.
The coefficients of t q^2 are

    shear = -1/6,
    volume = -1/3 + beta - beta^2/2 = 1/6 - (beta-1)^2/2.

Independently, inverse rates define the diagonal metric with transverse
entries exp(-2h), exp(∓2h). The respective scalar curvatures are
-2(h')^2 and 4h''-6(h')^2. Integrating with their volume densities
gives -epsilon^2 q^2 and +epsilon^2 q^2 per coordinate volume.
Only beta=1 in this family gives both R/6 coefficients. This is the
usual scalar heat coefficient derived here in two specific exchange
channels. At t=4096 and q=.01/sqrt(t), shear.py reports magnitudes
.1666650 and .1667088. Uniform sites give -.3333300 in the volume test.

At the next order J=1-x/6+x^2/60+... in the scaling limit x=t q^2.
The two x^2 coefficients are 1/60 and 7/60 for beta=1. For a geometric
check the integrated squared invariants (R^2,Ric^2,Riem^2), in units
epsilon^2 q^4, are (0,1,4) and (8,3,4), respectively. The scalar
combination (5,-2,2)/360 yields exactly the same two values.
fourth.py retains lattice corrections and obtains ratio 6.99959 at
t=4096. The resulting logarithmic term survives a finite change to
the short-loop weighting when the long determinant tail is retained.

## Strict obstruction at finite spacing

For each positive t consider the shell -Tr exp(-tL)/(2t) per site
divided by the positive unperturbed Z(t). Let P be the unsubtracted
uniform shear cost at the same rms amplitude. Let A and B be the
q^2 costs of shear and volume at beta=1. Expansion of the preceding
formulas, including J=1-t b Q/6+..., gives

    P=m-t v
    A=t^2 v b/6
    B=t^2(2v+4m^2)b/12 - t m + 1/4.

For a pure covariant cosmological plus Einstein action one needs P=0
because uniform shear preserves volume, and A+B=0 from the two
integrated curvatures. In fact for every t>0,

    A+B-P/8 = -t G/6 < 0,
    G=7b^2-12b+9-16t b(1-b).

Proof. b increases from 0 to 1 with derivative v/2>0. At any zero of
G, put Q0=7b^2-12b+9. The derivative along the Bessel ratio is

    6 (1-b)^2 (b+3) (7b^2+6b-9)/(b Q0).

Hence any crossing below b*=(-3+6 sqrt(2))/7 must be downward and
any crossing above it upward. At b* the value is positive. Indeed the
positive series for I1/I0 at t=7/5 gives b>.79403>b* (eight terms
and a geometric upper tail for I0). Substituting 7/5 and b* into G
already gives a positive value, and b* occurs earlier. Since G starts
at 9, the crossing signs exclude all zeros. barrier.py checks the
identities and rational bounds.

Thus no nonzero positive mixture of these finite shells with convergent
coefficients passes both tests. This includes the full lattice Gaussian
determinant. It does not apply to arbitrary microscopic exchange laws,
counterterms, signed matter contributions or a continuum limit.

## What a repair costs

ultraviolet.py gives full determinant A=.00148923, B=.00360009,
P=.206578 in lattice units after weighting by Z. The ratio -B/A
is -2.41742 instead of +1. Removing t below 256 yields 1.00146
and a small residual P. Hence quoting an induced Newton constant
from the full shear coefficient alone would be misleading.

For an explicit escape, pick normalized shells at .25 and 2 with
weights .03167045 and .96832955 to cancel P. Mix an arithmetic fraction
f of the two endpoint capacities into their geometric bond mean.
For beta=1 the multiplier is 1+f(cosh(delta h)-1), adding f m/8
to B and leaving A,P unchanged. Fit f=.90758271. The two costs
become ±.0858774. repair.py gives -B/A=1.0000565 at q=.00625.
Two parameters were fixed by two conditions. No symmetry currently
selects this fit. Mixed momentum directions, nonlinear Ward identities
and other spins remain independent tests.

Background: [Vassilevich, heat kernels](https://arxiv.org/abs/hep-th/0306138),
[Visser, induced gravity](https://arxiv.org/abs/gr-qc/0204062).
