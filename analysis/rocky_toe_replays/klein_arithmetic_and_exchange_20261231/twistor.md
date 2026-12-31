# A native optical twist between split and elliptic finite twistor geometry

## Provenance and scope

Prior work already established PG(3,2) and the 35 projective Klein lines, the 28 Conwell complements, and finite twistor transforms. Relevant repository archaeology includes `analysis/w33_BREAKTHROUGH_41_PG32_klein_quadric_audit.py`, `analysis/2026-10-28_f2_klein_native_gauge_bridge.md`, `analysis/2026-10-28_twistor_klein_AG_CSS_six_frontiers.md`, `analysis/2026-10-29_klein_e8_hamming_twistor_transform.md`, `analysis/2026-10-29_doily_polarity_twistor_involution.md`, `analysis/PASS363_367_QR_CLIFFORD_REFINEMENT_SYNTHESIS.md`, and `analysis/w33_20260924_hermitian_3p1_spread_bridge.py` (a distinct q=3 Hermitian/elliptic spread construction already cited in Forty Points). The preceding Life v0.128 provided the actual torus-pair/antiflag and partition/Klein correspondence; the next optical-Majorana pass gave 28 four-pair contexts and their rank-seven quartic selection. We reconstruct the Heawood rotation systems, optical contexts and winding rank independently. The new result is a finite twistor **switch on the actual eight torus labels**, complete Hermitian line incidence, and an exact stroboscopic ambiguity and all-q null-walk obstruction.

