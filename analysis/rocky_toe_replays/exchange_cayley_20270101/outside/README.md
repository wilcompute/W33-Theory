# The native optical antiflags select protected Majorana codes

## Scope and prior work

This pass starts from the actual two signed torsion Cayley forms (Life v0.204, `reciprocal_cover_20270101/outside/cayley_winding.py`) and their two affine coordinate systems on the eight native toroidal Heawood charts. It independently reconstructs the point/line chart action and links it to a new physical code classification without using a pre-labelled Fano incidence table for the code's syndrome geometry.

The repository already has native Majorana fault analysis and optical antiflag work, in particular `rocky_toe_replays/klein_arithmetic_and_exchange_20261231/optical.md` (eight chart Majoranas, three-path probes, coherent phase operations) and `rocky_toe_replays/relational_resources_20261229/control.md`. A master grep of single-cell/Majorana-Hamming/optical-Knill-Laflamme terms found these and the earlier quintic-cubic-photon-code comparator. This is not a comprehensive novelty search. Established primary antecedents include [Hastings, Small Majorana Fermion Codes](https://arxiv.org/abs/1703.00612), [Vijay and Fu, Quantum Error Correction for Complex and Majorana Fermion Qubits](https://arxiv.org/abs/1703.00459), [Knill and Laflamme, general QEC](https://arxiv.org/abs/quant-ph/9604034), and [Fidkowski–Kitaev, interacting Majoranas](https://arxiv.org/abs/0904.2197). Standard Majorana/Hamming stabilizer techniques are not newly claimed. The distinctive result here is the exact correspondence of the two independently defined native toroidal affine systems, Heawood **edges and antiflags**, and the maximum protected omitted-check spaces, together with a uniform parity field mechanism that recognizes the complementary saturated-winding quartets.

## 1. Recover the literal Heawood graph from paired affine differences

Keep the eight chart masks and affine labels from the previous winding calculation:

    masks = [127,6714,7384,5910,3357,4563,2955,1742]
    A = [0,1,2,4,3,5,7,6]
    B = [0,1,2,4,5,7,6,3]

The affine labels are binary triples. Their 14 affine hyperplanes each define extended Hamming [8,4,4] binary self-dual codes C_A,C_B. Recompute the 168 type-preserving automorphisms of the native graph with Fano lines {l,l+1,l+3} (mod 7), and transport each rotation-system sign through its actual cyclic neighbor order. This gives the actual chart permutations. The 42/14/14 quartet orbits and signed orientable 14+14 supports are recovered, exactly matching the affine hyperplanes. C_A∩C_B={0,all-ones}.

For each unordered pair {i,j} of charts, define paired differences

    (a,b)=(A_i+A_j,B_i+B_j) ∈ (F2³−0)×(F2³−0).

The map is injective: two distinct pairs with the same differences cannot intersect (each coordinate is a bijection), and their union would then be a quartet common to both systems, impossible. Hence exactly 28 of 49 paired differences are realized. Reconstruct the nonzero-difference labels of the seven native graph lines by the unique fixed vector of their actual chart stabilizers on A, and similarly the seven points on B. The resulting labels, in the original cyclic point/line order, are

    A-line labels:  [7,4,5,2,6,3,1]
    B-point labels: [4,7,2,3,5,1,6]

All 168 group transformations intertwine these point and line actions. Directly, the unique binary bilinear form separating the two cases is

    aᵀ D b with D = [[1,0,0],[1,1,1],[1,0,1]].

D is nonsingular. The value is zero on the 21 missing pairs and one on the 28 pairs realized by charts. The zero set is precisely the actual 21 Heawood edges, not merely isomorphic by its cardinality.

There is a stronger native correspondence. For every actual nonincident point p and line l, the three length-three paths p–line'–point'–l make a nine-edge theta network. Any two paths form a hexagon; each hexagon appears in two of the eight toroidal charts. The six charts used by these three arm pairs are distinct. Direct rotation face tracing verifies that the **remaining central pair** has paired difference (label(l),label(p)). This holds for all 28 optical antiflags.

For each missing difference pair, the two affine translations on chart addresses, i→A⁻¹(A_i+a) and i→B⁻¹(B_i+b), form two disjoint perfect matchings. Their union is always one Hamiltonian 8-cycle (all 21 checked). The two neighbors and a center produce 168 pointed triples, covering all 56 chart triples exactly three times.

## 2. An actual physical 8-Majorana cell has two exact effective Majoranas

Use the earlier signed quartic local Hamiltonian H_c=H_A+H_B. The verifier recomputes it in a sparse exact Clifford monomial algebra from the native oriented quartet orbits:

    H_c=2I−16P_c,   rank(P_c)=2,
    spectrum -14 twice,+2 fourteen.

The uniform Majorana zeta=N/sqrt(8), N=sum_i gamma_i, and its parity partner eta=i zeta Pi, Pi=gamma_0...gamma_7, satisfy exactly

    zeta²=eta²=I, {zeta,eta}=0,
    [H_c,zeta]=[H_c,eta]=0,
    i zeta eta=−Pi.

The effective odd operators zeta and eta obey CAR also across cells, with physical grading. The even projector P_c commutes with both. Their restrictions generate the full rank-two matrix algebra, confirmed by trace pairing of I,N,i N Pi,Pi. Thus no unidentified low-state degrees are removed: the full 16D local algebra factors into an effective 2D matrix factor and an 8D spectator factor. H_c acts only on the latter. This does not assert that eta is a primitive one-Majorana mode; it is a high-weight parity-dressed operator supplied by the physical cell.

Take eight such cells, indexed by the actual chart positions, hence 64 physical Majoranas and 16 exact effective Majoranas. Put C_A on the eight zetas, C_B on the eight etas. Each is self-dual and even; together C=C_A⊕C_B is a self-dual length-16 binary Majorana stabilizer space of rank 8. Its signed parent stabilizer is exactly the product of the prior opposite-parity Cayley spinor signs, now acting on the effective modes. All 65,536 signed stabilizer multiplication identities are verified. The natural total physical parity is −1, with no coherent mixture of total parities.

## 3. Classify all parity-compatible linked stabilizer omissions

Represent each parent affine generator by its constant coefficient and three linear coefficients. The exact parent syndrome of an effective Majorana support (u,v) is

    s(u,v)= ( |u| mod 2, sum_{i∈u} A_i ; |v| mod 2, sum_{j∈v} B_j ).

Use binary vectors throughout. For a subspace W of parent syndrome labels, omit the corresponding linear combinations of stabilizer checks, i.e. retain R=Ann(W)⊂C. The natural signed projector is

    Q_R = |R|^{-1} sum_{c∈R} epsilon_c Gamma_c.

It defines 2^{dim W} logical states; the allowed parity-compatible W annihilate the all-ones total parity check. Verify exact signed projector squares and fixed odd parity for all 49 resulting protected codes below.

A one-cell arbitrary error in the effective matrix algebra is a linear combination of I,zeta_i,eta_i,i zeta_i eta_i. Across the eight cells there are 25 distinct monomial basis errors including I. The product of any two errors, up to irrelevant phase, is a monomial on at most two cells. No nonidentity such product lies in C (min cell support of C is four). Knill–Laflamme therefore holds iff each nonzero W syndrome is absent from all two-cell products: no nontrivial error product can lie in R^perp\R.

Of 127 possible nonzero parity-compatible syndromes, the 64 odd/odd choices all occur as a pair zeta_i eta_j, since both affine labels run through F2³. The 14 even/even choices with only one nonzero difference arise from two zetas or two etas. Of the remaining 49 even/even nonzero difference pairs, we just proved that exactly 28 occur by taking both Majoranas in the same two cells.

Consequently the **21 good omitted directions are precisely the literal Heawood edges**. The other 106 one-dimensional omissions all fail with explicit two-cell monomial witnesses. All 625 ordered one-cell error pairs are covered; the certificate reproduces the entire effective two-cell error set. Unlike the preceding two-cell parity-pair construction (only flagged single-Majorana recovery), this corrects unflagged arbitrary one-cell noise.

This extends to the original 64 physical Majoranas, not merely the effective subspace. Let E,F be arbitrary operators each supported in one physical cell, even and odd parity-homogeneous components allowed. If support agrees, their product E†F is supported in that cell, and its compression by P_c belongs to the full effective 2D matrix algebra. If support differs, compression factorizes into the two compressed operators with the ordinary CAR grading; the even block projectors commute with all other cells. In either case the effective KL identity implies the physical KL identity. The corrected error model includes arbitrary local operators on a single eight-Majorana cell, including leakage into its spectator sector and odd poisoning errors. Ideal recovery exists; no measurement circuit, parity-restoring physical reservoir, or noisy threshold is supplied.

## 4. Maximum protected omitted subspace: native optical theta networks

For any dimension r, every nonzero W element must be one of the 21 incidence flags. Such a W has injective coordinate projections into the two F2³'s (neither component may vanish for a nonzero element), so dim W≤3. If dim W=3, W would be the graph of an invertible map M, and aᵀDM a=0 for every a, forcing DM to be alternating. An alternating 3×3 matrix has even rank≤2 in characteristic two, contradiction. Thus no 3-dimensional W can correct all unflagged single-cell errors.

Enumerate all two-dimensional W by triples {x,y,x+y} of the 21 flags. There are **28**, each flag occurring in four. Each W is precisely the middle three edges of one actual optical theta network: the three points lie on the nonincident target line and the three lines go through the nonincident starting point. Exact comparison uses the actual path enumeration of section 1. This makes the native 28 optical antiflags select 28 exact two-logical-qubit codes. All possible 504 extensions of a good 2-space by a good extra element fail closure inside the good set.

All 49 protected codes are replayed with explicit normalizer and stabilizer supports, minimum effective Majorana distance 4 and minimum cell distance 3. The r=1 code has 384 nontrivial logical monomials and 8 malignant three-cell erasure sets; r=2 has 960 and 20. Each full logical weight enumerator is invariant within the 21 or 28 orbit. The lowest total-cell-support check basis has respectively weights [4,4,4,4,4,4,5] and [4,4,4,4,5,5], by greedy basis extraction in the binary matroid with supports sorted by weight. These are effective support-in-cells bounds; parity-dressed eta operators and check circuits are not low-weight in original physical Majoranas.

One can give an exact commuting Hamiltonian parent by adding supplied positive penalties (I−S_j)/2 for each of the remaining generators to the eight cell H_c. All checks commute with H_c and the other checks, hence the 2^r-dimensional code is the exact gapped ground space. The physical spectator gap is 16; if each check penalty is λ>0, the gap is at least min(16,λ). A primitive low-body realization is not claimed.

## 5. A collective physical parity field recognizes free versus torsion winding

Let Z_i=i zeta_i eta_i=−Pi (a physical local even operator). All Z_i commute, and their product is the fixed total physical parity −1 in the natural opposite-Cayley code. For a chart subset S, the parent syndrome of the parity product Z_S is

    (|S| mod 2, xor_{i∈S} A_i; |S| mod 2, xor_{i∈S} B_i).

All odd support sizes have odd/odd syndrome; size two and six give a realized antiflag. The 28 torsion quartets have either exactly one affine summation zero or the other, according to their Cayley family, and cannot be logical parity operators on any protected code. By exact enumeration the remaining 42 free-winding quartets (the saturated rank-seven orbit of Life 0.202) have incidence syndromes: one complementary quartet pair S,S^c for each flag. These are the only nontrivial parity-subset logical monomials modulo the total parity stabilizer, and none belongs to the retained stabilizer.

This is a sharper distinction than equal scalar clock energy: the free-winding quartets generate the leading four-cell parity-sensitive logical operators, whereas the torsion quartets themselves define the signed stabilizer parent. The missing syndromes in the latter carry the exact physical information about which free quartets become undetectable on a chosen code.

## 6. All-order uniform collective-field transparency with a flat gap

Supply the positive flat outer penalty H_out=Δ(I−Q_R), Δ>0, and couple a uniform local parity field V=sum_i Z_i, so H_eff=H_out−hV. Unlike the generic single-cell-error statement above, this is a claim about an actual specific Hamiltonian. It is not valid for arbitrary choices of check energies.

The spectral projector E_k of V for a Z-configuration with k negative eigenvalues has expansion

    E_k = 2^-8 sum_{S} K_k(|S|) Z_S,
    K_k(j)=sum_u (-1)^u binom(j,u) binom(8-j,k-u).

On the odd-parity sector only odd k occur. Compress E_k into Q_R. Every nontrivial term surviving the compression is a free quartet in one of the complementary pairs of section 5. They have equal coefficient K_k(4) and their operators differ by the negative sign of total parity, so the pair cancels. The identity and total parity supply

    Q_R E_k Q_R = [binom(8,k)/128] Q_R  (k odd)
                 0                       (k even).

The verifier proves all 441 such projector identities in exact Gaussian-integer Clifford algebra (49 codes times 9 projectors). Thus compression of *every* power and spectral function of V is scalar, not just the first few moments. The four spectral weights, in increasing eigenvalue order (-6,-2,2,6), are (1,7,7,1)/16.

For any orthonormal logical vector ψ, the normalized nonzero projections E_k ψ/sqrt(w_k) form a common four-dimensional auxiliary space; the projection identities hold also between distinct logical vectors. The span of all E_k applied to the code is invariant under Q_R and V, and has dimension 4·2^r. On it the exact matrix is

    H_eff = I_(2^r) ⊗ [ Δ(I_4−|v><v|) − h diag(-6,-2,2,6) ],
    v=(1,sqrt(7),sqrt(7),1)/4.

Every level in this cyclic space is exactly replicated across all logical directions at every h. Outside the space Q_R is zero, so energy is at least Δ−6|h|. The lowest auxiliary eigenvalue is strictly below that threshold for every finite h: a vector at a minimizing diagonal entry has nonzero overlap with v, lowering its Rayleigh quotient by Δ times its squared overlap. Thus the ground degeneracy 2^r is exact under the arbitrary-strength **uniform** parity field in the fixed total odd sector. Since the full physical Clifford algebra factors into exact effective modes and independent spectator factors, adding the physical cell Hamiltonians retains this result (spectator vacuum, gap 16). The absolute gap need not be volume-uniform in any extended many-cell generalization; here at large h it becomes small.

Direct full 128-dimensional fixed-odd-parity diagonalization, independently building Jordan–Wigner matrix operators on eight effective fermionic modes, checks the lowest energies of representative r=1 and r=2 codes at fields 0,.01,.025,.05,.1,.4,1,4,−4. Max predicted branch residual is below 2.5e−14. At h=.05, Δ=1, common lowest energy −.0203156489493 and first gap .72031565. At h=4 common lowest −23.06525214, gap .06525214.

## 7. Important counterexample: ordinary nonflat check penalties split

A flat code projector may be a many-cell interaction. The same all-order protection cannot be inferred from the commuting-code gap alone. For the minimum-total-support independent check basis of each of the 49 codes, give each violated check one unit of energy. A fourth-order path of a uniform parity perturbation through the four distinct sites of a logical S has denominators determined by the numbers of violated checks after 1,2,3 toggles. All are positive (distance under parity-only products is four). Its rational coefficient is

    A(S) = sum_permutations 1/[cost({i_1}) cost({i_1,i_2}) cost({i_1,i_2,i_3})].

Repeated-site paths and lower-order return terms have scalar compression. Hence the two complementary paths contribute -h^4 [A(S)-A(S^c)] Z_S to the fourth-order nonscalar effective Hamiltonian. **All 49 tested minimum-support basis parents have at least one nonzero difference.** This is not a theorem for every possible weighting/basis. Numerical h=.05 splits the chosen rank-one and rank-two lowest branches by 7.01843e−6 and 3.03887e−5 respectively, while their flat parent branch has numerical splitting at roundoff. A nonuniform parity field likewise loses the complement argument. The flat parent or another physically derived symmetric denominator mechanism is essential.

## Replays

    python optical_codes.py > optical_codes.json
    OPENBLAS_NUM_THREADS=1 python parity_clock.py > parity_clock.json

The first module uses only the Python standard library; the second imports the first and NumPy. The frozen outputs record the native automorphism checks and optical assignments, 127 one-omission controls, all 49 protected code support certificates, exact compressed spectral checks, exact rational path-difference coefficients and independent ED. No physical hardware, no autonomous selection of the outer code or actual clock from the parity field, no microscopic implementation of high-weight checks, no full TOE is claimed. The exact result is a new operator-level connection of physical parity, native optical winding and unflagged information protection.
