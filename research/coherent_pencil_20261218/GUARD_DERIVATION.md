# When the exchange determines its own eligibility rule

21 December 2026. Follow-up to [intrinsic schedules](INTRINSIC_SCHEDULE.md), [the microscopic interaction](MICROSCOPIC_EXCHANGE.md) and the [half-period question](../../analysis/PASS13036_ROUND.md). All computations concern mathematical models.

## Classification

On a cyclic word of n >= 7 ternary colors, use the oriented reflection exchange R(a,b)=(2a-b,a). A guard is a translation-invariant Boolean function of four consecutive colors, invariant under every permutation of the alphabet, enabling a change of the middle pair only. Consider a periodic history with exactly one outgoing and one incoming arrow in the full graph at each visited word.

Call a history mixed if successive exchanges sometimes use the same bond, sometimes overlap on one site and sometimes use disjoint bonds. These are the three algebraically different interactions. On one bond R squared equals its inverse, neighboring generators obey the braid relation, and disjoint generators commute.

**Theorem.** Only two guards can support a mixed history. Every such history is directed. In one branch the sign of the active color difference is constant, and in the other it reverses precisely on odd hops. Requiring a common oriented difference or choosing the positive spatial direction selects the first branch uniquely.

| Guard | Enabled normalized difference triples | Signed hops | Active sign |
|---|---|---|---|
|194|010, 112, 110|0, 1, 2|constant|
|67|010, 112, 012|0, -1, -2|staggered|

This is a conditional derivation. The braid equation alone leaves arbitrary eligibility choices. Mixed motion is an additional physical criterion. The theorem neither presupposes the sequence of sites nor maximizes a period. A two-color-site guard cannot isolate an event on a nonconstant ring. Three-site subrules occur in the search by ignoring an outer color and neither survivor does that. Larger neighborhoods and hidden state remain outside this result.

## Reproducible proof by finite local exhaustion

Use d_i=x_(i+1)-x_i and s=d_i nonzero. The left and right neighboring differences change by -s and +s. Normalize by multiplying by s. Writing the two normalized neighbors as L,H gives the bit index 3(-L mod 3)+(1+H mod 3). This exhausts the nine orbits because every color permutation is affine over F3.

1. An enabled bond stays enabled unless its four-color window changes. A new unique successor must therefore lie at signed displacement between -2 and 2. The same argument applies backwards. This bound follows from locality.
2. Center a firing at zero, normalize its sign to one and list all 729 assignments of the other six differences in the radius-three window. The five possible centers are fully visible. Before and after the firing, require the correct forward and inverse matches at these centers. An inverse test is the forward predicate applied to the unique preimage at that bond. Ignoring all external matches only enlarges the candidate set.
3. [guard_graph.py](guard_graph.py) records the previous and next hop as directed edges between labels (source context bit, signed displacement, ratio of active signs, destination context bit). The endpoints of adjacent edges agree for every real history. A periodic mixed history must stay in a strongly connected component containing all three absolute distances. [The complete list](guard_graph.json) leaves 12, 66, 67, 194 and 272. This argument also covers n=7 where the difference sum adds an ignored constraint.
4. For 12, 66 and 272 the components force strict alternation of zero and nonzero hops. The nonzero hops must include both distances one and two. At a change of distance the history must contain a double firing flanked by hops of different absolute lengths. [guard_bridge.py](guard_bridge.py) tests this directly in eight color positions with the active pair normalized to (0,1). It permits both directions and both signs. Only 67 and 194 admit such a window. Thus the three extra candidates are impossible. [guard_theorem.py](guard_theorem.py) checks the alternation and reads both direction and sign directly from the remaining components.
5. Existence is witnessed at twelve sites for both branches. [guard_rings.py](guard_rings.py) independently peels finite rings for every mask, using a variant of qring.py. The earlier arbitrary-size family supplies the positive branch for every n >= 11. [guard_certificate.py](guard_certificate.py) and [guard_audit.py](guard_audit.py) separately check the local double-firing test in difference and color coordinates. The sign-preserving forward test alone leaves 66 and 194.

## Why the two branches come together

On even rings set (Td)_i=(-1)^i d_(-i). T is an involution. It maps normalized (L,H) to (-H,-L), interchanges guards and intertwines the two local updates. For color differences to integrate back to periodic colors, their sum must vanish. The sum after T equals the original alternating color charge h mod 3. Thus the duality is internal on the neutral sector modulo common color translations. A charged state needs a twisted boundary on the other side. Odd rings do not admit this periodic staggering.

[guard_dual.py](guard_dual.py) checks every one of the 2160 positive-branch states and reconstructs the 432 distinct neutral difference states as 1296 opposite-branch color words, forming 18 cycles of length 72. The other branch also has 24 length-66 cycles outside this correspondence.

