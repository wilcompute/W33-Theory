# Seven coherent causal flags as an exactly controllable, erasure-protected native qutrit register

Scope: follow Life v0.34 / 415247b2bff7b4b33e39500f52735e7b71eadc3b, in particular analysis/rocky_toe_replays/finite_causal_metric_20261229/channel_record_geometry.md and its seven-branch chart. This construction supplies the missing physical flag-register actuator and a sharp locality/erasure boundary. It does not derive a spacetime Hamiltonian. Prior literature on quantum erasure secrecy: Cleve, Gottesman, Lo, https://arxiv.org/abs/quant-ph/9901025; complementary private and correctable channels: Kretschmann, Kribs, Spekkens, https://doi.org/10.1103/PhysRevA.78.032330. Compare coherent channel/implementation distinction in Abbott et al., https://doi.org/10.22331/q-2020-09-24-333. All flag encodings and pulse controls below are supplied, not claimed to arise automatically from a single unassisted photon.

## 1. A four-qutrit seven-flag actuator

The prior finite metric–momentum chart requires seven coherent flags to realize six independent metric weights and six conjugate phases, with a single qutrit carrier. Instead of treating a seven-level register as primitive, encode a 9-label register on four physical qutrits using arithmetic in F3:

    C|x,y> = 3^(-1/2) Σ_a |a,a+x,a+y,a+x+y>.

Its stabilizers are X(1,1,1,1), Z(1,-1,-1,1). Every three remaining coordinates determine (a,x,y) uniquely because any three rows of the affine square are independent. Every one erased coordinate is uniformly distributed independently of both logical inputs; exact cross-reduced matrix units verify Knill–Laflamme for arbitrary superpositions/reference. This is a [[4,2,2]]_3 stabilizer code. Choose seven of its nine labels as the metric branch flags (two labels are excluded). One physical flag erasure is then still exactly correctable; every flag unitary that leaves this subspace invariant retains that protection continuously.

For each projective direction r in {(1,0),(0,1),(1,1),(-1,1)}, the corresponding logical linear form r·(x,y) is a physical coordinate difference on a pair: sites (0,1), (0,2), (0,3), (1,2), respectively. There is an exact logical projector decomposition

    P_z = |z><z| = (Σ_r δ_{r·(x,y),r·z} - I)/3.

Indeed when the logical point equals z all four tests pass; otherwise exactly one passes because every nonzero difference vector has exactly one perpendicular projective direction. This gives **every diagonal flag Hamiltonian** as a sum of at-most-two-body diagonal operators which preserve the whole code. In particular all six independent phases conjugate to the metric weights in Life v0.34 can be physically tuned while protecting flag coherence. The physical extension of the projector sum is only asserted to equal a rank-one logical projector on the code. Exact codeword checks: 243.

## 2. Complete two-body logical operator census

Write a physical Weyl as X(s)Z(t). It preserves the stabilizer code iff s·(1,-1,-1,1)=0 and t·(1,1,1,1)=0. Its logical Weyl label is d=(s_1−s_0,s_2−s_0), p=(t·u,t·v), where u=(0,1,0,1) and v=(0,0,1,1). All 49 physical normalizer Weyls of support ≤2 were enumerated (including identity). They compress to 33 distinct logical Weyls:
- d=0: every p in F3² (9 diagonals).
- each nonzero d: precisely one ray {0,p,-p} (24 off-diagonal Weyls).
For axial d=(±1,0), p=(0,1), and d=(0,±1), p=(1,0). For diagonal d=(1,±1) and their negatives, p is parallel to d, not perpendicular. Every allowed triple of phases can be represented on a common physical pair. Hence the operator

    X^d Π_{p·z=c},    Π=(I+ω^(−c) Z^p+ω^(−2c) Z^(2p))/3

