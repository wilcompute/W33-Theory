# Endpoint-only neutral probing selects a Heawood pivot

The previous rotor work found the route dynamically but chose pivot and sign in advance. The new rule needs an addressed root and the local rotation network, not the rotation mask, a supplied pivot, or measurement of logical flux.

## Exact selection rule

Write r for the old cyclic turn of the three root ports, and P for the permutation taking any root inlet to its first-return port. The root-flipped return permutation is P composed with r: the first departure in the new rotation is the old departure for inlet r(i). Face words through the root correspond to the cycles of the respective return permutations; other faces are unchanged. If P is even and face count is unchanged, both return permutations are 3-cycles and the same three open segments contribute to one abelian boundary before and after. If P is odd, it is a transposition and the move preserves the face count. Select the unique p with P(p)=r(p).

Let q=r(p) and s=r(q), so P swaps p and q. Denote the signed edge words of the original segments p→q, q→p and s→s by alpha, beta and gamma. The old constraints are alpha(x)+beta(x)=0 and gamma(x)=0. The new ones are beta(x')=0 and gamma(x')+alpha(x')=0. The pivot p occurs only once incoming in beta and once outgoing in gamma; it is absent from alpha. Set x'_p=x_p+sigma*alpha(x) mod 3, with sigma the oriented incidence of pivot p at the root, and leave other coordinates unchanged. The two new constraints follow, and alpha is unchanged so the shear can be inverted and the charged carrier reset. The unaffected faces omit the pivot. The argument applies to abelian edge variables on a cubic rotation network without a loop at the root.

## Nondestructive probe

Two fixed dummy inlets reveal arbitrary P; infer the third output by bijectivity. If P is promised to be a transposition, one dummy inlet suffices: a moved inlet gives the swapped pair and a fixed inlet gives its complement. In particular, at root 7 probe inlet 0: it returns at 11 for mask 5, and at 0 for mask 21. These masks agree throughout the radius-two ball, but the probe yields their different correct pivots (11 and 4).

Use a neutral species with no dependence on x. Its tick implements an on-site turn permutation on the incoming dart, followed by disjoint edge swaps. For an exact reversible oracle, apply a fixed number of ticks, recording the root dart/occupancy each tick into fresh scratch by reversible copying in the position basis. Reversibly copy the first positive-time root arrival to an output label. Reverse the routing and erase scratch. This is coherent under superposed geometries: there is no measurement, and the neutral species never loads logical flux. Following the charged shear and flip, uncompute the root output by evaluating the old turn pattern using the postflip endpoint flag to reinterpret the root orientation. The initial dummy probe port need not be the correction pivot.

The three first-return segments use disjoint directed darts and have total length at most 42. Each has length at least six by Heawood girth and no backtracking in the interior. Thus the longest single return is at most 30 hops and two sequential unpadded queries take at most 36 forward hops, excluding computation, reverse uncompute, and padding. Both bounds are saturated in the census. One fixed exact schedule uses 30 forward and 30 reverse ticks for each probe.

## Exact limits and replay

All 229,376 directed mask/root pairs were checked. The rule maps all 102,144 directed changed-face, genus-preserving moves over F3 (2,688 at genus two and 99,456 at genus three), checking transformed target face rows against the source face span in gauge-fixed chord coordinates. This is a scheduled coherent implementation with a supplied neutral carrier and addressed root. It does not derive a time-independent probe clock, select which root to move, implement genus changes, establish code distances in transit, or prove fault tolerance.

Run python -B probe.py from this folder and compare with results.json. rotor.py is the previously published graph/geometry replay dependency.
