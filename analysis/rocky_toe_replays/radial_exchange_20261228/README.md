# Radial exchange, the lapse and a coupled horizon frame

28 December 2026. Baseline c68346395 with parallel reservation 7828f9eee.
See [the previous loop obstruction](../exchange_return_gravity_20261228/LOOPS.md),
[previous horizon failure](../exchange_return_gravity_20261228/HORIZON.md),
[return counters and signed loops](RETURN.md) and [frame and dynamics](FRAME.md).

Run `python -B verify.py` in this directory with NumPy and SciPy.
Add `--full` for the C++17 pulse evolution using g++ on Linux. The suite
recomputes JSON within tolerances. independent.py is a cross-implementation
shooting control whose printed output is recorded separately. These are
research experiments. No part of this packet establishes a microscopic
theory of all matter or a dynamical selection of the dimension of nature.

## 1. The radial experiment

Take an ordered chain of shells, with data w and canonical variable 2p.
At a link of width h and midpoint r set

    C=r/2,   J=(w_right-w_left)^2/h + h(p_left^2+p_right^2)/2,
    V=h(1-w_mid^2)^2/(2r^2),   E=exp(-J/C).
    m_out = C + (m_in + V/2 - C) E + V/2.

The exchange adds a magnetic cost in two halves and uses a fraction
1-E of the remaining capacity between them. In particular

    partial m_out / partial m_in = E.

The sensitivity of final cost to an earlier mass perturbation is a product
of later E values. This supplies a concrete interpretation of the radial
redshift factor. The directed scan is spatial. Its index is not proper time.
The calculation has an inverse when E>0, which can be ill-conditioned.
The value m is not a count of the 21 native pointer exchanges.

The choices C=r/2, magnetic potential, canonical structure and areal radial
coordinate are motivated by spherical Einstein-Yang-Mills (EYM). They are
inputs. In particular C fixes the gravitational normalization. This is a
reverse construction of a scalar transfer realizing the known reduction.
There is no derivation here from just a seven-vertex pointer network.

Take a smooth limit with k=w'^2+p^2, U=(1-w^2)^2/(2r^2), N=1-2m/r.
The same leading equations hold for E=1/(1+J/C) or any smooth response
starting with 1-J/C. transfer.py compares the first two choices.

    m'=N k + U,       S(r)=exp(-integral_r^R 2 k(s)/s ds),
    S'/S=2k/r,        S(R)=1.

In polar coordinates the metric interpretation is
ds^2=-N S^2 dt^2+dr^2/N+r^2 dOmega^2. S is the redshift multiplier,
often called the lapse function in EYM notation. The ADM lapse on a
static exterior slice is S sqrt(N). These are different quantities.

The output M=m(R) has first variation at fixed endpoints

    delta M = S(H) delta m(H)
       + integral_H^R S [2N(w' delta w' + p delta p)
                          + 2w(w^2-1) delta w/r^2] dr.

