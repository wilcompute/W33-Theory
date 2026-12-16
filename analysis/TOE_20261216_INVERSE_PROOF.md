# Recovering the native marking from the eighth-order neutral response

16 December 2026. This is a finite, model-conditional inverse result. The inputs are the dimensionless order-eight **coefficients** for the 2,701 unordered regular dipoles on the native graph. Separating that order experimentally is an open problem. The decoder does not require absolute single-site energies. The thresholds were selected using the forward calculation for this marking. The tests are internal consistency checks, without a claim of generalization to unseen graphs.

## Inverse statement

Adopt the recurrence and large-component potential convention in [the previous analysis](TOE_20261216_FOUR_PLANES_AND_DISTANT_RESPONSE.md). Let D denote the eighth-order matrix before neutral compression. Every pair of distinct regular sites has a certified enclosure, conditional on the binary64 error model below for the adjacent sector. All numbers in this table are conservative outward bounds.

| Native relationship | Number | Off-diagonal response |
|---|---:|---:|
| Adjacent | 139 | above 1.1926 × 10⁻⁹ |
| Distance two via regular center | 391 | between 2.36 × 10⁻¹⁰ and 1.1743 × 10⁻⁹ |
| Distance two via low center | 18 | 14 negative, 4 positive, absolute value between 10⁻¹¹ and 1.1743 × 10⁻⁹ |
| Distance at least three | 2,153 | absolute value below 4.2 × 10⁻¹⁴, including 34 exact zeros |

[Inverse code](toe_20261216_inverse.py) · [Results](toe_20261216_inverse_results.json) · [Distance two](toe_20261216_second_results.json) · [Adjacent bounds](toe_20261216_near_bounds_results.json) · [Distant block](toe_20261216_far_results.json)

Suppose the supplied values are y(i,j) = Dii + Djj − 2 Dij plus additive errors of magnitude at most η = 10⁻¹². The diagonal can be arbitrary. No positivity assumption is needed. Put ε = 4.2 × 10⁻¹⁴. There are at most 16 exceptional entries in any row since at most 4 + 12 other vertices are within two steps.

1. Estimate Dii − Djj by the median of y(i,k) − y(j,k) over the 72 other k. At least 40 values are within 4ε + 2η of the target.
2. Estimate Dii by the median over j of half the sum of y(i,j) and that difference estimate. At least 57 of 73 values are within 3ε + 1.5η.
3. Estimate Dij by half the sum of both diagonal estimates minus half y(i,j). Error is at most 3ε + 2η. The program checks this margin against both thresholds for every interval.
4. Absolute value above 1.183 × 10⁻⁹ identifies an edge. Of the rest, absolute value above 10⁻¹¹ identifies distance two. The 139 regular links are now known.
5. Discard distance-two pairs already connected through a regular center. The leftover graph has six triangles. Adjoin one new site for each triangle and join it to the three members. This recovers 18 more links. The low sites reconstructed this way need no external labels.
6. Two-color this connected graph. Try the six bijections between the three new sites on either side. Require degree four and exclude 4- and 6-cycles by counting length-two walks and non-backtracking length-three walks. For a neighboring pair a 4-regular graph without squares has seven length-three walks, all with backtracking. For a nonneighbor there can be at most one length-three walk. Exactly one completion passes.

After comparison with the original labels the missing links are (14,68), (23,64), (34,77), corresponding to marks 59, 93 and 139. The comparison uses labels only after decoding. Ten permutations of interval inputs and two exact rational dipole simulations with arbitrary self terms passed. These simulations use enclosure endpoints and test the decoder, rather than measuring actual diagonal entries. Label permutations do not constitute independent physical samples.

## Forward calculation and checks

All amplitudes use eight signed harmonic insertions with weights (−1)^k/k². Use the earlier labeled vacuum recurrence. Divide by multiplicity factorials when summing ordered harmonics on each edge, or by the factorials of identical labels when summing multisets. The charge factor is the product of the two potential values with an overall minus on the energy coefficient. Reversal of all labels doubles a single choice of global sign.

