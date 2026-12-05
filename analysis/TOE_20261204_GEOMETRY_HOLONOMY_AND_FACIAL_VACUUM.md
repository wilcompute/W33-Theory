# Geometry transport holonomy, winding-field gap, exceptional recoupling and facial vacuum

Date 2026-12-04. Research baseline f61caf3f52e777cf31512f494df8e18f34fde663, incoming parallel head 89088e2e013f94a547b0d0319a1c45023dc8fb5a. Server-side calculation, no local workstation access. All five requested directions investigated, plus an enlarged local connection, full holonomy group generation, exact guard supports and a new vacuum tunneling coefficient. No claim of completed TOE, empirical physics, fault-tolerant hardware or native W33 dynamics.

## 0. Provenance, continuity and prior-art boundaries

Read the previous report analysis/TOE_20261204_TOROIDAL_OSCILLATOR_ARCHAEOLOGY.md and its actual handle-transfer, dynamics and winding producers. The earlier results (21 shared edges, two ternary partitions, Fano incidence, crown graph, local handle transfer, binary cyclic-run winding multiplicities) are inputs, not rediscoveries.

Parallel commits inspected:
- c33c6758f2701006e1c1d5f809767e0772707a88: minimum coherent readout support.
- 62b67a4fd3b949fb2879ca9368aaa4e621eb7151: gauge-preserving carrier readout and exact T3 base distance.
- b7971bfbefd320ba40d9c980f8db476e5f7ec0b7: autonomous carrier tests, exact refined T3 distances (3m,28m²), relative local section transport and strictly rising diamonds.
- 89088e2e013f94a547b0d0319a1c45023dc8fb5a: robust clock capture, fault injections, minimum branch compensation supports, enlarged SU2 endpoint/rishon model and exact crown Schur symmetry.

Relevant actual reports read: analysis/rocky_toe_replays/autonomous_carriers_and_refined_code/{diamond,refinement}/README.md; analysis/rocky_toe_replays/robust_clock_and_guard/{diamond,matter,extra}/README.md. The parallel relative-section result already finds 60,032 equal-relaxation pairs with nontrivial old logical translations dependent on newly released ancilla values. It does not by itself give a closed flat-to-flat entangling gate with clean ancillas. The new transport calculation includes genus-preserving edges and entire connected components. Parallel T3 distance theorem supersedes prior bounds 20..28 (base exact28). Prior SU2 independent endpoint symmetry is a model and obstruction, not derivation of old U1 link. Our G2 construction is distinct but uses the same scalar-return design principle. Prior crown all-order symmetry is not repeated. Additional repo searches: G2 F4 centralizer E8; Spin7 Spin9 E8; G2 rishon; G2 recoupling; octonion G2 Casimir; Heawood holonomy genus. BT537 (analysis/w33_BREAKTHROUGH_537_F4_G2_dual_pair_5level_heawood.py) already owns G2-F4 dual pair and arithmetic genus ladder. November native E8/C9 and full-248 linked-wire reports concern different SU3/E6 representation and chirality problems.

Outside literature context, checked via web search:
- Ceballos/Doolittle, generalized Heawood graphs and triangulated tori, https://arxiv.org/abs/2307.11859 ; construction and duality known, our cyclic winding spectrum derived below.
- Vuillot et al., code deformation and lattice surgery are gauge fixing, https://repository.tudelft.nl/record/uuid%3A1d888934-5fe1-4a1a-9ced-01d062e70729 ; framework known, not proof of these new exact loops.
- Sage branching-rule tutorials https://sporadic.stanford.edu/thematic_tutorials/lie/branching_rules.html ; standard G2 in SO7 and G2-F4 dual pair in E8; concrete spinor witness below.
No priority claims without comprehensive literature review. The present calculations are finite discrete mathematical constructions, not measured observables.

## 1. Full genus-one/two local connection and clean logical holonomy

Use Heawood vertices m and 7+l, m,l in Z7, three edges labelled (m,d) with l=m+offset[d], offsets(0,6,4). Rotation bits reverse cyclic local order. Oriented face boundaries via cycles of p q with chain sum(e-q(e)). Physical edge flux modulo vertex gradients has dimension 8 over F3. Fix a spanning tree; chords [8,11,13,14,16,17,19,20]. For a unit physical edge shift e_j, let u_j be its 8-coordinate image after eliminating the tree. At geometry r, rows F_r of oriented face cycles restrict to chords, code flux space K_r=ker F_r. The vertex X constraints are fixed. Gauge invariance of a row means it annihilates gradients, so face evaluation in the quotient equals physical evaluation.