## A conditional minimum for twelve

A globally well-defined alternating charge uses even circumference. The observable s times the sum of colors is invariant under all relabelings for constant active sign precisely when three divides the circumference. It advances once per event. Six is the only smaller candidate multiple of six. All 511 masks there yield only guard 67 for mixed histories, and it uses both signs. Twelve works. Removing requirements changes the minimum. In particular positive mixed cycles already occur at ten and eleven.

At twelve all positive cycles wind five times in 72 exchanges. The hop counts (stay, one, two) are (24,36,12) for the 18 neutral cycles and (30,24,18) for the 12 charged ones. Thus charge neutrality is detectable from timing statistics without observing the colors. The mean drift is identical, 5/6. For the gap family the unwrapped drift is (n-2)/(n+m-2) with m gaps. This variable drift and the exact two-site bound give no universal Lorentz symmetry or time dilation law.

## Exact complex braid classification

[quantum_guard.py](quantum_guard.py) asks for a two-site unitary commuting with simultaneous S3 color permutations, preserving each ordered reflection-product sector, and satisfying the constant braid equation. This lifts the earlier permutation problem to complex amplitudes.

On the equal-color sector the commutant is pI+qJ by double transitivity. Normalize p to one by a global phase since it acts on the sum-zero plane. On each nonzero difference sector cyclic color translation forces a circulant aI+bR+cR^2. Inversion identifies the two coefficient lists. The symbolic three-site braid residual on all 27 basis states gives the following elimination polynomial over the rationals.

    q(q+1)(3q+1)(q^2+3q+1)(3q^2+3q+1) = 0

Unitarity requires |1+3q|=1. The real roots leave only q=0, where the ideal forces at most one nonzero coefficient and unitarity gives I, R or its inverse. For the two complex roots q=-1/2 ± i sqrt(3)/6, the ideal gives a+b+c=1 and b,c each in {1+q,-1-2q}. Substitution leaves exactly the three positions of the exceptional coefficient -1-2q among two copies of 1+q. The script checks unitarity and the cube identity modulo the quadratic. This proves nine solutions up to phase under the stated hypotheses.

The six coherent solutions have squared amplitudes 1/3 on each of three outputs and produce Schmidt rank three from an equal basis pair. Acting at the classical active bond leaves one third of the probability outside the legal set on 576 of 2160 inputs. The other 1584 have all three outputs in the set. This basis test does not establish that state-dependent application is unitary. In particular the amplitudes do not solve the autonomous Peres instrument.

## Tests of propagation and curvature

[guard_transport.py](guard_transport.py) uses the equal-sector braid block as an internal three-state coin, with a conditional shift on a legal history. The small-momentum slopes follow by restricting the shift velocities to the sum-zero coin plane. Velocities (-1,0,1) give ±1/sqrt(3) per layer, but the resting branch has no history exchange. Requiring one history exchange on every branch with (-1,1,1) gives -1/3 and 1. The internal coin itself also costs an operation. The symmetric layer dispersion cannot be advertised as exchange-count relativity. Compare [Arrighi, Forets and Nesme](https://arxiv.org/abs/1307.3524) for the separate issue of convergence of quantum walks.

On the previous four-defect payload, the commutator of adjacent moves has order four and its square has linear part minus identity. Disjoint moves commute. The braid hexagon itself is flat. This distinguishes order dependence from an actual spacetime curvature field.

The five nonconstant modes of six directed coordinate axes fail a cubic quarter-turn character test for a symmetric traceless tensor (+1 versus -1). [edge_tensor.py](edge_tensor.py) uses instead the six unordered pairs of the four projective lines acted on by the payload. Embed the four labels as tetrahedral vertices. The six edge directions w give tensors 3ww^T-2I with one relation, their sum. Every vertex permutation intertwines the edge action with tensor conjugation. The actual payload supplies A4. The chosen spatial embedding extends the action to all 24 vertex permutations. This is a representation construction.

As a separate test on a cubic lattice impose zero divergence with forward differences and remove the uniform edge coordinate. All 511 nonzero momenta on an 8 cubed lattice retain two modes. A scalar leapfrog wave step preserves the constraints and has approximately isotropic speed at long wavelength. The lattice, divergence constraint, wave equation and speed are supplied. Deriving gauge dynamics, a continuum limit and universal source coupling from the exchange is open.

## Replay

Run the ten Python files named above from this directory with Python, NumPy, SciPy and SymPy. Each emits JSON. The finite ring scan is the slowest. Preserve the earlier Python and JSON dependencies. Compare exact counts and allow roundoff in the propagation tests.
