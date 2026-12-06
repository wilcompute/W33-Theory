# Continuous twist bonus

The modular check covers the 324 physical labels exactly. With round-to-nearest IEEE arithmetic (no unsafe optimization) the same replay yields a positivity certificate for arbitrary real transverse twists.

By the square symmetries the winding polynomial in u = cos θ_x, v = cos θ_y is

    c00 + 2 sum_(j=1..3) a_j[T_j(u)+T_j(v)]
        + 4d u v + 4e[T2(u)v+u T2(v)],

where T_j are Chebyshev polynomials, a_j is the coefficient at (j,0), d at (1,1), and e at (2,1). The support in the replay is exhaustive. Since |T'_j|≤j² on [-1,1], each derivative is at least 2a1−8a2−18a3−4d−20e. The replay puts this bound above .08688, so the polynomial has its unique minimum in (u,v) at (-1,-1). Its value there is above .08080.

Those two inequalities are insensitive to floating point rounding: every numerical DP operation is on positive values, with ≤18 summands and one division per layer, and at most 511 weighted-orbit terms accumulated per winding. The bound can use an overestimate of 10,000 rounding factors along every expanded summand; cuts and orbit multiplicities are exact integers. No underflow or overflow occurs: every individual rational ordering weight is at least 72^(-17) and no more than one, with at most 18! orders per matching. Positive-sum monotonicity bounds the relative forward error by max((1+2^-53)^10000−1, 1−(1−2^-53)^10000) < 1.2e-12 for arithmetic at least as precise as binary64. Even adding final display rounding does not consume the lower-bound margins. In midpoint values the derivative lower bound is 0.08688783728689596 and the minimum is 0.080806373481267587. The algebraic nonzero checks on physical labels do not need these floating point assumptions.
