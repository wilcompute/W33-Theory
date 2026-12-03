# Two exchanging species: exact total conservation does not imply universal fall

Take Einstein gravity, a canonical massless scalar χ, and two species of massive particles, with local worldline actions −∫m_i(χ)ds and m_i(χ)=m_{i0} exp(β_iχ/M), M the reduced Planck mass. Pressureless species obey ∇T_i=−β_iρ_i∇χ/M; the scalar stress has the opposite sum. This is exact covariant total conservation. At the same event and velocity the two force laws differ by −(β_1−β_2) times the gradient of χ projected orthogonal to their four-velocity, divided by M. Equal acceleration therefore needs equal scalar charges per inertial mass, a vanishing projected gradient, or another mechanism such as screening. Total conservation is insufficient. Compare [Baldi's two-species coupled dark-sector example](https://doi.org/10.1103/PhysRevD.90.083508).

## A metric-dark disturbance that is not force-dark

At equal densities and β₊=−β₋=β, a constant χ is an exact expanding FLRW background, with no background net scalar source. For the linear relative disturbance, equal and opposite density and momentum perturbations cancel in total, as do the induced mass-density shifts. The scalar's stress is quadratic about constant χ, so it does not contribute a linear metric source. Yet χ is dynamically sourced by the charge contrast, and the relative force is nonzero for k≠0. This metric-dark result does not require the quasistatic approximation. The following simple growth exponents do use the leading subhorizon limit: let D=(δ₊+δ₋)/2 and R=(δ₊−δ₋)/2, δ_i the number contrasts. With derivatives in N=ln a,

    D'' + D'/2 − 3D/2 = 0,
    R'' + R'/2 − 3β²R = 0.

For β=1/2, positive R exponent is (−1+√13)/4≈.651388. The leading differential acceleration is twice the force per species, with magnitude 2β²ρ|R|/(M²p), p=k/a. It equals 4β² times the Newtonian acceleration that a *common* contrast R would cause, not that of the actual metric-dark mode. Opposite couplings hide a linear metric source, not a physical relative force.

## Nonzero energy exchange in an evolving finite-density background

Define x=χ'/M, f=ρ₁/(ρ₁+ρ₂) and E=H'/H=−3/2−x²/4. Then

    x'=(-3−E)x−3(1−x²/6)[β₁ f+β₂(1−f)],
    f'=(β₁−β₂)x f(1−f).

These follow from the canonical scalar equation and individual energy exchange, not an imposed composition. At β=(.5,−.25), x(0)=−1 and f(0)=.9, after one e-fold the two normalized matter transfer rates β_i x are −.4199933 and +.2099966. The second species fraction has grown to .180995. A nonzero constant matter ratio at rolling χ cannot give a common attractor for unequal couplings because its logarithmic derivative is exactly (β₁−β₂)x.

An independent spectator check on the earlier rolling single-species scaling solution gives b=δ_b/δ_d in the growing forced mode,

    b=(3/2−β²)(1+2ββ_b) / [(1+2β²)(3/2+β²−2ββ_b)].

At dominant β=.5 the leading subhorizon b is 10/21 for a neutral spectator, 5/27 for opposite coupling and 1 for the same coupling. These are a controlled nonuniversal comparator, not measured cosmology or W33-derived matter couplings.

Replay with `python two_species_exchange.py` (SciPy).
