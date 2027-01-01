# Actual three-term monad cubic, flat singlet branch and color–weak mass separation

Scope: an explicit stable holomorphic SU(3) bundle on the Fermat quintic and free Z5 quotient, supplied as a compactification comparator (not derived from exchange). This extends the preceding `conjugate_sector` investigation (Life 0.189, 4aee7b96). The parallel Pass13194 b716019 uses a **different rank-four SO(10) bundle and a distinguished fat point** to achieve color–weak separation. Here an independently constructed rank-three E6 comparator has actual conjugate matter and a certified doublet–triplet rank difference. Neither comparator's input compactification geometry or physical normalized couplings have been autonomously derived. Pass13195 was only reserved (85f6182d) at check time.

## Maps and actual cohomological products

Use the monad from `extra.py`:
```
A=O(-1) --g--> B=2O+5O(1) --f--> C=3O(2).
```
Its middle cohomology V is slope stable of rank three, c1=0, and Chern data c2=4H², c3=-6H³. The character arrays of H¹(V) and H¹(V*) are respectively (4,3,3,4,4) and (1,1,1,0,0); ordinary quotient gives 4×27 + 1×bar27. Each of the 27 weights under nontrivial E6 Wilson line keeps at least three net chiral families; extra multiplicities are character dependent. The previous chart-surjectivity proof and equivariance checks are carried along unchanged.

Let K=ker f, rank four, so V=K/A. In cohomology H¹(V)=coker(H⁰(B)→H⁰(C)). The wedge determinant map wedge³K→det K⊗A*≅O is multiplication by g, with wedge order giving only an overall convention. The determinant Koszul complex for K has terms
```
wedge^(4-k) B ⊗ Sym^k C ⊗ A*,   k=0,...,4.
```
All are positive line bundles: the leftmost has at least O(3) after the twist. Their higher cohomology vanishes. Thus H³(O) equals degree-three homology of this global polynomial complex. For three classes represented by u,v,w in H⁰(C), the actual cubic cup product is represented by g⊗uvw in degree three. This is a chain map since fg=0. Tensor products use ordinary symmetric multiplication, and different scalar choices of the H³(O) generator are physically overall normalization. Work modulo the quintic homogeneous relation z4⁵=−Σ_(j<4)zj⁵ and restrict total Z5 character zero. H³(O) is one-dimensional because the Z5 action preserves the holomorphic three-form.

The last three global section dimensions are 6390→5860→1935; exact sparse rational elimination gives image rank 3924 at degree three. For all 6390 relation columns and 228 allowed unordered character triples the degree-four differential vanishes as an integer identity. All nonzero cubic classes reduce to proportional remainders, and all 228 are nonzero in the chosen basis. The same normalized values reduce correctly under three finite-prime independent replays (101,103,107). `exact.json` lists all rational cubic entries and polynomial representatives. No physical HYM metric is used in this computation.

For V*, reverse and dualize the monad, K'=ker(g^t), rank six. The determinant map is wedge by the three columns of f^t, with twist det C=O(6). Degree-three input is a product of three H⁰(A*) linear classes, multiplied by the maximal 3-column f minors; the corresponding wedge-six resolution likewise has positive line terms. Last three relevant dimensions 980→2130→2385; relation rank 783. The two possible invariant conjugate triples (z0,z0,z0) and (z3,z3,z4) both reduce to **zero over Q**, so the entire conjugate cubic vanishes in this specific bundle. This is not a claim of exact all-order vanishing in other models.

## Distinct neutral family algebra and charged extra modes

Normalize Y000=1. The 4 neutral symmetric matrices Y_k are nearly dense, and Y0 invertible. Relative matrices M_k=Y0^-1Y_k commute exactly. M1 has separable characteristic polynomial
```
λ (5180 λ + 1773) (717242645 λ² + 123928497 λ + 3824739) / 3715316901100.
```
Its roots are 0, −0.3422779923, −0.1325558419, −0.0402287769. The rational algebra generated is Q⊕Q⊕Q(real quadratic), not the irreducible cubic field of the older three-family monad, nor a fat-point algebra. Distinct eigenvalues imply simultaneous diagonalization by congruence, yielding four pure neutral cubic terms over the splitting field.

By exact polynomial projectors, the ranks of neutral idempotent insertion into pairs (t,-t) are:
- zero-eigenvalue projector: (1,0,0,0,0);
- rational nonzero linear factor: (1,1,1,1,1);
- irreducible quadratic factor: (2,2,2,2,2).
This distinguishes three regularly paired families from a neutral extra direction without counting alone.

The unpaired t=3,4 four-dimensional spaces each have one common radical against the neutral pencil. Their exact basis vectors are
```
r3=(-3850/897,4845/1196,-5/9,1)
r4=(401940/58903,-74/197,-59755/117806,1).
```
Despite their invisibility to ordinary neutral pairings, the 334 triple Y(r3,r3,r4) is nonzero (exact fraction in radical.json). Choose complementary hyperplanes orthogonal to respective two-extra insertions; of 144 mixed products checked in this basis, 142 vanish and two (2,4,4) mixed products remain nonzero. Thus the additional sector does not factor off completely in this canonical splitting. This provides a potential coherent connection to the regular family sector rather than merely another isolated neutral family.

## All local bundle moduli are monadic: exact tree-level flatness gate