Genus ceiling 2 gives connected component of 912 masks, 1568 undirected edges, cycle rank657. 224 of the edges change genus; 1344 preserve genus but change face rowspace. Each flat chart has K_r dimension2 and two clean reservoir digits; each genus2 chart has K_r dimension4 and zero reservoir. The four-coordinate fibers have the same dimension. We construct maps of these fibers rather than pretend a unitary between ground spaces of different size. They are realizable as chosen gauge-invariant controlled linear shifts; no intrinsic connection claimed.

Up move at vertex v: choose first two incident physical edges j,k and first two lost face rows f,g. Local minor A=[f_j f_k;g_j g_k] invertible. Let U=[u_j,u_k] A^-1. Input (x,s) in old K and reservoir F3² maps to (x+Us,0); inverse extracts s=(f dot y,g dot y), then x=y-Us. The prior local transfer report proves all 47264 genus-changing moves globally; here use its restriction to ceiling2 and verify actual fiber isomorphisms. For genus-preserving move with same rowspace use identity. Otherwise precisely two old and two new face rows meet the vertex star nontrivially. Pick a common incident pivot j with nonzero old and new row restrictions. Normalize affected old and new rows f,g to f(u_j)=g(u_j)=1. Use transvection
       x' = x+u_j (f(x)-g(x)).
