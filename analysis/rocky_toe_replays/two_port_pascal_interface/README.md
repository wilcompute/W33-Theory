# Two local contacts unlock a Pascal logical pair, but not cheaply

## Reconciliation with parallel master

Reviewed the five intervening reports and their changed-file inventory since 9b68077: [higher incidence and controls](https://github.com/wilcompute/W33-Theory/commit/918fdce), [barriers and braid](https://github.com/wilcompute/W33-Theory/commit/4ed0107), [Singer propagation and memory](https://github.com/wilcompute/W33-Theory/commit/59b8663), [distance and gauge fixing](https://github.com/wilcompute/W33-Theory/commit/fa2e8f4), and [regional interfaces and all-orders decoupling](https://github.com/wilcompute/W33-Theory/commit/418b92c). In particular, the last report proves all-orders decoupling on the **entire propagation orbit** for middle dimension m≥3. This packet does not dispute that statement. It finds exactly how support must change before the orbit can participate in noncommuting logical operations in one finite example.

## Full orbits are the wrong small interface

Build the [[1395,217,d]] ternary middle-incidence CSS code of PG(5,2), use the primitive polynomial x^6+x+1, and take the selected 63-element orbit of span(1,g,g²). Every chosen coordinate has four private lower and four private upper checks. Extra whole orbits behave as follows:

- Adding any one of the other 22 orbits gives no nonzero supported normalizer, so the larger region is still correctable. For Hamiltonian terms supported there and on auxiliary fields, all-orders logical decoupling follows by [stabilizer cleaning](https://arxiv.org/abs/0810.1983) just as for the original orbit.
- Adding two other orbits gives 227 empty interfaces and four one-dimensional logical spaces per Pauli sector. All four already live on the added coordinates alone, and their mutual X/Z pairing ranks are zero, even across the four choices. Adding three other orbits still gives no supported normalizer that touches the original propagation orbit.
- Of all 7,315 four-added-orbit choices, five give any normalizer that uses original propagation coordinates. Four of those are stabilizer-only; just one adds new commuting logicals (two independent X and two Z classes, pairing rank zero). No region in this five-orbit family has a conjugate pair.

The method is exact ternary rank/nullspace arithmetic. For region R, the Z kernel dimension is |R|−rank A_R and the supported Z stabilizer dimension is rank G−rank G_(complement). Pair rank is unchanged by quotienting the X and Z spaces by their supported stabilizers.

## A smaller, genuinely noncommuting interface

Use each radius-one **Grassmann contact ball** about a chosen propagation coordinate as a port. A ball includes its center and all middle subspaces intersecting the center in dimension at least two; this is not an assumed metric coupling in physical space.

- One port, alone or with the full propagation orbit, is correctable. With the full orbit retained it has 155 coordinates and a seven-dimensional kernel per sector, all accounted for by supported stabilizers.
- Among the 31 separations of two distinct orbit centers modulo translation and swapping, exactly offsets 1, 5 and 6 support a conjugate pair after adding their two contact balls. These are exactly the adjacent pairs of the native propagation contact graph (both signs included). All 28 nonadjacent separations have zero logical dimension in either Pauli sector, even with the full propagation orbit retained.
- For offset 1 the two balls alone, **171 coordinates**, carry one conjugate logical qutrit. Adding the remote part of the orbit does not increase that count. Removing every propagation-orbit coordinate from the two balls makes the remaining 161 coordinates correctable. This is genuine region-dependent access involving the propagation coordinates, not access confined to the surrounding support.

## Exact interaction-order cost in the 171-site interface

The two-ball Z and X kernel dimensions are 15. Restriction against the dual logical fixes a 14-dimensional affine coset for a nontrivial Pauli label; the opposite label has the same weight spectrum. Exhaustive enumeration of all 3^14=4,782,969 words per sector gives **minimum physical weight 64 in each sector**. The explicit shortest X and Z representatives in the packet use three propagation coordinates each, commute with the ambient checks, and pair to one. This is a support-restricted minimum, not the distance of the full code, and not claimed for every translated-multiplier variant of the port.

This also yields a formal perturbation result. For the supplied syndrome-diagonal check penalty plus uncoupled neutral fields, a virtual expansion in terms each touching one memory coordinate cannot have a non-scalar logical term supported in these two balls before order 64. A sequence of fewer than 64 insertions cannot supply the minimum support, and the intermediate resolvents depend on syndrome and fields, not on a logical label. If each insertion touches at most r memory coordinates the analogous lower bound is ceil(64/r). Conversely, choose the 64 Pauli factors of the certified shortest Z representative and add their Hermitian conjugates as independently tagged controls in a fixed commuting field background. No nonempty proper subset of its factors can return to the code: it would be either a shorter logical or a stabilizer whose removal leaves a shorter logical. Hence every permutation contributing to the target phase monomial at order 64 has nonzero intermediate penalties and the same denominator sign. The resulting coefficient is nonzero for this specified control. The X construction is dual. This is a formal engineered logical interaction, not a computed physical timescale or a spontaneously generated matter–Maxwell coupling.

## Replay

Use Python 3 for `orbit_activation.py`, `paired_activation.py`, `orbit_threshold.py`, `crossing.py` and `local_ports.py`; stdout matches their respective JSON files. The 7,315-region scans are the longer replays. Compile `c++ -std=c++17 -O3 coset_min.cpp -o /tmp/pascal-coset`; then `python -B port_basis.py | /tmp/pascal-coset | cmp - min_weights.txt`. Run `python -B verify_min.py | cmp - direct_check.txt` for a separate direct check. Focused tests only, not full repository CI.
