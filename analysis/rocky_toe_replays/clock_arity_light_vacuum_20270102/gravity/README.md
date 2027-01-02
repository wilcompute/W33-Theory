# Moving-incidence canonical transport, clock energy localization, and reciprocal tensor sourcing

## Context

The preceding packet (Life 0.216, c29ad8c1af; render ab7971b08a) proved a Schur selection of geometric-mean clock dressing, universal exchange-gap clock sourcing under a common microscopic clock, and exact cubical-face subdivision/diagonal flip transport of the curl Poisson structure. It found that arbitrary local diagonal clocks cannot stay diagonal under all incidence equivalences. The current problem is how local energy records and geometry can be transported together through true 3D moves, and whether the scalar energy source from clock swaps suffices to determine physical tensor response.

We checked parallel commits through latest Life 0.216 (including the independent quantum clock force, autonomous flux/rank and mass/proton results); earlier native linear Regge and scalar-FEM comparators were also reviewed: `constraint_records_20261231/kinetic.md`, `physical_exchange_and_response_20261231/space.md` and `dynamical_comparison_20261230/gravity.md`. Those already establish supplied linear Regge gauge constraints, exact endpoint-coupled kinetic closure, two acoustic tensor branches plus an extra optical branch, and preservation of scalar affine energy in geometric refinements. We do not rederive those claims. The new results here are the exact *curl Poisson* Pachner normal forms, moving-frame energy/current and clock-swap laws with the associated canonical geometry-momentum shift, and the contrasting scalar/tensor source tests in a reciprocal canonical model.

