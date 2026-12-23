# Local auxiliary compactification: exact arithmetic, localized magnetic sources and a static Higgs obstruction (2026-12-23)

## Scope and repository delta
This extends the immediately preceding native block-charge construction (commit dbc7fb66b4b5a343e2d66581715ee76a9358fa9c, analysis/rocky_toe_replays/helicity_curvature_locality_20261223/compact.md and compact.py). I reviewed its report/diff and the incoming fc00ca71b4a5404e641cd8363a157e549a1457a4 pass 13111 on distinct E8/elliptic-family parity; these results do not resolve the compact block magnetic problem. Primary contexts: Arkani-Hamed, Cohen, Georgi, dimensional deconstruction, https://arxiv.org/abs/hep-ph/0105239 ; discrete charge-lattice residual symmetry classification, Petersen, Ratz, Schieren, https://arxiv.org/abs/0907.4049 ; Gaiotto et al. generalized global symmetries, https://doi.org/10.1007/JHEP02(2015)172 . The construction below is a supplied auxiliary microscopic gauge geometry, not a derivation of the native K or a physical chiral theory.

## 1. Exact local presentation of the formerly extensive generator
Let the blocks have sizes m_b, total N, g=gcd_b m_b, a_b=m_b/g and d=N/g. The prior compact magnetic lattice has integer means n_b and globally integer weighted mean, with fractional relative branches A_(m_b-1)/K. Its electric lattice has generators u_b=1_b/m_b, s=1/N times the all-ones vector, relative v_i=K P_b e_i. Exact relations are

    d s = sum_b a_b u_b,       sum_(i in b) v_i = 0.

Indeed the first relation is primitive since gcd(a_b)=1. There are no cross relations between relative and mean sectors: the lattice is free of rank N. Earlier proper-support obstruction applies in this original sheet-coordinate expression, not in an enlarged gauge network.

Introduce reference unit characters r_b and connect them by differences r_b-r_parent (or along the native reference graph); pin r_root=u_0 to avoid an extra photon. Introduce neutral characters x_b=u_b-r_b and z=s-r_root. Introduce local arithmetic nodes for a_b*x_b and d*z: multiply an integer by the binary doubling recursion, with separate doubling and addition, and aggregate weighted leaves by pairwise summation. Each elementary character relation has support at most three, coefficients at most two, and is neutral under the common diagonal U(1). Equate the two output nodes:

    d z = sum_b a_b x_b.

Every intermediate relation has a unit pivot; eliminating it over Z gives the original presentation exactly. This also avoids high diagonal charges on intermediate arithmetic nodes (all are neutral). Each input and intermediate may be copied along a tree to bound fanout by introducing auxiliary equalities. The new microscopic geometry has added degrees of freedom and control terms. Locality here means in the augmented tree/code geometry, not that an arbitrary binary addition tree is already a subgraph of the original complex. Reference copies can be connected on native edges.

The relative block sum relation can be implemented by local partial sums, or using the actual spanning tree in section 3. Equality constraints are exact compact Higgs character constraints (a torus homomorphism); if imposed as hard constraints the gauge group is exactly the original compact torus. This is not merely a matching Lie algebra, since integral elimination tracks global quotients.

## 2. Remove torsion using local auxiliary Higgs pins
The old locks x_b=0 and v_i-v_j=0 for connected block graph give residual group U(1) x Z_d x product_b Z_(m_b). The new local pin z=0 removes the Z_d. Pin any one v_i=0 per block to remove Z_(m_b). Their electric shifts are local in the auxiliary presentation, while in original sheet coordinates z=s-u_0 is the extensive character proved unavoidable in the earlier support theorem. Therefore the locality theorem has not been contradicted; its degrees of freedom have been extended.

The arithmetic presentation remains exact mod ANY q, prime or composite: unit pivots are invertible even over Z_q. Original hard-constraint kernel has q^N configurations because the primitive relation yields a free rank-N lattice. Old locked kernel cardinality is q gcd(q,d) product_b gcd(q,m_b). New locked kernel has exactly q configurations (diagonal). The same presentation can impose local finite modular Gauss constraints by requiring each row of the character matrix to vanish mod q. This is group-level counting, not finite-temperature gauge dynamics.

