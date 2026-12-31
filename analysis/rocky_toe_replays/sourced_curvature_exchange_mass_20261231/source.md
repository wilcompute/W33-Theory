# Interacting null evolution: signed-triangle instability, exact positive local energy, and a canonical endpoint-force obstruction

The previous pass found that an affine spacetime-triangle scalar with positive barycentric mass quadrature cannot be made stable on the null-sliced rectangular mesh in the fine-spacing massive regime. A specific signed midpoint mass rule gave a strictly causal free field recurrence, an exact symplectic boundary map, and a positive quadratic invariant. This pass asks whether that rule survives a genuinely nonlinear potential. It does not. We then compare an actually interacting, exactly energy-conserving local null evolution and isolate the precise obstruction to keeping the standard canonical gluing structure.

The constructive energy-preserving scheme is established mathematics: [Comech and Komech, well-posedness, energy and charge conservation for nonlinear wave equations in discrete space-time](https://arxiv.org/abs/1008.3032) analyzes the Strauss–Vazquez discretization and positive discrete energy at the CFL bound. [Discrete gradient methods have an energy conservation law](https://arxiv.org/abs/1302.4513) gives broader local energy-conservation principles. [Discrete gradient versus symplectic schemes](https://arxiv.org/abs/0810.1378) discusses the general tradeoff. Repo search for Strauss/Vazquez/discrete-gradient returned no matches. The contributions here are the exact failure of the prior signed triangle action for quartic self-interaction, explicit local positive density and its current improvement in the project normalization, the calibrated momentum balance failure and the endpoint-force uniqueness obstruction to simultaneous canonical symplecticity and exact energy. Neither the known energy-conserving wave scheme nor general discrete-gradient methodology is claimed new.

## 1. The previous signed triangle rule fails nonlinearly

Use the fixed flat spatial ring and null time step h=a, with q_n its field on time slice n. Supply V(q)=m²q²/2+g q⁴/4, g>0. The earlier signed mass rule moved weight two to the spacelike edge midpoint of each triangle and removed weight one from each spacelike endpoint, leaving the total rule affine-exact. Applying the same barycentric weights to this full potential gives the exact one-slab action

    L_d(x,y) = ||y−x||²/2 − (a/2)[W(x)+W(y)],
    W(q) = Σ_j (q_(j+1)−q_j)²/(2a)
          + a Σ_j [2V((q_j+q_(j+1))/2)−V(q_j)].

For clarity the first coefficient is a/(2h)=1/2 at h=a. The spatial and potential terms in W are energies, and the slab weights are h/2=a/2. This is the same signed quadrature as the previous free pass, now evaluated on the nonlinear nodal data, not an arbitrary instability test. The canonical variation gives

    q_(n+1)=2q_n−q_(n−1)−a grad W(q_n).

It is local in space and symplectic by the fixed-slice action, with the same finite Lorentz transformation identity of the underlying signed spacetime-cell quadrature. But W is not positive: for an even ring and staggered field q_j=(−1)^j Q,

    W/L = 2Q²/a − a V(Q) = (2/a−a m²/2)Q²−a gQ⁴/4,

unbounded below. The staggered subspace is exactly invariant for the even potential V. Its amplitudes obey

    Q_(n+1)+Q_(n−1)=−2Q_n+a² V'(Q_n)
                  =(a²m²−2)Q_n+a² gQ_n³.

Choose Q_(−1)=Q_0>0 sufficiently large that a² g Q_0²+a²m²>5. Inductively if Q_n>=Q_(n−1)>0 then Q_(n+1)>2 Q_n; its cubic amplification eventually dominates arbitrarily strongly. Thus there are unbounded trajectories in the exact interacting symplectic map. No continuous coercive conserved energy can exist globally for this map, since its compact sublevel sets would bound every trajectory. This is not just failure to identify an energy invariant, and does not depend on rounding or quantum approximations.

The root cause is precise: the signed triangle rule's negative mass weights can be stabilized by the quadratic spring at small free cutoff mass, but that same fixed spring cannot bound the negative quartic generated for staggered fields. In one test L=8,a=.5,g=.5,m=.5, Q_0=11.22497; after four ticks the amplitude is 3.29533e46 and W is −5.89612e185. Six other-size/amplitude trajectory controls confirm the exact staggered reduction. Small-amplitude local stability can still exist, but this action does not supply globally positive stable nonlinear microscopic dynamics.

## 2. A genuine causal interacting alternative with pointwise implicit solve

Instead use the two-endpoint divided difference

    G(z,x) = [V(z)−V(x)]/(z−x),   G(x,x)=V'(x),
           = ∫_0^1 V'(x+t(z−x)) dt.

For quartic,

    G(z,x)=m²(z+x)/2+g(z³+z²x+zx²+x³)/4.

On the null lattice the Strauss–Vazquez-type evolution is

    z_j+x_j−y_(j−1)−y_(j+1)+a² G(z_j,x_j)=0,

where x=q_(n−1), y=q_n, z=q_(n+1). This is implicit only in **the single future variable z_j**, not an elliptic inverse across a whole slice. For convex V, G_z=∫_0^1 t V''(x+t(z−x)) dt≥0. The derivative of the left side with respect to z is ≥1, hence the map of z is strictly increasing and onto R (its slope lower bound guarantees divergent limits). Therefore the equation has a unique real solution, with the same property in x by time reversal. The resulting history update is globally defined, reversible and uses only interior/null neighbors. If the supplied V'(0)=0, zero data outside the causal cone remain exactly zero by induction; there is no nonlocal inverse. This is actual nonlinear local evolution with strict field-history causality at h=a, not a formal perturbative correction.

It is not the signed triangle action from section 1, and need not be a canonical map. That distinction is evaluated below.

## 3. Exact conserved half-step energy and manifest positive local density

Let Dq_j=(q_(j+1)−q_j)/a. Multiplying the update in second-order form by (z−x)/2 and summing by parts gives the exact conserved discrete energy

    E(y,z)= a Σ_j [ (z_j−y_j)²/(2a²)
                   + (D_j z)(D_j y)/2
                   + (V(z_j)+V(y_j))/2 ].

Indeed kinetic difference telescopes, the spatial term is the difference of the cross-gradient energy, and G(z_j,x_j)(z_j−x_j)=V(z_j)−V(x_j) exactly. This familiar conserved quantity is particularly useful at the null ratio. Put d=z−y, b=(z+y)/2. Since D z D y=(D b)²−(D d)²/4,

    E=a Σ_j [(d_j+d_(j+1))²/(8a²)+(D_j b)²/2
              +(V(z_j)+V(y_j))/2].

The second expression follows by summing squares around the ring. Every displayed term is nonnegative when V≥0. If V(q)→infinity as |q|→infinity (including the pure positive quartic), E is coercive in both slices on a finite ring. Consequently this actual nonlinear update has bounded trajectories for all finite initial data, in sharp contrast to the signed midpoint action. On an infinite lattice finite E controls the corresponding sum of local positive contributions and pointwise field magnitudes. It does not give a uniform continuum bound on every centered time derivative: the kinetic edge-average factor vanishes at the Nyquist pattern, and the potential then supplies field-amplitude control.

### Local energy Ward, including a positive energy density

A symmetric local split of the conserved energy is

    e_j(y,z)=a[(z_j−y_j)²/(2a²)
        + ((D_j z)(D_j y)+(D_(j−1) z)(D_(j−1) y))/4
        +(V(z_j)+V(y_j))/2].

With delta=z−x the exact bond energy current at time n is

    J_j^n=−D_j y (delta_j+delta_(j+1))/(4a),

and the pointwise update multiplied by delta_j/2 gives

    e_j(y,z)−e_j(x,y)+a(J_j^n−J_(j−1)^n)=0.

This is a local continuity law even for interacting quartic fields, not just a global conserved number. Moreover we can choose the manifestly positive density

    e_j^+=(a/16a²)[(d_j+d_(j+1))²+(d_(j−1)+d_j)²]
          +a[(D_j b)²+(D_(j−1)b)²]/4
          +a[V(z_j)+V(y_j)]/2.

It has the same integrated energy, and its difference from e is exactly F_j−F_(j−1), where

    F_j=(d_(j+1)²−d_j²)/(8a).

Hence the positive local density obeys the exact Ward identity using

    J_j^{+,n}=J_j^n−[F_j(y,z)−F_j(x,y)]/a.

All these currents and densities have bounded stencil width independent of volume. This is a constructive local energy improvement (not a repair of the prior relativistic material stress symmetry, which has its separate invariant-average no-go). It guarantees positive assigned energy at every node for this scalar update. The continuum field stress would still need a momentum current consistent with this local energy transport.

## 4. Exact limits: the calibrated sine momentum is not conserved, and standard canonical gluing fails

The prior calibrated free momentum in slice-history variables is

    P(x,y)=−Σ_j y_j D_c x_j,
    D_c=(T−T^(-1))/(2a).

Since D_c is skew and commutes with the symmetric nearest-neighbor shift sum, the update gives exactly

    P(y,z)−P(x,y)=a² Σ_j G(z_j,x_j) D_c y_j.

For g=0 the right side vanishes because G is proportional to z+x, which itself is a constant times the symmetric shift sum of y. For nonlinear G there is no such cancellation. Numerical controls show momentum excursions as large as 1.01197 in the supplied normalization. Thus the new energy method does not repair the physical reciprocal gravity source merely by having a positive local energy Ward.

There is an equally precise symplectic limitation. On a spatially homogeneous field, write the history map (x,y)→(y,z) with z+x−2y+a² G(z,x)=0. Differentiating implicitly gives

    det D(update) = −∂z/∂x
                  =(1+a² G_x)/(1+a² G_z).

Here the history form dx wedge dy is the constant two-form associated with the standard centered fixed-slice kinetic action, up to its overall canonical coefficient. For the quartic divided difference,

    G_z−G_x=g(z²−x²)/2.

Unless g=0 or on exceptional histories with z²=x², the determinant differs from one. This is already an obstruction on the invariant homogeneous subspace to the standard canonical symplectic structure. It is not a claim that no alternative noncanonical invariant measure, enlarged phase space or exotic variational multiplier can exist.

### Family-level tradeoff, not an accident of the chosen quartic

Consider all local endpoint-force laws of the same null-sliced form z+x−neighbors+a² F(x,z)=0 that are defined for arbitrary histories. Suppose this law is required to preserve the displayed *physical half-step energy E* exactly on all histories. On homogeneous histories the conservation equation is

    [V(z)−V(x)]−F(x,z)(z−x)=0.

Every pair x,z is realized by selecting y=(x+z+a²F(x,z))/2, so the energy requirement forces the divided difference F=G for all endpoints (with the coincident limit). Standard history symplecticity, by the determinant calculation, requires F_x=F_z everywhere; this means F depends only x+z. But for x=b−d,z=b+d,
 
    G(b+d,b−d)=V'(b)+d² V'''(b)/6+O(d⁴).

For smooth V the condition that G depend only on the midpoint implies V'''(b)=0 everywhere. Conversely a quadratic V has affine divided difference and satisfies standard history area preservation. Hence **within this endpoint force family, no genuinely nonlinear smooth onsite potential can simultaneously preserve the specified positive half-step energy and the constant centered-history symplectic form for all histories**. The result is not a general obstruction to energy/symplectic integrators with other invariants, variable time, additional variables, nonconstant symplectic forms, or other force dependencies.

The raw residual also fails the unweighted time-local discrete Helmholtz condition: an exact Euler–Lagrange residual is a variational gradient, whose neighboring mixed derivatives in independent history variables must be equal. Here

    partial E_n / partial q_(n+1) = 1+a²G_z(q_(n+1),q_(n−1)),
    partial E_(n+1) / partial q_n = 1+a²G_x(q_(n+2),q_n),

which are unequal for generic quartic histories. This rules out the raw residual itself being a nearest-time variational derivative, not all possible equation multipliers or equivalent extended actions. The 120 Helmholtz comparisons include exact quadratic equality and nonlinear counterexamples; direct finite-difference Jacobian determinants range .586670 to 1.741484 in the quartic controls, residual against the formula ≤4.22e−10.

## 5. What this says about finite interacting spacetime evolution

The signed affine-triangle action supplied the desired free gluing properties and Lorentz-cell variation. Its actual quartic extension has an exactly invariant unstable high-momentum channel with unbounded trajectories. A distinct known discrete-gradient evolution supplies **global nonlinear stability, exact positive local energy and causality** on the fixed null lattice. The tradeoff is the loss of the standard canonical map and of the previously calibrated sine-momentum conservation. These are precise operational statements: they do not conflate a conserved positive energy with unitarity, a symmetric stress, or a gravitational constraint algebra.

One route remains to derive a genuinely interacting spacetime action with a different null-cell structure or an extended metric/clock phase space, preserving both the necessary local spacetime conservation identities and a viable canonical/quantum law. Simply demanding energy conservation from this scalar implicit endpoint rule cannot accomplish that. A nonlinear theory needs more than the free signed quadrature, and the energy bound alone cannot certify a reciprocal physical source.

## 6. Replay

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python source.py. The JSON records 18 interacting or linear trajectories of 100 null updates (maximum total E drift 3.27e−13, max pointwise solve residual 2.00e−14), 1,800 local Ward checks (standard energy density ≤1.07e−13, positive improved density ≤1.15e−13, momentum balance ≤5.59e−14), six strict field causality runs, six signed-quartic unstable trajectories, 101 history Jacobian checks, and 120 Helmholtz comparisons. The exact identities follow algebraically; the finite trajectories are controls on the implemented independent models. No actual interacting quantum theory, material metric backreaction, full repository CI, or experimental gravity result is claimed.