Primary mathematical/physics context:
- Dittrich and Höhn, [Canonical simplicial gravity](https://arxiv.org/abs/1108.1974), evolving phase spaces and canonical Pachner dynamics with constraints.
- Höhn, [Canonical linearized Regge calculus: Counting lattice gravitons with Pachner moves](https://arxiv.org/abs/1411.5672), distinct gauge/graviton role of the four 3D move types.
- Bahr and Dittrich, [From covariant to canonical formulations of discrete gravity](https://doi.org/10.1088/0264-9381/27/15/155001), linearized first-class constraints and nonlinear breaking.
- Barham et al., [A mimetic discretization of the macroscopic Maxwell equations in Hamiltonian form](https://arxiv.org/abs/2108.07385), metric-free Maxwell Poisson bracket and exact Gauss constraints.

The present packet does not solve full nonlinear HDA or derive gravitational coupling or spin-two dynamics from first principles. It separates several mechanisms that were previously easy to conflate.

## 1. Exact local canonical Pachner 2↔3 and 1↔4 on a native tetrahedral lattice

The Maxwell curl matrix is D=d1, with Poisson J=[[0,D^T],[-D,0]], d0^T E=0 and d2 B=0. In moving incidence, compare augmented old and new phase spaces of equal size, introducing the appropriate canonical and Casimir coordinates. The following are explicit local integer constructions, not dimension matching.

### 2↔3

Take the bipyramid formed from tetrahedra 0123 and 0124 meeting on interior face 012. Replace them by 0134,0234,1234. Boundary faces are unchanged, new edge 34 is added, old face 012 is removed and new interior faces g_i=(i,3,4), i=0,1,2 are added. Let [ijk] denote the signed edge-boundary row of triangle ijk. Then

    g_i − g_0 = [0i3] − [0i4],
    [012] = [123] − [023] + [013].

These yield an explicit unimodular row transformation R (boundary rows retained, old base synthesized from the three boundary rows and g1−g0, g0 retained as new active row, g2−g0 minus its two boundary rows retained as a zero row). A column shear C subtracts the old-edge components of g0 from the new diagonal column. Consequently

    R D' C = D ⊕ 1 ⊕ (one zero magnetic row).

The new auxiliary electric and magnetic entries paired by the unit incidence are a canonical pair; the extra magnetic row is a Gauss Casimir fixed to zero. Thus the 2↔3 move adds exactly one Maxwell active pair and one new magnetic Casimir, not an arbitrary independent unprotected state.

### 1↔4

Subdivide tetrahedron 0123 by a new vertex n. Add radial edges (i,n), i=0,1,2,3, and six internal triangles (i,j,n). For the latter rows,

    [ijn] − [0jn] + [0in] = [0ij].

Use three rows [0in], i=1,2,3 as active auxiliary rows, and the three remaining rows after subtracting this identity as zero magnetic rows. Transform radial edge coordinates to e_in−e_0n+e_0i for the three active variables, and retain e_0n as a gradient coordinate. The exact block normal form is

    R D' C = [D ⊕ I_3, with one extra zero electric column and three extra zero magnetic rows].

Thus a 1↔4 move adds three active Maxwell pairs, one electric Casimir and three magnetic Casimirs. This has a useful interpretation: it adds three *field* oscillator degrees of freedom under refinement, not three gravitons. In established canonical linearized Regge gravity the 1↔4 move instead introduces four gauge lapse/shift directions (and a 2↔3 produces a curvature/graviton degree). So simply assigning each new curl oscillator to a gravitational polarization is incompatible with the gravitational counting, even with perfectly canonical matter transport.

### Canonical, energy and Gauss transport

For either move let D_aug be the displayed block normal form and T=diag(C^-T,R^-1). Then

    J'=T J_aug T^T,  W'=T^-T W_aug T^-1,
    J'W'T=T J_aug W_aug.

Both Poisson and linear Hamiltonian flow are intertwined, with exactly preserved quadratic energy. The verifier checks the old constraints d0^T E,d2 B and the zero auxiliary Casimirs imply the new constraints, and the reverse implication for arbitrary exact new cochains. The initial unit Hodge W_aug is an input; its transformed tensor is local and determined by invariance. Resetting it to diagonal identity changes physical energy rather than transporting the same field.

The tests use native periodic Freudenthal triangulations L=3,4 with 162,384 tetrahedra and 324,768 combinatorially admissible 2↔3 moves (shared triangular face, opposite-apex edge absent). They sample 24 moves per type on each mesh, 96 exact checks total; the transformed metric differs from identity only in at most 40/63 entries for the two moves. A naive metric reset produces doubled-energy defects as large as 158/155 respectively in the tested integer fields. We do not claim geometrical convexity or flat physical realization of every admissible combinatorial move. These are local integer PL/topological transports, not Regge's canonical gravitational evolution.

## 2. Positive energy localization and the actual clock-swap law under incidence changes

At a unit Hodge metric on the augmented old frame, let P_i be the individual coordinate projector. The local energy record is

    ε_i=z^T P_i z/2=z_i²/2,
    dot ε_i = z_i(J_aug z)_i = Σ_j I_ij,
    I_ij = J_aug,ij z_i z_j = −I_ji.

Thus the record-energy current is antisymmetric and pairwise conservative. Moving the incidence must transform the **energy localization projector** together with the metric and field:

    P_i'=T P_i T^-1,
    ε_i' = z'^T W' P_i' z'/2 = ε_i.

Each P_i' is an idempotent, self-adjoint in W', and the complete family is a resolution of identity. The energies are nonnegative (orthogonal projection in that positive inner product). Their time derivatives agree exactly under transported Hamiltonian flow; the currents in the co-moving record labels are the same antisymmetric currents. The transported projectors are generally not diagonal in the new coordinate frame but remain local for a single move.

A clock rate operator N=Σ_i n_i P_i has quadratic localized energy response H_N=z^T N z/2 in the old unit Hodge field comparator. If two clock rates n_i,n_j are exchanged, energy change is

    δH=(n_j−n_i)(z_i²−z_j²)/2.

Under an incidence change and correct N'=TNT^-1, the same swap has exactly the same energy change as above. A swap of the new bare coordinate rates need not: it assigns a different localization projector, even if it is given the same label. This produces an explicit operational localization law independent of the elementary incidence representation.

On 2↔3 and 1↔4 moves of L3/L4 periodic triangulations, we checked 3,484 exact individual local energy/nonnegativity/current derivatives and 252 clock swaps. Transported projectors have at most five nonzero entries. A bare diagonal clock swap gives doubled-energy response errors up to 120 in the supplied integer states. This is a finite counterexample to identifying all coordinate-based local clock readouts as invariant energy records. It is a classical quadratic field-energy comparator, not a claim of a clock POVM implementation or full quantum gravitation.

## 3. Geometry momentum is part of the moving clock: otherwise a frame change falsely gravitates

A related exact canonical obstruction arises for a continuous interpolation of frames. In active canonical variables x,p and geometric coordinate q with momentum π, let a q-dependent invertible local shear S(q) define

    Q=S(q)x,  P=S(q)^-T p,  A=S' S^-1.

Then the canonical one-form transforms as

    p^T dx + π dq = P^T dQ + [π−P^T A Q] dq.

The true new geometry momentum is therefore Π=π−P^T A Q. Matter-energy covariance alone is insufficient: the geometry kinetic energy must also transform, including the connection momentum P^T A Q. If the underlying Hamiltonian was a decoupled harmonic field plus q²/2+π²/2, in the new representation it becomes

    H'=[|S^-1 Q|²+|S^T P|²]/2 + [Π+P^T A Q]²/2+q²/2.

This is canonically equivalent and has exactly qddot=−q. By contrast, using Π²/2 and dropping the connection produces artificial reciprocal force from a pure coordinate change.

For the explicit two-pair shear S=[[1,q],[0,1]], the full six-dimensional Poisson map is symbolically verified. At q=Π=0, Q=(1,2), P=0, the naive Hamiltonian gives qddot=+2; the correctly transformed Hamiltonian gives zero. This is a precise failure case for deriving an apparent mass source from a moving coordinate basis without updating the geometry's own momentum. Pure canonical Pachner transport is a gauge/representation relation; it creates no physical gravitational force unless a new invariant energy/stress law is specified. The continuous shear is a canonical active-space analogy, not an actual smooth interpolation of combinatorial simplicial incidence (which changes discretely).

## 4. Scalar clock records are fundamentally insufficient for the two tensor polarizations

Even correctly localized scalar energy density and energy current do not determine transverse-traceless stress. A direct native Maxwell example suffices: choose transverse electric field E_x(z)=a cos(k z), E_y=0, B=0, and rotate the transverse electric orientation by 90 degrees or 45 degrees. All have identical local energy density and zero initial Poynting current; all obey divergence constraints. But the symmetric stress difference drives opposite plus polarization under 90-degree rotation and independent cross polarization under 45-degree rotation. Thus scalar records cannot distinguish the very information needed to source spin-two helicity. This is more precise than comparing different scalar energies or merely counting modes.

Construct a reciprocal canonical **symmetry-reduced** comparator with two TT coordinates h=(h_+,h_cross), momenta P, and fields varying only along z. Its transverse metric perturbation is

    g=I+κ(h_+ σ_z+h_cross σ_x).

The tracefree perturbation is the actual linear TT tensor in this reduction; no scalar or vector graviton polarization is introduced. Its smallness is monitored so metric stays positive. Supply the quadratic geometric wave energy (P²+|D h|²)/2 and matter energy (E^T gE+B^T gB)/2 per cell, with staggered forward difference D and curl C(E)=D E R^T where R rotates xy by 90 degrees. Then

    Edot=C^T(gB),   Bdot=−C(gE),
    hdot=P, Pdot=−D^T D h−κ/2 (E^T σ_a E+B^T σ_a B).

All these equations derive from the one declared Poisson/canonical Hamiltonian. In this invariant 1D transverse reduction, both Maxwell Gauss constraints hold identically. Each of the electric, magnetic, tensor-gradient and tensor-kinetic subflows is explicit, local, and exactly Hamiltonian: electric/magnetic terms kick P by their metric derivative and shear B/E with h fixed; tensor terms separately kick P and translate h. Their symmetric composition is a second-order Poisson integrator. This computes actual matter backreaction, not just a prescribed tensor deformation.

On L=12,24 with three halved steps, the three field orientations produce identical scalar local field energy histories up to 1.05e−16 despite opposite or crossed nonzero metric response. The two initial TT sources at wavevector 2k span rank two; their orientation relations persist to 1.31e−18. At L=24 the tensor amplitude is .00152257, and relative energy error converges to 6.80e−9 at t=.5, dt=.005. The scalar energy equivalence is an exact transverse rotational covariance of this reduced Hamiltonian; the tensor source is rank two, not a scalar correction. The matter field rotation and tensor double-angle rotation supply both orientation channels.

This is a supplied two-polarization TT sector selected by translational reduction and tracefree spatial variables, not a derivation eliminating extra modes in a full 3D dynamical geometry. In particular the Maxwell cochain projector alone does not generate the gravitational constraint algebra.

## 5. Constrained scalar propagation must include the energy of the tensor field itself

The reciprocal TT comparator also exhibits a precise scalar Ward relation. Assign anchored energy density

    ρ_m,n = (E_n^T g_n E_n+B_n^T g_n B_n)/2,
    ρ_g,n = (P_n²+|D h_n|²)/2.

Write F_n=g_n E_n, G_n=g_n B_n. Direct substitution of the canonical equations yields local total continuity

    dot ρ = D^T j,   ρ=ρ_m+ρ_g,
    j_n= j_m,n+j_g,n,
    j_m,n = G_n·(F_(n+1) R^T),
    j_g,n = −(D h)_n·P_(n+1).

The local metric-work term P_n·stress_n enters dot ρ_m with plus sign and dot ρ_g with minus sign, canceling only in the total. Matter energy alone violates its own putative conserved scalar source continuity even though the Hamiltonian is closed.

Consider the supplied nonzero-mode scalar elliptic constraint L s=ρ−mean(ρ), L=D^T D. Differentiating and solving with zero-average s gives the exact kinematic Ward identity

    D dot s = j−mean(j).

This identity holds in one spatial direction, where every nonzero Fourier current is longitudinal. It is the consistency of scalar spatial sourcing with total energy conservation, not a newly derived Einstein scalar constraint or scalar force Hamiltonian. The harmonic zero mode is explicitly excluded. The reciprocal tensor Hamiltonian above does not include the eliminated scalar's own force; that remains a separate dynamical requirement.

On 40 random coupled states (L=12,24) total continuity residual ≤6.94e−17 and scalar gradient-velocity residual ≤6.87e−16. Using only matter clock energy misses a work term as large as .0080393 in the supplied units. This is another reason why the gravitating source must include geometry energy and not just exchange-generated matter rest gaps. The prior reciprocal scalar comparator's missing geometry redshift problem now appears as a direct local continuity defect in a dynamical tensor sector.

## Conclusion / next discriminants

- Canonical incidence moves and positive co-moving energy localization are constructible without assuming a gravitational field equation.
- The current local clock-swap force must be defined using transported energy projectors and a geometry momentum connection; otherwise pure frame change mimics real force.
- A scalar exchange energy source does not determine oriented stress. Two independent TT channels are necessary and genuinely driven by matter orientation. The reciprocal reduced construction is explicit but does not select those degrees of freedom in full moving spacetime.
- A consistent scalar constraint must see total conserved energy including geometry and its local work.

Next: derive an actual non-gauge geometric energy for Pachner holonomies (rather than exact energy refactorization); extend the tensor source Ward identities to full 3D with discrete momentum/stress conservation and a preserved scalar plus vector constraint algebra; test whether the clock/metric operator transport can enforce these identities autonomously rather than adding shape wave energy and its propagation speed; preserve the field Gauss sector through quantized moves and dynamically generated spin-two constraints.

## Replay

Python 3, NumPy, SciPy and SymPy. Run

    python -B verify.py

which executes the three standalone verifiers (energy_transport imports the pachner helper) and writes their adjacent JSON files.