The derivative of the composition constraint fg=0 on the affine polynomial-map parameter space is
```
(δg,δf) ↦ f δg + δf g.
```
Each character of Hom(A,C) has dimension 21 and every corresponding block has full rank 21, certified independently modulo 101, 103, 107 (hence full rank over Q). The resulting smooth incidence variety of composition-zero maps has no infinitesimal obstruction within the map space. Each B,C,A bundle remains the same, rank conditions are open.

For the endomorphism hypercohomology of the monad, all line-bundle summands have H¹,H² zero on a smooth quintic, so only q=0,3 rows occur. In q=0, H² vanishes by the full-rank derivative; via Serre duality the q=3 H^(-2) term vanishes. Consequently all Ext¹(V,V) directions come from the polynomial maps; their dimensions by character are (9,11,13,13,11), total57 and quotient9. The quotient map-space dimension equals the moduli tangent dimension, yielding a smooth local chart up to stable bundle equivalences. All the cohomology dimensions in `extra.json` remain constant in an open neighborhood. There is therefore no local bundle modulus at this point that gives a linear 27·bar27 mass coupling (the bilinear remains zero along all local bundle moduli). Within smooth equivariant quintic polynomial deformations, the same maps still compose to zero independent of Q, rank conditions open, and H¹ dimensions similarly remain fixed. This concerns the classical holomorphic bundle reduction, not flux superpotentials, instantons, SUSY breaking, or all extra fields. Residual c2(TX)-c2(V)=6H² still requires a hidden sector or source.

## Native E6 color–weak rank difference on a D/F-flat singlet branch

From actual E8 roots, choose the earlier pair of E6 singlet weights S,N (indices 0,1 in sorted weight basis) with inner product 1/3 and SU5 common centralizer. Use true order-five alcove labels (1,0,1,0,0,1); S,N phases 0,1; roots simultaneously neutral to them and the Wilson line form the A2+A1 root system. Their cubic mass graph has five stars (three color and two weak central nodes). Center and two satellite cohomology dimensions:
- Color: (4,3,3), weight phase triple (1,4,3).
- Weak: (4,4,3), weight phase triple (0,0,4).

Use nonzero S=e1 (second neutral polynomial representative) and N=r4 as above, allowed by their Wilson phases. The **actual rational** central-to-satellite combined matrices [Y_S Y_N] have exact ranks 4 for color and 3 for weak. Thus every central color direction acquires a partner mass, while one central weak direction remains massless. This is a genuine rank-level doublet–triplet split in this new E6 sector, rather than an imposed diagonal texture. Satellite surplus remains: 2 color and 4 weak satellite modes for the specified stars, and the conjugate sector has no cubic masses. In 1000 random modular samples most configurations have ranks (4,4), so the special singlet direction is not dynamically selected by this calculation. It is not a full realistic particle spectrum.

The opposite conjugate S,N weights have available H¹(V*) modes in characters 0,1. Since their Wilson phases differ, the root S−N does not belong to the unbroken Wilson gauge algebra; only Cartan D terms arise for this two-weight vacuum. For each weight choose the conjugate VEV magnitude to match the positive physical norm of its corresponding 27 VEV. Then Cartan D terms cancel exactly, independent of unknown HYM norms. E6 cubic has no two S/N insertions (native weight sum is not a 27 weight), so both the 27 cubic F terms and the conjugate cubic F terms vanish on the branch. E6 cubic invariance forbids mixed 27²bar27 and 27 bar27² invariants at the unbroken compactification stage. Bundle-modulus bilinear terms are absent by the preceding cohomology constancy result, so these do not obstruct classical F-flatness at cubic order. F and D flatness here is a tree-level statement in the displayed sector, not proof of quantum vacuum selection or stability after including other moduli and sources. In particular zero conjugate cubic means many mirror/exotic modes still require a noncubic lifting mechanism. We did not compute physical kinetic metrics for this new monad and cannot reuse the old rank-three positive monad metric.

## Replay

Python 3, NumPy, SymPy. Run in the supplied directory:
```
python extra.py          # prior validity certificate
python cubic.py          # three primes
python exact.py          # actual rational cubic, ~10 s
python compare.py        # 684 exact rational-to-prime checks
python anticubic.py
python moduli.py
python flavorcheck.py
python split.py
python radical.py
python isolate.py
python triplets.py
```
All new scripts executed, and their JSON files are frozen; rootdata.py is the native root enumerator. Exact and modular elimination independently compute the same products; compare.py independently verifies all 684 modular entries against the rational calculation. All principal ranks and cubic zero/nonzero assertions are exact over Q (full-rank modular witness where specified).

Primary methodological references: L. B. Anderson et al., [Yukawa Couplings in Heterotic Compactification](https://arxiv.org/abs/0904.2186) (established polynomial cup-product approach); [Vanishing conditions for higher order couplings in heterotic theories](https://doi.org/10.1103/PhysRevD.110.086007) (moduli obstructions and perturbative vanishing criteria). This packet is a concrete extension to the supplied three-term monad maps and actual native E6 weight data, not a new general theory of heterotic Yukawas.

Remaining key test: derive the singlet direction from dynamics and lift the unmatched conjugate/exotic sector through actual higher-order geometric couplings, or compare with the parallel SU4 fat-point mechanism. The independent suggested physical metric, branch selection, proton stability and realistic supersymmetry breaking remain open.