Literature context: the classical Klein map between Q^-(5,q) and H(3,q^2) is used explicitly in [arXiv:2104.07999](https://arxiv.org/abs/2104.07999), while [Bamberg and Lee, arXiv:1608.03055](https://arxiv.org/abs/1608.03055) specify the Hermitian generalized quadrangle and its dual. The real split Plücker metric and twistor extension are treated in [arXiv:hep-th/9302073](https://arxiv.org/abs/hep-th/9302073); Hermitian Grassmannian codes in [arXiv:1804.03024](https://arxiv.org/abs/1804.03024). Uniform mixing of other graphs is an established subject, e.g. [Ahmadi et al., arXiv:quant-ph/0209106](https://arxiv.org/abs/quant-ph/0209106). Classical facts are credited; this is not a priority claim over these general results.

## 1. A four-by-four event patch from every pair of tetrahedral halves

Let V=F2^8_even/<11111111>, retaining the eight unoriented Heawood torus address labels. Write x as an even subset modulo complement. Its quadratic form q(x)=|x|/2 mod 2 has polar form B(x,y)=|x∩y| mod 2. Its 35 nonzero singular points are the complementary four-subsets, and its 28 nonsingular points are actual optical pair labels (two-element subsets).

Choose any one singular point u (a partition A|B of the eight addresses into two sets of four). Treat this point as the finite conformal infinity. The 16 singular points satisfying B(u,x)=1 are represented uniquely as

    x(a,b) = {a} ∪ (B \ {b}),   a∈A, b∈B.

Using the representative with exactly one address in A gives a canonical 4×4 event chart. For two distinct events x(a,b),x(a',b'), they are null-related exactly if a≠a' AND b≠b'. Thus the graph is the complement of the 4×4 rook graph, with strongly regular parameters (16,9,4,6) and spectrum 9^1,1^9,(-3)^6. This is a concrete split determinant-null geometry with two four-address axes; it is not identified with the physical electromagnetic light cone.

Label the addresses in each half by F2². For a difference (a,b), the induced quadratic form is

    Q_s(a,b)=N(a)+N(b),    N(x,y)=x+y+xy.

The two anisotropic binary norm planes sum to a split four-dimensional quadratic form. Equivalently, by a change of basis it is the determinant of a general binary 2×2 matrix. The familiar real split form of the determinant has two positive and two negative directions; finite binary fields themselves have Witt types, not ordered-real signatures.

## 2. A three-path optical label changes the real-form analogue

For a nonsingular optical pair v, set q_v(x)=q(x)+B(v,x). Translation of the quadratic Gauss sum (or elementary Arf theory) changes the sign because q(v)=1; q_v is the elliptic six-dimensional form. Its nonzero zero set Q_v has 27 points, exactly 15 shared with the original 35 Klein points. These are standard quadratic-refinement identities. The novelty here is the link to the *same toroidal event chart* and its physically motivated optical probes.

The chosen infinity u remains singular for q_v exactly if B(u,v)=0. Among the 28 actual optical pair labels, precisely twelve meet this condition: v lies entirely in one tetrahedral half. The bijection from the split affine chart to its elliptic counterpart is explicitly

    F_{u,v}(x)=x+B(v,x)u.

Indeed q(F(x))=q(x)+B(v,x)B(u,x)=B(v,x) and B(v,F(x))=B(v,x), while B(u,F(x))=1. For x,y in the chart the new polar pairing is

    B(F(x),F(y))=B(x,y)+B(v,x)+B(v,y).

This is exactly Seidel switching of the unsigned null graph across the cut determined by B(v,x). If v lies in A, the cut consists of two entire rows against two other rows, since B(v,x(a,b))=1_{a∈v}. If v lies in B, the cut is the two columns indexed by v versus the other two. Opposite tetrahedral edges (complement pairs within the same half) give the same cut, because they differ by u and B(u,x)=1 on the chart. Hence twelve probes realize six distinct cuts: three row cuts and three column cuts.

The switched graph is the Clebsch graph, strongly regular (16,5,0,2), spectrum 5^1,1^10,(-3)^5, and is triangle-free (Witt index one in the affine quadratic form). The split graph has triangles and two null plane rulings. All 420 eligible (u,v) choices / 210 inequivalent cuts verified. Products of the six elementary cut characters generate all 16 affine-linear sign characters modulo global sign. Of these, ten yield the split type (the identity plus nine row-and-column combinations), six the elliptic type. This is an explicit toroidal realization of the known binary four-dimensional quadratic refinements.

## 3. Actual Hermitian 2×2 twistor geometry, not only a graph

A row cut changes Q_s(a,b) into Q_e(a,b)=N(a)+ell(a)+N(b), where ell is a nonzero binary linear functional; a column cut swaps the roles. The two nonzero zeros of N+ell form a hyperbolic basis. The other two-bit factor is exactly F4 with norm z z^2. Thus the new metric is explicitly

    Q_e(r,s,z)=rs+z z^2=det [[r,z],[z^2,s]],  r,s∈F2, z∈F4.

In every switched chart construct this coordinate isomorphism rather than infer a Hermitian interpretation from counts. For the Hermitian form on F4^4, h((a,b),(c,d))=a†d+b†c with a,b,c,d in F4², its maximal totally isotropic graph lines are

    L_X = {(a,Xa): a∈F4²},   X=X†.

The determinant-null adjacency has exact geometric meaning: different graph lines L_X,L_Y meet in a unique projective twistor point iff det(X−Y)=0. Enumerating the full 85 projective points gives 45 Hermitian isotropic points and 27 maximal totally isotropic lines, each containing five points, each isotropic point lying on three lines.

The explicit affine graph-line mapping extends uniquely to the remaining 11 Klein points by their 16-component affine neighborhood signatures. The vertical twistor line (a=0) corresponds to u, and all other ten boundary elements match individually. For *each* of the 420 charts the complete 27-point incidence is preserved: 147,420 pair intersection tests; 18,900 polar-line triples mapped to triple-concurrent Hermitian twistor lines; 50,400 affine pair determinant/incidence checks. This realizes the classical duality Q^-(5,2) ↔ H(3,4) for every admissible actual toroidal optical switch. It is stronger than assigning a count of 27 to E6 matter, and still does not derive chirality, local Lorentzian dynamics, or the holomorphic Penrose transform.

## 4. Connection to the integer winding/optical context obstruction

Independently reconstruct the eight unoriented face systems by enumerating all 16,384 rotation systems, the 28 optical antiflags by their actual three shortest paths, and the corresponding four-pair matchings by mapping shared six-cycles to their two tori. On each 4+4 partition compute the ternary winding span rank using the actual chord/face incidence.

On all 21 rank-seven winding partitions, exactly four of the twelve admissible central optical labels have their entire four-pair native commuting matching compatible with that infinity, i.e. every pair of the matching lies inside one half and no pair crosses the partition. They are exactly two opposite-edge pairs, one row cut and one column cut. These yield two independent native-context-compatible elliptic twists; their product returns a split form. On all fourteen rank-eight (index-seven in the earlier integer computation) partitions, none of the twelve admissible optical labels has its full native matching respecting the same partition. Thus six abstract elliptic chart cuts always exist, but access through the *entire native four-pair context* discriminates the winding classes: two context-compatible cuts in each rank-seven chart, zero in each rank-eight chart. This does not prohibit other supplied coherent control methods (including the prior optical-marker/Majorana interaction).

## 5. A discrete signature ambiguity: equal ticks, different null locality

Let A_s and A_e be the split and elliptic unsigned null-graph adjacency Hamiltonians, and S=J−I−2A the Seidel matrix. For each admissible cut there is a diagonal sign matrix D such that S_e=D S_s D. Both S obey S²=2S+15I and spectrum (-3)^10,5^6. Thus the dense signed Hamiltonians S produce exactly gauge-equivalent dynamics at **all** times, with each off-diagonal transition probability sin²(4t)/16. This is a supplied dense signed comparator, not a null-local physical field.

Unexpectedly, even the strictly null-supported **unsigned** Hamiltonians produce identical integer ticks up to that same local phase convention. The three eigenvalues give the exact identity

    exp(-i π A/4) = exp(-i π/4) (I-S)/4

for either graph, including the different uniform-mode eigenvalue. Therefore

    exp(-i n π A_e/4) = D exp(-i n π A_s/4) D     (integer n).

At the one-tick time all transition probabilities equal 1/16; 107,520 entries of the intertwining and 215,040 mixing probabilities checked over the 420 choices. Nonetheless, at generic sub-tick times null locality differs and is operationally detectable: at t=.25, in the sample chart the split return probability is .6132113 versus .7291985 elliptic, with total variation .2248401 for the full event distribution. The short-time return coefficients are different vertex degrees (9 vs 5); both signed dense walks give identical probability distributions independently of time. Thus knowing only a repeatable exchange-tick unitary cannot determine which null graph was traversed, even requiring the Hamiltonians to have nonnegative, equal-strength, null-supported hopping. This complements the prior positive-local-Hamiltonian branch ambiguity, now a finite **signature/Witt-type and locality** ambiguity. A finer clock, calibrated Hamiltonian perturbations, or independent incidence readout is necessary.

## 6. Why the binary uniform-mixing mechanism fails for every q>2

Let Q be a nondegenerate four-dimensional quadratic form over F_q of split (+) or elliptic (−) Witt type epsilon=±1. On the additive event group F_q^4 consider equal null hopping A via all nonzero Q(x)=0. Its degree is

    k=q³+epsilon q²−epsilon q−1.

For nontrivial additive character labelled by xi via the nondegenerate polar form, sum over t∈F_q^× to impose Q=0. Completing the square reduces the inner quadratic Gauss sum to epsilon q² times the phase psi(−Q(xi)/t). The Gauss sum is elementary: a hyperbolic pair contributes q, while the anisotropic norm plane contributes 1+(q+1)sum_{a≠0}psi(ta)=−q. The Fourier spectrum is therefore

    r=epsilon q(q−1)−1  (multiplicity k, nonzero dual null),
    s=−epsilon q−1     (multiplicity q⁴−1−k).

For U=exp(−itA), the nonneighbor amplitude c is constant because the adjacency algebra has three eigenvalues. With f_j=exp(−itj), spectral interpolation gives

    c=[f_k−f_s−(f_r−f_s)(k−s)/(r−s)]/q⁴,
    (k−s)/(r−s)=1+epsilon q.

Consequently |c|≤(2q+2)/q⁴ split, and |c|≤2q/q⁴ elliptic. For all prime powers q≥3, both are strictly below 1/q², the amplitude magnitude required for an exactly uniform column. **Equal-strength strict null-local hopping on either of these four-dimensional event spaces cannot ever mix exactly uniformly unless q=2.** This is an all-time elementary bound, not a finite scan. Exact Fourier spectra and independent inverse-FFT amplitude formulas were checked over primes 2,3,5,7,11 in both Witt types, 80 time/control cases, worst formula discrepancy 4.80e−16. For q=3 the upper nonneighbor amplitudes are 8/81 split and 6/81 elliptic, both below the uniform 1/9 value. This rules out only equal-strength undirected null hopping; complex phases, added controls, different local generators, or physically realistic relativistic propagation are not excluded. Uniform mixing is not a necessary feature of light.

## 7. Finite causal orientation obstruction

The five nonzero null increments of the Hermitian binary chart are five four-bit vectors with sum zero, every four independent (verified). This is precisely a folded five-cube generator system. Each nonzero additive translation has order two: a translation-invariant directed null step is its own inverse and forces a two-cycle. There is also a five-step null closed loop using all directions once. More generally over any finite F_q the additive group has characteristic p, so repeated application of a nonzero translation closes after p steps. No nontrivial finite translation-invariant causal partial order can be inferred from such steps. One can add an unbounded exchange-count lift to orient these cycles, but that is additional clock structure. The finite split/elliptic distinction specifies null incidence, not the ordering of events in physical time.

## Replay

Run `OPENBLAS_NUM_THREADS=1 python twistor.py > replay.json` and compare with twistor.json. The source is standalone, reconstructs all Heawood face systems/optical contexts/ranks and Hermitian GF4 geometry, and reads no prior certificate. Matrix and incidence equalities and the chart type census are exact; quantum walks use NumPy eigensystems and FFT with explicit tolerances. No physical light speed, Lorentz signature over the reals, gravitational dynamics, elementary propagation law or hardware implementation is claimed.
