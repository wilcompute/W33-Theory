# A recurrent relational collision clock with exact bounded error, reversible local records and an energy-rate theorem

The prior reciprocal two-body update conserves total momentum but cannot generate a second encounter between separated free worldlines in uncompactified Minkowski space. Here finite spatial topology supplies actual recurrent eligible collisions, without a programmed sequence of interactions. The resulting count has a surprisingly useful exact bounded-error relation to the compactification's relational time. Its rate is bounded by conserved energy but is not uniquely determined by that energy.

## 1. Physical recurrence from spatial topology

Take flat 1+1-dimensional spacetime quotiented by a spacelike displacement L a, with a²=-1 and L>0 in signature (+-). The unique future unit timelike vector u orthogonal to a defines a physical compactification frame; coordinate τ=u·x is single-valued on this cylinder. Lorentz transformations of the entire identification data transform this frame covariantly. A fixed cylinder does not have the full boost group as a symmetry, so this is an explicit relational topology resource, not a secretly Lorentz-invariant vacuum.

Place N labeled equal-rest-mass hard points on the spatial circle. Between encounters each follows its free future timelike line. At contact execute the nontrivial elastic solution of equal-mass 1D scattering, exchanging the incoming momenta. Energy and momentum are conserved exactly; a local event occurs only when two actual neighboring trajectories reach the same spacetime point. The next event is selected by the smallest positive gap/approach-speed value, not by an externally prescribed pulse sequence. More intrinsically the local worldlines and their intersections define the events; ordering across separated events uses the cylinder slice. Generic positions avoid triple or tied simultaneous events, and disjoint simultaneous collisions can be resolved in either order.

