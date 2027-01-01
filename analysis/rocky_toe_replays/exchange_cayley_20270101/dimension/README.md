# Rank-changing quantum incidence covers: finite temperature rank three versus macroscopic obstruction

## Scope, provenance and assumptions

The preceding packet `reciprocal_cover_20270101/geometry` proves the exact all-rank static Heawood cover census and two-sheet matter-dressed switch calculation; earlier repository graphity, autonomous attachment and apartment-frame results are reused, not claimed here as new. This packet asks whether a nonzero finite deck rank emerges dynamically **without a fitted rank chemical potential**, and tests an important failure mode of extending the two-sheet coherent result to many sheets.

The chosen base is the 14-vertex cubic Heawood graph B, with binary cycle/cohomology ranks eight. The chosen fixed deck group is G=F2^R, so the number of sheets N=2^R and all voltages form X in Mat(R,8,F2) after tree-gauge fixing. Let l_e be the cohomology image of the elementary physical edge e (21 distinct nonzero classes). Each elementary update sends X→X+v l_e^T for any nonzero v∈G. Physically the update translates the edge matching across the entire deck fiber, preserving each vertex's degree. In tree gauge the switch may be followed by a vertex-dependent sheet relabeling. This is a supplied coherent *collective* move; its physical support grows with N, so it is not a primitive bounded-support exchange. The original two-sheet comparator also used a degree-preserving collective switch. No assumption that binary deck rank equals the dimension of a real continuum is made.

The normalized energy per sheet is H_R=D−gA_R, with D equal to the actual massive half-filled band vacuum cost and A_R the average over all 21(N−1) edge translations. Total Hamiltonian is N H_R; each collective translation then has coefficient g N/[21(N−1)], approximately fixed at large N, and the degree bias is not separately fitted. If W=row(X), D(W)=mean_{x∈W} e(x), where e(x)=E(B_x)−E(B_0), E(B_x)=−Tr sqrt(1+B_x^T B_x/4). The mass one, hopping .5, seven occupied orbitals per sheet, candidate family and choice g are supplied. For g>0 the bare geometry comparator has a unique positive ground state by Perron–Frobenius because the edge labels span F2^8 and the translations connect all matrices. The ground therefore lies exactly in the combined GL(R,2) and Heawood graph-automorphism invariant sector; excitation gaps reported are only in that sector, not the full graph spectrum.

