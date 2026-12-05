# Autonomous gauge-covariant carrier transfer needs a direction resource

This continues the [Heawood carrier replay](../../gauge_carriers_and_3d_membranes/README.md). It distinguishes an engineered, time-independent circuit Hamiltonian from spontaneous selection of a route or geometry by the lattice.

## Constructive autonomous clock

Unfold a chosen oriented six-edge loop into seven positions t=0,...,6: the two positions at the same physical base vertex are distinguished by two local ports. Add a final port t=7 for extraction at that vertex. Each interior stage lives at a distinct vertex on the six-cycle. For t<6, V_t adds the signed angle of its local link to the carrier label. The final V_6 is the local reversible port gate on charge-frame difference d and neutral record b,
```
(d,b) -> (-b,b+d) mod 3.
```
This is the earlier extraction, now a Hamiltonian matrix element rather than a scheduled pulse. Start with a gauge-neutral carrier/reference pair and b=0. In the one-carrier sector put
```
H = (Omega/2) sum_(t=0)^6 sqrt((t+1)(7-t))
                   [ |t+1><t| tensor V_t + h.c. ].
```
Every term commutes with the combined gauge action: endpoint gauge phases are carried by the mobile matter, and V_6 only changes a relative coordinate. Prefix products of the V_t conjugate the matrix to Omega J_x of spin 7/2 tensored with the identity. Thus at tau=pi/Omega the state is at the output port with amplitude (-i)^7, the Wilson value in the blank output digit, and the pair reset. At 2 tau the input returns up to a common phase. This is the engineered static transfer law of [Christandl et al.](https://doi.org/10.1103/PhysRevLett.92.187902) applied to gauge-covariant edges and the neutral output port. All stages are fixed in space or as port labels at the root, so no sequential external switching is used. A supply of ports, chosen path, calibrated bonds and an output sampling time are still needed. The extension does not select the path from W33 or establish a latched output or robustness to arbitrary couplings.

The 216-dimensional one-carrier calculation uses the full hopping and output permutation, not just its endpoint identity. It compares all three possible record inputs and gauges, including inverse evolution. Eigenmode errors are below 9e-15; the basis permutation checks gauge covariance exactly. Separate species can execute two such clocks concurrently if permitted to share sites/links: their data-dependent hoppings are diagonal in unchanged link angles and act on distinct species. This is not a hard-core two-particle construction.

## Two exact obstructions without those ports

1. **Reciprocal unmarked ring, even with inhomogeneous real couplings.** In a Fourier component of the carrier's charge frame, reversing the fixed link angles sends H to its transpose provided the bare hoppings and onsite potentials are real. The root-to-root amplitude of exp(-iHt) is identical for the two signed fluxes at every time. For w=+1 and w=-1, the desired signed Wilson readout has phases omega and omega^-1 on the k=1 component. The identical amplitude must miss at least one target by sqrt(3)/2, even allowing a common overall phase. This does not forbid interference readouts involving other final positions or an orientation marker.

2. **Translation-invariant unmarked hexagon, even with engineered complex chirality.** Allow arbitrary Hermitian directed covariant hoppings of path length at most R along the ring, with static complex coefficients. A localized input has nonzero overlap with all twisted plane waves; exact same-position signed readout requires all six phases in each F3 flux sector to match the target. In the k=1 carrier component the three sectors sample the common Laurent dispersion at p_n=2 pi n/18, with w=n mod 3. At a proposed transfer time, write a_n=3 tau E(p_n)/(2 pi) after dropping a common phase. Exactness requires integer a_n congruent to -n modulo 3. Its discrete Fourier support must be in [-R,R] mod 18. Since a_n are integers, vanishing coefficients are invariant under the Galois action on eighteenth roots; for R<=5 the only allowed complete orbits are {0} and {3,15}. Those sequences satisfy a_(n+2)-a_(n+1)+a_n = constant, whereas the required residues make it -n-1 modulo 3. This contradiction rules out every R<=5, even allowing odd dispersion and arbitrary time. A range-six sine term at frequency 6 achieves the target exactly, but is already a full-loop Wilson term, not a sequence of local bare moves. The result assumes the single-band translation-invariant unmarked model and fixed background, not arbitrary multiband or coupled matter Hamiltonians.

Replay: `OPENBLAS_NUM_THREADS=1 python clock.py`. The source-independent frequency obstruction is analytic; the replay checks the cyclotomic orbit set, target recurrence residues and the range-six comparator.
