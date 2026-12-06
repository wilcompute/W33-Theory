# Exact four-defect fusion and controlled non-Clifford rotation

The untwisted convolution model uses equivariant vector bundles on X×X, X×Y, Y×X, Y×Y. Here V=F2^4/<1111>, G=V⋊S4, X=G/H0 and Y=G/H1. Identify both with V. An element (v,p) acts on X by px+v and on Y by py+v+c(p) (the sign is immaterial in characteristic two). The transition cocycle c has adjacent-transposition values (7,1,1), in low-three-bit representatives. X×Y is transitive. The stabilizer of (0,0) is C3=ker(c), and D_j is the line bundle induced by its character ω^j. On Y×X, D_j* uses the opposite phase, with the arguments reversed. This model uses untwisted equivariant convolution (see established group-theoretical tensor-category context in [Etingof–Nikshych–Ostrik](https://annals.math.princeton.edu/wp-content/uploads/annals-v162-n2-p01.pdf)); it does not equip the mixed boundary defects with braiding.

## Four inputs, all output types

For D_j D_k* D_l D_m*, fix outer endpoints (0,x). Flat path data are three intermediate vertices in Y×X×Y: 512 paths for each endpoint. The stabilizer K_x acts as a monomial representation on the path fibre. There are three orbits of x under H0=S4: 0, one-coordinate class (four possible), and two-coordinate class (three possible). Their stabilizers are S4, S3 and D8, respectively.

For a path fixed by p in K_x, its character contribution is the product of its four edge characters. To calculate the exponent on (a,b)∈X×Y, choose a transport t_{a,b} taking (0,0) to (a,b); then take the logarithm in C3 of t_{a,b}^{-1}(0,p)t_{a,b}. It is independent of transport choices for fixed edges. D* contributes the negative exponent. Nonidentity p can only contribute if p is a 3-cycle: the affine Y action has no fixed points at other nonidentity cycle types. Each 3-cycle fixes two X and two Y points. On the resulting 2×2 edge grid, the character exponents have checkerboard signs. There are eight choices of intermediate fixed points. Thus the four edge signs s_i have product +1 for x=0 and −1 for the singleton endpoint, with each allowed sign vector appearing once.

With a=(j,−k,l,−m) mod 3 and q_j=ω^{a_j}, the resulting trace is
`t_σ = 1/2[ ∏(q_i+q_i^{-1}) + σ ∏(q_i−q_i^{-1}) ]`, with σ=±1.
If n<4 inputs are nonzero, t is (−1)^n 2^{3−n}. When all four are nonzero, t=(1+9σ ε)/2, with ε the product of the four exponents treated as ±1. The * means two sign flips and does not change ε. The 81 tuples produce (t+,t−) with counts (8,8):1, (−4,−4):8, (2,2):24, (−1,−1):32, (5,−4):8, (−4,5):8.

Character inner products now give all 1,053 output multiplicities:
- S4: ((512+8t+)/24, (512+8t+)/24, (1024−8t+)/24, 64,64).
- S3: ((512+2t−)/6, (512+2t−)/6, (1024−2t−)/6).
- D8: (64,64,64,64,128).

For the all-vacuum labels these are (24,24,40,64,64), (88,88,168) and (64,64,64,64,128). Each fibre has dimension 512 when weighted by irrep dimensions; the full defect quantum dimensions also include orbit sizes 1,4,3. The 13 output sector dimensions sum with the displayed multiplicities to 8⁴=4096 for each tuple. The JS replay checks the checkerboard edge rule directly, the exact trace formula and integer dimensions using only finite arithmetic.

## Pentagon and its limits

On any alternating chain the bundle for any binary tree is canonically the direct sum over the same ordered intermediate points, with the same ordered tensor product of fibre vectors. This flattening is equivariant and isometric and proves pentagon exactly on all four-input fibres, including in each output multiplicity space. Given complete orthonormal tree bases B_T in one such common space, each change-of-channel map is B_U^† B_T. Along either pentagon path the intervening B B^† factors are the identity, so the products agree. This is a structural proof, not a computation of all conventional channel-gauged F-symbol entries.

## A supplied control that goes beyond the failed braid ansatz

In the existing D0 D0* D0→D0 sector, the left and right vacuum lines have overlap c=1/8. On their span W, two supplied vacuum-channel reflections, I−2P and I−2Q, have product with determinant 1 and trace 4c²−2=−31/16. Neither eigenvalue can be a root of unity: if it were, the trace would be an algebraic integer, contradicting its nonintegral rational value. Hence the rotation has dense powers in SO(2) on W and is the identity on W⊥. Its infinite projective order precludes a Clifford action in any finite-dimensional ordinary stabilizer encoding that realizes these two gates and is preserved by them. If a controlled quarter phase I+(i−1)P is also available, conjugating the dense torus by that phase gives a distinct rotation axis, hence the two rotation tori generate dense SU(2) up to phases on W. This is a leakage-free, single-encoded-qubit controllability statement with supplied phase kicks. It is neither an intrinsic braid, a measurement-only gate, protected against physical errors, nor a claim of multi-qubit universality.

In the fixed Pauli frame |0>=L, |1>=(R-L/8)/sqrt(63/64), the right reflection sends |0> to (31|0>−sqrt(63)|1>)/32. Its maximum fidelity with a pure Pauli eigenstate is 961/1024, so it is a concrete magic-state witness in that supplied frame. Under rank-one projector perturbations deltaP,deltaQ in operator norm, the overlap is at most 1/8+deltaP+deltaQ. The vacuum-only braid obstruction therefore persists if deltaP+deltaQ<3/8. Irrational rotation order is not an open condition. The single-reflection witness, in contrast, remains distinct from every pure stabilizer state for a perturbed reflection preserving the chosen plane with 2 deltaQ<63/1024 (a conservative trace-distance bound). This is not a microscopic gap or leakage estimate.