Computed 7,371 exact modular cardinality checks on 273 size partitions via Smith normal form, for q=2,3,4,5,6,7,9,15,16 at all three constraint sets. Examples [2,3] old torsion Z30, [3,3] Z3 x Z6, [4,4,2] Z2 x Z4 x Z20, with exactly one surviving free factor. Native sparse blocks [15,15,15,27315] old torsion product Z15^3 x Z27315 x Z1824. All 1,575 small native blocks plus 3,735 singleton blocks instead give Z15^1575 x Z27360. New pins remove every factor in either geometry. Native large partition evaluated by exact formula, not dense SNF.

## 3. Native relative magnetic source lift with local path support
Choose a spanning tree T_b on the induced physical graph of a block. Replace the relative block relation with local tree-divergence relations v_i=(B_T f)_i, where each edge has a new neutral character f_e. Tree incidence over Z injects the edge lattice as the zero-sum vertex lattice; leaf elimination solves f uniquely. Thus this presentation is integrally equivalent to sum_i v_i=0, has no extra torsion, and works also for every Z_q. A high-degree sum at a node can be implemented by elementary partial sums in that node, each with coefficients ±1 and support three. Neutral tree-flow coordinates are auxiliary character generators, not original physical currents.

For a refined local magnetic cocharacter n=(e_i-e_j)/K within a block, all mean character evaluations vanish, while v_i(n)=+1, v_j(n)=-1 and the rest vanish. The unique integer f evaluation is the oriented unit flow on the tree path i-to-j. Every gauge coordinate outside that path (and its local arithmetic copies) is zero. This realizes a local fractional magnetic source in the enlarged compact group without an extensive mean shift. It is not automatically a low-energy source in the Higgs-locked phase.

Rebuilt the complete 27,360-vertex native augmented graph, selected three previously used 15-site components [0,7,16], and the connected reservoir of 27,315 vertices. Each small component has depth-four BFS tree, 14 original internal edges with tree path length 1 and four with length 7. The reservoir has depth-five BFS tree, with all 84,924 original internal edge endpoint pairs connected by tree paths of length <=9, mean 4.444821. Exact reservoir histogram: length 1:27314, 2:6960, 3:7306, 5:7312, 6:1088, 7:16000, 8:11264, 9:7680. Thus a nearest-neighbor fractional pair source requires at most nine physical tree-edge flow changes, plus bounded node arithmetic, independently of K. This is a static cocharacter lift, not an autonomous tunnelling schedule or a volume-independent theorem for all possible resolutions.

The global common magnetic cocharacter n=1 evaluates to one on each u_b,s,reference, and zero on every neutral arithmetic variable. Hard final pins admit exactly these common integer cocharacters.

## 4. Finite penalty: a newly identified soft arithmetic mode and repair
Hard constraints are not finite energy. Consider the quadratic Hessian of a Villain/Higgs locking comparator in independent neutral coordinates (unit kinetic metric), each elementary arithmetic constraint and each old endpoint lock weighted J. Let x_R=1/a_R,z=1/d and all other x_b=0. Set every intermediate to the correct arithmetic output. Both terminal outputs have value 1, so all arithmetic terms vanish. Only x_R and z endpoint pin terms would cost energy (including z pin makes the bound valid even after removing the global residual). Rayleigh gives

    lambda_min <= J(a_R^(-2)+d^(-2))/2.

Actually the minimally pinned Hessian computed below includes the old x locks but not z, making the upper bound looser still. In the native sparse case a_R=1821,d=1824, upper 3.0106883954e-7 J. The 46-variable mean presentation has 42 hard rows, 37 independent neutral chart coordinates. Numerical old-pin Hessian lowest eigenvalue = 4.356534806694436e-8 J. This mode is from binary amplification and remains a serious finite-stiffness cost even though exact hard algebra is trivial.

