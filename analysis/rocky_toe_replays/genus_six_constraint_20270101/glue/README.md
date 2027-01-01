# Genus-six K12 quantum gluing: the composite clock register, binary winding obstruction and characteristic phase correction

This uses the actual A4-regular orientable triangular K12 map from the preceding `genus6` and `genus6_code` packet, not a fabricated complete-graph face set. The 44 input oriented faces are frozen in faces.json. Their dual is a topological genus-six map; a straight-edge face-complete Euclidean realization is not established. We extend the genus-one Császár/Szilassi coherent gluing construction to 12 winding coordinates and a genuinely composite 2/3-primary discriminant group. The results are finite quantum-information and arithmetic statements, not a new physical spacetime or fermion model.

Mathematical references: [Deloup–Turaev, Reciprocity for Gauss sums on finite abelian groups](https://www.maths.ed.ac.uk/~v1ranick/papers/turaev3.pdf), [Bravyi–Fattal–Gottesman, GHZ extraction yield for multipartite stabilizer states](https://arxiv.org/abs/quant-ph/0504208). For the genus-six geometry itself see [Séquin's K12 topological handle construction](https://people.eecs.berkeley.edu/~sequin/GEOM/K12on_G6.html).

## 1. Actual lattice and a composite prime-power reversible circuit

Construct the 66 oriented edges, primal incidence B, dual face-boundary F and saturated integer harmonic W of rank12 by the preceding Hermite-nullspace procedure. Set Z=(B^T_0,F_0,W), G=Z^T Z, where subscript 0 omits one redundant column. The block determinants are

    primal:     61917364224
    dual:       2028908190892032
    harmonic:   3407786659953311219712.

All three constituent lattices are primitive in the ambient integer lattice: the column-Hermite form of their transpose is identity, checked explicitly. Their orthogonal sum has gluing index

    I=654295038711035754184704 = 2^49·3^19.

The discriminant D=Z^66/GZ^66 has I² elements, with nondegenerate pairing b(Q,Q')=Q^T G^-1 Q' mod1. The gluing subgroup L=image(Z^T) in D has I elements and is Lagrangian for this pairing because (Z^T)^T G^-1 Z^T=I. The common exponent 6912=256·27 allows residue encoding D=image M, L=image A, where M=6912G^-1, A=6912Z^-1= M Z^T are integral, verified exactly.

Unlike the genus-one odd-exponent case, one cannot simply use field Gaussian elimination. Separate via CRT into rings of order 256 and 27. Over R=Z/p^k, diagonalize the actual A by invertible modular row/column operations, choosing the least p-adic valuation in each active block. A pivot p^v divides all entries in that active block, so its column and row can be eliminated without dividing by nonunits in an invalid way. The recorded operations certify U*A*V=diag(p^v) mod p^k and U^-1 U=I. The nonzero image-cyclic generator orders have exponent lists:

    p=2: [8,8,6,3,3,3,2,2,2,2,2,2,2,2,1,1] (16 generators, total exponent49).
    p=3: [3,3,3,1,1,1,1,1,1,1,1,1,1] (13 generators, total exponent19).

To coherently prepare |L_p>, create on each diagonal input register the equal superposition of the subgroup p^v R, and set each remaining coordinate to 0. Apply U^-1 by its exact reversible row-operation sequence (SWAP, multiplication by a unit, modular SUM). No nonunit operation is implemented as an invertible gate. Subgroup input state preparation is supplied as a Fourier state on a p^(k-v)-dimensional subregister embedded in a p^k-dimensional wire. The two prime factors give the full coherent |L> without enumerating I amplitudes.

The routing hardware is the actual incidence graph with 66 edge, 12 vertex and 44 face sites, plus twelve explicitly anchored harmonic sites. Anchors are distinct actual edges with nonzero support of the associated W column, selected by a matching, not an intrinsic frame derived from geometry. Output coordinates use 11 actual vertex and 43 actual face sites plus 12 harmonic sites. Route modular SUMs and SWAPs along shortest incidence paths by ordinary SWAP transport and reverse; unit scaling is one-site. Every routed map is checked on all 134 independent hardware generator words, and all scratch wires restore even for arbitrary dirty values.

    p=2: 574 abstract row gates, 3574 routed gates = 558 SUM +3008 SWAP +8 SCALE.
    p=3: 413 abstract row gates, 2575 routed gates = 400 SUM +2165 SWAP +10 SCALE.
    Maximum shortest-route distance: 6.

This is exact finite routing in a supplied modular quantum gate model. The high-dimensional gates are not decomposed into elementary hardware operations, error correction is not supplied, and the circuit does not establish a natural constant-depth local Hamiltonian. It demonstrates that the actual composite gluing group has an explicit coherent reversible realization rather than merely an equality of arithmetic sizes.

## 2. New even-primary phase obstruction and its exact correction syndrome

Because the ambient lattice is odd, take a binary characteristic lift w satisfying G w≡diag G mod2. Then the quadratic function

    q_w(Q)=(Q^T G^-1 Q − w^T Q)/2 mod1

descends modulo G. Under Q→Q+Gt, the change is an integer by the characteristic congruence. Its polarization is b. On a gluing word Q=Z^T e the form reduces to

    q_w(Z^T e)=(e^T e−(Zw)^T e)/2 mod1.

Therefore q_w vanishes on **all** of L precisely when Zw≡1 mod2, the ambient characteristic vector. Otherwise its restriction to L is a nontrivial sign character.

The actual ranks are rank G mod2=34, rank Z mod2=50. The characteristic equation has 2^32 binary lifts, but exactly 2^16 satisfy the gluing compatibility equation. Thus only 1/65536 of the individually valid block-characteristic triples cancel coherently. All 12 harmonic columns lie in the binary span of the primal and dual cut columns (rank50 both before and after W is added). Consequently one may choose harmonic characteristic w_H=0, and for each of its possible 2^12 choices there are exactly 2^4 compatible cut-characteristic extensions. The executable provides explicit good and bad characteristic words and checks all 66 ambient generator signs. With a good choice the normalized total Gauss sum is +1 by orthogonality over L cosets; with a bad choice the **return amplitude of |L> after applying the phase gates** is zero by character orthogonality. The latter is not a claim that the normalized Gauss sum vanishes.

This is directly an error-correction problem. A characteristic change δw∈ker G mod2 produces the finite discriminant phase-Pauli error b(d,Q) with

    d=−Gδw/2 (integral),   2d∈G Z^66.
    q_(w+δw)(Q)−q_w(Q)=b(d,Q).

Its residue label is −3456 δw mod6912. A Fourier transform F_b maps the modulated |L> to a uniform state supported on a coset of L shifted by d (sign convention irrelevant for order two). Since L=L^perp, measuring the quotient D/L extracts the corresponding character syndrome without distinguishing words within its coset. A compensating phase after inverse Fourier removes the error. The code verifies the 16-dimensional sign map, syndrome charges and all character identities exactly. This is a finite group correction mechanism, not the derivation of dynamical gravitational or gauge force laws.

Crucially, the order-two torsion L[2] cannot diagnose the entire sign syndrome. The full L character-sign rank is 16, whereas restriction to L[2] has rank only 2: on a cyclic factor of order 2^d with d≥2, its order-two element is an even multiple of the generator and an order-two character evaluates trivially. Only the two Z2 direct factors retain the signs. The code independently checks the actual ambient generator restriction rank and supplies an explicit incompatible characteristic whose restriction to all 65536 order-two words is trivial. There are 2^14−1 nontrivial full mismatch characters invisible to every order-two gluing experiment. A binary certificate cannot establish full composite phase cancellation.

## 3. Exact binary gluing normal form: four GHZ and eight Bell pairs

The order-two part of D has local dimensions in qubits (10,10,12), and L[2] has binary dimension16. It is extracted from each prime-power residue encoder by restricting every nontrivial image cyclic coordinate to its order-two element, followed by reduction into independent local D[2] bases. This gives a genuine 32-qubit uniform subgroup-state support, not the full 2-primary group. Every one of the 65536 support words is enumerated, with no duplicates. The local projection ranks are (8,8,12), single-block-supported subgroups zero, so the reduced entropies are exactly 8,8,12 bits.

The CSS stabilizer of a uniform binary subgroup uses its support for X shifts and its ordinary binary annihilator for Z phases (not necessarily the restricted discriminant pairing, which can be degenerate on torsion). The co-local X subspace dimensions are (8,8,4), span16; co-local Z dimensions (6,6,4), span12. The tripartite stabilizer count therefore yields GHZ=32−16−12=4. We additionally construct and verify actual local basis changes yielding an explicit canonical support, independent of invoking the classification theorem:

    A: (a,s,0,0)
    B: (b,t,0,0)
    H: (a,b,s+t),

where a,b,s,t are each independent four-bit vectors. The two local block bases for A/B extend their 8-dimensional projections with two zero coordinates; the H basis is full rank12. To construct them, use the co-local A–H and B–H subspaces; their H projections are rank8 each with common 4-dimensional intersection. Lift an independent basis of that intersection to each, and extend with four separate directions. The resulting local basis maps and input basis change are verified against all 65536 support words exactly.

The a variables give four Bell_2(A,H), b gives four Bell_2(B,H), and each (s,t,s+t) parity plane is a GHZ_2 after local Hadamards. Thus

    |L[2]> = 4 Bell_2(A,H) ⊗ 4 Bell_2(B,H) ⊗ 4 GHZ_2(A,B,H)
                  ⊗ two local |0>_A ⊗ two local |0>_B

up to explicit local Clifford operations. There is **no direct Bell pair between A and B**. The harmonic block mediates all genuine entanglement in this qubit slice. This contrasts the genus-one seven-primary normal form, which has three A–B Bell_7 pairs surviving harmonic erasure. The statement does not mean the full K12 discriminant group has been compressed into 32 qubits; the discarded higher powers are essential, as the phase-syndrome obstruction proves.

## 4. Full composite gluing: trace harmonic information and only a single qutrit Bell pair survives

The preceding loss conclusion extends nontrivially to the whole prime-power group. For a uniform coherent L⊂D_A×D_B×D_H, its projections to each sector are surjective (all blocks primitive). No nonzero L word is supported in one sector: subtract integral contributions in the other two blocks, leaving an ambient integer vector in the rational span of one primitive block, hence a vector in that block's integral lattice and trivial discriminant class.

Let K=ker(proj_H:L→D_H) of size k. Its projections A0,B0 are injective; K is the graph of an isomorphism A0≅B0. After measuring/tracing H the A,B marginal is a uniform mixture of equal-amplitude K-coset states, each a maximally entangled k-dimensional state supported in local A0 and B0 cosets. Distinct local coset sectors are orthogonally flagged. Within one pair of local coset sectors, the possible relative shifts in B0 form a coset of

    S = B0 ∩ proj_B(L∩(D_B×D_H)),   |S|=r.

To see this, subtract a K element to remove the A coordinate, then require that the remaining B displacement is in B0. The H labels are injective on these shifts because L has no single-block support. All shifts appear with equal weight. After local Fourier transforms on the finite groups A0,B0, averaging shifts in S dephases exactly between different restrictions of characters to S. Every character of S extends, with k/r extensions; the resulting r flagged blocks are maximally entangled k/r-dimensional states. Both local quotient and restriction flags can be measured and corrected, yielding a deterministic Bell_(k/r) and a separable residual flag state. Therefore distillable entanglement and logarithmic negativity are exactly log(k/r) (the latter bounds the former and is attained).

Compute k,r without enumerating the vast group. The modular Smith procedure gives every required image order. For a projected row matrix A_proj with diagonal entries p^v over Z/p^k, its domain kernel has basis of multiples p^(k-v) in each pivot column and arbitrary nonpivot coordinates, transported back by V. Multiply A by that kernel basis to obtain the corresponding subgroup generator matrix. Finally compute intersection size by |U∩V|=|U||V|/|U+V|, using the image order of the concatenated generator matrices.

Actual results:

    primary 2: |K|=2^6, |S|=2^6, surviving Bell dimension=1.
    primary 3: |K|=3,   |S|=1,   surviving Bell dimension=3.

The entire post-harmonic primal-dual marginal therefore has **exactly ONE Bell_3 worth of distillable entanglement**, with log-negativity log3; all its two-primary A–B entanglement is lost. The full gluing amplitude state is astronomically large (I terms), but this finite group calculation is exact for its entire Hilbert space and every sector, not extrapolated from the qubit slice. It is a strong change from genus-one, where primal-dual retains three Bell_7 factors. Increased winding capacity does not simply supply more direct bipartite quantum channels.

## 5. Native surface-code winding directions: four plus four COMMUTING logical records

Return to actual 66 physical edge qubits and the prior [[66,12,3]] CSS code. Integral harmonic columns W reduce to 12 independent binary supports. They are in the kernels of B and F^T, and W^T W≡0 mod2 (all 12 harmonic Gram Smith invariants are even). Their logical span is much smaller than naive identification with the 12 canonical logical qubits. Compute quotient images independently: modulo face-boundary span for one polarization and modulo vertex-star span for the other. Exact image ranks are 4 and4, combined rank8. All eight resulting logical Pauli coordinates commute, because every harmonic overlap is even. They cannot generate the twelve independent canonical X/Z pairs of the full native surface code.

The exhaustive 4096 binary W combinations gives:
* 16 words trivial in both logical quotient tests;
* 240 nontrivial only in each one of the two tests;
* 3600 nontrivial in both tests.
* Minimum physical support of any harmonic word with nontrivial logical image in either polarization is eight.

This is a statement about this linear family of harmonic-supported Pauli operators, not an increased minimum distance for the surface code. The logical directions are protected records of winding, not separately supplied extra spacetime directions. Importantly the 32-qubit discriminant torsion resource is a distinct register from these 66 surface-code qubits; their numerical relations derive from the common lattice but no physical encoder between them is claimed.

## 6. An operational interference/falsification experiment for gluing

On full D use F_b with kernel exp(2πi b(d,d'))/sqrt(|D|). L=L^perp implies F_b |L>=|L>. A charge-identical uniform incoherent mixture has Fourier-L acceptance probability |L|/|D|=1/I, whereas ideal coherent gluing passes with certainty. The characteristic-compatible full phase operation also returns |L> exactly. Wrong phase correction gives zero return; if the harmonic phase alone is omitted, the phase restricted to L is −q_H. Surjective harmonic projection makes the overlap the normalized mean of a nondegenerate finite quadratic Gauss sum. Character orthogonality gives magnitude 1/sqrt(|D_H|), so

    return probability with missing harmonic = 1/3407786659953311219712.

Full phase restoration raises it to 1. No giant direct Gauss enumeration is necessary for this exact probability. After tracing H the missing-harmonic phase is a scalar on each H-conditioned coherent block and hence invisible to A,B observables. The finite model predicts large contrast only for joint/coherent access; it does not predict an altered optical interference law or a new experimental signature of a universal photon.

## Replay and limitations

Run `OPENBLAS_NUM_THREADS=1 python glue.py` in this directory (Python + NumPy + SymPy). It rebuilds W, Z, G, complete modular generators, row-gate schedules, exact residue ranks and dimensions from the fixed 44 oriented faces; results.json stores all certificates. The implementation's matrices, modular inverses and gate identities use exact integers. The only reported real-valued entanglement quantity is log3, from an exact integer dimension. No giant Hilbert space vector, hardware experiment, dynamical gauge coupling, Lorentzian continuum, derived chirality or TOE is claimed. The raw graph, harmonic anchor choices, finite charge registers, characteristic choices, controllable modular gates and state preparations are supplied. The actual finite gluing process, strong characteristic-syndrome obstruction and contrast between genus-one and genus-six harmonic entanglement are the new results.
