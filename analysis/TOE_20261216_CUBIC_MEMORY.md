# A signed quartic linking all 28 gap axes to a two-qubit memory

See [the selection proof](TOE_20261216_GAP_SELECTION.md), [code](toe_20261216_cubic_memory.py) and [certificate](toe_20261216_cubic_memory.json). The starting points include the repository's [27-site code](w33_pass4606_paired_axis_periodic_complex_quantum_hamming.py), [Pauli cubic](PASS12656_E6_CUBIC_IS_TR_X3_QUATERNIONIC_SUM_RULE.md), and [signed lift](TOE_20261216_BRAID_SELECTION.md). Related background includes [the three-qubit split](https://doi.org/10.1103/PhysRevD.78.124022) and [the generalized quadrangle](https://arxiv.org/abs/1009.3858).

## The eight-bit kernel

Use E8 modulo twice the lattice, with q(v)=v squared divided by two modulo two. The bilinear pairing is nonsingular. Each pair of opposite roots has the same label. Choose the root a=e6-e7 with coordinates numbered from zero. Choose a null h with pairing one against a. The hyperbolic plane they span leaves a six-dimensional complement. The script finds three hyperbolic pairs in this complement, giving a concrete three-qubit Pauli dictionary. This choice is a frame convention.

For any active root b pairing to one with a, write b=h+v+epsilon a in binary coordinates. Then q(v)=1. Pairing b with a-b gives the same v. The 28 projected axes biject to the 28 three-qubit Pauli labels with odd Y parity. The kernel elements in a-perp act independently of the choice of representative on each axis. These seven binary degrees of freedom give every affine linear evaluation on the 28 labels. The eighth degree distinguishes representatives. The evaluation code C has weights 0,12,16,28. Enumeration verifies pair and triple even intersections, and the span of entrywise products of pairs is the 21-dimensional dual.

## All cubic sections at once

There are 315 four-subsets with binary sum zero. Each pair lies in five, each site in 45. These are the minimum words of the dual because the constant evaluation enforces even weight and distinct labels exclude weight two. They span the dual. At a site v, the three differences to the other members of a block sum to zero and commute as Pauli operators. They lie on the elliptic quadric q(x)+B(v,x)=0. Their product in the Hermitian tensor convention, with Y=iXZ, is a scalar sign s_T. The three differences are the same unordered triple from every corner of that affine plane. Consequently one coefficient works for all four corners.

Define F(y)=sum s_T product of y_j over j in T. Each coordinate derivative is a cubic on 27 sites. For each of the 28 choices the script expands every coefficient of grad N(grad N(x))=N(x)x over the integers for that derivative N. All pass. One reference section is also directly matched by coordinate sign changes to the independent E8 switch cubic in the previous pass. This does not identify F with the E7 invariant on 56 variables.

## Commuting checks and spectrum

Put X and Z checks from C on 28 qubits. This gives a CSS [[28,14,4]] code. The signed operator F(Z) commutes with them. Its eigenvalue on an X-symmetrized coset with representative x is the sum of s_T times (-1)^(x dot T). Only representatives in the dual satisfy the Z checks. A Walsh transform covers all 2^21 cosets and filters all 2^14 logical strings exactly. Within the CSS sector:

| F(Z) | Multiplicity |
|---:|---:|
| -41 | 324 |
| -25 | 2412 |
| -9 | 5112 |
| 7 | 5508 |
| 23 | 2484 |
| 39 | 396 |
| 55 | 144 |
| 135 | 4 |

The four maximizers also exhaust the unrestricted maximizing cosets. The Hamiltonian -F(Z) restricted to the code therefore has a gap of 80 in coefficient units. This is not the physical gap if the checks have finite penalties. Include all X checks with positive strength to select the symmetric cosets. The four representatives form a two-dimensional subspace modulo C, including zero. Write D for their span together with C. The resulting space is the CSS code with X checks C and Z checks D-perp. Its dimension is 2^2. Direct enumeration gives X distance six from D minus C. Its Z distance is four since 180 weight-four words in C-perp act nontrivially. The 135 remaining weight-four words span D-perp and have positive signs, providing a second parent Hamiltonian with only those Z terms plus X checks. The 180 logical terms split into groups of 60 for each nontrivial logical Z character, each group perfectly sign balanced.

All weights of C are multiples of four. Each nonzero selected coset has weights congruent to two modulo four. Thus physical S on all 28 sites exactly preserves the encoded space and implements diag(1,-1,-1,-1), or CZ times the two logical Z gates. This is entangling and Clifford. No universality or fault-tolerance threshold follows.

**Convention sensitivity.** Changing the sign assigned to one elementary Pauli observable reverses 15 quartic terms. Each cubic separately is related by local sign choices, but the global spectrum changes. In the control run the maximum becomes 105 and the next value 57. The proof of the particular memory and logical gate uses the stated Pauli and coordinate convention. The local cubic identities alone do not fix the global Hamiltonian.