has an exact physical two-body realization. We checked all 8 displacement directions, three source levels, 27 affine codewords: 648 selector and controlled shift tests. The Hermitian and anti-Hermitian parts are legitimate continuously code-preserving Hamiltonians. An axial displacement cycles the three points of one row or column. A diagonal displacement maps an entire transverse line to a different line; it is not a cycle within that line.

The enumeration is also an upper bound: any two-local physical operator expands into Weyls of support at most two; all Weyls outside the stabilizer normalizer have zero code compression. Thus no other two-local code-preserving logical matrix elements can be obtained even by clever cancellation in a physical sum.

## 3. The choice of which seven flags matters: exact control on axial deletions

For any deletion of two labels, require zero amplitude between retained and removed labels at every time. For a nonzero displacement d, every off-diagonal coefficient is constant on the three-point source level p·z=c. Therefore a directed selector above is allowed exactly if all of its edges stay on their own side (retained or deleted). Distinct displacements cannot cancel a leakage edge since each ordered pair has a unique displacement. This gives the full two-local logical invariant-subspace control graph.

All C(9,2)=36 deletion choices yield precisely two classes:

| Deleted points | Number | Directed controls | Unoriented edges | Connected components | Generated Hermitian Lie dimension |
| --- | ---: | ---: | ---: | --- | ---: |
| Same row or column (axial) | 18 | 6 | 9 | 7 | 49 |
| Different row and column (diagonal) | 18 | 8 | 11 | 2+5 | 29 |

For example delete (0,0) and (0,1). The remaining graph consists of three intact triangles: rows x=1, x=2, and column y=2. It is connected. It is **not** the Fano incidence geometry; two of its triangles are disjoint. Every retained vertex has an independent diagonal projector as above. Commuting a permitted shift Hamiltonian with these diagonal projectors isolates the two Hermitian quadratures of any individual graph edge. Commutators of adjacent edge matrix units generate all matrix units inside each connected component. Thus the exact generated Lie algebra is u(7) (or su(7) after removing global phase); for a diagonal deletion it is u(2)⊕u(5), and the two blocks cannot mix under the specified controls.

This is a full continuous controllability statement, not a minimal compiled gate count. At intermediate times the physical Hamiltonian preserves the stabilizer and seven-dimensional flag subspace, so one erasure remains correctable throughout. It avoids the previously observed temporary distance collapse of serial bare-payload scattering. No claim about arbitrary faulty control gates or two-share loss.

## 4. Couple the seven protected branches to the actual single qutrit carrier

Let A_e(y) be any of the traceless Hermitian carrier generators associated with the seven G_e matrices in Life v0.34. With the encoded flag register, implement

    H_probe(y) = Σ_e P_e ⊗ A_e(y).

Each P_e is a sum of pair-difference projectors, so every term has support at most three physical qutrits (two flag shares plus the one carrier). This Hamiltonian implements the required coherent seven-branch Stinespring unitary without measuring or decoding flags. It preserves the encoded flag subspace at every continuous time, and any one flag erasure can be corrected even when the record is entangled with the input reference. Flag amplitudes are controllable by the u(7) controls above, and the conjugate phases by encoded pair-difference terms; the causal Choi marginal and exact Berry canonical form of the previous chart are unchanged by the fixed encoding.

Three-body support is also a sharp direct-interaction threshold under exact code preservation: with only two-body physical terms, any term coupling the carrier to a flag share compresses to scalar on that flag by one-erasure Knill–Laflamme. Terms confined to flag pairs or to the carrier alone cannot produce a conditional branch evolution. This no-go permits time-dependent code deformation, virtual excursions, added mediators, or other mechanisms outside the supplied code-preserving model. The three-body construction is explicit; the particular branch generators and controls remain supplied; no autonomous gravity Hamiltonian follows.

## 5. Two-share access reveals two mutually unbiased classical contexts and one quantum split

