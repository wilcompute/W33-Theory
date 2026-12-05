# A necessary simultaneous-limit criterion in the full cubic regulator

The two-link crossover in README.md is reduced, but a separate stiffness inequality works in the **full** regulator of [the preceding cubic flux pass](https://github.com/wilcompute/W33-Theory/blob/970a3ea116fd0b1715fe4c8258bdb5e00d99fbb0/analysis/rocky_toe_replays/lapse_flux_and_reversible_exchange/flux/README.md). Use side L≥3, K>6 clock states, δ=2π/K, η=δ/g, quadratic magnetic potential, and the same strict plaquette admissibility/Dirichlet shift. In the zero magnetic sector the unit electric gap satisfies

    Δ_e/(g²/(2L)) ≤ sinc²(δ/(2L²)) √[8/(8+η⁴)].

In particular, η→0 is **necessary** for approaching the continuum-clock electric susceptibility, uniformly with respect to the spatial side in this inequality. There is no equality claim, lower bound, or sufficient condition on the simultaneous scaling.

## Harmonic test state

Let F be the lifted curl of the clock field, with m=0. Use the real Moore–Penrose inverse of the usual cubical curl C to obtain the real coexact potential a=C⁺F. It is orthogonal to gradients and harmonic forms. Then A−a modulo 2π is flat. Let U_i(A) be its Wilson phase for any one winding line in direction i. Flatness makes it independent of the representative line. It is gauge-invariant and has electric character one under the axis-i flat cut shift, zero in perpendicular directions.

For an admitted link shift A→A+δu with unit oriented edge vector u, the lifted change is exactly δCu. The change in A−a as a compact connection is thus δ(I−C⁺C)u, the sum of a gradient and a harmonic form. Its circulation in direction i equals δ/L² if u is parallel to i, otherwise zero. Thus multiplication by U_i inserts a uniform phase δ/L² on each admitted kinetic hop of direction i exactly, without any smooth or weak field approximation. Its use in the Rayleigh quotient is a variational test, not a claim that curved sectors or transport dynamics are solved by this multiplier.

Choose a nonnegative, translation- and cubic-symmetry invariant ground state ψ_0 in m=0; a nonnegative ground state exists by the negative real off-diagonal signs, and symmetrizing it over the finite symmetries (including flat cuts and gauges) gives a nonzero positive-overlap vector with the same energy and in electric sector zero. Let c=⟨ψ_0,T_l^P ψ_0⟩≥0 for a projected one-link shift. Positivity and symmetry make c common to all links and real. The phase multiplier does not change the potential or the kinetic diagonal and only changes hopping on L³ links pointing in direction i. Therefore

    Δ_e ≤ (g²/δ²) L³[1−cos(δ/L²)]c
        = [g²/(2L)] sinc²(δ/(2L²)) c.

## A volume-uniform uncertainty bound on c

A neutral trial state uniform over the flat m=0 configurations has zero magnetic energy and zero off-diagonal one-link expectation because a single-link shift is not flat. Its energy is 3L³/η². The projected kinetic operator is positive: it is a sum of Dirichlet compressions of positive clock Laplacians. Consequently the ground energy bounds the magnetic expectation, giving for any plaquette p

    Var(R_p) ≤ ⟨R_p²⟩ ≤ 2/η⁴,              R_p = F_p/δ.

Here cubic and translation symmetry make plaquette second moments equal; using Var≤second moment does not need zero mean. For adjacent link and plaquette, exact finite-clock admissibility gives [R_p,T_l^P]=±T_l^P, including when the shift annihilates a boundary configuration. An admitted shift cannot wrap the lifted plaquette branch. Taking its expectation, centering both operators, and applying Cauchy–Schwarz to the two terms gives

    c ≤ 2√Var(R_p) √(1−c²),

since both T_l^P and its adjoint have operator norm ≤1. This gives c²≤8/(8+η⁴) and the inequality in the heading. The bound retains the regulator's actual Gauss and electric labels; it was not inferred from the two-link surrogate.

For instance η=1 puts the limiting normalized electric susceptibility at most 0.942809, despite the possibility of a good composite-product fit in a different control. Along any sequence with η bounded away from zero, the full cubic labelled electric response cannot approach one. The estimate uses only quadratic magnetic energy, admitted shift locality, and the stated symmetry; it does not exclude a different regulator, normalization, or a direct photon/strong-field limit on its own.

A replay numerically checks the Hodge phase identity on sampled admissible L=3,4,K=9,18,36 configurations, all global electric cut shifts, and discrete gauge transformations. These checks are not needed for the analytic inequality. Run `OPENBLAS_NUM_THREADS=1 python full_bound.py`; results in full_bound.json.
