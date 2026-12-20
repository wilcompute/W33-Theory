# Two spinor slots, two signs and a spacetime obstruction

December 19, 2026. Extends [ONE_GATE](ONE_GATE.md) at f2dc480f9. This directory uses the same trace metric, Jordan product, row action and cover numbering as [SPIN_SIGN](SPIN_SIGN.md). Each JSON is the stdout of the same-stem Python script.

## 1. Minimal binary support for dense exceptional control

In the chart (a,b,1), take a,b to be octonions whose 16 coordinates are zeros or ones. The point is p = yy†/h, y = (a,b,1)ᵀ and h = 1 + |a|² + |b|². Index slots from zero. Split the slots into two sets according to element 32 on the spinor.

* Negative slots are 0–3 and 8–11.
* Positive slots are 4–7 and 12–15.

For all four embeddings, **a two-slot seed gives compact E6 density exactly when the slots have opposite signs**. There are 64 such pairs among 120. One occupied slot never suffices. This is a minimum for this binary chart and this gate family.

If all occupied slots agree in sign, either 32 or 3 fixes the spinor. The upper block is quadratic in it, so the entire point is fixed. That nonscalar central involution then commutes with G and the added gate, precluding density in the irreducible 27. This also excludes the zero-slot point.

For the positive result two_seed.py reduces the mixed cases to eight G orbits per embedding. All use h=3. It checks the two-frequency rotation identities of ONE_GATE for products of conjugated Peirce reflections with nonintegral trace. These supply continuous commutator directions in the closure. Conjugation by G and the original reflection gives rank 52 modulo 1009 in every representative. This lower bound saturates the F4 dimension. F4 transitivity transports the order-four gate to the previous certificate, giving compact E6. The initial point (0,4) needs only 10,35,41,52 directions on successive passes. small_seed.py separately measures Jordan closure over the finite field. Jordan closure alone is not used for the Lie density argument.

The phase can be characterized without fitting an angle. Require a unitary scalar on each Peirce space that squares to the Peirce reflection and preserves the cubic. On the eigenvalue 1, 1/2 and 0 spaces write its phases as a,b,c. The two nonzero cubic types impose ac²=1 and b²c=1. The square rule imposes a²=c²=1 and b²=−1. Therefore (a,b,c)=(1,±i,−1). The two choices are inverses. The rule still assumes a rank-one point, this square root operation and the Peirce decomposition. Every G-invariant point gives a commuting gate, so no equivariant selection of a single fixed point solves this.

### Correction to the physical interpretation

For (0,4) the upper block has twice-time 2, spatial current (2,0,...,0), and projected mass squared zero in the marked cut. For (0,12) twice-time is also 2 and all the spatial current lies in an omitted direction, giving projected mass squared 4. The 64 mixed seeds split 32 and 32. The old positive-mass statement for full **linear** span stands. Dense generation can use iterated conjugations even when linear span is deficient. Consequently a nonzero projected mass is unnecessary for dense generation. The numbers have no physical units.

## 2. Which gauge symmetry survives?