References: [Gross–Tucker voltage lifts](https://www.sciencedirect.com/science/article/pii/0012365X77901315) (established permutation-cover construction); [Fulman–Goldstein finite-field rank distribution](https://arxiv.org/abs/1211.0504) (established q-binomial rank counts); [Quantum graphity](https://arxiv.org/abs/0801.0861), [fragmentation obstruction](https://arxiv.org/abs/1506.07588). The overlap result below is reminiscent of [Anderson orthogonality](https://doi.org/10.1103/PhysRevLett.18.1049), but differs because our gapped model's perturbation is replicated across half the sheets rather than being a local scatterer in a gapless Fermi sea; the exact product law here is distinct.

## Exact rank-changing quotient, all 417199 rowspaces compressed to 1761

Every rank r subspace W supports exactly M_R(r)=prod_{j=0}^{r−1}(N−2^j) voltage matrices X. This counts injective maps from the r-dimensional quotient determined by the kernel into the sheet coordinate space. A sheet relabeling acts as GL(R,2) on X; its orbits are precisely these rowspaces. The actual Heawood graph has 336 automorphisms (168 point-line preserving and 168 swapping). Their explicit action on all 21 edge classes is verified, preserving the signed incidence spectral cost. Grouping all 417199 binary subspaces by the 336 actions gives 1761 orbits, rank orbit counts 1,6,70,413,781,413,70,6,1.

For a rowspace W of rank r and edge label l:
* If l outside W and v in im(X), v corresponds to a functional a on W. The new rank-r rowspace is the graph x→x+a(x)l, one translation per nonzero functional. If v outside im(X), the new rowspace is W+<l> and there are N−2^r translations.
* If l inside W, a v in im(X) with a(l)=1 gives rank r−1, precisely one translation for each hyperplane of W not containing l. The remaining N−1−2^(r−1) nonzero translations leave W unchanged (including v outside the image).

These formulas are microstate transition counts, not free probabilities. If i is graph-automorphism orbit of W, multiplicity is M_R(r) times its orbit size; grouped count C_ij is integer and weight_i C_ij=weight_j C_ji. In a normalized symmetric basis the averaged shift is A_ij=sqrt(C_ij C_ji)/[21(N−1)]. Both the integer detailed balance and total multiplicity sum N^8 are checked for every transition. For R=1..4 we independently enumerate each actual representative voltage matrix's nonzero v and e and verify the formulas. For R=8 the matrix has 1761 rows and 233631 nonzero entries, compared with the underlying 2^64 graph basis.

Exact counts and numerical diagonalization over 82 supplied g values (0 plus geometric grid from 1e−5 to 1) show rank three is never the mode for R=4..8; max probabilities .09348, .005105, .0002102, .000007538, .0000002523 respectively. R=3 does support near-full rank 3 at large g, but this is because the deck rank cap is three, not dimensional selection. This finite scan alone does not exclude windows between grid points, so we prove the all-g large-deck obstruction next.

## Exact large-deck limit and uniform rank obstruction

Let P_e be the projector averaging **all** N translations of the edge e, including identity; A_e=(N P_e−I)/(N−1), A_R=mean_e A_e. Restrict to GL(R,2)-invariant rowspace wavefunctions. Modulo l_e the fixed quotient rowspace has dimension s≤7. The rowspace lifts form 2^s graphs of linear functionals (rank s, not containing l_e) and one preimage W containing l_e (rank s+1). The uniform projector on a fiber coset becomes one rank-one projector on these rowspaces. Its normalized vector has amplitude squared 1−2^s/N on the rank-(s+1) preimage and total amplitude squared 2^s/N on the graph lifts: the count is exactly N−2^s choices of edge column outside the quotient image, versus 2^s choices inside. (R≥8 ensures every lift is possible.) In this block, indicator D_e=1_{l_e∈W} is the distinguished coordinate projector; rank-one projector difference has norm sqrt(2^s/N). Thus

  ||A_R−K|| ≤ eps_R = 2^((7−R)/2)+1/(2^R−1),  K(W)=k(W)/21,

where k(W)=#physical edge classes in W. Restricting further to graph automorphism invariant states cannot increase the bound. For large R the limiting energy of a rowspace is D(W)−g k(W)/21.

Using the actual seven integer characteristic-polynomial types and rational root isolation at 10^-28, scaled integer square-root enclosures of each e(x) at 10^-18 give strict rational interval inequalities for all 417199 subspaces (exact invariance under all 336 actions checked). The critical coupling is e_full=D(F2^8) in [.03165135598368378,.03165135598368379]. For every proper nonzero W,

  D(W)−e_full k(W)/21 > delta=0.00745.

The minimum by rank is .007450578, .008915056, .010276593, .011880479, .012218377, .009966321, .007843729 for ranks 1 to 7. Largest proper k is 15. It follows the limiting ground is rank 0 for g<e_full, rank 8 for g>e_full and exactly the two endpoint rowspaces degenerate at g=e_full; all proper ranks remain gapped there. There is an avoided crossing at finite R, not a proven finite critical transition. The inequality depends on the stated m,h.

For any finite-R ground of the bare graph comparator, Rayleigh bounds give P_intermediate≤2 g eps_R / Delta(g), where Delta(g)≥delta for g≤e_full and ≥delta+6(g−e_full)/21 above. Since (6/21)e_full>delta, the uniform-in-g bound is

  P(1≤rank≤7) ≤ min(1, 2 e_full eps_R/delta).

At R=24 (16,777,216 sheets) this is .0234704, and R=32 .00146687. It vanishes for all couplings in the large-deck limit, even if g scales with R. This sharply rules out robust intermediate-rank selection in the specified bare collective switch model, not arbitrary graph dynamics. In particular no rank-three phase can be deduced from this mechanism.

## Exact induced Wilson-projector interaction

Let hat e(c)=2^-8 sum_x e(x) (-1)^(c·x), c in the Heawood cycle space dual to the character classes. Orthogonality yields the exact static matter energy

  D(W) = sum_c hat e(c) 1_{c in W^perp}
       = sum_c hat e(c) 1_{Xc=0}.

So every virtual closed propagation contributes a Wilson-flatness projector on the actual cycle labels. A general cycle is a disjoint union of degree-two components since Heawood is cubic. Rational intervals certify all coefficients nonzero with the following signs:

| cycle edge count | components | number | coefficient sign and representative value |
|---:|---:|---:|---:|
| 0 | 0 | 1 | +.031651356 |
| 6 | 1 | 28 | −.001199515 |
| 8 | 1 | 21 | +.000142158 |
| 10 | 1 | 84 | −.0000126945 |
| 12 | 1 | 56 | +.00000147626 |
| 12 | 2 (disjoint hexagons) | 42 | −.00000150012 |
| 14 | 1 | 24 | −.000000149236 |

The coefficient for the disconnected pair of hexagons has opposite sign from a connected twelve-cycle, even though both have the same support weight. This is a concrete topology-sensitive induced many-cycle interaction, not just a length penalty. The dominant term is the shortest apartment, but the full competing signs matter. These coefficients are static filled-band energy, not a dynamical continuum magnetic coupling.

## Exact finite thermal rank-three modal interval and its limit

If sheet relabelings are gauge, the physical graph Hilbert has one state per rowspace (not a weight for every voltage matrix). With g=0, for R≥8 all 417199 rowspaces occur. The canonical thermal partition by rank is Z_r=sum_W,dim W=r exp(−b D(W)), where b=physical inverse temperature times N if total energy is N D(W). Taylor series interval arithmetic using positive fixed-point rounded terms and explicit tails, together with the exact e(x) intervals, verifies **for every b in [350,351]** that Z_3≥7.407699 while every other Z_r≤6.855402. Thus rank three is the most probable rank with no explicit rank penalty in this finite thermal, unlabelled geometry comparator. It is broad modal selection, not near-unity probability; the numerical grid gives maximal rank-three probability approximately one third. The alternative labelled-map Gibbs measure carries m_R(r) multiplicities and does not share this interval. At fixed physical inverse temperature and N→∞, total cost N D(W) suppresses positive rank exponentially whereas even the labelled-map entropy grows only 8R log 2, so rank zero returns. This cannot serve as a scale-independent three-dimensional universe.

## Actual many-fermion vacuum dressing: a stronger macroscopic obstruction

The bare geometry comparator neglected wavefunction overlap. At R=1 the previous packet had two sheets with overlap near .93. Here every deck shift v≠0 flips one signed edge in exactly N/2 character blocks (orthogonality of finite deck characters). The full Slater overlap factors into a product of their single-character overlaps. A physical edge on the tree can be switched before choosing a tree gauge; a simultaneous sheet gauge change on both matter frames leaves the absolute overlap invariant. There is no claim that a graph switch alone automatically enforces the gauge phase. The absolute envelope suffices without any chosen phase.

The exact uniform bound follows directly from the occupied graph chart. At m=1,h=.5, the occupied frame is [(T);I](I+T^T T)^−1/2 with T=h B(m+sqrt(m²+h² B^T B))^−1. The inverse is B=(2m/h)T(I−T^TT)^−1, and ||T||<u=3/5 by degree bound ||B||≤3. For ||T||,||T'||≤u,

  ||B−B'||_F ≤ L ||T−T'||_F, L=4(1+u²)/(1−u²)².

This follows by the inverse difference identity and ||T^TT−T'^TT'||_F≤2u||T−T'||_F. A physical signed-edge flip gives ||B−B'||_F=2. Principal-angle sine matrix has Frobenius norm at least ||T−T'||_F/(1+u²), by the chart's normalized orthocomplement. Finally, |det(V^TV')|²=prod_j(1−sin²θ_j)≤exp(−sum_j sin²θ_j). Therefore

  |det(V^T V')| ≤ exp[−2/(L²(1+u²)²)] = exp(−512/83521) < .993889.

Actual exhaustive 5376 overlaps (256 characters, 21 physical edges) lie in [.9282183923,.9310156413]. Fifteen random physical-cover direct determinants, up to R=5 (224 occupied orbitals) independently agree with character products to numerical precision. No weak coupling approximation entered the overlap factorization.

For any projected graph-state Hamiltonian retaining the ground Slater frame of each cover, the normalized kinetic magnitude is bounded by exp(−512 N/(2·83521)); all row sums of absolute switch amplitudes are below this number, regardless of gauge phase. The first positive rank static energy per sheet is >.00895 by the exact intervals. The ground-state trial rank zero has energy ≤0, hence

  P(rank>0) ≤ min(1, g exp(−(512/83521)2^(R−1))/.00895).

At g=.1, R=12, the rigorous upper bound is 3.9425×10^-5; at R=16 it is 6.4508×10^-87. The actual numerical overlap bound decays far faster. This orthogonality catastrophe defeats even the full-rank branch if the matter is forced to remain in the supplied instantaneous vacuum and g is fixed. It does not prove the full many-body model stays fragmented: the total graph mixing norm scales as gN while the single particle–hole gap remains 2m, so a vacuum projection is not uniformly controlled in that limit. Dynamical dressing involving excited sectors or genuinely bounded-support sheet-switching (leaving the abelian voltage family) is necessary to escape this particular obstruction.

## Replay
Run rank_dynamics.py, rank_limit.py, vacuum_dressing.py, local_sheet_switch.py. They write matching frozen JSON files and use NumPy/SciPy/SymPy; no external packages beyond those. The other five Python files are copied incidence and band helpers from the previous packet, not new replay modules. All assertions run locally in the server environment; full repository CI/hardware not tested.

## A genuinely bounded-support escape: permutation-sheet transpositions

There is a natural way around the volume-exponential suppression. Leave the Abelian translation family and use permutation voltage covers, with each matching defined by a permutation P_e∈S_N on the sheets (the established Gross–Tucker construction). A transposition of two entries of one P_e crosses only two physical bonds. Then ΔB is rank one and has exactly four changed entries, Frobenius and trace norms both 2, independent of N.

The same massive graph chart T(B) obeys a **forward** dimension-uniform Lipschitz bound:
 
  ||T(B)−T(B')||_F ≤ [h/(2m)+h³ d²/(4m³)] ||B−B'||_F.

Proof: split the difference of h B M^-1 into the B change (||M^-1||≤1/(2m)) and inverse change. The square-root difference is the solution of a Sylvester equation with both square roots ≥m, so its Frobenius norm is at most ||h²(B^TB−B'^TB')||_F/(2m) ≤ h² d ||ΔB||_F/m. The inverse difference contributes at most h d times this quantity divided by 4m². At m1,h=.5,d3 the forward coefficient is 17/32, and thus ||ΔT||_F≤17/16.

Any two such charts with operator norms ≤u=3/5 have all principal cosines ≥(1−u²)/(1+u²)=8/17 by the normalized graph overlap formula. Their squared sine sum is ≤||ΔT||_F². Applying −log(1−x)≤x/(1−q) for 0≤x≤q=1−(8/17)² now gives a rigorous **lower** overlap bound

  |det(V^T V')| ≥ exp[−(17/16)²(17/8)²/2] = exp(−83521/32768) > .07817.

This bound is uniform in sheet count; it is the opposite of the collective Abelian upper bound. The static vacuum cost change is also bounded independently of N by 1.5: trace-norm Lipschitz for the positive square roots supplies h²/(2m)·2d||ΔB||_* ≤1.5 (using the eigenvalue trace perturbation inequality, or the integral resolvent representation). Every instantaneous matter gap still ≥2m.

The additional verifier local_sheet_switch.py tests 12 fully occupied Slater vacua through 64 sheets (896 sites, 448 occupied orbitals). The actual one-switch overlaps lie [.92956,.93102] with no decay to zero. In every disconnected starting example, tenacious fragmentation is escaped by merging exactly two Heawood cells (one 28-site component, all other 14-site components unchanged), with energy change .01791557 independent of total N. In all random-permutation trial examples, the connected graph remains connected and energy changes of either sign occur. These are local comparators, not a macroscopic ground-state connectivity or dimension theorem. But they supply an honest route to construct geometry with actual bounded-support switches while retaining the massive fermion vacuum, without relying on exponentially suppressed simultaneous translations. Full many-body ground-state control for interacting local switches, and dimensional selection in the vastly enlarged permutation-voltage space, remain open.