It takes g(x')=f(x), keeps other common rows, and inverse swaps f,g. On old code x' = x-u_j g(x). All maps verified on a basis of source/destination four-coordinate fibers and inverse. This is a gauge-quotient shift (computed from actual physical edge j), not just arbitrary relabeling of logical bases.

BFS spanning tree from mask0 chooses four-coordinate frame at each chart. Root physical columns:
 [2,2,0,2,0,2,1,0] and [0,0,1,1,0,1,0,1], followed by reservoir unit vectors. For each edge compute closed tree-loop transport by comparing source frame transported across edge with destination frame. All81 vectors per chart independently dictionary-indexed; ranks verified. Of 1568 undirected edge loops 1071 identity,497 nonidentity,466 distinct matrices. 657 independent graph cycles (tree edges identity). Exact orbit on ordered independent pairs of vectors: 6240 =80*78, all possible. Of these 48 preserve root clean 2-space as an ordered basis, so every GL2(3) map on the root logicals can be realized with reservoir input/output zero.

Explicit 18-reversal witness (vertices zero-based):
  [2,13,4,11,7,8,6,13,9,12,8,4,7,11,12,6,9,2].
Masks:
  0,4,8196,8212,10260,10388,10644,10708,2516,3028,7124,6868,6852,6724,4676,580,516,4,0.
All interior genus2. The matrix in column convention is
  [[1,0,0,0],[1,1,0,0],[0,0,2,0],[0,0,1,2]].
On clean inputs it is (a,b)->(a+b,b). It maps |0> tensor |+> to qutrit Bell state; this follows by linear extension of permutation, not by simulating a photonic device. Geometry returns to initial mask and reservoir clean. With arbitrary reservoir inputs it also applies nontrivial reservoir block. General selected path maps are linear permutations and hence Clifford (X maps by M, Z by M^-T). They cannot create non-Clifford gates or Fourier/phase rotations from computational-basis permutation gates alone.

Full group proof: saved 466 generators and paths. Generator index4 is determinant1 rank-one transvection; index0 determinant2. Conjugation BFS on index4 yields all1040 rank-one transvections (80 nonzero vectors times26 nonzero annihilating covectors /2 scaling). Specifically find every elementary I+aEij with i !=j and a=1,2 by at most two conjugating generators (certificates saved). Elementary transvections generate SL4(3); determinant2 adds other coset. Therefore exact generated group GL4(3), order 24,261,120. No need to enumerate 24 million matrices. This is a true group generation proof relative to selected connection, not priority claim or evidence of canonical gravitational holonomy.

Artifacts:
 analysis/toe_20261204_heawood_full_holonomy.js
 data/toe_20261204_heawood_full_holonomy.json
 data/toe_20261204_heawood_holonomy_generators.json
 analysis/toe_20261204_heawood_GL4_certificate.js
 data/toe_20261204_heawood_GL4_certificate.json
Standalone JS exact F3 arithmetic. Generator arrays use COLUMN convention. Replay group certificate with saved generator JSON on stdin. The generator JSON is produced from the same holonomy script with return object extended by 'generators:G'; reproduce by changing the final return to include that field, and stdout to print run().generators. This procedure is documented rather than hiding a manually prepared list.

## 2. Distance-preserving computational subspace, obstruction and repair

On genus2 the full code generally has X-distance1; the first 18-step gate cannot be called protected. Instead carry only the original two-dimensional active subspace S in four-coordinate fiber and maintain two additional Z stabilizers. On flat charts require reservoir clean. On genus2 charts constrain inactive logical directions. The combined code has vertex X stabilizers, all native face Z plus two guard rows spanning S^perp in 8-dimensional gauge quotient. This is an explicit subspace of physical CSS code space; no new physical data edges needed at fixed stage.

Enumerate 130 two-dimensional subspaces of F3^4 and all physical X shifts on 21 edges of weight1 or2, quotient vertex gradients. There are 42 distinct nonzero quotient classes of weight1, 658 including weights<=2. For each chart, a subspace is safe at dX>=D precisely if its 8 nonzero vectors avoid quotient classes below D and have zero reservoir in flat chart. Graph vertices = (mask,active subspace). Transport on edges gives next active subspace; compare carried ordered basis around fundamental graph cycles. First chosen connection:
   dX>=3: 33168 safe nodes globally, root component36 nodes, 36 masks,56 edges, holonomy trivial.
   dX>=2: 95440 safe nodes, component64388 nodes,912 masks,86560 edges, holonomy order24 (SL2(3)), controlled SUM witness24 reversals.
   dX>=1: 116496 safe nodes, component80656 nodes,912 masks,121184 edges, group order24, original 18-step witness.
These results are not no-go for every possible connection. Requiring clean reservoir at EVERY flat visit limits the group compared with endpoint-only GL2.

Repair: at every rank-one same-genus change allow all star-supported correction directions
   u=i u_{s0}+j u_{s1}, (i,j) !=(0,0)
with f(u),g(u) nonzero; normalize each row by its evaluation and apply reversible transvection x->x+u(f_norm-g_norm)(x). Deduplicate maps on actual source fiber. These choices may use either or both of two incident physical edges; their differences are legitimate distinct local control operations. Keep inverse for each option. Give each edge variant tag = vertex+14*option index. Immediate backtrack cancels only if SAME tag; an excursion with different option can have nontrivial holonomy. Not a purely geometry-only loop invariant.

Enlarged connection:
 dX>=3 root component20288 nodes, all912 masks,62720 undirected multiedges, 23 nonidentity generators and group order24=SL2(3) (contains all 24 determinant1 matrices; data record).
 dX>=2 root component66320 nodes, all912 masks,264992 multiedges, group order24, shorter14-reversal SUM.
Explicit dX>=3 SUM loop tags:
 [0,7,32,18,35,11,30,16,0,5,6,38,15,1,10,34,5,0,11,35,18,32,7,0].
Vertices/option = tag mod14 and floor(tag/14); choices are deterministic enumeration per UNDIRECTED edge, inverses used on reverse. Actual masks and ordered active bases in data certificate. Closed mask0, reservoir clean, logical action (a,b)->(a+b,b). All 23 interior masks genus2. Some repeated geometry masks have different active subspaces, so they are different augmented code charts. The 24-step route preserves both asymmetric distances exactly, not just lower bound: dX3,dZ6 at every one of25 stages.

Distance and guard verification: BFS over all6561 gauge-quotient flux labels with the 42 signed physical unit shifts gives minimum edge weight distribution 1,42,616,3240,2646,16 at weights0..5. Repeated steps on same edge cannot improve minimal support since they combine mod3; word length equals min Hamming weight among gauge-equivalent edge shifts. For each active subspace, take min nonzero quotient weight for dX. For Z operators, every gauge-invariant Z corresponds to an 8-coordinate row y, physical edge coefficients y dot u_j. Enumerate3280 projective nonzero rows, find least support row not annihilating S: dZ6 throughout. Build extra guard rows by greedily adding smallest support independent rows annihilating S to F_r. Two guard checks at each genus2 chart, weights6,8,9,10 (not all <=6). Matroid greedy selection minimizes ordered weight basis for fixed retained face space. All exact guard support and signs saved, including active bases. Root and endpoint no extra checks. Guards can be high-weight and need fault-tolerant syndrome extraction, scheduling, measurement and ancillary protection. Static distance at every stage is not proof that gate faults during transvections preserve distance; propagation and timing remain open. Ancilla clean at entry and exit, no new qudits claimed at intermediate stages beyond reservoir convention.

Artifacts:
 analysis/toe_20261204_heawood_guarded_holonomy.js, data/...json
 analysis/toe_20261204_heawood_star_options.js, data/...json
 analysis/toe_20261204_heawood_guarded_SUM_exact.js, data/...json
Full independent replay of safe state graph and exact guard distances. Not same as parallel branch-specific compensation footprint or carrier fault injection.

## 3. Binary/ternary winding field: all-dimensional spectral gap

Take generalized Heawood T^d, D=d+1, n=2^D-1. Prior cyclic carry theorem gives nonempty proper subset T of cyclic period generators u_i=2e_i-e_(i+1) (sum u=0), unoriented w_T=sum_T u_i with complement sign, and multiplicity M_r=n*3^(d-2r) for r runs. All these are prior f61caf3. New: define translation Laplacian on abstract mod3 winding register F3^d
     H=sum_[w] M(w)[I-(T_w+T_w^-1)/2].
Fourier character a_i=chi(u_i) in F3, sum a_i=0. Eigenvalue lambda(a)=sum_[w] M(w)(1-cos(2pi*chi(w)/3)) = 3/2 B(a), B number of bad missing triangles counted with multiplicity.

Write binary t_i indicator of subset. Oriented binary word weight product of T_{t_i,t_{i+1}}, T=[[3,1],[1,3]]=2I+J. Its product equals 3^(D-2r). Both constant words have zero charge, so included without changing bad count. Since opposite orientations are paired and weight n/3 per oriented word, B(a)=n/6 * sum_{t with sum a_i t_i !=0} prod T. Total unoriented missing triangles = n/6*(4^D+2^D-2*3^D). Transfer trace integer DP over binary last state and residue mod3 (two start states) computes all weights. Exact character enumeration d=2..11; all 177147 characters at d11, no triangle enumeration needed there.

Theorem: For any nonzero a, minimum B=n*(4^d-2^d)/6, attained exactly by adjacent charges +1,-1 (either orientation). Thus spectral gap
     lambda_gap=n*(4^d-2^d)/4, multiplicity2D.
Proof: Expand each factor T=2I+J. Choose cut edges (J factors) of the cyclic binary graph, other edges force equal binary spins. With k>=1 cuts there are k connected components, weight 2^(D-k). Summing exp(2pi i a·t/3) over constant spins in each component gives product (1+omega^{A_C}), with A_C total charge. Normalized by 2^k, a neutral component contributes1, nonneutral magnitude1/2. Since total charge zero, if any nonneutral at least two, so real part <=1/4. For no cuts, all spins equal and character contribution exactly2*2^D. For >=1 cut, all components neutral iff cyclic cumulative charges at cut positions all agree. If n_j count prefix-charge values j=0,1,2, number of neutral k-cut configurations is sum_j binom(n_j,k). For nonzero a at least two n_j positive; convexity in integer n_j (increment binom(n,k-1)) shows maximum for distribution (D-1,1,0) up to permutation. For k=2 strict unless this extremal multiset: maximize sum n_j(n_j-1)/2 subject to at least two positive. Thus real character trace maximized by adjacent opposite charges, whose prefix distribution is extreme and each charged cut has exactly two opposite nonneutral components, giving positive product ratio1/4 (saturates bound). Such characters occur exactly2D times. For adjacent opposite pair, bad charge precisely when their two binary spins differ. Weighted sum =2 T_{01}(T^{D-1})_{10} =4^(D-1)-2^(D-1). This yields formula above. Proof uses arbitrary D>=3, not fitted to census.

For d2..6 lambda_gap=21,210,1860,15624,128016. For d11 gap4291822080, multiplicity24. Normalized by total missing-triangle multiplicity, gap tends3/8, so this uniform global winding translation field is uniformly gapped in large d. Equivalent diagonal Wilson potential selects trivial character. It is not a local field on spatial torus, and cannot yield gapless photon by taking d large alone. Spatial refinement and local transverse dynamics necessary. This is a concrete negative physics test, and a candidate protected nonlocal memory comparator. Prior parallel exact refined T3 dZ=3m,dX=28m² remains independent.

Artifacts analysis/toe_20261204_binary_torus_winding_gap.js, data/toe_20261204_binary_torus_winding_gap.json.

## 4. Exceptional algebra: explicit Spin7 embedding and G2 scalar-channel dynamics

The prior natural K7 edges span so7 and split into two Cartan partitions; octonionic cross-product subspace J_a has complementary g2 residual. Natural opposition is not a Lie automorphism. New exact spin lift: identify the seven labels with [1,2,4,3,6,7,5] imaginary octonion basis. Let gamma_a be left multiplication on full real octonions, 8x8 real skew. Verify {gamma_a,gamma_b}=-2 delta_ab I (49 pairs). Natural vector generator L_ab=E_ab-E_ba lifts to -gamma_a gamma_b/2. Verify every one of441 bracket pairs and scalar invariant of lifted g2, dimension1; full so7 spinor invariants dimension0. On imaginary basis the g2 lift equals original action exactly. This is concrete bracket-preserving so7 action, not just matching21 counts.

Use standard compact E8 vector-space decomposition so16 + positive half-spin128; block split R16=R7+R9. Restriction of chiral Spin16 spinor to Spin7 x Spin9 is (8,16) (standard spin branching). Thus E8=(21,1)+(1,36)+(7,9)+(8,16). so7 invariants36. Restrict so7 to G2; 21=14+7, 8=1+7 by actual spin witness; centralizer dimension36+16=52. Standard dual pair G2 x F4 identifies type F4, not dimension alone (already BT537). Full bracket-preserving embedding of actual 21-edge so7 into D8 is standard block inclusion; NOT identification of natural edge triples with prior seven E8 A1 root triples. Those structures are algebraically different.

Choose independent G2 vector representation at each link end, matter vacuum singlet plus 7-dimensional vector excitations at common gap Delta. Let K_a=iJ_a Hermitian. Verify sum_a K_a²=6I_7 exactly. At vertex-end define
 A_(v,e)=sum K_(v,e)^a T_v^a /sqrt6,
 T^a=|a><vac|+|vac><a|.
V_e=-h A_(v,e) A_(w,e). G2 equivariance of octonionic cross product makes the contraction scalar under independent endpoint G2 transformations. End(V7)=1+7+14+27 contains vector once, so within this specified transition sector a G2 invariant amplitude is unique up to scalar (not excluding other operators). On vacuum matter band second-order same-edge return is -h²/(2Delta) times identity; cross-edge second-order does not return all matter to vacuum on simple graph. This removes leading flux dependence in this chosen enlarged link model, not old U1 link. Physical gauge invariant singlet constraints at vertices needed.

Normalized pair recoupling O=sum_a K_a tensor K_a /6. Exact projectors: delta, phi, antisymmetric complement, symmetric traceless give eigenvalues -1,+1/2,-1/2,+1/6 on dims1,7,14,27. At valence3 singlet unique (phi tensor). Each pair O on it gives +1/2. At valence4 invariant dimension4 by 7 tensor7 multiplicity-free selfdual decomposition. Basis delta_ab delta_cd, delta_ac delta_bd, delta_ad delta_bc, psi_abcd (dual octonionic 4form). Gram matrix [[49,7,7,0],[7,49,7,0],[7,7,49,0],[0,0,0,168]]. Compute O12,O13,O14 by sparse actual J action on all2401 tensor coordinates; close exactly in basis. Data matrices unnormalized (multiply by1/6); eigenvalues -6,-3,1,3 before normalization. Norm-squared of commutator [O12,O13] =83/72 using invariant inner product (negative trace square, since commutator anti-Hermitian). Thus scalar second-order return and noncommuting fourth-valence recouplings coexist. Degree3 Heawood alone cannot store nontrivial local singlet degrees of freedom in this representation. Enlarge link valence or representation.

For simple n-edge ring and each edge used once, intermediate vacuum never returns until final; number of excited sites at proper subset S equals number of cyclic transitions in its indicator. Exact rational DP W(empty)=1; W(S)=sum_{e in S}W(S-e)/(# excited sites) for proper nonempty S; full ring has no denominator. Verified n3..12 equals binom(2n-2,n-1)/2^(n-1). Here only assert general formula conjecturally beyond range; DP exact for all specified n. Hex n6 coefficient63/8 (720 permutations) in units h^6/Delta^5. Each vertex visited twice, contractions yield O_v, so distinct-edge irreducible ring contribution is -63/8 times product O_v. For trivalent all-vector singlets this gives scalar -63/512 per graph six-cycle; not nontrivial recoupling. Uniform graph-edge dynamics counts all28 graph six-cycles regardless of which are facial, so does not select geometry by itself. Need orientation-sensitive channel or distinct auxiliary. Higher-order repeated-edge/folded contributions not computed; no full Schrieffer-Wolff or continuum physics claim.

Artifacts analysis/toe_20261204_g2_vector_recoupling.js, data/...json; analysis/toe_20261204_spin7_e8_hex_ring.js, data/...json.

## 5. Geometry vacuum from explicit hexagon faciality auxiliaries

First a useful general no-go: define positive face penalty Delta times indicator of nonzero F3 flux. Replacing three old faces with their sum never increases this penalty, because 1_{s1!=0}+1_{s2!=0}+1_{s3!=0} >=1_{s1+s2+s3!=0}. For nested relaxation, adding any geometry-independent Hermitian matter term preserves operator order and hence nonincreasing static ground energy with genus. At genus4 all face rows zero. With uniform gauge-invariant X hopping -u sum_e(X_e+X_e†), the fully X-polarized state attains -42u in genus4 (vertex constraints satisfied), and no nontrivial face-check geometry can attain that energy for u>0 and positive penalty: unique fully X-polarized state violates nontrivial Z checks with nonzero probability. Therefore ordinary positive constraint penalties alone favor constraint relaxation, not flat vacuum. This is a comparator, not a no-go for all quantum gravity.

Construct 28 local faciality projectors Pi_c for simple unoriented Heawood six-cycles c. From all16384 rotation masks determine six vertex bits whose two complementary local patterns make c a face. Exhaustively verify membership iff restriction matches one of those patterns for every cycle/mask. Each is a six-vertex diagonal projector, invariant under global reversal and graph automorphisms; no explicit genus input. Use a two-state auxiliary per graph cycle:
 H_c=Delta|1><1|-h Pi_c X.
For fixed geometry, independent auxiliaries; inactive ground0, active ground -epsilon where epsilon=(sqrt(Delta²+4h²)-Delta)/2. Hence exact induced V=-epsilon N6(r). Full census:
 g1 N6=7:16.
 g2 N6=4:224, N6=3:672,N6=1:112.
 g3 N6=2:2352,N6=1:6496,N6=0:2032.
 g4 N6=0:4480.
Thus flat vacuum manifold exactly16 orientations, geometry gap3epsilon. Could include gauge by replacing Pi_c with Pi_c P_{Z(c)=1}, commuting diagonal projector. At flat state 7 checks rank6, each syndrome constrained sum zero, so nonzero syndromes violate >=2 checks and 2 is attainable. Flat zero-flux ground manifold dim16*9=144 in vertex-gauge-invariant sector. Next energy above this manifold at least min(2epsilon,Delta), including bare auxiliary excitation; exact geometry gap3epsilon. If epsilon is too large, auxiliary excitation gap Delta must not be omitted. No claim of dynamically preserved degeneracy for uncontrolled orientation hopping. Add perturbations bounded norm <=14|t|+42|u| for orientation and signed edge shifts, respectively; Weyl separation at least min(2epsilon,Delta)-2(14|t|+42|u|) if positive. This protects low-band separation, not internal logical splitting. This is a fixed graph six-local interaction chosen by faciality; not a derivation from native pairwise exchange. At weak h, epsilon≈h²/Delta, so geometry gap small; new challenge improve scales.

New effective tunneling within projected auxiliary-ground band: for fixed zero flux, overlap between active and inactive auxiliary ground state is c=sqrt((1+Delta/sqrt(Delta²+4h²))/2). A reversal toggles subset of facial auxiliaries, hopping gets factor c^(#toggles). For every one of56 distance-six flat pairs, enumerate all720 shortest paths, denominators 7-N6 at intermediate geometries. All histories have total12 auxiliary toggles; rational sum 1229/1800 in epsilon^-5 units. Leading six-hop amplitude in THIS projected comparator:
 - (1229/1800)c^12 t^6/epsilon^5.
This differs sharply from prior genus-only coefficient -180t^6/kappa^5 and is spectroscopically testable for chosen models. It is not full microscopic coefficient: paths through excited auxiliary bands omitted; adiabatic elimination requires hierarchy. The full auxiliary ground energies are exact, projected hopping overlap exact, six-hop sum conditional. No Regge action, continuum Einstein limit, physical coupling or mass prediction. Curvature selection comes from supplied local facial projectors; future work derive them from oriented exchange.

Artifacts analysis/toe_20261204_hex_facial_vacuum.js, data/toe_20261204_hex_facial_vacuum.json.

## 6. Integrated processor interpretation and replay contract

Five requested fronts: full logical holonomy completed for chosen ceiling2 connection; winding field gap proved generally; exceptional Spin7/G2/E8 bracket lift and candidate scalar recoupling constructed; explicit facial-energy auxiliary vacuum constructed with exact static spectrum; geometry-adaptive processor realized as exact linear code maps with stage-distance-three gate and physical guard support. Not a universal, fully fault-tolerant processor. Prior dual-port and projector transfer remain separate finite modules; current gate and vacuum use same edge labels but not one unified timed hardware Hamiltonian. Need full independent Fourier/phase and non-Clifford resource, guards during transport, local interactions selecting one physical connection, and real-time schedules. No claim that all five ultimate physics goals closed.

Replay commands from repository root:
  node analysis/toe_20261204_heawood_full_holonomy.js
  node analysis/toe_20261204_heawood_GL4_certificate.js < data/toe_20261204_heawood_holonomy_generators.json
  node analysis/toe_20261204_heawood_guarded_holonomy.js
  node analysis/toe_20261204_heawood_star_options.js
  node analysis/toe_20261204_heawood_guarded_SUM_exact.js
  node analysis/toe_20261204_binary_torus_winding_gap.js
  node analysis/toe_20261204_g2_vector_recoupling.js
  node analysis/toe_20261204_spin7_e8_hex_ring.js
  node analysis/toe_20261204_hex_facial_vacuum.js
Each source prints JSON; compare to corresponding data file, allowing negligible floating differences in small real matrix computations. All substantive assertions ran in server JavaScript; full repo regression/CI not run. Exact mod3/integer path DP, small real matrix rank by floating Gaussian elimination on integer/half-integer matrices, and some rational output via JS BigInt. The guarded searches use deterministic BFS order, explicit tags and physical quotient enumeration; all artifacts independently reproducible without external dependencies. No new external PDF analysis. Workstation offline from earlier user instruction, not accessed. New files only; parallel commits preserved by nonforce expected-head push.

## 7. Next independent research targets

1. Circuit-level protection of all24 transport steps: physical syndrome-extraction and hook faults including changing guards, local ancilla schedule, exact fault propagation with Pauli faults; search lighter redundant guard generators and flag circuits.
2. Derive connection and face auxiliary projectors from autonomous local orientation-sensitive matter–gauge exchange. Compare microscopic sixth-order amplitudes with projected facial-vacuum coefficient, including excited auxiliary histories.
3. Construct spatially local winding field with both gapped global sectors and gapless transverse photon, derive continuum dispersion and electric/magnetic stiffness independently under refinement.
4. Extend coherent geometry transport to full genus4 and higher-dimensional Pachner moves, include nontrivial symplectic/phase gates and prove path relations; classify holonomy modulo control-choice freedom.
5. Embed G2 valence-four noncommuting recouplings in actual exceptional E8 matter network with chirality/SM tests, compute full SW terms and check whether a genuine shared local interaction selects gauge plus geometry dynamics.

Bottom line: closed geometry changes can perform a clean, stage-distance-preserving logical SUM for a specifically constructed local connection. The cyclic winding register is uniformly gapped and the facial auxiliary model selects flat geometry. These are exact finite results and clear mechanism tests; fundamental physical dynamics are still to be derived.
