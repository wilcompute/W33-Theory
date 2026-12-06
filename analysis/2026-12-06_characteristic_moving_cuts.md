# Exact moving cuts and causal brackets on a characteristic scalar lattice

The preceding moving-embedding control kept every Fourier mode but gave a spacelike bracket near the cutoff light front. Here the field lives on a local spacetime graph. I compare an isolated characteristic checkerboard with the full square regulator, vary the order of elementary slice moves, and test the field Poisson bracket separately from the causal support of the update equation. [Moving Fourier slices](2026-12-06_fcc_mixed_bracket_moving_scalar.md) · [Earlier characteristic transfer](toe_20261203_three_alternative_probes.py)

The incoming Wilson cylinder computes physical charge transport across a spatial link in a finite reciprocal matter–gauge model. Its current continuity test is complementary to the conserved symplectic flux across the temporal cuts here. Extending the moving cuts to that model would require including both the gauge data and the matter–gauge couplings while preserving Gauss's law. [Parallel dynamical Wilson cylinder](rocky_toe_replays/dynamical_links_checked_gates_and_weak_comb/slab/README.md)

## A local characteristic evolution can still have a nonlocal Poisson bracket

Let an elementary diamond carry a past value \(O\), side values \(L,R\) and future value \(F\), with \(F+O=r(L+R)\). A spacelike staircase can replace \(O\) by \(F\) while retaining its neighbors. For a symplectic current consisting of constant directional coefficients on the two edge slopes, invariance under that move fixes the two coefficients to opposite signs, up to one overall factor. In units where the magnitudes are one, the old edge contribution is \(dO\wedge(dL+dR)\) and the new one is \(-dF\wedge(dL+dR)\). They agree exactly by the diamond equation.

On a periodic alternating staircase with \(2L\) vertices, the matrix of this symplectic form has even–odd block \(I+P\) with \(P\) the cyclic shift on \(L\) entries. If \(L\) is even it has two full-form null modes. If \(L\) is odd, the block inverse is \((I+P)^{-1}=\tfrac12\sum_{j=0}^{L-1}(-P)^j\). Thus two field samples separated by spacelike distances on this cut can have a bracket of magnitude \(1/2\) in the chosen normalization, even at the largest allowed distance between opposite parities. This persists with increasing odd \(L\). The replay checks five periodic sizes and preserves the local form across a corner in each. The obstruction concerns this single-checkerboard field and its directional-edge symplectic current.

## Keeping the square lattice restores causal brackets and moving-cut composition

Use a scalar at every vertex of a square spacetime lattice with time step and spatial spacing equal in units where the limiting cone speed is one. For \(0<r<1\) the free equation is

\[
\phi_{t+1,x}+\phi_{t-1,x}=r(\phi_{t,x-1}+\phi_{t,x+1}).
\]

The equation restricts to the diamond recurrence on either spacetime parity. The variational symplectic flux of the square action pairs the two parities. Orient each crossing from the past side to the future side of a cut. Its contribution is \(c_{ab}\,d\phi_a\wedge d\phi_b\), with temporal \(c_{ab}=1\) and spatial \(c_{ab}=-r\). The divergence of this current vanishes on solutions of the linearized equation because \(d\phi_a\wedge d(\mathrm{EOM}_a)=0\). On a horizontal cut this is the local canonical pairing \(\sum_x d\phi_{t,x}\wedge d\phi_{t+1,x}\). The elementary time move and any legal finite sequence of moves preserve it. Each one-parity sector is Lagrangian under this square form, so discarding a checkerboard would discard the canonical partners. The square regulator has one canonical pair per spatial site. [Discrete multisymplectic variational integrators](https://arxiv.org/abs/math/9807080)

A moving cut is specified by integers \(t_x\) with adjacent differences at most one. Store two field values at each site, on \(t_x\) and \(t_x+1\). A site's cut may advance whenever its two neighbors have reached at least \(t_x\); the data for the update at \(t_x+2\) are then present. Invertibility follows by solving the update for the former earliest value. The tilted cut crosses some spatial links as well as all the temporal ones. Including their current terms gives the symplectic form on that cut, and the exact recurrence gives the same endpoint data for any legal schedule.

For a field bracket with an earlier event, the equal-time bracket vanishes and the one-step bracket is diagonal in space. Each subsequent update extends support by at most one spatial link. Therefore the field Poisson bracket vanishes when \(d(x,y)\ge |t-u|\) in lattice steps. This is a bracket result and does not rely solely on support of a prescribed source update. On the 12-site ring two different 18-move cut schedules give identical rational answers and preserve symplectic rank 24. For both tested couplings the replay verifies 2,394 zero brackets on or outside the light front and 672 nonzero interior brackets. The free Fourier dispersion is \(\cos\omega=r\cos k\). The exact conserved quadratic form on two consecutive layers has eigenvalues \(1\pm r\cos k\), so it is positive with a gap in its quadratic coefficients of at least \(1-r\). This energy bound establishes free stability for \(0<r<1\).

## The locality check survives a local interaction

Add the onsite term \(g\phi_{t,x}^3\) to the left-hand side of the equation. The contribution of its derivative to the variational flux divergence is zero because \(d\phi_x\wedge\phi_x^2d\phi_x=0\). Local advance remains reversible and the linearization about a trajectory retains the same causal stencil. For the supplied \(r=.6,\ g=.12\) state, the replay compares independent legal schedules through the same tilted cut. The tangent symplectic defect is \(1.12\times10^{-16}\), and the largest tested bracket on or outside the cone is \(1.74\times10^{-16}\). This is a finite-trajectory test. It does not bound nonlinear long-time energy drift.

There is also a full-layer quantum update. Write \(\pi_t=\phi_t-\phi_{t-1}\) and use the local potential

\[
V(\phi)=\sum_x\big[\tfrac r2(\phi_{x+1}-\phi_x)^2
+(1-r)\phi_x^2+\tfrac g4\phi_x^4\big].
\]

The unitary \(U=\exp[-i\sum_x\pi_x^2/(2\hbar)]\exp[-iV(\phi)/\hbar]\) gives the kick–drift evolution with the same field recurrence in dimensionless step units. The potential terms commute at each step. The field commutators retain the same support bound even with the cubic term, since a field commuting with an operator also commutes with its powers. This establishes a local quantum evolution on horizontal layers, with the moving-cut symplectic check supplied by the variational calculation above. The graph and time step remain supplied. Equivalence of legal cuts of this fixed graph does not establish a dynamical metric, a continuous boost symmetry, or the nonlinear Einstein constraints.

[Replay](toe_20261206_characteristic_moving_cuts.py) · [Certificate](../data/toe_20261206_characteristic_moving_cuts.json)
