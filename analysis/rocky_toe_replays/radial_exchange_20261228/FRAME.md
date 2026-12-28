# Static frame and actual time evolution

## Correcting the earlier gauge test

The previous vacuum Schwarzschild frame carried a gauge field that failed
its source-free equation. This time the input is the *coupled* magnetically
charged-field ansatz of SU(2) EYM with nonconstant gauge amplitude w.
The one-node colored solution approaches a pure gauge at infinity.
We solve it numerically before lifting it. This makes the metric respond
to gauge stress and separates the field equations from the representation
problem.

For N=1-2m/r, S normalized to one at the outer boundary, the static metric
is -N S^2 dt_static^2 + dr^2/N + r^2 dOmega^2. A change to ingoing flat
slices gives g_tt=-NS^2, g_tr=B=S sqrt(1-N), g_rr=1. Set A=2-NS^2
and dT=dt+(B/A)dr. Then g+2dt^2 has radial-time part
A dT^2+(1-B^2/A) dr^2. This chart is local. No use of the static time
coordinate at N=0 is required.

## Construct the 27 by 3 frame

Use two complex columns on the first four rows, equal to the stack

    sqrt(1-f) I_2
    sqrt(f) U,        U=i n.sigma, f=(1-w)/2.

Here n is the unit angular vector. Their connection is f U* dU, the
magnetic hedgehog up to convention. In particular the angular field is
proportional to f(f-1) and the radial field to f'. The Frobenius norms
of F_rtheta and F_thetaphi are |w'|/sqrt(2) and
|1-w^2| sin(theta)/sqrt(2). They need not commute. The real trace of
their horizontal metric is

    df^2/[2 f(1-f)] + 2 f(1-f) dOmega^2.

Use the remaining 23 rows for the real third column. It is the stack of
a clock circle of radius sqrt(u) and phase omega T, a unit vector of
19 normalized real degree-nine spherical harmonics times sqrt(v), and
a radial circle of radius sqrt(z) and phase chi. The addition theorem
gives the angular coefficient 9*10/2=45. Choose L=4 and omega=5,

    u=3A/(L omega)^2,
    v=(3r^2/L^2-2 f(1-f))/45,    z=1-u-v,
    z chi'^2 = 3(1-B^2/A)/L^2 - f'^2/[2f(1-f)]
               - u'^2/(4u) - v'^2/(4v) - z'^2/(4z).

Thus the frame Y is orthonormal. With Q_ab=(partial_a Y)* (I-YY*) partial_b Y,
the connection curvature is Q_ab-Q_ba and the metric is
L^2 Re tr Q/3 - 2 dt^2. The radial margin is positive on the 211-point
test grid from 1.9 to 4. At seven selected radii spanning H=2 the largest
component error is below 3e-8 and the gauge norm errors below 3e-11.
The separate flux-form differential residual is below 3e-10 on the
tested exterior grid. Values use a finite outer boundary and first-order
regular expansions just inside and outside the horizon. This is a
numerical local lift, not a global analytic existence proof.

The dimension is an embedding choice. The gauge doublet and geometric
spectator occupy disjoint rows. The latter compensates the doublet's
metric cost. Nothing here selects E6, proves equal species coupling,
or derives the clock subtraction. Any on-shell pair is stationary
under compactly supported frame variations of the pulled-back EYM action
by the chain rule. The converse can fail for rank-deficient frames.

## Time-dependent scan

evolution.cpp evolves the canonical pair on a uniform interval [0,32].
The initial mass at the origin is zero. There is no horizon boundary
condition. Put w=1-a exp(-(r-8)^2) and p=w' initially, with vacuum
Dirichlet endpoints. Each right-hand side first evaluates the nonlinear
mass scan and then its exact reverse-mode gradient. For interior grid
points use w_dot=(partial M/partial p)/(2h),
p_dot=-(partial M/partial w)/(2h). sanity.py independently checks four
random directional derivatives by complex step. The equations are
Hamiltonian. The RK4 time integrator is neither exactly reversible nor
symplectic. Boundary influence and unresolved gradients limit long runs.

| amplitude | links | min N through time 32 | largest sampled relative mass drift |
|---|---:|---:|---:|
| .30 | 2048 | .738712 | 4.14e-11 |
| .50 | 512 | .027782 | 7.62e-9 |
| .50 | 1024 | .014690 | 3.72e-10 |
| .50 | 2048 | .007278 | 1.97e-11 |
| .50 | 4096 | .003395 | 1.12e-12 |

The weaker pulse re-expands, with min N back to .98096 at time 32.
The stronger pulse concentrates near radius 1.16. Halving the time
step at 1024 links changes the sampled minimum by less than 1e-9.
The smallest N scales roughly with mesh spacing. Neither its location
nor the late central redshift has demonstrated uniform convergence.
In polar time grid freezing can mimic a horizon. A horizon-penetrating
evolution with null expansion and outgoing ray tracking is needed.

threshold.py is an independent *initial data* test. It inserts
w=(a^2-r^2)/(a^2+r^2), p=0, m(0)=0. The first double zero N=N'=0
requires r=|1-w^2|. The smooth constraint gives a*=1.208472171,
r*=.938907586. The 8192-link scan finds a*=1.208472230.
Negative N is only a formal continuation of this spatial chart.
The reported area is geometric, not a microscopic entropy.

## Rejected alternatives

memory.py also tests the integrated occupation from a localized impulse
under nearest-neighbor diffusion. The three-dimensional continuum response
is proportional to erfc(r/(2 sqrt(t)))/r. As an ansatz for inward speed
squared this produces a zero outgoing speed, but r times the response
decreases with radius. The inferred mass decreases outward, violating
the nonnegative density test on a flat slice. A conserved packet on
ingoing null shells instead gives the positive Vaidya control when an
inverse-radius radial flux equation is supplied. The shell experiment
checks that recurrence; it does not derive the spacetime from the packet.
The octave tests use t^k times the diagonal heat return. At long times
the octave weights scale as T^(k+1-d/2). The marginal exponents for
k=0 and 1 occur in different dimensions. This fact alone cannot
select dimension.