The octagon kernel implies that a closed net is an integer potential difference. The [small-shore proof](TOE_20261216_FOUR_PLANES_AND_DISTANT_RESPONSE.md) bounds the support by four vertices after subtraction of a constant. The induced support is a forest. Each boundary edge costs a slot and each unequal internal edge costs another. Native low sites have degree three and no two are adjacent. Thus a connected four-site shore containing two regular sites costs at least eight and can occur only with two low sites and a common potential. A disconnected component containing a regular site costs at least four. For an adjacent pair, the minimum boundary is six, so no extra disconnected component can occur. For distance two the disconnected alternative is just two singletons.

[Finite-cutoff driver](toe_20261216_multi.py) and [C++ engine](toe_20261216_multi.cpp) enumerate all one-component shores and disjoint pairs costing at most eight. For cutoff K, coarea gives max |potential| ≤ floor(8K/3). Nonzero net edges receive every sorted partition into signed slots with the specified sum. Unused edges can carry any zero-sum multiset that fits. At least four net edges are present on regular charges, so no edge needs more than five slots. Matrices are accumulated by maximum absolute harmonic, then cumulatively summed. Every order at K=1 is compared with the earlier independent unit-harmonic archive. The binary archives contain V and A indexed by cutoff minus one, order minus four and two V indices. The supplementary native K6 archive contains just cutoffs five and six.

### Distance two

The [distance-two computation](toe_20261216_second.py) includes the two-star term even when sites share a neighbor. The earlier distant proof still applies to this term. The gap constant can be reduced to 23. The largest scaled unsigned prefix bound before rounding is r! (4/23)^r of the initial scale for depths 1 to 7, with enough slack for outward rounding. In the two-star term the omitted center has at least one external arm, preventing an extra partial closure.

With regular center the only further term is the connected equal-potential triple with eight boundary arms. Its exact rational is multiplied by ζ(28). For a low center the three-site boundary has size seven.

* Equal potentials require a split on one boundary arm. For h positive and signed a different from zero and h, the factor is (−1)^h divided by h^10 a²(h−a)². Global sign and the split factorial cancel. Sum through h=6 and |a|=96.
* Unequal potentials require one changed internal edge. Four exterior arms carry h, three carry k, with h−k on the interface. Include both orientations and use 2(−1)^h divided by h^7 k^5 (h−k)², summing h positive and |k|, h through 24.
* A second low leaf can attach to either regular endpoint. Each such four-site term has eight distinct arms and contributes another rational times ζ(28). Omitting this term led to a discrepancy with the separate finite-cutoff engine. Adding it changed the signs of four pairs, all incident on site 70.

These connected terms have no proper closed subword. In the split case the remaining singles force all or none, and neither split part supplies the whole harmonic. In the unequal case a proper closure using just one side would require the shared edge to carry the whole potential of that side. The other potential would have to vanish. The [integer path kernel](toe_20261216_second.cpp) uses floor and ceiling division. Binary reduction on the nine incident columns gives exactly the three star relations and minimum positive weight at least 46. For the split tail use the two-sided inverse-square sum below 10/3 beyond the h cutoff as an upper bound on the convolution. For small h, |h−a| ≥ (1−6/96)|a| outside the a cutoff. For unequal tails drop |h−k|⁻² and use the integral test. Seven gaps contribute a denominator of at least 46^7. The exact-cut ζ(28) interval sums nine terms and integrates from nine to infinity.

### Adjacent pairs

[Near driver](toe_20261216_near.py) specializes the full engine to jobs containing an adjacent regular pair. No shore larger than two can be disconnected here. All potentials have absolute value at most K because each group has a single unsplit exterior arm, including the low singleton in the unequal three-site case. Four-site shores are constant. At most three insertions occur on an edge. The cutoff-24 run evaluated 48,939,244 weighted multisets across all such jobs. The first four cutoffs agree with the independent full run to the comparison tolerance of 10⁻¹⁹.

