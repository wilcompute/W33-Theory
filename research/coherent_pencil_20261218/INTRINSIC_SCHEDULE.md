# Exchange count as internal time

21 December 2026. This extends [microscopic exchange](MICROSCOPIC_EXCHANGE.md) and addresses the half-period question in [Pass 13036](../../analysis/PASS13036_ROUND.md).

## What makes an event happen?

On an oriented ternary ring let d_i = x_(i+1) - x_i mod 3. For a nonzero central difference s = d_i, normalize three consecutive differences by multiplying by s. Enable the central bond exactly for these triples, with the following changes in the same frame.

| normalized input | output | type |
|---|---|---|
|010|211|1|
|110|011|7|
|112|010|6|

The only color update is the previous Hurwitz exchange R(a,b) = (2a-b,a). It subtracts s from both sites. A legal history has one matched input and one matched output everywhere. Every arrow is one actual exchange. The site can repeat, advance one, or skip one. There is no scan order in the rule. The enumeration scans to verify uniqueness.

The four-site condition is extra physics. A bond-only relabeling-invariant guard either enables every unequal pair or none, and a nonconstant ring has at least two boundaries. Neither the ring, its direction, nor the legal initial state follows from the braid relation. Other states can freeze or branch. The rule does not prescribe a tie break.

[ring_search](ring_search.py) and [qring](qring.py) test all 511 nonempty subsets of the nine outer contexts after normalizing the central colors to 0,1. The bit index is three times the left outer color plus the right outer color. The second scan requires a unique predecessor in the full graph. At 11 sites mask 194 alone maximizes isolated period (363). At 12 sites masks 67 and 194 tie at 72. The latter has 30 isolated cycles. These are finite searches through size 12. [carrier_audit](carrier_audit.py) is a comparison using a globally recognized minority color.

## A family with a proof

Choose m = 2 mod 3 positive gaps k_1,...,k_m, each at least one. Start at bond zero with the cyclic difference string

    10 0^k1 212 0^k2 212 ... 212 0^km 210

There are m-1 separators 212. The digit sum is 1+2(m-1) modulo three, so integration gives a ring of n = 3m+2+sum(k) colors. Choose x_0=0. A block emits types 1, then k copies of 7, then 6,1,6. Its bond offsets are 0, then 1 through k, then k+1,k+1,k+3. The next block starts at k+3.

To check the induction, mark the initial 1. The preceding tail 210 and this 1 followed by zeros become 2121 followed by a new 1 after the first exchange (the old and new 1 are adjacent). Each 110 -> 011 moves the adjacent ones one place forward. At the first separator the local run is 11212. Firing the second 1 twice changes 11212 to 01012 and then 21112. Firing the last 1 gives 21010. The new mark is its last 1. This places 21 and a zero behind the mark, with k zeros between the restored previous separator and this 21. Reading from the mark gives exactly the cyclically shifted list of gaps. Unchanged separators flanked by zeros contain neither enabled inputs nor inverse matches. At the traveling pair and at the three end moves the displayed triples give one of each, counting also the neighboring zeros and the restored separator. All active differences remain +1. Negating all colors reverses this sign.

The new marked color started at the old marked color (the intervening differences sum to zero mod three) and decreases by one. Thus after B = 4m+sum(k) events the colors rotate left two and increase by one. A pass consumes no program bits. For gaps (n-9,1), n at least 11, the unique longest run of 7 fixes the phase of the type word and B=n. Returning requires a whole number of passes. The unique active address forces the rotation to vanish, then the additive shift must vanish too. Hence

    period = n lcm(n/gcd(n,2), 3).

[intrinsic_schedule](intrinsic_schedule.py) tests the recurrence on 292 binary programs plus varying sizes through 257. On one 12-site cycle, 1008 of 1728 single-color changes immediately fail the two degree checks. The other 720 are undetected by that test. This is no error-correction guarantee.

## Time, orientation and the half-period question

On all 30 isolated twelve-site cycles the active sign s is conserved, 15 cycles of each sign. For any such orbit with length of the ring divisible by three,

    q(x) = s sum_i x_i mod 3,      q(R_i x) = q(x)+1.

Indeed the sum changes by -2s = s. Every color permutation is x -> h x+b, h=±1. The translation drops out and both factors transform by h. This observable is global but the update does not consult it. Each of its three values occurs exactly 720 times. It counts events modulo three. A finite cyclic state cannot store an unbounded elapsed count.

For the previous 192 flag vectors v, simultaneous inversion sends (v,s) to (-v,-s). Decode s v. Rank r acts by v -> s r(s v). All 1536 sign, flag and rank cases are equivariant involutions, including rank two. This assumes a shared sign gauge between clock and register. Independent inversions would erase the reference. Physical routing of rank operations remains a separate requirement.

