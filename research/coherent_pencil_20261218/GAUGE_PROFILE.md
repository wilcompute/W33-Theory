# Gauge localization test for the aligned wall

Follow-up to [Aligned walls](ALIGNED_WALLS.md). Field-dependent gauge kinetic terms are an established mechanism. See [Arai, Blaschke, Eto and Sakai](https://arxiv.org/abs/1801.02498). The specific test here uses the graph's existing quadratic map as the kinetic weight.

For an aligned wall in one extra dimension take an unbroken generator and a transverse gauge polarization. Add a common invariant gauge kinetic factor

    f(z) = 2 Σ_j |zᵀ C_j z|² + ε = sech⁴ x + ε.

This is a choice of action. The zero-gauge-field scalar background remains stationary. The transverse mode equation with no gauge mass and natural no-flux boundary conditions is

    −(f A′)′ = m² f A.

At ε=0 set ψ=√f A. The equivalent operator is

    −∂² + (√f)″/√f = −∂² + 4 − 6 sech² x.

This is exactly the scalar translation operator, since √f is proportional to the derivative of the kink. The spectrum has m²=0,3 and continuum starting at 4. The normalized zero mode A₀=√3/2 is constant in gauge coordinates and localized in canonical coordinates. Its canonical density is identical to the normalized wall tension density. Thus [the wall form factor](wall_gravity.py) applies also to the zero-mode kinetic density. The odd excited mode has zero linear overlap with any even matter density, including the centered sech² fermion density.

For bulk coupling g₅ and unit wall width, g₄²/g₅²=1/∫f=3/4. Constant A₀ gives the same overlap with every normalized matter density carrying the same charge, and (∫f A₀³)²=∫f A₀⁴, the expected non-Abelian zero-mode coupling relation. This checks overlaps only. The scalar equations can receive sources from nonzero gauge fields. The choice of a common kinetic normalization across simple factors is additional input.

## The bulk limit is singular

A positive constant ε, however small, makes ∫f infinite on the line. The second independent zero solution grows as ∫dx/f and cannot repair this. On [−R,R] the coupling ratio tends to 1/(4/3+2Rε) up to exponentially small tail corrections. The volume and ε→0 limits do not commute. Even at ε=0 the bulk kinetic coefficient tends to zero, making perturbative bulk control questionable. Establishing radiative protection or giving a controlled confining completion is essential.

[wall_gauge.py](wall_gauge.py) discretizes the weighted flux with harmonic interface weights and checks zero-mode normalization, eigenvalues and cubic/quartic overlaps on 16 boxes. Run it with Python, NumPy and SciPy. At R=48 and spacing 0.02 the first nonzero squared eigenvalue is 2.99890 at zero floor and 0.001187 at ε=0.001. The latter box modes are sensitive to the distant bulk. See [numerical data](wall_gauge.json). No physical mass scale or measured coupling follows from this dimensionless test.