Adding the necessary single z pin gives minimum 8.700422443317867e-8 J, still below the Rayleigh bound. One supplied repair is to put a direct unit Higgs pin on each neutral arithmetic node. This adds J I in the neutral chart and gives computed minimum 1.000000087004225 J. It preserves the final hard kernel because all arithmetic outputs vanish there. It is not the original physical Hamiltonian: it adds many explicit charged condensates and alters the metric. Likewise a graph of reference copies on the native expander, with bounded pendant unit leaves, can retain a positive graph gap. For reference Laplacian gap lambda and at most D leaf copies per reference, variance of the enlarged graph is <=(1+2D) Var_ref + 2 sum_leaf (y_leaf-x_parent)^2 by evaluating at mean_ref. Hence augmented graph gap >=min(lambda/(1+2D),1/2). This bound controls the equality network alone; it is not a full coupled physical mass-gap proof with arbitrary kinetic metrics.

## 5. Sharp counterweight: deconfining the same relative magnetic source is obstructed by the Higgs pins
In a compact exterior lattice with angle links A, Higgs phases phi, integer Villain sheets n and k, and integer Higgs charge row c, set

    F=dA-2*pi*n
    G=dphi-c*A-2*pi*k
    V=c*n+dk.

Then exact cochain identities are

    dG=-c*F-2*pi*V,       dV=c*dn.

Thus a relative magnetic charge on which the Higgs condensate has nonzero character is an endpoint of an integer Higgs vortex. A common magnetic charge annihilated by the condensed neutral characters has no such obstruction. This is a compact charge-pairing statement, not an inference from Lie algebra dimensions.

In three-dimensional cubic exterior space suppose static energy includes positive canonical kinetic terms

    E >= beta ||F||^2/2 + kappa ||G||^2/2.

By norm Cauchy,

    4*pi^2 ||V||^2 <= (||c||^2/beta + ||d_1||^2/kappa) (2E).

The cubic curl incidence has ||d_1||^2 <= 12 (periodic Fourier or Dirichlet restriction). If c*dn has a unit pair of opposite endpoints at dual graph distance R, integer vortex flow must have ||V||_1 >=R, by pairing its divergence with a 1-Lipschitz distance function; ||V||^2>=||V||_1 for integer entries. Therefore a rigorous static string energy bound follows:

    E >= [2*pi^2/(||c||^2/beta + 12/kappa)] R.

For a unit neutral Higgs pin, c is one canonical coordinate, ||c||^2=1. Every separated relative pair violating that pin has positive linear static energy cost at fixed beta,kappa. An elementary local arithmetic row also has uniformly bounded norm (<=5 if doubling with coefficients 1,-2). Multiple rows only strengthen the available bound if their energies are included. This is conditional on a canonical positive stiffness in the enlarged coordinates; the native original-sheet metric or a dynamical finite-temperature free energy may differ. No quantum gap, vortex entropy balance, or continuum photon pole is proven here.

The precise distinction: a local auxiliary fractional magnetic source may exist algebraically, but simultaneously Higgs-condensing all residual factors and allowing these relative monopoles as deconfined low-energy magnetic particles is impossible in this static canonical action. Conversely retaining relative vortices as gapped/confined defects is consistent with one surviving diagonal gauge mode and unit block charges.

## 6. Coulomb comparator and limitations
With the enlarged fields hard synchronized on both angles AND integer magnetic lifts in the diagonal cocharacter, the remaining action is the ordinary compact U(1) Villain comparator with effective beta equal to the sum of the unit-coordinate kinetic weights. Then the unit u_b Wilson operators are ordinary diagonal Wilson loops and known weak-coupling Coulomb bounds apply (Guth, PRD 21, 2291, https://doi.org/10.1103/PhysRevD.21.2291). Merely locking angles while independently summing magnetic lifts gives a product of Villain weights, not a Villain weight at the summed beta. No claim of a fixed-coupling unrestricted Coulomb phase for the finite-penalty model, uniform Berry transport, monopole fugacity or chiral boundary dynamics. All constructions supply additional degrees and Higgs interactions; no autonomous selection of K. The previous hard global mean barrier is not magically removed by rewriting its electric character as an auxiliary neutral variable.

Replay: `FIBRE_SOURCE=/path/to/augmented_hodge.py OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python compact.py`. Frozen JSON includes all exact SNF checks, native mean Hessian and actual tree path census. Source fallback /tmp/rocky_ab/augmented_hodge.py; if absent, arithmetic calculations still run and native source unavailable is reported.
