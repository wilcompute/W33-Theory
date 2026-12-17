# The split hexagon action, soft charges and the expanded factory

16 December 2026. See [curved response](TOE_20261216_CURVED_RESPONSE.md) for the independent compactification and Landau tests.

## 1. Equal counts do not give a regular action

Use the [12,096 sextets](TOE_20261216_GOLDEN_WARD.md) and [1,120 optimal memory planes](TOE_20261216_EXCHANGE_CARRIER.md). To fix a classical hexagon represent a six-bit displacement as two interleaved three-vectors x,y and take the trace-zero Zorn matrix with both diagonal entries x dot y. This is the unique null lift over F2. Distinct nonzero points are joined when the octonion product vanishes. The [script](toe_20261216_hexagon_memory.py) computes the 63 lines in the 315 isotropic lines and transports them with the 63 symplectic transvections. Compare [the split Cayley hexagon in three-qubit geometry](https://arxiv.org/abs/2105.13798). There are 120 classical images. Schreier generators for the stabilizer close to 12,096 permutations of the 28 odd labels. This is the classical G2(2) action.

A sextet has fifteen pair differences. Count hexagon lines meeting that set in j points. These four numbers are invariant. Exhaustion gives the following complete classifier.

| Orbit size | Stabilizer | j=0 | j=1 | j=2 | j=3 |
|---:|---:|---:|---:|---:|---:|
| 6,048 | 2 | 25 | 32 | 5 | 1 |
| 4,032 | 3 | 24 | 36 | 3 | 3 |
| 2,016 | 6 | 27 | 30 | 3 | 3 |

The action on optimal planes instead splits into 112 and 1,008. At each tip take the differences from the other 27 sites. Exactly nine hexagon lines lie in those differences, disjoint and covering them. In a size-112 partition each of the three grids contains three entire lines. In the larger orbit each contains one. The four special partitions per tip give twelve triples on nine lines. Each pair belongs to one triple. Thus they recover the affine plane AG(2,3), including its four parallel classes.

The tip stabilizer has order 432 but its image on nine lines has order 144. Its kernel has order three. At the reference tip 27, fixing all four classes setwise leaves 54 permutations. Those with cube identity form a subgroup of order 27 with center of order three, acting regularly on the other sites. This identifies the exponent-three Heisenberg group. Its center is precisely the kernel on nine lines. [Permutations and counts](toe_20261216_hexagon_memory.json). This recovers a regular address action from the hexagon and the memory objective. Earlier [Payne and trinification work](TOE_20261213_EXACT_LOCAL_GRAVITY_E6_MAGNETIC_DYNAMICS.md) supplies context. A regular permutation action alone does not fix a lift to signed operators.

## 2. Testing a common metric coupling

Assume the [single metric and spin-two pole](TOE_20261216_GOLDEN_WARD.md) and the hypotheses of [Weinberg's soft graviton argument](https://doi.org/10.1103/PhysRev.135.B1049), including Lorentz-compatible asymptotic scattering and decoupling of longitudinal polarizations. For an elastic channel between species i,j exchanging nonzero momentum k, the leading Ward identity gives (g_i-g_j)k=0. Include such a channel for each pair sharing an active mixed cubic. This is a conditional test of the interaction support, not evidence for those amplitudes in nature.

Use all six family assignments for each of 45 cubic monomials. On 81 labels the exchange adjacency is the tensor product of the three-family complete graph and the 27-point collinearity graph. Its degree is 20. The [Laplacian test](toe_20261216_soft_equivalence.py) gives eigenvalues 0,15,18,21,30 with multiplicities 1,12,20,40,8. Thus all 81 leading tensor charges must agree. For squared pair residuals summed over edges the lower bound is 15 times the squared deviation from the common mean. Isolating one internal coordinate in every family lowers rank from 80 to 77. A separate sector without scattering links is unconstrained by this test.

There is a second condition for the equivalence principle. If masses were proportional to absolute Cartan eigenvalues and the angular fluctuation were a propagating scalar, its couplings would be logarithmic slopes v_i/x_i along a unit tangent v. At the earlier flat kernel extremum they are approximately -1.192, 2.747, .176, with squared norm nine. Indeed x_i²+v_i²=2/3, sum 1/x_i²=18. The weighted log slopes cancel only after including the family root differences. [Numbers](toe_20261216_soft_equivalence.json). A light unscreened scalar of this type would mediate nonuniversal forces despite the common tensor charge. Range, mixing, stabilization and actual mass dependence must be derived to turn this into an experimental prediction.

## 3. Encoded resource circuit

[OpenQASM 2](toe_20261216_encoded_batch.qasm) expands the [earlier six-wire protocol](TOE_20261216_GOLDEN_WARD.md). Qiskit parsed 169 wires, 3,153 CX, 334 H, 441 resets, 148 measurements, 15 inverse T pulses and 15 conditional S-dagger corrections. There are five 28-site data blocks (0 through 139), a resettable 28-site resource (140 through 167) and one X-check ancilla. The ideal code preparation uses a systematic nine-row generator for both logical plus states. Logical Z1 is a weight-four word with character 128 in the stored nine-bit ordering. A parity ladder on the resource implements the raw inverse T. Block addition uses 28 transversal CXs. Measuring only the resource parity after addition suffices in the ideal circuit since the remaining amplitudes are uniform on that parity class. The correction uses another parity ladder. These ladders remain vulnerable to propagated phase faults. This is an implementation for experiments and fault analysis, not a fault-tolerant raw state preparation claim.

### Classical interpretation

Use the [JSON masks](toe_20261216_encoded_batch.json) and [generator and decoder](toe_20261216_encoded_batch.py). Site zero is the low bit. For each 28-bit group of the check register take its nine dot products modulo two with the stored basis. Use the low seven bits as a key in the correction table. Reject missing keys. XOR the returned nine-bit word into the character. Require both high bits of each corrected check block to vanish. Split sx into three seven-bit groups and require unanimity and a valid key. The corresponding output phase correction is a Pauli frame, with physical site found by matching the returned character to a basis column (zero means no correction). The retained block is sites 112 through 139. External leakage flags, if used, also veto acceptance. Host postprocessing is required.

### Noise experiment

Each scenario samples 720,000 histories in twelve independent batches. Phase errors are propagated as nine-bit characters per block. For each physical toggle pair a Z-only fault at rate p is split uniformly among control, target and joint phase flips. Each injection layer adds independent data Z flips at rate p. A leakage event at rate l per toggle pair gives a correlated Z kick on both partners followed by return. A detector of efficiency e rejects observed events. This effective leakage model is complementary to the earlier qutrit simulation. It omits persistent leakage. Noisy destructive readout, repeated syndrome bits and feedforward use flip probability b. A coherent raw angle offset epsilon acquires a random injection branch sign. The five active bits are propagated with complex amplitudes. All 32,768 independent raw phase patterns at 1 percent error per pulse are marginalized exactly by convolution over 32 Walsh bins. This assumes the specified effective faults. It does not simulate each physical gate in the encoder, ancilla or recovery as a noisy channel.

| p | epsilon radians | l | e | b | acceptance | conditional infidelity | estimated standard error |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 | .86009 | .00003609 | analytic control |
| .0002 | .01 | .0001 | 0 | .0005 | .82386 | .00006962 | .00000664 |
| .0002 | .01 | .0001 | .95 | .0005 | .78911 | .00004977 | .00000400 |
| .0002 | .04 | .0001 | .95 | .0005 | .78464 | .00005426 | .00000400 |

The last two estimates overlap at this precision. Rejecting flagged runs lowers yield. The noise model has no calibrated hardware parameters. No physical QPU job was submitted. The circuit and simulations do not establish a device threshold.

Run the five scripts linked across the two notes with tracked inputs, NumPy, SciPy and SymPy. The factory writes its QASM alongside JSON. Independent Windows and server runs agreed to the displayed precision.
