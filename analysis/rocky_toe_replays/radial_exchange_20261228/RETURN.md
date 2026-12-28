# Reversible measurement and the signed-loop obstruction

## Two registers

memory.py counts return words of the ordinary square walk. register.py
uses four axes with positive integer rates (a,a,b,b), encoding weighted
edges as parallel ports. For B=4(a+b), let C_j be the total weight of
words of length j returning to the starting point. The finite occupation
Green function with a step cutoff is

    G_n(a,b) = sum_{j=0}^n C_j / B^(j+1).

The last factor 1/B is the mean holding time. Omitting it would erase
the scale. At even length 2k the exact numerator is

    binom(2k,k) sum_j binom(k,j)^2 binom(2j,j)
                        binom(2k-2j,k-j) a^(2j) b^(2k-2j).

This follows by interleaving two planar return words. At odd length
the count is zero. A cyclic program counter sequences reversible adds
into initially empty layers, count accumulation, a square add into an
output word, then reverse computation of the counts and layers.
All counts in the examples fit the stated words. The output advances
modulo a known denominator squared. Running the inverse recovers the
initial data. At depth six the program takes 21 compound operations;
these are array updates, not the 21 K7 pair events. It needs clean
storage, known local rates and an internal program. It supplies a
reversible finite computation, not a derivation of its program or
a permanent source of blank bits.

A squared Green counter gets the linearized volume right but at h=.3
with (a,b)=(exp(2h),1) it undercounts by about 5.6 percent for n=6.
A second register gives an exact alternative on paired rates:

    G_n(1/a,1/b) = G_n(b,a)/(1/(ab)) = ab G_n(a,b).
    mu = G_n(a,b)/G_n(1/a,1/b) = 1/(ab).

The proof uses only symmetry and homogeneity of degree -1. It works
with any finite cutoff and the massless infinite sum. No continuum
limit is necessary. To avoid division, if site i has outputs (g_i,h_i)
use a forward rate proportional to h_i g_j times a symmetric factor.
Then (g_i/h_i) rate_ij equals (g_j/h_j) rate_ji. reciprocal.py verifies
32 rational cases, the product rule and a finite-contrast curvature
test. The capacity is exact for a *frozen* local patch. An inhomogeneous
walker sampling neighbors need not return the same ratio.

For arbitrary axis rates in d dimensions the same ratio has homogeneity
-2. The desired volume has degree -d/2, so this unpowered rule can only
work under uniform rescaling in d=4. Permutation symmetry gives the
same first variation for all directions there. Four dimensions alone
are insufficient: (1,1,1,4) at n=0 gives 13/28 instead of 1/2.
Using a different power changes the dimension criterion. Neither this
count nor the independent three-spatial-dimensional virial test proves
a unique dimension for the universe.

## What matched exceptional matter cancels

Compare [the repo heat table](../../2026-12-10_toe_supertrace_defect_flux/README.md),
[the light-pair calculation](../../PASS13112_ROUND.md), and
[the lattice barrier](../exchange_return_gravity_20261228/LOOPS.md).
For a common massless principal lattice operator with identical dispersion
per component, the orbital determinant cancels pointwise if Str 1=0.
This is stronger than just killing the uniform shear cost. It also kills
both desired orbital gradients. Supersymmetric flat matching does not
by itself create an Einstein term.

Treat spin couplings via the continuum Laplace-type endomorphism E on
the scalar lattice regulator. Include the vector ghosts. In the convention
-D^2+E the signed coefficients (Str 1, Str E/R) are (1,xi) per real
scalar, (-2,-1/2) per Weyl fermion and (2,1) per gauge vector.
For C chiral and V vector multiplet components, Str 1=0 and

    a1/R = -Str E/R = (C-V)/2 - 2 xi C.

| Spectrum assumption | C | V | minimal a1/R |
|---|---:|---:|---:|
| Three 27s and E6 adjoint | 81 | 78 | 1.5 |
| Three full 56s and E7 adjoint, control only | 168 | 133 | 17.5 |
| Light left-right scenario | 89 | 15 | 37 |

The last row counts three (16+10+1) sets plus two doublet pairs and
SU(3) x SU(2) x SU(2) x U(1). It assumes the surviving gauge group,
multiplet completion and degeneracy. The surface calculation does not
supply a complete spectrum including massive towers, thresholds, ghosts
and curvature couplings. No claim of an actual UV cancellation is made.
At xi=1/6 the first two signs change. In particular no bare coefficient
is a spectrum-independent prediction.

## An exact contact test beyond signed counting

Let Z(t)=[exp(-2t) I0(2t)]^4 and m(t) be the one-axis heat expectation
of 2-2 cos k. The frozen volume response of the diagonal kernel under
rates (exp(2h),exp(2h),1,1) is -2 beta h with beta=2tm.
Contracting a local continuum curvature insertion with the diagonal
propagator gives a relative volume factor 4 beta-3, by integrating
(1-2 beta h)(4h''-6h'^2) by parts. The shear response has factor -1.
This comparison keeps two derivatives only. For squared mass z define
I(z)=integral Z(t) exp(-zt) dt. Since Z'=-4mZ,

    integral (4 beta-3) Z exp(-zt) dt = -I(z)+2 z I'(z).

At zero mass the volume factor has the wrong sign for Einstein matching.
A positive mass pushes the ratio below -1. supertrace.py verifies this
by independent quadratures. Thus even if the principal multiplet cancels,
the illustrative contact model retains a problem. This test assumes
link connections preserving the frozen flat spectrum and no additional
two-derivative lattice spin terms. It is not a full lattice chiral
fermion, supergravity or gauge-field simulation.

A proposed remedy is to normalize the local curvature vertex by the
inverse reciprocal Green function, rescaled to unity in the flat
background. Then the frozen massless contact weight is exactly G/G_dual
in the paired family, and the sign is restored. This is the
volume_normalized column in supertrace.json. It changes the vertex
itself. The reciprocal identity alone does not force nature to do this.
The earlier positive-shell inequality still holds for its original rule.

Background: [Visser on induced gravity](https://arxiv.org/abs/gr-qc/0204062)
and [heat-kernel conventions](https://arxiv.org/abs/hep-th/0306138).
