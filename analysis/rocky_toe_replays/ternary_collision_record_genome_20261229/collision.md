# A sharp ternary boundary for native collision memory

Previous Life v0.24 established a pair/Wigner partial-transpose spectrum relation. Here we derive a physical channel (a single input/output carrier exchanging with a separate program register), a complete exponent-three boundary for ordinary two-step entanglement breaking, and a certified example with positive ordinary quantum capacity despite that serial obstruction.

## One microscopic unitary, arbitrary program

Let G be an odd finite abelian group of order n. The linear permutation
 U|x,j>=|x−2j,x−j>
is exactly unitary (determinant 1). Feed the first input with an arbitrary state A, the second with program ρ; retain first output and trace second. Write the channel Λρ(A)=Tr_E U(A⊗ρ)U†. On a matrix unit |x><y| it is
 Λρ(E_xy)=Σ_{u,v: x−u=y−v} ρ_uv E_(x−2u,y−2v).
Its normalized Choi matrix is precisely the surviving pair R12(ρ) of the three-share code from last pass, via x=a+j. Thus the physical programmable collision channel has CP/TP and unitality for arbitrary ρ, while its Choi partial transpose has Wigner spectrum. This is an actual single-carrier input/output operation with a separate program input and discarded environment, not two simultaneously independent copies of a bare qutrit at different times.

Define the algebraic coCP map Φρ=T∘Λρ. Its Choi is the Bell-diagonal R12(ρ)^T2; hence Φρ is CP if and only if Wρ≥0, but positive and trace preserving for every physical program (composition of CP with transpose). It is not a permitted quantum channel on arbitrary reference-entangled inputs if Wρ has a negative entry. In the group Weyl convention D(a,b)=χ_b(a/2) X(a)Z(b), Φρ is the possibly signed Weyl sum with weights Wρ(q,z) and displacements D(−2q,−z). Its multiplier on D(a,b) is Tr ρ D(−a,2b), by the character orthogonality in the Wigner formula. These identities are verified as full Choi, not just moments.

## Characteristic-three is exactly the universal two-collision entanglement-breaking boundary

If exponent(G) divides three, 2b=−b. Let P be parity on the program labels. Then the multiplier is Tr ρ D(−a,−b). Composition of two such algebraic maps has multiplier χρ(−v)χσ(−v). It equals a genuine covariant measure-and-prepare channel: POVM E_u=D_u(PρP)D_u†/n, prepared states D_u σ D_u†. The POVM sums to identity by Weyl twirling; a character expansion gives multiplier Tr(PρP D_v)Tr(σ D_v†)=χρ(−v)χσ(−v). This proves the composite is entanglement breaking, including for Wigner-negative programs whose individual Φ maps are not CP. No physical intermediate Φ is implied.

For the real physical channels, ΛσΛρ=TΦσ TΦρ=Φ_(σ^T)Φρ because transpose conjugation reverses the Weyl momentum labels. This is precisely the previous measure-and-prepare composite, hence **every ordinary two-collision sequence with independently supplied programs and discarded environments is EB** on exponent-three alphabets. No claim about corrected parallel uses or retained environment/side memories. The companion temporal.md gives an independent direct matrix-unit Bell-twirl identity. The verification in channel_square.py checks full Choi equality to explicit covariant measure-and-prepare on both C3 and C3² for pure and mixed programs, with errors <1e−10.

The opposite direction has a particularly simple exact witness. If G has exponent not dividing three, choose r of odd order at least five and program ψ=(|0>+|r>)/sqrt2. On diagonal units E_xx two successive *physical* identical Λ collisions give output weights 1/4,1/2,1/4 on x,x−2r,x−4r. On E_(x,x+r) they produce E_(x−2r,x−r)/4, and similarly the conjugate. In the partial transpose of the normalized two-step Choi, this off-diagonal term connects basis vectors |x,x−r> and |x+r,x−2r>. Both diagonal entries vanish, since their output-input offsets −r and −3r are not 0,−2r,−4r for order≥5. These are n disjoint 2×2 blocks with off-diagonal entry 1/(4n). Each antisymmetric vector is an exact negative eigenvector of eigenvalue −1/(4n). Hence two physical collisions are NPT, not EB. At order three the same offsets coincide with allowed diagonals and the obstruction vanishes. Exact integer matrix-unit path enumeration confirms for C5,C7,C9,C11,C15,C3×C9 and controls C3,C3².

Together: for this native collision family on arbitrary odd abelian group labels, the property that **every two physical program channels compose to EB** holds iff the group has exponent dividing three (including trivial group). In particular C9 and C3² have equal carrier dimension yet different two-time quantum propagation. This operational discriminator is distinct from the preceding multicopy state invariant. It does not rely on a claim about the general PPT-square conjecture, which is false; the counterexample above can have NPT individual channels and does not purport to disprove any PPT-specific conjecture.