[event_triality](event_triality.py) projects the linear parts of the three four-defect moves onto the four lines of F3^2. Each permutation conjugates the three double transpositions by the **same** three-cycle. These involutions and identity form a regular Klein group. Identify it with E[2] by a choice of frame. The intrinsic q now indexes the orbit of any nonidentity translation. On the corresponding four-dimensional permutation module the sum over three consecutive events is

    K = T_0 + T_1 + T_2 = J - I,   spectrum (3,-1,-1,-1).

The nonconstant subspace simultaneously carries the three nontrivial characters permuted by the rotation. This answers the representation part of Pass 13036. Selecting that triplet for D and the constant for Delta is compatible at this level. It gives no SO(10) embedding or mass mechanism. Equal event weighting gives K/3 as a mean. The sequential product is identity. A physical coupling to the sum still requires an additive observable or coherent mechanism.

## Programs with no externally supplied bond list

Use a four-defect payload with three addressed bonds. Route types 7 and 6 to bonds 1 and 2. Type 1 goes to bond 1 if d_(i+2)=s, otherwise bond 0. This reads one extra color. Each block gives 0, k copies of 1, then 2,1,2. With type 1 always sent to 0, the two gap gates for k=1,2 generate order 24. With the extra read they generate the full affine group of order 216 from the previous model.

[event_payload](event_payload.py) stores and replays a gap word for every homogeneous matrix in [the catalog](event_payload.json). With 14 gaps and j twos, n=58+j and B=70+j. For j=4,5,6 there are 72 distinct actions each, jointly all 216. This is sharp at fixed exchange length. The subgroup generated by elements of order dividing four is characteristic, has size 72 by enumeration, and all three moves have the same nontrivial coset by the three-cycle test. A word length fixes its coset.

This is a controlled permutation on the product space. The clock costs B exchanges. Actually applying one payload braid per event adds B attempted operations, with fixed payload kets possible. The coupling is an assumption. No hidden analog durations are required for the finite catalog. Program choice and readout phase remain initial and measurement conditions. The clock continues around the ring.

## Selecting a moving sector

Let L be the graph Laplacian, a sum over allowed arrows of the projectors up to normalization onto ket differences. Its kernel contains one constant per weak component. At twelve sites there are 5624 components and 5463 frozen singletons. Add a diagonal V counting pairs of simultaneously enabled forward bonds separated by one to three bonds, plus the same count for inverse matches. This uses at most seven consecutive colors. [event_selection](event_selection.py) checks the full graph. Among active components 161 survive radius one, 32 survive radius two, and exactly the 30 cycles survive radius three. A component survives precisely when V vanishes everywhere on it.

There is an exact selection with an activity reward. Let D count outgoing arrows. Set H = L + V - epsilon D with epsilon = 1/(2 n 43416^2) at n=12. Any penalized component has size M at most 43416. Join a site where V is positive to each vertex by a simple path. Cauchy-Schwarz bounds the squared amplitude at each vertex by M times the L+V energy, so that component has gap at least 1/M^2 above zero before the reward. D is bounded by n. Frozen states stay at zero. The cycle constants alone reach -epsilon since D=1 there. This is a finite-size existence bound with a small reward, no claim of a robust thermodynamic gap. An independent test using only forbidden windows finds width 11 necessary at n=12 for that diagonal filter with L.

A ground state is stationary. On the isolated histories the directed step itself is a unitary permutation and the Laplacian is 2I-F-F†. Continuous Hamiltonian evolution spreads in both directions. Static selection and directed exchange counting are distinct. Compare [Nagaj and Wocjan](https://arxiv.org/abs/0802.0886) on programs encoded by initial states.

## Three remaining physical tests

* [event_vacuum](event_vacuum.py) intersects all 2160 states with all 80 previously marked self-dual codes in their stored order. The best Golay intersection is 24 words, the best single-cycle intersection three. No whole cycle lies in any of these codes. General obstruction for any minimum distance above two follows immediately from the two changed sites.
* [event_angles](event_angles.py) uses the generated 44-address route for gaps (1,2) repeated four times. It fits logical two-level rotations for squared sines 1, 1/2 and 1/5 of the earlier 8/27 dilation. Inspect replay and bias_1e-4 in the JSON. A common additive timing bias produces errors around 0.012 in Frobenius norm. Durations are optimized externally. Singular-vector basis changes and full autonomous instrument synthesis remain open.
* [event_spectrum](event_spectrum.py) tests the symmetric strain of a collective displacement. For any nonzero wavevector the transverse traceless projector annihilates sym(q tensor u) identically since every term has a longitudinal leg. Four directions confirm this numerically. A tensor assembled that way cannot supply the two radiative polarizations. Independent tensor dynamics and universal coupling remain unestablished.

## Reproduction

Run each linked Python file from this directory with Python, NumPy and SciPy, redirecting stdout to a temporary JSON for comparison. Retain the earlier register and marked-code artifacts. The two exhaustive mask scans are the slowest. Numerical pulse fits can vary with the linear algebra backend. Compare replay residuals. The graph counts and programs use discrete checks.
