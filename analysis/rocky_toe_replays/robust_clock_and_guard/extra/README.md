# The Heawood crown is an exact flat-band operator algebra

This is an operator-level consequence of the [toroidal oscillator and crown calculation at f61caf3](https://github.com/wilcompute/W33-Theory/commit/f61caf3), for its explicit **zero-flux** geometry Hamiltonian. Work in units of the prescribed curvature cost κ and let t denote the dimensionless hopping. The Hilbert basis is the 16,384 Heawood rotation masks, with `H = diag(genus−1) − t A_cube`. The 16 flat masks were already known to give a distance-six crown; their previous leading path sums do not themselves prove anything about all-order splittings.

## Exact action on ordered pairs

Let the seven point neighborhoods use offsets (0,6,4), with the local neighbor order inherited from the offset order. Enumerate all 168 Fano automorphisms on the point side; the duality point m→line −m and line l→point −l gives the other 168 Heawood graph automorphisms. The induced action on the 14 orientation bits is an affine signed permutation: take the image of each rotation, and flip its destination bit precisely when the local permutation of the three native neighbors is odd. It preserves the genus because it is an isomorphism of rotation systems, and preserves the cube kinetic matrix because it permutes coordinates and adds a fixed binary mask. Global reversal of all 14 bits is also a symmetry (it reverses the surface orientation), and is not among those 336 signed actions. The verifier checks genus at every mask for each graph automorphism and verifies the pair orbits with and without global reversal:

| Hamming distance | Pair orbits from graph automorphisms | After adjoining global reversal |
|---:|---:|---:|
|0|8+8|16|
|6|56+56|112|
|8|56+56|112|
|14|8+8|16|

Let P project onto the flat masks and Q=I−P. Both preserve this symmetry. Consequently the exact energy-dependent Feshbach operator
```
S(E) = PHP − E P − PHQ (QHQ−E)^−1 QHP
```
commutes with every signed action. Its matrix entries are constant on precisely the four ordered-pair classes, so it lies in span(I,A6,A8,A14), with A_d the distance-d adjacency on the 16 masks. The two halves of the crown are identified by complement reversal A14. Within either half A8 is K8, and A6=A8 A14. They have the common diagonal labels below; because these are fixed subspaces of the exact Schur operator, the two seven-fold branches cannot split at higher order within this model.

| reversal parity | dimension | A6 | A8 | A14 |
|---:|---:|---:|---:|---:|
|+|1|7|7|1|
|+|7|−1|−1|1|
|−|1|−7|7|−1|
|−|7|1|−1|−1|

For 0<|t|<1/14 the Q block is strictly positive by the degree-14 adjacency bound. Distinct flat sites, separated by at least six hops, have disjoint neighbor sets; therefore QHP is injective. S(0) is strictly negative, and the inertia identity for Hermitian block elimination gives exactly 16 strictly negative eigenvalues of H with all other energies positive. Every row of the table contributes a single scalar root with the indicated multiplicity. Coincidences between rows are not excluded by the symmetry alone; for sufficiently small nonzero t the leading sixth-order splitting separates all four rows. For larger t there is no isolated-band claim.

## Separate the sixth- and eighth-order operator terms

Let Δ_s=E_(seven,s)−E_(singlet,s), using signed differences. At dist 6 or 8, all shortest monotone paths are irreducible through Q: to visit another flat site along a shortest path needs at least 6+6 steps. The exact rational inverse-gap sums are 180 and 4285/2; this replays the earlier decimal path data without rounding. The two positive terms of the resolvent in S have coefficients `c6=180 t^6+O(t^8)` and `c8=(4285/2)t^8+O(t^10)`, before the common minus sign in S. The null diagonal root itself shifts at order t²; evaluating c6 at that root and accounting for the scalar energy derivative dress the sixth-order term at order t^8 but with opposite parity signs. More explicitly, let E0 solve the common diagonal scalar equation. It is analytic near zero with E0=O(t²), energy derivative −1+O(t²). Third and higher matrix factors in expanding around E0 do not amplify the off-diagonal splitting because every row perturbation is already O(t^6). The shift nonlinear in those row perturbations is O(t^12). All scalar functions are even in t: checkerboarding the full cube maps H(t) to H(−t) and acts as identity on the entirely even flat masks. Therefore
```
Δ_s = s 1440 t^6 + O(t^8),
Δ_+ + Δ_− = 34280 t^8 + O(t^10).
```
The second combination cancels the dressed sixth-order transition and gives a direct spectroscopic test of the eighth-order same-half transport, not a new claim that shortest eight-hop paths form the full eighth-order effective Hamiltonian. At t=.010 the exact-sector numerical solves yield Δ_+/t^6=+1443.55823, Δ_−/t^6=−1440.11852 and (Δ_++Δ_−)/t^8=34397.06, consistent with the analytic limits.

Replay: `OPENBLAS_NUM_THREADS=1 python crown_symmetry.py` (NumPy/SciPy). It verifies the finite permutation and path identities and solves each scalar Feshbach equation using the full Q block, not a crown-only truncation. Floating branch values are illustration, not a rigorous error certificate. The mechanism protects representation multiplicities of a chosen zero-flux geometry Hamiltonian; it does not protect logical qutrits under identity hopping, give a native Hamiltonian, or establish that the symmetry survives selecting a flux sector or adding orientation-sensitive matter.