This is the standard integrable equal-mass hard-point construction (see [Jepsen's original hard-rod work](https://doi.org/10.1063/1.1704288) and the [relativistic point-collision treatment by Dunkel](https://math.mit.edu/~dunkel/Diplom/diss.pdf)). The new use here is the exact count-clock bound and conservation-constrained rate optimization. If particles are completely indistinguishable and have no internal distinguishing/record degree, the equal-mass exchange is equivalent to unlabeled free crossing; the count then requires actual physical record couplings or an event criterion beyond unlabeled momenta.

Spatial compactness is essential. It returns otherwise freely departing momentum trajectories to one another; the prior no-recollision result in noncompact space is unchanged. No new fundamental interval, force or energy is supplied between events except the explicit cylinder/ballistic model.

## 2. Exact all-time count-clock theorem

Ignore particle labels temporarily and follow each original velocity along its straight ghost trajectory; exchanging velocity labels at contact is equivalent to the ghost lines crossing. With initial phase x_i∈[0,L), velocity v_i, and generic endpoints, each unordered ghost pair has crossed exactly

    C_ij(τ)=|floor[(x_i−x_j+(v_i−v_j)τ)/L]−floor[(x_i−x_j)/L]|.

This is just the integer count of crossings of the relative position through multiples of L. Every physical collision corresponds to one such crossing; label assignment through the event is reversible. Thus the total collision count is exactly the sum of C_ij. Define the positive constant

    R = (1/L) Σ_(i<j) |v_i−v_j|.

Each floor difference differs from its continuous increment magnitude by strictly less than one, so for every τ≥0

    |C(τ)−Rτ| < N(N−1)/2.

This is an all-time deterministic error bound, not a central-limit approximation or random-walk variance. If R>0, the calibrated event estimate τ_hat=C/R differs from the relational Minkowski-cylinder time by less than N(N−1)/(2R), uniformly in elapsed time. Relative error vanishes at long times. A finite collision rate therefore implements an autonomous approximate clock with no accumulating diffusive drift in this model. The statement excludes triple coincidences or defines their pairwise crossing multiplicity; the verified trajectories are generic.

The clock's actual event spacetime coordinates come from geometric eligibility rather than a preloaded list. One must still read or combine the distributed record to know the global count, and simultaneity is established by the physical cylinder geometry. This is not a derivation of universal Lorentz time from abstract exchanges independent of geometry.

## 3. Reversible local records and capacity cost

Give each labeled particle a neutral degenerate Q-level counter initialized zero, Q odd. At actual pair contact, simultaneously exchange the momenta and increment the two local counters modulo Q. The contact map has the exact inverse: exchange momenta again and decrement both counters. No other particle's counter is touched. Its physical time-reversal involution reflects the momenta and negates counters, so the reverse of an incrementing trajectory is again the prescribed incrementing dynamics in the reflected record conventions. This is a reversible classical record gate, and could be represented by a unitary permutation of the finite counter basis.

After C events the sum of local counters modulo Q is 2C, hence multiplication by the modular inverse of two recovers C mod Q. No central scheduling pulse or global synchronized counter gate is needed. The global READOUT still requires an aggregation or collecting the local records; it is not instantaneous communication. Since the counters are degenerate abstract degrees, their increment can be incorporated without changing the classical kinetic energy; actual physical coupling and record initialization cost are supplied. After Q events the aggregate modulo clock aliases, although the individual distributed counters may retain more information. No finite counter can store an unbounded count without aliasing somewhere. The model does not evade thermodynamic costs of resetting or erasing the record, nor claim that fully isolated reversible dynamics has spontaneous permanent classical records.

The actual event-driven code advances sorted hard particles to the earliest eligible adjacent collision, swaps, and increments both counters. It independently computes total ghost-line floor crossings and runs the entire trajectory backward by reflecting its final velocities and counter signs. All 48 generic runs reverse positions, velocities and counters; event counts agree in both directions and with the independent floor expression.

## 4. Equal total energy and momentum do not calibrate the event clock

At fixed L, four particles of unit mass with total momentum zero and energy E=6 can have:
* velocities (-sqrt5/3,-sqrt5/3,+sqrt5/3,+sqrt5/3), all γ=3/2;
* velocities (-sqrt3/2,0,0,+sqrt3/2), outer γ=2, inner γ=1.

Their rates are respectively 8sqrt5/(3L)≈5.96285/L and 3sqrt3/L≈5.19615/L. Same invariant total energy, number of particles, mass and topology; different collision rates by an exact factor. Thus there is no unique event-count time calibration even after fixing these macroscopic conserved quantities. The distribution of relative velocities still matters. This is a stronger obstacle than the preceding two-body recoil moment ambiguity because the collisions are genuinely recurrent.

## 5. Exact maximum event-clock frequency at fixed energy

There is nevertheless a useful resource theorem. For N equal masses m, total energy E in the cylinder frame and zero total momentum, sort v1≤…≤vN. Then

    L R = Σ_i c_i v_i,   c_i=2i−N−1.

Write γ_i=1/sqrt(1−v_i²)≥1, Σγ_i=E/m, and f(γ)=sqrt(1−1/γ²). For every configuration,

    L R ≤ Σ_i |c_i| f(γ_i).

Here f'>0 is strictly decreasing for γ>1, so this upper bound is a strictly concave maximization in the energy allocations with weights w_i=|c_i|. The optimal solution obeys the exact one-dimensional multiplier equations for every w_i>0,

    γ_i² sqrt(γ_i²−1) = w_i/λ,
    Σ_i γ_i = E/m,

and the zero-weight central coordinate if N odd has γ=1. For E>Nm every nonzero-weight coordinate is strictly above 1 since f' diverges at 1, and the multiplier is uniquely determined by the strictly decreasing sum. The weights are symmetric and increase towards the extremes. Choose v_i=sign(c_i) f(γ_i); velocities are sorted, occur in opposite equal-γ pairs, and total momentum is exactly zero. Hence the upper bound is attained with the stated physical momentum constraint, and the formula is the exact maximal collision rate. At E=Nm all are stationary and R=0. This is not a mere numerical optimization.

It follows, for example, that L R is always below Σ|c_i|=floor(N²/2) at finite mass-energy and tends to that bound as E grows without bound. In the near-rest limit E/m=N+ε, expand f(1+δ)=sqrt(2δ)+O(δ^(3/2)); Cauchy-Schwarz gives

    L R_max = sqrt(2 ε Σ c_i²)+O(ε^(3/2))
            = sqrt(2 ε N(N²−1)/3)+O(ε^(3/2)).

The bound connects kinetic energy, particle count and topology to a maximum feasible exchange-clock frequency, rather than equating energy to frequency without the architectural constraints. It also shows a finite maximal rate at arbitrarily high energy on a fixed circle with fixed number of carriers, due to relativistic speed saturation.

The verifier solves the monotone multiplier system for N=4,5,6,10,20 and E/(Nm)=1.1,1.5,3, and checks 100 random symmetric-energy allocations in each case against the exact optimizer. The counter-clock comparison and the rate optimization are independent of the ghost-floor numerical checks.

## 6. Scope and replay

Targeted repository searches for “hard rod collision clock ring”, “event count winding collision” and “relativistic billiard event count” identified earlier causal-record/scattering results in [Life causal record curvature](https://github.com/wilcompute/W33-Theory/blob/dc0c819512ff76d49c4c4d1912786fdc183f0186/papers/life/sections/08t_causal_record_curvature.tex), not the present spatial-circle collision eligibility clock. The immediate antecedent was the prior reciprocal two-body no-recollision and Poisson null-count obstruction. This work supplies an actual recurrent, reversible schedule within a specified compact geometric model and an exact count-time calibration error; it preserves the requirement of physical event records and does not claim that compact spatial topology or its frame are derived from a more elementary exchange.

Run OPENBLAS_NUM_THREADS=1 python events.py. Forty-eight generic full event-driven trajectories at N=4,6,10,20; independent ghost count identities; full time-reversed position, velocity and modular record return; conserved energy/momentum; equal-energy different-rate counterexample; 15 optimization cases and 1,500 random comparison banks. No real physical apparatus, quantum implementation of the counters, spontaneous clock emergence from a geometry-free law, or full TOE claimed.