This follows directly by differentiating the scan. Use M as Hamiltonian
on the (w,2p) pair. Apart from endpoint terms this gives

    w_dot = S N p
    p_dot = (S N w')' + S w(1-w^2)/r^2.

The composite S is the backward sensitivity of the same forward mass map.
Consequently this reduced model uses no independently evolved metric array.
It still needs the canonical time update. A local asynchronous relativistic
realization of both scans is an open problem.

## 2. Static shooting in two independent descriptions

Set p=0. Interior stationarity gives (SNw')'=S w(w^2-1)/r^2.
At a supplied nonextremal horizon H, m=H/2 and regularity gives
w'=w(w^2-1)/(H-(1-w^2)^2/H). shoot.py evolves m,w,w',log S.
independent.py evolves m,w,SNw',S. Both use a one-node branch reaching
w near -1, with w+1+R w'=0 approximating the outer boundary.

For the discrete check define F_i(m,w_left,w_right) by the transfer
above. At stationarity the two derivatives of adjacent links cancel
after multiplication by the corresponding downstream sensitivities.
Thus if p_i here denotes the incoming cost derivative (only in transfer.py,
not the dynamical p), solve F_left + E_i p_i=0 and set p_next=F_right.
At the horizon start with p_i=0. At R use the terminal cost (w_R+1)^2/R,
so p_R+2(w_R+1)/R=0. This differs from the shooting condition by a
finite-radius N factor. The random complex-step check tests the complete
terminal objective, including both endpoints.

| H=2, R=640 | w at H | m at R | S at H |
|---|---:|---:|---:|
| continuous slope solver | .34207203 | 1.23677951 | .95708113 |
| independent flux solver | .34207203 | 1.23677951 | .95708113 |
| 8192 exponential links | .34207132 | 1.23677949 | .95708138 |
| 8192 reciprocal links | .34208458 | 1.23677927 | .95707795 |

The amplitude direction in the discrete stationary energy has negative
second derivative, about -.738. This branch is a saddle. It is not
an energy-minimizing vacuum. Known colored black holes and regular
solitons are the comparison targets, not discoveries of this packet.

## 3. Horizon first law as a boundary sensitivity

Moving the lower limit gives delta m at fixed coordinate H equal to
(1/2-m'(H)) delta H. The gauge boundary term vanishes there because
N(H)=0. Along a static branch the interior variation drops out. Hence

    dM_R/dH = S_H/2 [1-(1-w_H^2)^2/H^2] + 2 N_R w'_R dw_R/dH
            = kappa H + endpoint.

Here kappa=S_H N'_H/2. firstlaw.py varies H on the branch by ±.001.
At R=640 the mass derivative is .385264581, kappa H is .385265165,
and the endpoint correction is -5.60e-7. The residual is -2.38e-8.
For area 4 pi H^2 this gives kappa dArea/(8 pi) at infinity.
Using Hawking temperature kappa/(2 pi) would give the usual area law
in unit G. Temperature and microstate counting have not been derived.

## 4. A dimension obstruction with an explicit exception

Let d be the spatial dimension. Extend the static radial mass law by
C proportional to r^(d-2) and the usual magnetic quadratic terms
K proportional to r^(d-3) w'^2, V proportional to r^(d-5)(1-w^2)^2.
Write W(r)=integral_r^infinity K/C. With no central seed, finite energy,
and a dilation admissible at the boundaries, the exact solution for
the terminal mass under w(r) -> w(r/lambda) is

    M(lambda)=lambda^(d-4) integral (K+V) exp(-W/lambda^2) dr.

Stationarity requires the positive weighted average of
d-4+2W to vanish. For a nontrivial smooth profile with a kinetic region
this is impossible in d>=4. For d=3 it requires mean W=1/2.
soliton.py finds the regular one-node solution with no horizon,
b=.45371627 in w=1-b r^2+..., mass .82864696 and min N=.2423843.
At outer radius 320 the normalized dilation residual is 2.94e-8.
The dimensionless log-scale Hessian is -1.1221, so this solution is
unstable in the scaling direction, not a stable dimension selector.
The positive argument assumes the same radial reduction and standard
quadratic gauge action. Higher curvature, other gauge terms, different
boundaries or a horizon can evade it. The d=2 case is not excluded
by this inequality. Ordinary 2+1 Einstein gravity lacks local vacuum
graviton polarizations. Requiring both properties is an extra criterion.

## References and boundaries

- [Bizon, Colored black holes](https://doi.org/10.1103/PhysRevLett.64.2844)
- [Volkov and Gal'tsov, non-Abelian gravity review](https://arxiv.org/abs/hep-th/9810070)
- [Gravity and Yang-Mills hierarchies in higher dimensions](https://arxiv.org/abs/gr-qc/0601098)
- [Critical EYM collapse](https://arxiv.org/abs/gr-qc/9903081)

These sources contextualize established physics. The transfer algorithms,
sensitivity checks and frame calculations are given explicitly for replay.