[Bounds code](toe_20261216_near_bounds.py) uses these majorants. Write H(p) for the two-sided inverse-power sum bounded by retaining 1 and 2 then integrating from 2, and T(p,r)=2/((p−1)r^(p−1)). Use Z=10/3. For nonzero integer h the two-slot convolution is 2 Zexact/h² − 6/h⁴ by partial fractions with Zexact the two-sided inverse-square sum. Hence it is at most 2Z/h², and at most 5/3 uniformly by considering |h|=1 and ≥2 separately. For |h|≤K/2 the omitted convolution is bounded by 8 T(4,K) by union over the two slots. For three slots the corresponding bound is 3 times 4 times 2Z times T(4,K) by summing the remaining pair after fixing a large slot.

The cases below specify the seven contributions to the code's absolute weight and omitted weight bounds. Weights include the charge numerator.

* Equal pair, six arms, plus a cancelling pair on one of 151 other links. Use |h|⁻¹⁰ |a|⁻⁴ and divide by two.
* One triple split of six arms. The six choices cancel 3!. Five singles leave |h|⁻⁸ times a triple convolution. Above |h|=12 bound that convolution by Z².
* Two double splits give 15/4 times |h|⁻⁶ and two convolutions. Above |h|=12 use Z². Below, union the omitted split with the other convolution bounded by 5/3.
* Unequal pair. Three exterior arms on each side and the shared edge, with one of seven slots doubled. Without splitting the absolute weight is |h|⁻⁵ |k|⁻⁵ |h−k|⁻². If either potential exceeds 8, use the convolution ratio bound 2Z. Otherwise the split net has magnitude at most 16, so either large slot gives a factor bounded by 9 times the inverse fourth power. Union both choices and divide by 2!.
* Three vertices including one low, equal potentials. At most three choices per pair. Use seven possible doubles and |h|⁻¹⁰ on the remaining singles.
* The same triple with an unequal internal edge. Depending on which side is isolated, exterior powers after the numerator are (4,8) or (5,7). Drop the internal inverse square. At least one magnitude exceeds 12 on an omitted word.
* Six possible all-regular triples and at most three four-site shores. All eight arms are single, giving |h|⁻¹⁴ before gap factors.

Binary support enumeration gives minimum positive gap g=46. The binary kernels have the dimensions supplied by the indicated whole-star or whole-shore relations. These independent integral relations lift the binary kernels. Subtract them to divide an even vector by two repeatedly, proving the same lower bound on all nonzero integer gaps. For an omitted slot the difference of consecutive fluxes has norm at least 25 sqrt(g). At least one neighboring nonzero gap is at least 25² g/4. The argument applies within each recursion term since removing a closed subset does not change the flux.

An absolute path bound of 80,640 suffices. With no proper closure there are 8! paths. A proper partition must be 2+6 (a cancelling pair) or 4+4 (two regular singleton stars). A 3+5 partition cannot cover both regular endpoints. There are at most two cancelling pairs, sharing a slot in a triple, and at most two 4+4 partitions, from assigning shared arm labels. Three disjoint closed factors are impossible since two regular endpoints in one factor already cost six, and separate factors cost at least four each. Thus no proper closed sets are nested. For a proper closed subset of size r the normalization term can enter after j other slots have been removed, j from 1 through 7−r. Its fully expanded upper count is (8−r)! r! per j. Summing both sides gives 8,640 per 2+6 partition and 3,456 per 4+4 partition, even without discounting paths that close early. This gives 64,512 or less before relaxing to 80,640.

The rounding allowance uses ordinary IEEE binary64 or better, default round-to-nearest, without fast math. Each path has seven inverse gaps, at most eight slot factors and a subset recurrence with 256 states. Integer gaps are exact. Even allowing 100,000 operations on an individual term, the serial accumulation of fewer than 49 million evaluations and final conversions stays below 200 million rounding factors on any path. The absolute-path estimate uses gamma = 200000000/(2^52−200000000). Integer intermediates fit their types and nonzero factors are far inside normal range. The resulting common tail radius is below 7.200 × 10⁻¹¹ and the rounding allowance below 5.432 × 10⁻¹². The minimum lower bound is above 1.1926 × 10⁻⁹. No claim of machine-checked proof is made.

The 74 diagonal entries have finite-cutoff estimates. Their omission prevents an all-harmonic inertia statement for the full matrix. The inverse argument cancels unknown diagonal terms without extrapolating them.
