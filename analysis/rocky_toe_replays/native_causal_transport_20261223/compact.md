# Physical origin and obstruction of relative fractional quantization: compact charge lattice, native auxiliary gauge field and Higgs tradeoff

## Context

The preceding fractional branch comparator introduced sheet lifts n_y=q_y/K with integer mean. It retained an exact diagonal compact Villain sector and reduced a supplied physical gradient activation barrier by K², allowing K=292 to yield O(1) energy path on the 27360-site fibre; relative links there were in a noncompact, internally flat/mixed-lift-fixed gauge. This pass distinguishes that useful comparator from a genuine compact relative gauge group, supplies an explicit finite auxiliary field realization, derives exact electric selection rules and a local Higgs obstruction, and tests whether microscopic K can be selected by topology or existing matter. Primary background: [Gaiotto–Kapustin–Seiberg–Willett, Generalized Global Symmetries](https://doi.org/10.1007/JHEP02(2015)172), [Sulejmanpasic–Gattringer modified Villain gauge theory](https://doi.org/10.1016/j.nuclphysb.2019.114616). The finite compact Wilson proof from earlier passes is not claimed to extend automatically to the newly compact relative group.

## 1. Exact magnetic and electric lattices

Let N fibre sites, 1 the all-ones vector, P=I−11^T/N, A={z∈Z^N:sum z=0} (root lattice A_(N−1)), and W=P Z^N (dual weight lattice within the relative subspace). The arithmetic-neutral fractional magnetic period lattice is

    L_K=Z·1 ⊕ (1/K) A.

It is magnetic because if one interprets all N gauge fields as compact with n periods, the torus is G_K=R^N/(2pi L_K). Its global electric character lattice is exactly

    L_K^* = {e: sum e_i∈Z, e_i−e_j∈K Z for all i,j}
          = (Z/N)·1 ⊕ K W.

Here (Z/N)·1 means {q/N 1:q∈Z}, NOT a finite cyclic quotient. Proof: magnetic basis columns 1 and (e_i−e_N)/K; evaluate Dirac pairing with each basis. The dual basis columns are 1/N 1 and K P e_i for i<N. Magnetic covolume is N/K^(N−1), and dual covolume reciprocal. Every allowed electric e can be written q/N 1+K Pz with q∈Z, z∈Z^N.

This creates a precise distinction between two theories. In the previous noncompact-relative comparator its ordinary sheet source Wilson e_y was well-defined under common integer lift shifts. In the fully compact G_K theory it is NOT a genuine Wilson character for K>1: pairing with (e_y−e_j)/K violates integrality. The uniform source 1/N·1 is genuine and has unit diagonal charge but no relative-mode coupling.

### Strong locality obstruction

If a character e∈L_K^* has even ONE zero component, all its other coordinates lie in K Z, by the difference condition. Its total diagonal charge is therefore divisible by K. For K>1 every genuine unit-diagonal-charge matter representation necessarily has FULL fibre support. A sheet-local minimal nonzero genuine charge is K e_y, of diagonal charge K. This statement is not merely that a particular source fails to be gauge invariant, but excludes all proper-support unit-diagonal-charge vectors.

More generally, given a fixed matter charge set inside L_1^*, exact refinement K requires K divide the integer gcd of all coordinate differences of all charges. If all differences vanish, the gcd=0 and no K is selected. If any sheet-local electric unit charge is physically required, gcd=1 and K=1 is forced. Fundamental center order three in some other exceptional matter representation does not by itself establish the actual numerical charge vectors on the fibre, and cannot be used to choose a larger K. Exact gauging of a relative electric one-form subgroup is forbidden if dynamical matter explicitly breaks it (finite heavy matter can at most leave approximate emergent symmetry). The replay checks 1,186,290 pairings, 2895 proper-support cases and explicit gcd examples.

## 2. Native local residue field realizes the lattice, but does not select its modulus

For each external plaquette introduce r in Z_K on each native fibre edge, separate from the previous modular Gauss register. Choose an integer representative, and take B1 r/K as the fractional sheet increment, whose total is exactly zero. Changing representatives shifts it by an integer root vector, absorbed into L_1. Sum over original integer-neutral sheet branch n^(0) in L_1 and over r to get

    n = n^(0) + (1/K) B1 r ∈ L_K.

Connected incidence B1 over Z_K has image all zero-sum residue vectors by the rooted tree construction, with K^(E−N+1) preimages per residue. The resulting quotient classes are exactly L_K/L_1 ≅ A/K A ≅ (Z_K)^(N−1). Prior H1(Y;Z)=0 and connected H0 imply H1(Y;Z_K)=0, so fibre face-boundary translations act transitively on the preimages; quotient them to remove the constant degeneracy. Each unit r_e increment is a strictly local pair fractional branch change ±1/K at adjacent fibre sites. Every modulus K works, including composite K, with the same construction. Torsion-free incidence topology therefore provides NO arithmetic mechanism selecting the threshold K=292. At native E=85050,N=27360,K=292 the number of relative cosets is K^27359 (~10^67450.4), but each native local register carries just K labels; the fibre cycle degeneracy before quotient is K^57691. These large counts are not physical vacuum degeneracies unless actual dynamics and observables warrant it.

For a genuine fully compact gauge construction, the above Z_K labels may represent an external discrete two-form gauge field valued in A/K A. Relative 1-form gauge parameter lambda (external link cochain in A/K A) acts as a→a+2pi lambda/K, r_2→r_2+d lambda mod K, with integer carry absorbed in n^(0). Then da−2pi n^(0)−2pi r_2/K is invariant. This is gauging the finite subgroup L_K/L_1 of the electric one-form symmetry, changing the magnetic flux lattice and projecting electric charges as above. It requires all microscopic charged matter respect the gauging. A Wilson line not satisfying the projection may be made gauge-invariant by an auxiliary surface S with boundary C and phase exp[−2pi i <e,r_2(S)>/K], but then it is surface-dependent (not a genuine autonomous local charge); surfaces linked with fractional magnetic flux distinguish it. The previous noncompact massive-relative term cannot simply be transplanted into the new compact one-form gauged action without the appropriate mixed-lift/Stueckelberg transformations. Relative fractional defects are genuine monopole branches only in an appropriate compact quotient theory; a charge-K Higgs condensate in the original compact group instead gives fractional-flux vortices, not unrestricted genuine fractional monopoles.

### Supplied dynamical residue ground-state comparator

At a fixed base and in a finite truncation, local r shifts and local integer-neutral pair moves generate the neutral residue states within a given common-branch sector. A supplied Rokhsar–Kivelson style constrained Hamiltonian can have amplitudes proportional to sqrt of the actual positive fractional Villain weights: for each adjacent allowed pair x,y with local action S(x),S(y), form the rank-one normalized projector onto

    |v> = e^(−S(y)/2)|x> − e^(−S(x)/2)|y>.

It annihilates the square-root Gibbs vector, and extends by local controls whenever S(y)−S(x) is local under the update. Its coefficient can be bounded by 1; support is the affected labels and energy-difference stencil. Quotienting duplicate residue representations and truncation boundary conditions remain necessary. Ground-sector uniqueness follows only within connected finite components of the supplied move graph; no lower bound on mixing gap, no spontaneous finite-K choice and no common-branch tunnelling mechanism follows. The replay independently verifies 36 such two-state projectors have unit trace and null vector. This is a concrete *dynamical implementation* of a supplied finite residue measure, not derivation from primitive native matter or true compact gauge theory.

## 3. Exact residual gauge group of local Higgs exchanges

In genuine G_K the allowed relative electric characters (q=0) are K W. Consider charge-K relative bifundamental Higgs fields on every native edge, with charges K(e_u−e_v). Connected incidence means their integer charge span is K A. The quotient of all relative characters by condensate charges is

    K W / K A ≅ W/A ≅ Z_N.

To see the arithmetic explicitly, P e_i maps to class of sum z mod N, and each root e_i−e_j is trivial. In basis P e_i (i<N), root basis e_i−e_N corresponds to columns of I+J_(N−1), whose determinant is N and cokernel Z_N (relations identify all classes and then impose N times the generator). Thus Higgs kernel is U(1)_diagonal × Z_N, independent of K. Explicit order-N representative of discrete subgroup is relative angle (2pi/K) P e_i. The replay checks 5445 relative-character classes.

Any neutral Higgs character with proper support is automatically in K A by the locality obstruction, so **no collection of such local relative Higgs fields can remove this residual Z_N factor**. A genuine weight Higgs K P e_i can remove it, but every nontrivial weight class has full support on N sheets. In the ordinary independent torus U(1)^N (different original magnetic lattice Z^N), charge-K edge Higgs fields instead leave U(1)_diag × Z_K^(N−1). This distinction is a test of the true global gauge group, not a prediction of deconfined topological order: whether the residual discrete gauge sector confines or remains topological still depends on interactions.

One possible architectural escape is to refine compact groups blockwise, G=product_b G_(m_b,K_b), retaining block-local uniform charge 1_{B_b}/m_b, then supply interblock Higgs fields of charges u_b−u_c with u_b uniform unit charge in block b. Their supported size is m_b+m_c rather than N. Condensing them locks block-average gauge transformations to one U(1); relative discrete factors from intra-block Higgs remain. At exact common block-field lock, Maxwell coefficient is sum_b m_b beta=N beta. This is a different block model with supplied interface/interblock locking, not proof that the original polar graph dynamically produces it. It illustrates how a factorization choice, not a numerical value of K alone, could reconcile locality and final diagonal charge.

## 4. Quantitative electric/magnetic refinement tradeoff

The smallest-norm nonzero vector of W is P e_i, with norm²=(N−1)/N: identity ||Pz||²=(1/N)sum_{i<j}(z_i−z_j)^2 and any nonconstant integer z has at least N−1 unequal pairs. Thus the minimal sheet-distinguishing unit-diagonal character is, up to sign of the relative weight and site permutation,

    e^(i)=1/N·1 + K P e_i.

Its relative squared charge is K²(1−1/N), diagonal norm²=1/N. At K=292,N=27360, the relative squared charge is 85260.8836 (in unnormalized charge units), and the massless pole fraction of total microscopic squared charge is 1/[1+K²(N−1)]=4.2868e−10. The uniform unit-diagonal probe instead has no relative part and pure diagonal response.

If relative vector mass scale m and microscopic coupling g are held fixed, the preceding Gaussian contact estimate for same-site source becomes

    D_ii(p)=g²/(N p²)+g²K² sum_{j>0}|u_j(i)|²/(p²+m² lambda_j),
    massive/diagonal ratio <= K² N G_i p²/m²,

where G_i=(L^+)_{ii}. Thus the 1%-correction upper momentum scale p/m shrinks by 1/K from the previous [charge matching certificate](https://github.com/wilcompute/W33-Theory/blob/246bf920a853e2c4a6a35a4be1fdf6f65d05eab6/analysis/rocky_toe_replays/finite_mixed_coulomb_20261222/charge_matching.json). Native K=292 values: flag 3.5102e−6, point 2.2746e−5, triangle center 3.3629e−6. This is tree-level matching in a specified Gaussian model, not a measured constant. The apparent 1/K² magnetic activation gain now has a K² relative charge cost at fixed mass scale.

### Microscopic Higgs scaling can cancel both gains and costs

Supply relative edge Higgs kinetic Villain term with phase theta_e and integer lift s,

    (v²/2) ||d_X theta_e−K(a_v−a_u)−2pi s||².

Around flat Higgs vacuum with gauge phase fixed for the massive vector expansion, this is physical mixed stiffness kappa=K² v² with physical mixed period 1/K. With Maxwell coefficient 1/g², relative vector mass²=g²K²v² lambda_j. For allowed sheet-distinguishing charge K, low-momentum relative contact coefficient becomes K²g²/(g²K²v²)=1/v² times Green diagonal. Thus contact cost relative to fixed Higgs units does not grow with K in this supplied mechanism. But likewise, a fixed microscopic penalty on INTEGER vortex mismatch scales physical gradient stiffness J_phys=K² J_int, since physical fractional lift is integer/K. The activation bound proportional to J_phys/K² then loses its reduction. At fixed J_int the original lower 1026J_int remains; with K292 and fixed physical J, by contrast the refined lower was .0120332J. Hence refinement at fixed physical stiffness is not obtained for free by replacing a unit-angle compact Higgs charge with K. A microscopic law selecting K must also explain which stiffness is held fixed, the global gauge quotient and allowed matter. No arbitrary K selected by root dimension can be inferred.

## 5. Practical dynamics and remaining obstruction

The local residue field plus supplied RK update provides explicit reversible fractional exchanges; true compact quotient also modifies which Wilson observables physically exist. If common compact nbar is instead an independent register on each base plaquette, then the exact algebraic splitting G_K=U(1)_diag×G_relative makes its shift a local base operation. But in the original sheet-local microscopic alphabet this shifts every sheet simultaneously, not a derived local primitive. Treating it as an independent degree is another architectural choice. Neither the base-local construction nor the finite residue generator supplies autonomous clock dynamics or a fixed-penalty unrestricted 4D Coulomb proof. The prior noncompact-relative neutral Wilson theorem remains a valid conditional comparator; a completed compact relative theory must respect the new genuine-charge lattice and its possible residual discrete sector before claiming realistic electrodynamics.

Replay compact.js: 1186290 exact integer-scaled Dirac pairings, 2895 support tests, 5445 residual tests, 13083 finite modular-flow assignments, 36 normalized RK projector tests, native numerical ratios and gcd compatibility checks. All executed in V8. No full historical audit, CI, chiral dynamics or hardware. No measured constants derived.

### Example simultaneous sufficient design window
At fixed physical stiffness J, relative mass scale m, gradient barrier target B, and probe x=p/m, the preceding sufficient route and 1%-matching conditions require a candidate K between ceil sqrt(JE/B) and floor[sqrt(.01/(N G_i))/x], also dividing the fixed matter charge gcd. For B=J, x=1e−5 the lower candidate is 292; flag upper is 102, triangle upper 98, point upper 664. Thus the particular simultaneous sufficient certificates do not overlap at flag or triangle sites but can at point sites if matter permits. This is not a necessary physical no-go: the route upper and relative contact upper may both be nonsharp, and Higgs-induced mass scaling can change the window.