The same code yields a precise connection to the two-logical-qutrit Pauli geometry underlying W33. Consider the three partitions of four physical qutrits into pairs. On each pair, use the reversible coordinate change (b,b+d)→(b,d), and Fourier transform its gauge coordinate b. All identities are exact.

- Axial partition (0,1)|(2,3): both pairs have difference x; the gauge coordinates differ by y. The gauge Bell pair becomes Σ_t ω^(−ty)|t,−t>/√3. A Fourier transform of the *logical* y input therefore gives product states on the two pairs, each carrying the same classical label (x,t), up to sign. After losing either pair the channel is exact complete dephasing in the joint logical eigenbasis of Z_x and X_y, with an isometric classical output.
- Axial partition (0,2)|(1,3): analogously broadcasts the basis of X_x and Z_y. These two joint eigenbases in dimension 9 are mutually unbiased: every overlap modulus is 1/3. They are two disjoint maximal commuting Pauli contexts, i.e. isotropic lines of W(3,3). That claim refers to the two logical flag digits, not two simultaneous temporal carriers.
- Diagonal partition (0,3)|(1,2): the differences are c=x+y and d=y−x, independent logical coordinates. The gauge shift x=2(c−d) splits into local phases for the two pairs, removable by two pair-local diagonal gates. After these local unitaries the code state is exactly |c>⊗|d>⊗|Φ_3> with a fixed maximally entangled gauge pair. This split transmits one logical qutrit to each pair, not merely a classical basis. A single surviving pair implements a genuine partial trace over the other logical qutrit (plus a constant mixed gauge).

These access modes differ even though all physical pairs have the same Hilbert dimension and every one-site erasure is corrected. They make the operational distinction between two complementary classical contexts and two independent quantum factors concrete. The exact finite-field Fourier-phase identities are independently checked over all labels, gauges and Fourier modes (324 checks). No two-share access recovers all seven flags.

## 6. Exact local tangent-rank loss on partial records

At the reference probe point y_spatial=0 all branch unitaries are identity; the flag state alone contains the twelve canonical chart coordinates (six probabilities, six relative phases). We selected the controllable axial deletion of labels (0,0),(0,1). Using seven nonzero integer-complex amplitudes, normalized density derivatives were constructed exactly. The full pure-state tangent rank is 12. After two erased shares, the exact modular rank witnesses are:

| Accessible remainder | Tangent rank |
| --- | ---: |
| Full flag state / any three physical shares | 12 |
| Either pair in axial (0,1)|(2,3) | 6 |
| Either pair in axial (0,2)|(1,3) | 8 |
| Either pair in diagonal partition | 8 |

All ranks agree at primes 109,193,241, with primitive roots of −1 and unity of order 3 used to reduce the exact algebraic derivatives. The structural upper bounds are 12 for the full pure seven-state manifold; 6 for first axial output (one slice contains only the single retained y label and therefore its three Fourier outcomes are equal); 8 for the other axial classical 9-outcome distribution; and 8 for a logical-qutrit density matrix under the diagonal split. Thus the nonzero minor witnesses attain exact generic bounds. These are local Jacobian ranks of the actual reduced states, not merely dimensions of the physical pair. At nonzero spatial probe parameters a carrier/reference can contain further partial information; no claim made that these ranks apply to those larger systems. At the reference point two-share loss cannot preserve the whole metric–momentum chart, regardless of the identical one-erasure protection.

## 7. Replay and limits

Run node temporal.mjs for the exact single-erasure matrix-unit cross traces (2916), projector identity, 49→33 normalizer census, 648 physical controlled-shift identities, all 36 deletion graph/control classes, and 324 pair Fourier identities. Run node temporal_tangent.mjs for the finite-field derivative ranks and three distinct prime controls. These are finite algebraic results, not claims of hardware execution. The branch metric construction of previous Life v0.34 remains supplied. Physical pulse engineering, logical fault tolerance against noisy checks, autonomous geometry dynamics, and derivation of spacetime coupling are separate open problems.
