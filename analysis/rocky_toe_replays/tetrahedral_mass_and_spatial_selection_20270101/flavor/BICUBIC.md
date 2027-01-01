# Parallel SU(5) bicubic candidate: independent anomaly completion and proton selection

Reviewed parallel master commit [88c5492f](https://github.com/wilcompute/W33-Theory/commit/88c5492f63d024cd3188f5c3725c6bbd341cf7ca), report, full new Life section, and the principal spectrum, exterior-coupling, stability, parity and verification code. This is a significant change from the old quintic Spin(10) candidate. Its 16960 member has four separate modular coupling checks showing zero udd, rank-one QdL, zero eWW, and ranks (2,2,3) for up/down/leptons. These establish the computed algebraic cubic pattern, not physical masses or exact nonperturbative protection.

## New hidden monad on the actual bicubic

For the proposed invariant (3,3) complete intersection X in P5, deck weights are W=(0,1,2,0,1,2). Work conditionally on a smooth X with free Z3 action and the supplied visible stable bundle. In Pass13203 code, `ga` names the C term's shift, not A's. The actual visible monad A=O(-1), B=O^6+O(1), C=O(2) has line characters A=0, B=(-W,-1), C=-1. All maps have character zero and determinant is equivariantly trivial.

Write h=c1(O(1)), τ for the order-three character line class. Formal Chern classes from the equivariant total Chern character (reducing torsion coefficients modulo three) are

```
c2(TX) = 6h² + τ²
c2(V)  = 2h² + 2hτ + τ².
```

The visible SU5 Wilson is diag(ω,ω,ω,1,1), integral cocharacter lift (1,1,-2,0,0); its pure torsion coefficient -q²/2=-3=0 mod3.

Construct a new rank-four symplectic hidden bundle, U, via

```
O(-1)^4 -> O^12 -> O(1)^4.
```

The output f is a 4×12 block-banded Toeplitz matrix of x=(z0,z1,z2) and y=(z3,z4,z5), each triple inserted at offsets 0,1,2 on every row. J pairs each column in the first block with the reversed corresponding column in the second block by ±1, and g=J f^T. The verifier checks J nonsingular skew, fg=0, and deck covariance using C row shifts (2,0,1,2), both six-column B shifts (2,0,1,2,0,1), and A shifts the negatives of C. Any point of P5 has at least one nonzero triple; polynomial convolution by that triple is injective on the row coefficients. Thus f has rank 4 everywhere, and g too. This yields an honest equivariant symplectic bundle on every smooth candidate X, rather than only a numerical finite-field rank claim.

Its formal equivariant coefficient is

```
c2(U) = 4h² + hτ + 2τ².
```

Consequently the two bundles match the ordinary c2 and mixed hτ coefficient of TX; they miss pure τ² by one unit. In the Spin11 commutant choose q=(0,0,0,0,4) in the even-sum cocharacter lattice. The Wilson correction -q²/2=-8=1 mod3 completes the formal identity:

```
c2(V)+c2(U)+c2(Wilson_hidden)=c2(TX).
```

This comparison is made before restriction to the free quotient, so possible relations among hτ and τ² after restriction cannot invalidate the identity. It does not imply either class survives independently. As usual, matching integral characteristic classes is a necessary cohomological heterotic anomaly condition, not a complete solution of the differential Bianchi identity.

All exact rational degree-zero, one and two polynomial ranks are computed by `bicubic_hidden.py` (there are no degree≤2 defining relations on a bicubic). Results by character:

| character | H0(U) | H1(U) | wedge² row-zero H0/H1/H2 |
|---:|---:|---:|---:|
|0|0|4|1/2/3|
|1|0|4|0/2/3|
|2|0|4|0/2/3|

With determinant zero, Picard rank one, and symplectic self-duality, the absence of H0(U) rules out positive/nonnegative-slope rank-one and rank-three subbundles; the sole H0(wedge² U) is the nondecomposable symplectic bivector, ruling out a destabilizing rank-two subbundle. This is the usual Hoppe-style determinant argument adapted to a symplectic structure. The result does not require an explicit Ricci-flat metric.

The Wilson breaks the hidden Spin11 to Spin9×U1 up to global quotient, with eight Spin9 spinor16 chirals (16 total index) and neutral vector9 multiplicity between 2 and 5. The latter follows from the same self-dual exterior-complex spectral-sequence bound described in README.md: the q=3,p=-2 extra contribution is at most row-zero H2=3. Therefore b0=21−16−[2,5]∈[0,3]; asymptotic freedom is possible but not yet guaranteed. The other allowed cocharacter type has four nonzero residues (because q²=1 mod3): short A1×A3, whose spinor indices alone already exceed 3h^∨. Thus the one-nonzero-residue class is again the only potentially asymptotically free hidden Wilson repair, although this new bicubic has weaker b0 bounds than the prior quintic.

## New model cannot inherit automatic proton protection or instanton cancellation

Replace the old A3×D5 E8 decomposition by A4×A4. Embed one A4 as first-five-coordinate differences in the doubled E8 root lattice. Its scalar center grading is 3 times the sum of those five coordinates modulo five. There are 40 adjoint roots and 50 roots in each nonzero grade. All 13,680 brackets including opposite-root Cartans have been enumerated; the universal scalar grading Smith invariants are (1,1,1,5), hence Z5 only, not continuous U(1). This independently extends the charged-insertion obstruction to the new model.

The physical multiplet bundle grades are 1 for 10, 2 for bar5, 3 for 5. The exact actual deck characters are Q=2,u=1,e=0,d=1,L=0,Hd=Hu=0, heavy color triplet T=2 and conjugate Tbar=1. All of the following carry zero **both** deck and bundle-center charges:

- Wanted Yukawas Q u Hu, Q d Hd, e L Hd.
- The cubic baryon/lepton violating terms udd, QdL, eLL (their absence in the tested members is geometric).
- The dimension-five supersymmetric superpotential operators QQQL and uude, and the heavy-triplet vertices QQT, QLTbar, ueT, udTbar, and mass TTbar.

Thus absence of a light colored triplet and geometric cubic safety are not a symmetry selection rule forbidding dimension-five proton decay. Integrating out massive triplets gives schematically C5 = Y_u^T M_T^{-1} Y_d^T; even a vanishing light projection does not imply these heavy-sector factors vanish. Establish the higher cohomological/holomorphic products or the heavy Green operator along with the physical normalization. The old quintic instanton numerator and auxiliary GLSM proof cannot simply be transferred to the new two-cubic model. Local nonzero line/conic numerators never by themselves establish a nonzero compactified, fully summed physical amplitude.

The free-action claim itself should be verified over the algebraic closure, not just native finite-field points. For each of the three two-dimensional coordinate eigenspaces, compute the resultant of the restrictions of both cubics to the associated P1; nonzero resultant rules out all fixed points there. Smoothness and multiplicity preservation also require algebraic-closure certificates or a certified rational lift. The supplied parallel finite-field checks are useful controls but not, in isolation, such certificates.

Replay:
```
python bicubic_hidden.py > /tmp/bicubic_hidden.json
cmp bicubic_hidden.json /tmp/bicubic_hidden.json
python bicubic_selection.py > /tmp/bicubic_selection.json
cmp bicubic_selection.json /tmp/bicubic_selection.json
```
