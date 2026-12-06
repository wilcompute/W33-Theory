# Local current stability and a nonflat avoided-crossing pump

This tests finite local transport at nonzero electric coupling. The full occupied-band Weyl transfer in b0a1a9f used externally prescribed links; the present six-state pump is not a full Weyl slab or an anomaly calculation.

## Cut-current response at fixed depth: bound independent of lattice volume

On a neutral physical sector, let the reference dynamics be a finite-range depth-N circuit of gates diagonal in link angles (the matter blocks need not commute). Let O be a gauge-invariant angle-diagonal observable of finite support, for example the matter current through a selected link at one update. The initial state has sharp plaquette flux, but can be coherently gauge-dressed and its matter arbitrary. Add electric rotations exp(-i e K_l) with K_l=-(T_l+T_l^dagger)/3, where T_l shifts the angle of link l by one in Z3; a scalar electric phase is irrelevant. Assume signed single-link flux signatures are all distinct and nonzero, as verified in the 40-site Singer slabs of f15426a. Gate support means the usual even-operator locality for fermionic gates.

Only electric rotations in the exact backwards light cone of O enter its Heisenberg evolution. Let M be their number and m_l their multiplicities by link. For a normalized state let F(e)=<O>_e. Then

```
F'(0) = 0
|F''(0)| <= (16/9) ||O|| sum_l m_l^2
|F(e)-F(0)| <= ||O|| [(8/9) e^2 sum_l m_l^2 + (4 M |e|/3)^3/6].
```

Proof: distinguish each rotation by its own real parameter and conjugate its generator by preceding reference gates. Such conjugation can attach angle-diagonal matter operators, but preserves each of its two signed plaquette-flux shifts. The first derivative has a single signed flux shift and vanishes in a sharp initial flux sector. Any mixed second derivative is an expectation of terms with two signed shifts, independent of whether they occur to the left or right of O. Distinct-link signatures cannot cancel because their negatives are included and distinct. Two insertions on the same link are allowed (the two opposite shifts cancel, including repeated derivatives at one location). Each ordered second derivative has operator-norm bound (4/3)^2 ||O|| by the norm of commutation with K_l. At general real e, each third derivative of the simultaneous-parameter circuit has norm at most (4M/3)^3 ||O||: expand by derivative location and use norm isometry of intervening unitary conjugations. Taylor's integral remainder gives the displayed inequality.

This controls a fixed-depth local current equally well in an arbitrarily large lattice, at fixed nonzero sufficiently small electric coupling; it does not rely on overlap of the global flat sector. A finite sum of local currents is bounded termwise. It is not uniform at long times, nor directly applicable to a fixed-coupling initial ground state whose preparation is unknown. In particular the inequality cannot establish an infrared pole or the long-time pumped chiral charge.

## Six-state pump with manifest continuity and an exact adiabatic lower bound

Use a gauge-fixed one-chord plaquette with angle q=0,+1,-1, magnetic cost Delta for q!=0, and one charged fermion transferring between left and right, with static compensating charge. Define the site Pauli Z=+1 on the left, -1 on the right. In the Gauss-reduced space,

```
H = delta Z + t sum_q |q><q| tensor [cos(2 pi q/3) X + sin(2 pi q/3) Y]
    + Delta (1-|0><0|) - (e/3)(T+T^dagger).
```

The current through the cut is i[H,Q_R], where Q_R=(1-Z)/2; only the Peierls hopping contributes and the continuity equation is exact. The first term is an applied bias; this is a finite nonequilibrium test, not energy- or flux-free spontaneous pumping.

At e=0 the gap above the ground state is min(2 sqrt(delta^2+t^2),Delta). The electric spectrum consists of -2e/3 and e/3, and thus the electric operator, modulo a scalar, has norm |e|/2. By the min-max principle the gap remains at least min(2|t|,Delta)-|e|. The instantaneous ground state cannot have exactly zero curvature amplitude when e is nonzero: on a vector supported solely at q=0, projection of H onto the other two flux sectors is a nonzero electric shift; no other Hamiltonian term can cancel it.

For a sweep from delta=-D to +D, the initial and final ground states each have at most t^2/(4D^2) wrong-side probability. To see this set G=Delta(1-|0><0|)-(e/3)(T+T^dagger). The ground energy is <= lambda_min(G)-D by a lower-site product trial, while the wrong-site diagonal has spectrum >=lambda_min(G)+D. The eigenvector equation then bounds the wrong-site component norm by |t|/(2D) because the off-diagonal Peierls block has norm |t|. The adiabatic limit consequently transfers at least 1-t^2/(2D^2) if the electric-shifted gap bound is positive.

Take t=.4, Delta=2, e=.3, D=3 and a cosine ramp. The rigorous gap lower bound is .5 and the rigorous adiabatic transfer bound is .991111. At duration 400, a time-step-halved RK4 replay gives local charge transfer +.991288157 and independently integrated cut current +.991288163, agreeing within 7e-9; reversing the sweep flips the transfer sign. The nonzero curvature occupation is .003389 to .005383 throughout that forward ramp. This verifies simultaneous charge transport and fluctuating relative magnetic curvature in a fixed nonzero-coupling finite model. Continuity and the spectral/adiabatic bounds are analytic; reported finite-time values are numerical. No many-body mirror removal, quantized four-dimensional anomaly, or volume-uniform adiabatic claim.

Replay: `node replay.js` (no external dependencies). The JS body was executed and the output is in results.json. The method uses the established adiabatic principle; for gap-dependent quantitative finite-time estimates see [Jansen, Ruskai and Seiler](https://arxiv.org/abs/quant-ph/0603175).

Exact reversal check: X acting on the matter sites composed with q -> -q on the gauge angle conjugates H(delta) to H(-delta) and Q_R to 1-Q_R. With the opposite endpoint ground state as the preparation, forward and sign-reversed bias sweeps therefore have exactly opposite charge transfer and identical curvature histories; the residual numerical asymmetry is integrator norm drift.

