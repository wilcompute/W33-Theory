# One E8 parent: exact correlated Higgs and family representations, cubic normalization, and center obstruction

The project has used an E6 force plus supplied height cost, independent family scalar, 351' and conjugate SM-singlet Higgs fields, and extra vectorlike matter for a circle-unification comparison. Pass13186 found aligned E6 torus minima but failed to recover CKM from a single family ternary cubic; Pass13187 reserved the question of a common E8 parent. The substantive 13187 output was not available at this replay's start. We ask a narrower algebraically decidable question: can the proposed elementary and composite fields all be realized as restrictions of actual E8 representations, and what does the *same normalized parent exchange* do? Previous native E6 pair invariant and its normalization are in [e6351](https://github.com/wilcompute/W33-Theory/tree/f435ca815120f639d6452bec75cf2d33db3998d0/analysis/rocky_toe_replays/reciprocal_volume_witness_20270101); actual compensated 351' SM-singlet branch in [compensatinghiggs](https://github.com/wilcompute/W33-Theory/tree/5687078646964127b160259a5afc52d693c547e0/analysis/rocky_toe_replays/exchange_arithmetic_gravity_20270101). Established parent tensor products and branching conventions: R. Slansky, [Group theory for unified model building, Phys. Rep. 79 (1981), table 53](https://web2.ph.utexas.edu/~vadim/Classes/2004f/Slansky.pdf), and [Branching rules and Clebsch–Gordan series for E8](https://electronicsandbooks.com/edt/manual/Magazine/J/Journal%20of%20Mathematical%20Physics/PDF/V17/JMP1976V17N08.pdf) (the 3875 branching). The parent irreps are established group theory; the independent exact lattice replay and quantitative grade++ compression/projection and linked family cost are the contributions here. No physical compactification or spectrum is inferred solely from tensor calculus.

## 1. Global center lock: a family-singlet 27 can never be an E8 restriction

Construct the 240 doubled-coordinate E8 roots: all permutations of (±2,±2,0,...,0) and all eight sign vectors with even negative count. The ordinary dot product is one fourth the doubled-coordinate dot product, so each root has norm²=2. Choose the primitive A2 roots doubled e1−e2 and e2−e3. E6 is their perpendicular root system (72 roots) and the A2 system has 6 roots. Each mixed root projects onto an A2 weight with triality t=(m1+2m2) mod 3 for A2 Dynkin entries m1,m2. Exact E6 projected weight coordinates in a simple-root basis have residue classes

    t=0: (0,0,0,0,0,0)
    t=1: (2/3,1/3,0,0,2/3,1/3)
    t=2: (1/3,2/3,0,0,1/3,2/3).

Grade counts are (78,81,81) among roots and eight Cartans add to grade zero. Thus the adjoint branches as (78,1)+(1,8)+(27,3)+(bar27,bar3) with correlated E6 and A2 center characters (the common kernel is a diagonal or anti-diagonal Z3 depending on conjugation convention).

This is not only a 248 restriction: the E8 simple-root Cartan determinant is exactly one, so E8's weight lattice is its root lattice. Every weight of every E8 irrep is an integral sum of roots, and the matched residue rule is additive. In particular a nontrivial E6 center character paired with trivial A2 triality **cannot appear in the restriction of any single E8 representation** before family symmetry breaking. Family-singlet 27 (or the symmetric traceless two-27 tensor, center charge twice that of a 27) is forbidden. The earlier 351' Higgs compensation calculation with independent family-singlet 27/Higgs representations can be a low-energy comparator only after family breaking or effective projection; it is not directly the field content of one unbroken E6×A2 parent. Neutral family decuplets have triality zero and are not excluded by this test.

## 2. Actual E8 adjoint-pair exchange, exact integer spectrum without dense diagonalization

The code chooses an actual E8 simple-root basis, checks unimodularity, and computes each root's integer coordinates a. For its simply laced lattice use the bilinear cocycle epsilon(a,b)=(-1)^(a^T L b), where L is strictly lower triangular Cartan matrix plus the identity. With the lattice root-vector convention

    [E_r,E_s] = epsilon(r,s) E_(r+s) for root sums,
    [E_r,E_-r] = -H_r,
    [H,E_r] = (H·r)E_r,

the invariant form has B(E_r,E_-r)=-1; using simple-coroot Cartans its metric is G. Exact integer adjoint action tables implement each bracket. All 240 opposite commutators on 248 basis vectors are checked (59,520). Distinct nonopposite commutator identities are also tested independently. These are the Lie algebra matrices, not a guessed E8 irrep dimension match.

Let M=2Ω with Ω=sum T_A⊗T_A in the normalization C2(ad E8)=30 (same root length and factor of 1/2 as previous E6 force). Its integer ordered-pair weight-block matrix is

    M = Cartan dot − sum_r ad(E_r)⊗ad(E_-r).

The 61,504 ordered tensor states partition into 9,361 total-weight blocks; exact Weyl reflections map these to five representative blocks. The zero-weight block of dimension 304 is largest. In every orbit representative the exact polynomial identity for symmetric tensors is

    (M+60)(M+12)(M−2)(I+Swap)=0,

and on antisymmetric tensors M(M+30)(I−Swap)=0. Rational trace moments reconstruct multiplicities, then orbit counts reconstruct the full exchange spectrum:

| pair symmetry | E8 parent channel | dimension | Ω |
|---|---|---:|---:|
| symmetric | trivial | 1 | -30 |
| symmetric | 3875 | 3875 | -6 |
| symmetric | 27000 | 27000 | +1 |
| antisymmetric | adjoint | 248 | -15 |
| antisymmetric | 30380 | 30380 | 0 |

The dimensions agree with established E8 tensor decomposition, but here the Casimir and projectors are actual exact native operators.

## 3. Grade++ compression identifies the necessary high-dimensional parent and exact projection weights

Restrict both carriers to grade +, namely (27,3), dimension 81. The mixed generators change grade and have zero compression; the grade-preserving part of Ω is precisely Ω_E6+Ω_A2, with no independent arbitrary relative normalization. The previous E6 identity gives exchange eigenvalues (-13/3,-1/3,2/3) on (bar27,bar351,bar351prime), while A2 fundamental exchange gives 1/3 in symmetric 6 and -2/3 in antisymmetric bar3. This yields

| total pair symmetry | E6×family channel | dim | compressed Ω |
|---|---|---:|---:|
| sym | (bar27,6) |162|-4|
| sym | (bar351prime,6) |2106|+1|
| sym | (bar351,bar3) |1053|-1|
| antisym | (bar27,bar3) |81|-5|
| antisym | (bar351prime,bar3) |1053|0|
| antisym | (bar351,6) |2106|0|

Independently checked on all 1,620 compressed weight blocks and 53,865 actual integer matrix entries, by polynomial identities and exact trace multiplicities. This compression is *not* an assertion that the entire grade++ subspace is invariant under Ω; E8 generators can exchange it with other pair sectors.

The symmetric grade++ subspace has no E8 trivial weight by family triality. Its 3875 and 27000 projector compressions can therefore be recovered from the linear spectral identity Ω=-6 P3875+P27000. It follows that

| selected grade++ irrep | weight in 3875 | weight in 27000 |
|---|---:|---:|
|(bar27,6)|5/7|2/7|
|(bar351prime,6)|0|1|
|(bar351,bar3)|2/7|5/7|

Crucially **the entire (bar351prime,6) is already pure 27000**: it saturates the maximum eigenvalue +1 as a compressed expectation and hence lies in the maximal eigenspace of the Hermitian full exchange. Its conjugate (351prime,bar6) is therefore also available from that parent representation, the natural representation to contract with identical grade-plus matter in a symmetric bilinear. This is not an elementary adjoint carrier; introducing a dynamical 27000 scalar or a composite, its kinetic normalization, and isolation of the desired channel needs a binding mechanism. Similarly the antisymmetric bar27×bar3 has weight 1/3 in the adjoint and 2/3 in 30380, whereas the other two antisymmetric channels are pure 30380.

This creates a useful distinction for the family anomaly compensator of Pass13185: the neutral family decuplet (1,10 or bar10) occurs in antisymmetric 8⊗8 of the family-adjoint sector, not its symmetric square, and must be in 30380, since the adjoint has no such decuplet. It is center-allowed but not an elementary adjoint restriction, and obtaining a *chiral* fermion in that representation is a new field-content/topological problem. Merely finding it in a tensor product does not produce a local propagating Weyl multiplet.

## 4. The E8 force fixes relative E6/family exchange, not cubic/force coefficient

The native pair formula from e6351 is

    Ω_E6 = I/6 + Swap_27/2 − D^T D/2
    Ω_A2 = Swap_F/2 − I/6.

On identical overall symmetric carriers Swap_27=Swap_F, hence

    compressed Ω_E8 = Swap_F − D^T D/2.

The constant cancels! Relative to the E6-only force of Pass13181, the E8 parent doubles family exchange while leaving the attractive cubic projection coefficient unchanged. An independent positive cubic cost λ D^T D with force coefficient g still needs λ>g/2 to reverse that sign. The group does not by itself generate that coefficient or select λ/g. The parent Casimir projector that favors pure 27000 selects (bar351prime,6), in which family is **symmetric**: that does not automatically realize the desired independently repelling family-height selector. The full operator algebra therefore restricts possible unifications rather than uniquely choosing one of those competing phases.

Another structural check concerns microscopic statistics. The E8 adjoint bracket restricted grade+++ is proportional to the symmetric E6 d_ijk tensor times totally antisymmetric family epsilon_abc. This follows from the unique antisymmetric equivariant map to conjugate grade and agrees with the proven adjoint overlap exclusively in bar27×bar3. For a single left-handed adjoint Weyl species, the Lorentz-scalar bilinear of identical Weyl fields is symmetric in internal indices (fermion anti-commutation and the antisymmetric spinor contraction cancel). An antisymmetric invariant f_ABC thus gives zero for a Yukawa term with two identical fields and one adjoint scalar. Multiple adjoint species with antisymmetric species coefficient or additional representation channels can evade this. A symmetric 351prime×6 scalar branch from 27000 can couple to the symmetric matter tensor, but carries family structure rather than an independent family-blind singlet. Consequently invoking one bare E8 Lie bracket cannot derive the desired neutral masses and family mixing of Pass13186.

Replay: python e8parent.py (NumPy/SymPy, no external data). All parent exchange normalization, center-lock and compressed spectral calculations are exact integers or rationals; the physical coupling and realization caveats above are essential. No selection of the two heights, electroweak/Planck scales, chirality, conjugate-sector binding, or a numerical CKM matrix is claimed.

## 5. The large elementary parent is not perturbatively economical

In the chosen normalization I_R=dim(R) C2(R)/248, C2(R)=60+2Ω_R for the above adjoint-pair irreps. The exact indices are I(3875)=750, I(27000)=6750, I(30380)=7350. If interpreted as complete elementary representations in a 4D nonsupersymmetric unbroken E8 Yang–Mills model, the standard one-loop convention β(g)=b g³/(16π²) gives pure gauge contribution -11 C_A/3=-110, just one real 27000 scalar contribution +6750/6=+1125, and just one Weyl 30380 contribution +2×7350/3=+4900. Both together give b=5915 even before the rest of the matter fields. Thus a weakly coupled ultraviolet-asymptotically-free realization with these complete elementary multiplets fails. At an ordinary gauge strength of order α=1/25, even the naive group-enhanced loop parameter α I/(4π) for either large representation exceeds unity. That is a perturbative diagnostic, not a controlled calculation of a Landau scale. Compositeness, strong coupling, compactification/truncations and a broken-group spectrum can evade the elementary-parent assumption; this result demands such additional physics rather than supplying it.

## 6. Independent audit of the arriving Pass13187 ratio-one result: full operator rather than basis-pair diagonal

The parallel [Pass13187](https://github.com/wilcompute/W33-Theory/commit/685a659a717acd2e792b9a354ccfb98206e787ab) adds a different-plane commutator-squared scalar cost and verifies its diagonal on all 6561 grade-plus root pairs. Its normalized bracket term is exactly the bracket contraction B†B below (the root structure constant squared is 1 in the unit root-vector basis, or 1/2 with the parallel convention and prefactor 2). We independently reconstruct each actual signed root bracket on grade++ using the E8 adjoint matrices, rather than just its basis diagonal.

For each total-weight block, M=2Ω is the compressed integer exchange and P is full two-carrier swap. The actual grade++ bracket vector z in a block is zero if the total weight is not a root; otherwise it has the signed root-sum entries. Across all 1620 blocks and 53865 entries,

    B†B = z z^T = −M(I−P).

Its rank is 81, with nonzero spectral value 20 on the antisymmetric (bar27,bar3) channel; it vanishes on all symmetric grade++ states. Its diagonal matches the parallel merge indicator on all 6561 pairs. Therefore for the stated supplied distinct-plane energy Ω+B†B, the full compressed spectrum is:

    symmetric: −4, −1, 1 (same as Ω);
    antisymmetric: 15, 0 (rather than −5,0).

This confirms the basis-pair interaction from Pass13187 and exposes its precise operator extension. In an E6×A2 product basis the bracket is cubic symmetric d times family alternating epsilon, so it contains interference and is not the diagonal merge projector on arbitrary superpositions. For distinct plane fields one can indeed choose this invariant coupling with the specified relative normalization. If both carriers are instead identical bosons in the same spatial/plane mode, their internal tensor is symmetric and B†B vanishes *identically*. Thus no independent positive merging penalty follows from this parent bracket on that symmetric internal sector; the difference between separately labeled plane fields and the earlier identical-carrier many-copy height law must be derived dynamically. This is not a refutation of the different-plane construction, whose additional field-assignment hypothesis is explicitly respected.