The repository already covers the F4 selector and its representation limitations in [the November selector](../../analysis/2026-11-18_Albert_qubit_qutrit_SM_selector.md) and the family construction in [the bi-Cayley analysis](../../analysis/2026-11-18_biCayley_Peirce16_SM.md). Compare [Todorov](https://arxiv.org/abs/1911.13124) and [Krasnov](https://arxiv.org/abs/2209.05088). Our tests add the actual signed action and its spacetime cuts.

gauge_intersection.py solves rational linear constraints on the 52 real derivations. Stabilizing a complex H3 slice setwise leaves 16 dimensions. Fixing E33 alone leaves 36. Imposing both gives 12 with derived dimension 11. Requiring both signs as well gives 8 with derived dimension 6. Adding the first mixed point leaves two commuting directions. All 64 mixed points give stabilizer dimension two after the signs. All 96 height-seven witnesses give zero. These statements concern F4. The compact E6 calculation also counts three extra imaginary directions after imposing the slice, E33 and signs, lost for the first mixed point.

### The alternative Spin(10) route

spinor_selector.py uses the compact Spin(10) fixing E33 in E6. Its generators are the 36 spatial rotations and nine imaginary boosts. Element 35 is the spin sign, and 32 splits the vector ten into six plus four. Their connected joint centralizer has algebra so(6) + so(4), dimension 21. A compatible pure spinor fixed as a vector defines SU(5) and a complex structure respecting this splitting. Intersecting gives S(U(3) × U(2)) at the connected group level by the usual SU(5) and Pati–Salam construction. Calculations here verify the Lie action. They do not classify disconnected components.

For complex spinors e_i + i e_j, i<j, we tested vanishing of sᵀs and all nine sᵀγs. The census is

| Pure | Equal sign | Count | Stabilizer dimension |
|---|---|---:|---:|
| yes | yes | 24 | 12 |
| yes | no | 32 | 6 |
| no | yes | 32 | 9 |
| no | no | 32 | 6 |

For slots 0 and 2 the unique central generator normalized to Q=6Y acts on the spinor with charges and multiplicities (1:6), (−4:3), (2:3), (−3:2), (6:1), (0:1). The vector has a triplet pair at ±2 and a doublet pair at ±3. The remaining coordinate is neutral. charge_channels.py checks the eigenprojectors by annihilating polynomials and traces. This is one family representation with a neutral singlet. A chiral four-dimensional field theory has not been constructed.

For that selector, acting on all 27 components,

    exp(i π Q) = element 3 = element 32 times element 35.

vacuum_scan.py checks the 24 compatible choices. Twelve use element 3 and twelve use 32. The third entry of each vacuum record gives that element. The hypercharge matrices are distinct. The original spin sign distinguishes the two parity lifts. A dense mixed two-slot generator and an equal-sign pure vacuum obey different selection conditions. They cannot be identified just because both have two slots.

### What the cubic actually couples

Restricting the polarized norm to 10 × 16 × 16 gives nine nonvanishing charge channels in the selected basis. In conventional left-handed notation the doublets couple to QL with up or down conjugate quarks and to the lepton doublet with the charged or neutral conjugate singlet. Here QL denotes the quark doublet. The remaining five channels have vector charge ±2. They include two quark doublets together and a quark doublet with a lepton doublet. Thus the parity identity by itself cannot eliminate potential baryon-number problems. The computed ranks refer to the vector leg of each channel. Physical rates need a mass spectrum and dynamics.

## 3. The three slices and the Lorentz conflict

three_axes.py cycles the three quaternion units on both quaternion halves. The resulting order-three Jordan automorphism preserves both signs. Only 16 elements of the original group remain in its conjugated intersection in the tested first embedding. The three nine-dimensional coordinate slices share six dimensions and span fifteen. Imposing their three corresponding pure vectors successively gives dimensions 12,6,6. This cyclic operation is insufficient to establish Spin(8) triality or three independent matter families.

For the marked pure vector the full compact E6 Lie centralizer of the gauge algebra has dimension five with three derived directions. Even its complexification has insufficient dimension for the complexified Lorentz algebra of dimension six. Directly, the ten real boost triples of ONE_GATE tested against the 24 gauge choices give 48 cases with four commuting gauge directions and 192 with three. No case preserves all twelve. This is an obstruction to treating both actions inside the same exceptional algebra as independent spacetime and internal transformations. It does not exclude a distinct geometric frame or larger representation.

## 4. Geometry from a varying plane

plane_gravity.py differentiates the orthogonal projector onto a graph over a spatial three-plane in R9. At the horizontal plane write B_i for the six by three derivative in direction i. The projected curvature is B_iᵀB_j−B_jᵀB_i. A graph field has 18 coordinates and 54 spatial first derivatives. Integrability of the graph as the tangent field of a local height function requires symmetry of the two tangent indices, leaving 36 first-jet components. A tested flat connection violates this symmetry. The normal curl is an embedding obstruction. Intrinsic torsion needs a coframe, and the induced Levi-Civita connection has zero torsion.

Six rank-one second fundamental forms vvᵀ, with v the three coordinate axes and three pair sums, span all symmetric spatial tensors while giving zero intrinsic curvature. The curvature derivative has rank six. bending_chart.py integrates this local construction. At each stage replace the component r along a unit direction by sin r and add the new orthogonal coordinate 1−cos r. Each bend preserves the metric because cos² r + sin² r = 1. At the origin the six second forms are the normalized dyads, hence independent on a neighborhood. All 729 sampled points passed the metric, normality and Gauss checks.

With a linearized Einstein operator supplied as an additional assumption, the induced spatial metric perturbations admit two transverse traceless null modes for three sampled lightlike momenta, none for a sampled off-shell frequency, and three static evolution kernel directions before constraints. This is a consistency test. The projector did not derive the Einstein action or Hamiltonian constraints. See also [prior embedding work](../../analysis/2026-12-09_toe_causal_reduction/README.md).

## 5. Preparing the encoded Bell resource

The target is uniform over (a,a+c,a−c,b,b+c,b−c) modulo three. offline_pairs.py starts from (a,a,b,b,c,c) supplied by three independent Bell pairs. Apply SUMs 4→1 and 5→3 followed by subtractions 0→4 and 2→5. Negate outputs 4 and 5 and reorder them into the corresponding blocks. This uses four two-qutrit operations in two disjoint layers plus local operations. Every input term is checked.

sum_network.py exhausts the linear SUM model by breadth first search on multisets of ternary projective columns. Free signs and permutations allow canonical sorting after every step. The output is accepted up to an invertible change of the three uniform summation variables. The minima with zero, one, two or three ready Bell pairs are respectively 7,6,5,4. The remaining inputs are plus states and zeros. This lower bound is specific to that gate model. optical_graph.py enumerates 4096 local symplectic chart choices for a graph preparation and finds eight edges at minimum. optical_shortcut.py is a separate heuristic reverse search.

The normalized two-photon reduced density matrices of three Bell pairs and the target have ranks 111 and 135. Passive unitary optics preserves this rank even with additional vacuum modes. Deterministic passive conversion alone therefore fails. Additional measured photons or nonlinear operations can change the problem. Compare [multiport heralding](https://arxiv.org/abs/2408.08473).

For n parallel Tao sources, use herald probability h and good conditional fraction f from the previous cavity model. Given j flags choose k=min(j,3) when f exceeds the independent SUM success g, else k=0. Count the preparation as good with probability f^k g^(7−k). This assumes perfect single photons as replacements, no switching loss and one factory output per round. At C=100, eta=0.995, width 0.02 and 24 ports the fixed policies with zero through three required pairs give 0.18309, 0.22475, 0.27026 and 0.30829. Adaptive routing gives 0.33452. The separate three_pairs and one_pair fields assume ideal recognition of good pairs. In the unlimited-storage good-pair accounting the three-pair route gives 0.02526 per source versus 0.04665 for one. This is an offline resource preparation test, excluding injection, decoding and memory losses.

## Reproduce

From this directory run the following stems in order with Python and NumPy, redirecting each stdout to the matching JSON in UTF-8. Use Python 3.11 or newer and keep assertions on. Inputs include previous cover and Jordan fixtures, one_flow.json and encoded_route.json.

1. small_seed, two_seed
2. gauge_intersection, spinor_selector, charge_channels, three_axes, vacuum_scan
3. plane_gravity, bending_chart
4. optical_graph, optical_shortcut, sum_network, offline_pairs

Integer and finite-field certificates are separated from floating eigensolvers, optical budgets, numerical curvature sampling and heuristic circuit search. The reported gate choice, pure spinor, extra Einstein dynamics and source efficiencies are model assumptions.
