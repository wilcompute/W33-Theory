# Local lift selection and cooperative frame-defect nucleation

The previous [quantum frame repair packet](https://github.com/wilcompute/W33-Theory/tree/72f64eafa8075e404d12c6b4e6f6b52ea1363054/analysis/rocky_toe_replays) found two signed lifts of the unsigned K5 Pauli frame permutations: a genuine S5 lift carrying a noiseless quantum bit, and a projective double cover with only a two-sector commuting invariant algebra. It also found 504 frozen nonidentity edge holonomies on the actual intrinsically flat, barycentrically refined Császár × circle geometry. This pass tests a concrete microscopic selector for the lift and uncovers the exact cooperative energy law for escaping the frame defect. The parallel [13166 reservation](https://github.com/wilcompute/W33-Theory/commit/c433e70d687e6813a65b643581a1d9fcaf005535) concerns force/repair, SM paths and record energy; at review it was a reservation without the underlying published experiments. No result from that reservation is assumed. Run `OPENBLAS_NUM_THREADS=1 python space.py` with NumPy and SymPy.

## 1. A local dynamical lift selector — conditional on carrier statistics

For each of the four adjacent transpositions, there are eight compatible face-fixing Clifford choices as in the preceding packet. Couple the four choices to six separate small closed propagation channels, one for every pair of Coxeter generators s_i,s_j. For an adjacent pair the channel has six sites, with successive local transitions alternately applying the chosen Clifford g_i and g_j. For a disjoint pair it has four sites. Each transition Hamiltonian is a nearest-neighbor hop with the same strength h and the appropriate Clifford on the three-qubit carrier; there are no explicit Wilson-loop or global group-relation penalties.

A local history-basis transformation makes all but one link ordinary hopping, the remaining link having unitary

    W_ij=(g_i g_j)^m,       m=3 adjacent, m=2 disjoint.

If W has eigenvalue exp(i phi), the corresponding single-particle energies on the L=2m clock sites are

    epsilon_(a,phi) = -2h cos((2 pi a + phi)/L).

For positive temperature, the one-carrier partition function in that channel is the sum of exp(-beta epsilon) over eight phases and L momenta. Its heat trace is strictly maximized by W=I, not merely by the existence of one invariant channel. Proof: expand the heat kernel in positive powers of the hopping matrix; every returning walk has winding number n and phase exp(i n phi). Its reversed walk contributes the conjugate, hence each winding contribution is bounded by its value at phi=0. Straight once-winding paths have strictly positive coefficients for every beta h>0, and therefore the bound is strict for any nonzero phase modulo 2 pi. Sum over channels. This is a finite-cycle instance of the magnetic heat kernel/diamagnetic principle, not a newly discovered general inequality; see [magnetic graphs and heat kernels](https://arxiv.org/abs/2005.10409) and [magnetic graph Laplacians](https://link.springer.com/article/10.1007/s00526-015-0935-x).

Put one thermal carrier in each of the six channels with a common local gate-choice register. For gate choices held fixed, total carrier free energy is additive. The strict bound selects precisely those assignments for which all six W_ij=I. The verifier computes all 384 pair-choice spectra and checks every one of the 4096 four-generator assignments. Exactly nine minimize the energy at every strictly positive beta (algebraically identified, independent of numerical tolerance). Twenty-four additional direct clock-matrix diagonalizations check the Wilson-channel spectral formula for both ordinary, projective, and noncentral choices.

All nine selected lifts are ordinary 120-element S5 representations with the SAME eight-dimensional character 2(#fixed colors−1), hence the SAME decomposition standard_4 tensor I_2 and four-dimensional quantum commutant. Thus the supplied six-loop positive thermal carrier mechanism specifically favors a protected logical qubit, not just a group of the right order. Numerically the nearest rejected assignment's free energy above the selected assignments, divided by h, is:

| beta h | Minimum positive excess F/h |
|---:|---:|
|0.05|8.6620e-10|
|0.25|2.57361e-6|
|1|0.00140293|
|2|0.01348364|
|4|0.04639763|

The exact strict ordering is analytic; margins are finite-precision. The short-temperature hierarchy follows from first winding only at fourth or sixth hopping order. Ground-state energy alone need not discriminate noncentral holonomies having an eigenphase zero. Also this purification is a supplied thermal selector over a gate-choice register: it does not prove that actual quantum geometry contains six such populated channels or that transitions between gate choices equilibrate. A positive finite-temperature normalizer is not a Hamiltonian for the full interacting information system.

### Opposite statistics, opposite selection

A massive staggered fermionic carrier with its negative band filled behaves differently on a four-site square. For mass Delta and hop h, zero versus pi Wilson phase gives (per channel)

    E_0 = -sqrt(Delta²+4h²) - Delta,
    E_pi = -2 sqrt(Delta²+2h²).

Strict concavity of the square root gives E_pi<E_0 for h>0. At Delta/h=0.25,1,4 the respective projective advantages divided by h are 0.606717,0.228034,0.0131454. This is the same parity-sensitive circulation mechanism documented in the project's earlier dart-fermion models. On these disjoint-relator loops a filled comparator favors the projective sign that destroys the full logical multiplicity, whereas positive one-particle thermal matter favors the ordinary sign. It is not a statement that all filled-band six-loop comparisons select a unique projective representation. It establishes why specifying the underlying carrier and vacuum law is essential; one cannot declare ordinary S5 universal from the loop algebra alone.

## 2. The 504 defects conceal an exact ferromagnetic droplet problem

Return to the prior actual geometric refinement and transported frame record. The rank of each barycentric vertex is the dimension of its original simplex: 0 original vertex, 1 edge center, 2 face center, 3 tet center. In canonical rank coordinates, each current dual-face connection differs from identity by at most the transposition of the omitted rank and 4. Exactly the faces of types (0,2,3) and (1,2,3) require correction, **all** others do not. All and only the nontrivial holonomies are the 504 edges of type (0,3), four per original tetrahedron. The original vertex has defect degree24; each tetra center defect degree4; no other vertex participates.

Each of the 126 old tetrahedra contains exactly 24 correction faces (12 of each type), and these sets are disjoint. Define a macro variable u_t=1 when every correction face in that old tetrahedron has been flipped, zero otherwise. Let S be the corrected set; let boundary S be the edges in the original 4-regular tetrahedron-dual graph connecting a corrected and an uncorrected old tetrahedron. Direct edge-local holonomy analysis gives

    E(S)/J = 504 − 4|S| + 6|boundary S|.

This is an exact many-body reduction on the 2^126 fully corrected/uncorrected block configurations, **not** a fitted Ising analogy:

- The four (0,3) internal edges of each corrected tetrahedron lose their original transposition flux.
- Edges (1,3) and (2,3) are flat at both complete block endpoints.
- Every old face on an interface carries six transposition defects (three edges from rank0 to2 and three from rank1 to2). Each such edge is incident to one correction belonging to each of the two old tetrahedra. Equal block choices cancel; unequal choices create one nontrivial holonomy.
- Old-edge subdivision edges (0,1) are unchanged.

The program verifies every edge and all locally relevant block combinations (one or two blocks per affected edge), without enumerating the full 2^126 configurations. It exactly recovers the field and interface coupling. In Ising variables sigma_t=2u_t−1, the energy is a constant −2J sum sigma −3J sum_(dual edges) sigma_t sigma_u. Thus cooperative error correction on this explicitly chosen syndrome Hamiltonian creates a natural bulk bias and interface tension from incidence geometry. It does not give the physical Einstein stress tensor: the underlying space remains flat and its intrinsic volume is precisely unchanged.

A block with k already corrected neighbors has endpoint energy change J(20−12k). A correction is energetically unfavorable in isolation or with only one corrected neighbor, but favorable with two or more. This gives an explicit nucleation mechanism and explains the previous absence of one- and two-face downhill moves.

## 3. Exact minimum local cooperative barriers

Inside one old tetrahedron, the 24 correction records are grouped by its four old faces, six records per face. The local energy along a partial block is the sum of:

1. One signed unit per corrected boundary record (+1 if the old neighbor is uncorrected, −1 if corrected);
2. One odd-parity penalty at each of the four original-vertex–tet-center edges;
3. One odd-parity penalty at each of the six old-edge–tet-center edges;
4. One nonidentity S3 holonomy penalty at each old-face–tet-center edge, computed by the alternating remaining transpositions.

Subtract the four original interior defects. Dynamic programming over the six-bit subsets within each old face, and all orders of the four old faces, constructs an elementary correction sequence. The exact global optimum *within the monotone 24-record block* follows from a matching lower bound even if arbitrary cross-face order is allowed: the energy peak is at least the initial energy, and immediately before the last correction the two internal endpoints of the remaining record's incidence are excited, adding two units. The final boundary change is at most +1; hence the penultimate configuration has energy at least the final value plus one. The constructed path achieves the larger of these two lower bounds.

| Corrected old-tet neighbors k | Endpoint change / J | Minimum peak above start / J |
|---:|---:|---:|
|0|+20|21|
|1|+8|9|
|2|−4|0|
|3|−16|0|
|4|−28|0|

Each path is also executed as actual face-transposition updates on the native connection, with every intermediate geometric edge holonomy recomputed. Consequently once two neighboring blocks have corrected, a whole new block can be repaired by a sequence that never rises above its starting energy. This is an exact collective correction mechanism which was invisible to single-face gradient descent from the original uniformly defective state.

## 4. Nucleation barrier from the native dual graph

For a fully corrected set of size n with e internal dual edges,

    (E(S)−E(empty))/J = 20 n − 12 e.

Complete enumeration of connected induced subsets through size 8 gives:

| n | Connected subsets | Maximum internal edges |
|---:|---:|---:|
|1|126|0|
|2|252|1|
|3|756|2|
|4|2583|4|
|5|9702|5|
|6|38388|6|
|7|157122|8|
|8|660366|9|

A component-partition maximization gives the same upper limits on internal edges for *all* subsets, including disconnected ones. The minimum possible energy at cardinality eight is therefore at least 52J above the defective start. Every sequential macro-correction path from empty to full (even permitting reverse block steps) passes cardinality eight. Searching 800 deterministic-seeded greedy monotone orders gives an explicit route to the flat connection with macro peak 76J. With the proven optimal internal block correction schedules, the corresponding elementary peak is 77J. Entry into the cardinality-eight macro state at its first occurrence requires one final correcting move whose predecessor is at least one energy unit higher, so the lower bound rises to 53J. Hence

    53J ≤ restricted sequential-block communication barrier ≤ 77J.

This restriction matters: paths interleaving incomplete blocks or flipping originally inactive faces could have lower barriers. The result is a rigorous lower/upper bound for the stated block-by-block architecture, not the exact unrestricted microscopic communication height, not an experimental activation energy, and not a tunneling amplitude. Quantum amplitudes require a supplied hopping generator and a treatment of degenerate intermediate configurations. For context on communication heights and metastability: [metastability of Glauber dynamics](https://arxiv.org/abs/1912.07798), [metastability under stochastic dynamics](https://www.eurandom.tue.nl/reports/2007/054-report.pdf).

An independent full actual-connection replay follows the best found order through all 3024 face corrections, checking each affected edge's nonidentity indicator and matching every computed within-block trajectory. It ends with zero local flux energy and the stated 77J elementary peak. The full elementary energy trace is retained in the certificate.

## 5. What this says about physical forces

One supplied primitive local interaction (hopping a thermal carrier through recoupling channels) can select an ordinary group law that preserves a qubit. A separate supplied local gauge-defect energy, when coarse-grained on the exact refined geometry, generates bulk pressure to align and a nonzero interface cost; it then requires collective nucleation rather than a pointwise descent law. The opposite filled fermionic comparator and the fixed metric during defect repair prove that neither energetic preference nor curvature stress follows from the abstract exchange count alone.

The next physical target is to derive the carrier species/vacuum law and couple the frame-defect interaction to a genuinely metric-dependent force observable. In the current certificate the coarse coupling is exact in the proposed frame energy and topological update model, but it is not yet a spacetime matter coupling or a physical theory of gravity.

Late parallel 6e29d574 (Pass13166) compares a majority repair rule
on the three competing exceptional subgroup families. Its loss of
trinification selection when rivals are included reinforces the
need to choose the physical carrier/occupancy law; our supplied
thermal recoupling loops select an ordinary lift only in their own
single-particle ensemble, and the independent frame-syndrome
nucleation energy is not an exceptional subgroup selection model.