## Positive one-use coding rate despite exact serial entanglement-breaking depth

Does the universal two-step EB property mean each one-step physical channel has zero quantum capacity? No. For G=C3 the environment of a pure program collision is the same Λ channel with parity-flipped program because x−2j=x+j. Take program vector v=(-2−i,1−2i,1−i), normalize to ρ=vv†/||v||²; take input σ=AA†/Tr AA† for
 A=[[2+i,−1+i],[−2+2i,i],[−2+2i,−2+i]].
The two exact rational output matrices are constructed by matrix-unit contraction in capacity_certificate.py. Their spectra lie near (0.05990310,0.20979932,0.73029759) and (0.02602019,0.25683418,0.71714563). Rational root isolation and the atanh-series interval bounds for log certify
 I_c(σ,Λρ) = S(Λρσ)−S(Λ_(PρP)σ) > 3/50 bits,
 actual interval approximately [0.06245067578,0.06245067622].
By the established quantum coding theorem a memoryless parallel-use coding rate is at least this positive coherent information. In contrast Q(Λρ∘Λρ)=0 because the serial two-step channel is EB. Thus the same native rule has an exact two-tick memory boundary and a positive ordinary coding-rate lower bound under many independent one-use channels. Retaining environments or inserting arbitrary correction controls changes the temporal channel and is outside this statement. It does not mean a bare single qutrit can directly run the coding protocol by itself.

The rank-two SEP/PPT and CCNR-saturating witnesses in temporal.md further distinguish hidden resources from transport capability. Non-EB single-use means some reference entanglement remains, and is not equivalent to positive unassisted quantum capacity; only the explicit positive coherent-information witness establishes the latter.

## Literature and replay
Established precedents: Horodecki, Shor and Ruskai, Entanglement Breaking Channels https://arxiv.org/abs/quant-ph/0302031; Devetak, The private classical capacity and quantum capacity of a quantum channel https://arxiv.org/abs/quant-ph/0304127; recent general PPT composition limitations https://arxiv.org/abs/2612.02372 and https://arxiv.org/abs/2612.27195. The project-specific results are the native collision family, exact exponent-three equivalence and capacity witness. Not a claim of general PPT-square resolution, observed fundamental ternary physics, or a physical TOE.
Run python collision.py, python channel_square.py, python capacity_certificate.py (NumPy, SymPy). Exploratory coherent_search.py and capacity.py are also included; deterministic certificate does not depend on random search. prior_magic_pair.py imports the previous verified Wigner helpers, retained with provenance.

## The missing two-tick memory is an explicit classical record

For the physical unitary collision with pure program ψ, measure the environment label e=x−j in its defining basis. The conditional receiver Kraus operator is
 K_e|x>=ψ(x−e)|2e−x>.
For a flat-modulus program |ψ(j)|=1/√n (its phases may be non-Clifford), every conditional K_e is a unitary divided by √n. The record e is uniformly distributed independently of the input and its reference, and a local permutation plus phase correction restores the entire input exactly. Thus two independent flat-program collisions without records can be entanglement breaking on exponent-three labels, while retaining and using one classical n-valued record per collision restores perfect transmission for any number of steps. This is ordinary environment-assisted recovery, not access to two independent temporal copies of a particle.

For a nonuniform pure program, after undoing the permutation a diagonal contraction with entries min_j|ψ(j)|/ψ(x−e) restores the input conditional on successful filtering. All n outcome branches have identical successful Kraus operator, so uniform success is n min_j|ψ(j)|². This is optimal for this specified environment-basis measurement and full-dimensional exact recovery, since a contraction cannot invert a singular value smaller than the minimum. If any program amplitude vanishes the guaranteed success is zero, without ruling out different choices of measurement.

The K_e have Hilbert-Schmidt Gram identity (their permutations are distinct because doubling is invertible) and Choi rank n. For the flat program, any classical-result-assisted exact reversal with no quantum side channel and receiver dimension unchanged must have at least n distinguishable outcome values: a full-space reversible CP subchannel has rank one (its Kraus operators are proportional to a unitary, by the full-space Knill–Laflamme condition), and summing fewer than n such branches cannot yield Choi rank n. Thus in one shot the log n classical record size is also minimal in that setting. Verification on C3,C5,C9,C3² establishes every branch, singular-value and Gram identity. This identifies the missing accessible record precisely and respects the distinction between ordinary two-step composition and adaptive control.

Run python environment_record.py as an additional entry point.
