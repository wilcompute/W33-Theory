# Conserved expanding recoil with genuine energy exchange

Take Einstein gravity, a canonical massless scalar χ, and nonrelativistic point-particle matter with worldline mass m(χ)=m₀ exp(βχ/M), where M is the reduced Planck mass. The matter action is the local coupling −Σ∫m(χ) ds. The separate stress divergences are opposite: ∇_μ T_m^(μν)=−(β/M)ρ ∇^νχ for pressureless matter, and ∇_μ T_χ^(μν)=+(β/M)ρ ∇^νχ by the scalar equation. The total stress is exactly conserved. On FLRW this gives

    ρ_dot+3Hρ=(β/M)ρ χ_dot,
    χ_ddot+3Hχ_dot=−βρ/M.

Neither χ(t) nor the energy-transfer function is imposed externally. The particular exponential coupling still is an action input, not a W33 derivation. Compare the original [coupled-quintessence calculation](https://arxiv.org/abs/astro-ph/9908023) with its own coupling convention.

For N=ln a, the exact flat scaling background has χ'/M=−2β, Ω_m=1−2β²/3, H'/H=−3/2−β² and requires β²<3/2 for a nonzero positive matter fraction. In the leading subhorizon, quasi-static approximation for perturbations let δ be particle-number contrast. The scalar correction to mass density is higher order in H²/p² at fixed β, with physical p=k/a. Then the Euler equation contains mass drag H+(β/M)χ_dot and acceleration by Φ+βδχ/M, and number continuity gives i p·v=−Hδ'. The scalar constraint δχ≈−βρδ/(M p²) adds an attractive force 2β² times Newtonian gravity. Together these yield

    δ''+(1/2−3β²)δ'−(3/2)(1−2β²/3)(1+2β²)δ=0.

The two N-exponents are 1+2β² and −3/2+β². The retarded impulse response in N is the difference of the two exponentials divided by the exponent separation, with a unit derivative jump. This is not a physical-time stationary pole. For the growing mode a²ρδ is exactly constant at this order, so the metric potential is nonzero and constant and the tidal response at finite p is physical. The matter perturbation itself carries net momentum. The exchange does not eliminate the extra scalar: its relativistic principal cone is null, just like the metric tensor cone, and its quasistatic residue is nonzero. No native FCC stress closure follows. Equal speeds at high frequency still do not imply universal tensor coupling.

Reproduce with `python exchanging_flrw.py`: 153 rational β fixtures check the background and exact quadratic roots; independent adaptive Runge–Kutta integration (SciPy solve_ivp) at β=.5 checks the driven reduced response. At this benchmark Ω_m=5/6, energy exchange is Q_m/(Hρ)=−.5, and the two exponents are 3/2 and −5/4.
