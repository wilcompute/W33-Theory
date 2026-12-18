# From the 128 Golay completions to a distinguished Monster lift

All script names below carry the prefix toe_20261218_. The input is the fixed cut and ordered list from golay_bridge.py. This pass continues commits 167d789a7 and b19e7bf33. It uses the explicit Monster arithmetic of mmgroup 1.0.8. See the [API](https://mmgroup.readthedocs.io/en/latest/api.html), [character methods](https://mmgroup.readthedocs.io/en/latest/applications.html), and [Moonshine codes](https://arxiv.org/abs/1005.1144).

## What lifts

Each completion is a copy of the extended Golay code. Its permutation automorphisms preserve the corresponding Leech lattice, so the coordinate stabilizer acts in Co₀ and faithfully in Co₁. We study the **specific** lift to the Monster over this Co₁ image in the centralizer of a 2B involution, with normal extraspecial kernel Q of order 2²⁵. A section means a homomorphism right-inverse to that projection on the specified subgroup. Other embeddings need not obey this test.

mathieu.py aligns the octad incidence graph with mmgroup coordinates and verifies the full binary code. monster.py first tests the Parker-loop extension by the Golay cocode. extraspecial.py and central.py allow the larger Q and first test modulo its center. A failed quotient test proves a failed full lift. Relative to the 192 cut symmetries only the orbit of 24 completions passes. Its stabilizer is elementary abelian of order eight. All nine other orbits fail even modulo the center. The 128 Parker sections up to cocode conjugation for this one stabilizer are a different count from the 128 Golay completions.

There is an important dependence on the symmetry being imposed. The complete coordinate group preserving the collection has order 1536, acting with image 768. In envelope.py the multiplicity-colored octads give an upper bound and generator checks recover equality. The four orbits have sizes 48,48,16,16. Each contains a failed cut orbit, so **no enlarged stabilizer splits**, by restriction and conjugacy. Even the successful 24 sit in a 48 together with two failed twelves. The criterion cannot select a physical vacuum by itself. The successful 24 have CSS distance two and the cut group acts on them with image 96. Its physical coordinate action is faithful, so the two sets of size 24 are inequivalent.

landscape.py also tests the K12 suggestion from Pass 12982. Every order-three coordinate element of both groups has cycle shape 3⁸. The 1⁶3⁶ shape needed for the cited rank-twelve coinvariant construction is absent here. This leaves open the larger Conway group. The intersection dimensions of the Golay codes range from 6 to 11 off diagonal. Intersection dimension 11 gives 24 square components and 32 isolated vertices. The 32 isolated vertices are precisely the distance-four completions.

## Independent lift enumeration

fusion.py uses the three commuting involutions stored in monster.json and redoes the calculation from their presentation. Write V=Q/Z(Q). For modified generators vᵢgᵢ the linear tests are (1+gᵢ)vᵢ=0 and (1+gᵢ)vⱼ=(1+gⱼ)vᵢ. The solution dimension is 31, simultaneous conjugation supplies 15 dimensions, and the fixed subspace of V has dimension nine. We obtain 16 free binary parameters modulo conjugation in the quotient.

For each parameter the remaining squares and commutators are central. In ordered extraspecial coordinates these are quadratic functions of the parameters. Testing zero, the basis and all pair sums proves they vanish identically. Commutators with the fixed subspace vanish by the analogous linear check. The eight choices of central signs are therefore inequivalent under Q. There are **2¹⁹ = 524288 sections modulo Q-conjugacy** over the fixed labeled subgroup. This is not a count of Monster conjugacy classes.

For each nonidentity element we eliminate the image of 1+g by Q-conjugation, keep the central correction by quadratic interpolation and evaluate the ordinary 196883 character on the reduced representatives. Traces 4371 and 275 distinguish 2A and 2B. All 31 observed patterns have directly rechecked witnesses. All 17 cases with four 2A elements were individually multiplied and checked in the Monster.

| number of 2A elements | Q-classes |
|---:|---:|
|0|447121|
|1|72764|
|2|4070|
|3|316|
|4|17|

Exactly one of the 17 has its four 2A labels forming the complement of a line in the Fano plane. In binary generator coordinates those labels are 1,2,5,6. The other three labels 3,4,7 are 2B. The invariant criterion is that no two distinct 2A labels sum to another 2A label. A representative, in mmgroup syntax, is

    M<d_5c5h*p_2381595>
    M<d_2b8h*p_174184886>
    M<d_5e8h*p_227720235>

The eight character multiplicities on restriction are 26899 for the trivial character, 22528 for character 3, and 24576 each for the six others. Character 3 is the unique linear functional taking value one on the four 2A labels. This distinguished pattern requires the additional no-line criterion. Counting fixed dimensions alone does not distinguish the 17.

## The actual 48-axis frames

abelian.py finds the 1024-element Q centralizer of the lifted eight. It is elementary abelian. Together they give a rank-13 elementary abelian group E. Direct character evaluation on all 8192 elements gives 336 of type 2A and 7855 of type 2B plus identity. The Walsh transform has nonnegative integer multiplicities, including trivial multiplicity 467.

In the Moonshine correspondence commuting 2A involutions with product 2B give orthogonal Ising axes. frames.py joins two labels when their product is instead 2A, so an orthogonal set is independent. Identical open neighborhoods partition the 336 vertices into 84 independent fours. The reduced graph has three components. Each has eight maximal seven-cliques, each vertex belongs to exactly two, and adjacency is precisely intersection of those pairs. This explicitly identifies three triangular graphs T(8). The largest disjoint collection of edges in K₈ is a perfect matching. Taking all four vertices of each selected class gives 16 axes per component. Thus the exact number of 48-axis frames **inside E** is

    (7 × 5 × 3 × 1)³ = 1,157,625.

The distinguished four axes prescribe two edges in each of two components. Exactly 3 × 3 × 105 = 945 frames contain them. frame_check.py constructs one such set with mmgroup Axis objects and checks all 1128 pair products are 2B and all scalar products vanish modulo 15. The product class is important because a zero scalar product modulo 15 alone is insufficient.

frame_codes.py computes binary incidence codes by restricting the characters of E to the 48 labels. Each possible character on the span extends to E. Equivalently a codeword records which Miyamoto involutions act by minus one. In the standard framed-VOA setting these are the 1/16 supports. The counting argument itself only uses binary linear algebra. The script checks divisibility by eight and finds **32 weight enumerators**, not necessarily 32 equivalence classes. Ranks range from 7 to 13. Exactly 414208 frames span all of E and have weight counts 1,18,687,6780,687,18,1 at multiples of eight. Only seven have rank seven. Their three weight-16 words partition the coordinates and four further generators give all 16 affine labels on each block. Thus these seven have three affine function blocks with a shared linear part and three independent constants. None of the seven contains any of the distinguished four axes. This prevents conflating the simplest code with the selected seed.

## Quantum computation

The 128 completions use 48 distinct ten-dimensional CSS check spaces B. In switch.py all 1128 unordered pairs can be switched by changing checks without measuring a logical observable. The test is that the rank of the cross pairing equals ten minus the intersection dimension. Binary transport around every cycle is trivial, also on the 24 distance-four nodes alone. Indeed all share the same logical quotient P-perp/hull(P), where P is the 14-dimensional punctured image. It maps isomorphically to B-perp/B by inclusion. Merely changing these checks does not supply non-Clifford holonomy.

There is another route with extra resources. rotation.py uses the distance-four logical.json encoding. Every one of the 120 four-qubit Hermitian Paulis with an odd number of Y factors has a physical representative of odd weight n=9 or 11 whose single-site syndrome columns have rank n−1. The columns sum to zero. Each syndrome therefore corresponds to just two complementary subsets. After applying exp(i x P_j) on each occupied physical qubit, measuring the syndrome and correcting the smaller subset of size k, the branch is proportional to

    cos(x)^(n−k) sin(x)^k I + i^(n−2k) cos(x)^k sin(x)^(n−k) P.

The saved sign converts the physical product to the canonical logical Pauli. Choose the sign of x accordingly. The relative phase is imaginary, so every branch is unitary after normalization. A failed angle is known and can be corrected by targeting the residual modulo a Pauli frame. feedback.py tests this with ideal input-independent branch probabilities. At each step it selects the most probable target branch among k=0 through floor(n/2). For residual tangent magnitude in [0,1] the k=0 success probability decreases and the central branch probability increases. Their endpoint bounds at the stored breakpoint give uniform positive lower bounds, so ideal retries terminate almost surely. For a π/8 target the 5000-shot means were 3.13 and 3.44 rounds respectively. The exact, much looser worst-case expectation bounds are 160 and 620 rounds.

A fourth logical qubit in the +1 eigenstate of Y allows an even-Y data Pauli to be multiplied by Y on that ancilla. This supplies arbitrary Pauli rotations on the other three qubits. The procedure uses tunable physical non-Clifford rotations, ideal syndrome measurements and feedforward. It is neither a transversal T nor a demonstration of fault tolerance. Physical errors during those rotations can be mistaken for the intended branches.

## Parallel physics review

Pass 12982 rejected the tested K3 flavor model and reported a prior-sensitive penalty with very low effective sample size for parity. Its neutron EDM estimate used a model loop function. Those are limited negative results, not experimental exclusions of every possible texture.

**A generic explanation of the numerical F-flat result.** Fix a finite complex linear space of homogeneous cubic singlet polynomials. Off its common base locus Bertini's theorem makes a generic member smooth as a projective hypersurface. Euler's identity implies any nonzero solution of all F equations is a projective singularity. Therefore every member of that same linear system vanishes there, including a Yukawa coefficient in its span. Adding D equations cannot remove this obstruction. This is a statement about generic independent coefficients in the chosen space. It does not apply automatically to a restricted symmetry family and a Yukawa outside its span. See [Bertini theorems](https://encyclopediaofmath.org/wiki/Bertini_theorems).

**A conditional way around it.** multiplicities.py keeps repeated fields that a dictionary keyed only by weight can hide. In the six Pass 12982 samples there are 21, 81, 60, 30, 36 and 30 distinct charge-neutral triples with three distinct weights and at least two copies per weight. flat_test.py chooses two copies per weight. Setting their coordinates to (1,−1) in each pair cancels the Cartan D terms at zero FI. A cubic of copy sums has zero gradient while the product of differences is eight in these unnormalized coordinates.

character_test.py strengthens this toy example. Assume three independent copy exchanges. Assign the active differences independent characters whose sum is β=3, the distinguished functional above. All other singlets are taken invariant, the superpotential neutral under these extra exchanges and the bulk matter cubic of character β. There are four unordered independent character triples. On the active slice the three weights have rank two and sum zero, so neutral powers must have equal exponents. For pure σ insertions the prior rotation rule requires total degree 3 mod 9. The product of the three differences can multiply the bulk cubic at degree three. For a pure singlet term the common exponent must also be even. The first possibility is (4,4,4), degree twelve. The script also checks first derivatives involving one inactive neutral-character σ or σ² field with the previous local shell bound, through twelve active insertions. None is allowed for the six witnesses. The degree-twelve term itself generically lifts the proposed direction. This is a conditional suppression mechanism, not an exact all-orders vacuum, normalized Yukawa or derived action of the Monster on matter. Existence of copies does not establish exchange symmetry, especially across distinct loci. Nonabelian conditions, geometric projections, other sectors and kinetic terms remain open.

**A separate time-dependent gravity check.** collapse.py evolves a weak Gaussian scalar in spherical polar-areal Einstein gravity, G=1, with central proper time. With A=1−2m/r, u=−δ and c=A exp(u), it integrates u'=4πr(φ'²+Π²), m'+u'm=ru'/2 and evolves φ̇=cΠ, Π̇=(r²cφ')'/r². This uses the standard field equations as inputs. See the [scalar collapse review](https://link.springer.com/article/10.12942/lrr-2007-5). At t=3 relative outer mass drift falls from 8.11×10⁻⁴ at 200 intervals to 1.27×10⁻⁵ at 1600. The independent momentum residual falls from 2.67×10⁻⁵ to 4.19×10⁻⁷. Peak compactness is about 0.0102. No horizon forms in this short weak-field run. This does not derive gravity from the finite model.

## Reproduction

Use a disposable checkout with the previous results present. The Windows calculations used Python 3.13, mmgroup 1.0.8 and igraph. The server tests use NumPy, SciPy and SymPy. Leave asserts enabled. In analysis run toe_20261218_fusion.py, axes.py, abelian.py, frames.py, frame_check.py and frame_codes.py in order. The axis and fusion scripts use the same reference generators as monster.json. The first maximum clique found by an independent search can differ from the archived frame. The explicit witness in frame_check.py remains verifiable. Run landscape.py, switch.py, rotation.py, feedback.py and collapse.py separately. The multiplicities script runs the earlier repository model generation, then flat_test.py and character_test.py use its data. Some prior imports regenerate adjacent files. The earlier Monster harnesses asked about a much larger group. This computation asserts no embedding of the entire vacuum group into the Monster.
