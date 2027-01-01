# Exceptional charged-insertion obstruction and dynamical hidden-Wilson selection

**Scope.** This continuation addresses the physical charged insertion missing from the previous conic/GLSM cancellation argument, and independently asks which hidden anomaly-cancellation choices support asymptotic freedom. It does not compute a nonzero charged instanton amplitude or claim to derive Standard Model flavor.

## 1. Physical E8 cannot carry the proposed scalar continuous insertion grading

Use E8 roots in doubled coordinates: (±2,±2,0^6), all permutations, and (±1)^8 with even parity. Split coordinates into 3+5 for D3×D5 = Spin(6)×Spin(10); D3≅A3. Root spaces yield the familiar adjoint decomposition:

```
(15,1)+(1,45)+(4,16)+(bar4,bar16)+(6,10).
```

There are 52 adjoint roots (plus 8 Cartans), and the remaining counts are 64,64,60. In the chosen chirality convention, the half-integer roots have grades ±1 mod 4 by the sum of their first three doubled coordinates, and the mixed integer roots grade 2. All adjoint roots grade 0.

A putative scalar grading assigns additive charges x,y,z to grades 1,2,3, with charge zero on both adjoints. A root-space Lie bracket [E_r,E_s] is nonzero if r+s is a root (or s=-r). Therefore scalar charges must obey, among others,

```
2x=y, 2z=y, x+z=0, 2y=0.
```

Conversely the complete root-bracket enumeration imposes no other relation. Its integer Smith invariants are (1,1,4). Thus the universal scalar grading group is Z4. In a torsion-free continuous charge group all x=y=z=0. This is stronger than examining the quadratic kinetic terms, which alone would permit more spurious phases.

For level-one physical E8 currents, the Lie bracket determines the single-pole OPE coefficient and thus the same necessary charge relation. The cubic 16·16·10 involves grades 1+1+2=0 mod 4. The verifier checks all 960 ordered root triples of this type; every one is neutral under the actual visible deck Wilson q=(4,4,4,2,2). This only tests gauge group selection, not the geometric cup product or instanton measure.

To test the possible loophole from the complex-four free-fermion description, we separately embed A3 as the root differences e_i-e_j in the first four of eight coordinates. The overall complex-four phase C=sum(first4 coordinates) is then an actual Cartan in its D5 commutant, not a scalar on full physical matter multiplets. For either A3 fundamental orbit there are 32 roots at C=-1 and 32 at C=+1 (split 32+32); for A3 six there are 6,48,6 roots at C=-2,0,+2 respectively. The D5 adjoint roots have 8,24,8 at those same charges. Every gauge-invariant physical root triple has total C=0, by additivity of Cartans. This rules out identifying the earlier auxiliary counting phase with a physical scalar grading just by calling it the overall complex-four phase.

**Boundary.** An accidental O-model/half-twist/spurionic GLSM symmetry need not be an interacting E8 current automorphism. The previous exact charge-excess-five uninserted computation remains intact. This obstruction establishes why that result cannot automatically be extended to charged insertions. It neither proves their nonzero value nor excludes a separately derived zero-mode/holomorphy cancellation. A correct continuation must specify physical charged vertex representatives, their O-model charges including spectator fields/twists, and account for all integrations, particularly the conic and its boundary components.

References: [Beasley and Witten, Residues and World-Sheet Instantons](https://arxiv.org/abs/hep-th/0304115); [Bertolini and Plesser, Worldsheet instantons and (0,2) linear models](https://arxiv.org/abs/1410.4541); [Braun, He and Ovrut, Yukawa Couplings in Heterotic Standard Models](https://arxiv.org/abs/hep-th/0601204). E8 root combinatorics here are independently enumerated, not inferred from quoted dimensions.

## 2. Hidden beta function selects *one* allowed Wilson type

We retain the actual prior rank-four Sp(2) hidden monad with k=7 and equivariant cohomology frozen by the preceding `stable_hidden.py/json` verifier. Its (4,32) and (5,11) matter arises from the E8 branching under Sp(2)×Spin(11). The exact spinor H1(U') character multiplicities are (3,4,3,3,4). The lower H1(∧²U') character multiplicities are (3,3,3,3,3).

The latter are only row-zero bounds: wedge-square monad terms have degrees p=-2,-1,0,1,2. On the quintic, line-bundle cohomology has q=0 or q=3 only. H1 receives p=1,q=0 and possibly p=-2,q=3. The latter contribution is at most row-zero H2 in the opposite character, by self-duality of the symplectic wedge complex and Serre duality (CY volume has deck character zero). The prior row-zero H2 values are (2,1,1,1,1); a d4 differential may remove part of this. Hence the rigorous componentwise H1 bounds are 3≤h1≤(5,4,4,4,4). The singlet Ω direction contributes no H1(O) and does not affect the gauge indices.

The actual visible Wilson has pure torsion coefficient 2 mod 5. In the even-sum Spin(11) cocharacter lattice, cancellation requires hidden -q²/2=2 mod5, equivalently sum(q_i²)=1 mod5. Every element is conjugate into a maximal torus and every mod5 tuple has a unique even-sum lift modulo 5 times the cocharacter lattice. Weyl permutations and independent signs preserve the condition. Classify coordinates by zero, absolute residue one, absolute residue two. Exhaustive 5^5 enumeration leaves precisely 650 residues in four classes:

|zero,abs1,abs2|count|semisimple centralizer|one-loop b0 interval/upper bound|
|---|---:|---|---|
|4,1,0|10|Spin(9) B4|[4,6]|
|2,2,1|240|B2×A1|≤ -8, ≤ -13|
|0,3,2|320|A2×A1|≤ -7, ≤ -10|
|1,0,4|80|short A1×A3|≤ -25, ≤ -3|

The b0=N=1 supersymmetric coefficient uses b0=3h^∨−ΣT(R); a positive value means one-loop UV asymptotic freedom. Indices are computed exactly by summing squared coroot evaluations with the actual character multiplicity and dividing by four. The coroot factor is essential for the short-root B1 ≅ A1 whose index differs from a long-root A1. No hidden assumptions about Weyl dimensions are used in this calculation. Gauge-neutral moduli and Abelian factors do not contribute to non-Abelian b0.

In particular, the previously selected anomaly-repaired representative q=(0,0,1,1,2), giving B2×A1×U(1)^2, is robustly not asymptotically free in either simple factor at its currently massless matter spectrum. This follows even omitting the vector contributions. A different allowed repair q=(0,0,0,0,6) gives B4×U(1) (global quotient not needed here), with six Spin(9) spinor16s (index2 each), and three to five vector9s (index1 each); b0=21−12−[3,5]∈[4,6]. This is the unique Weyl class with asymptotic freedom in an unbroken simple factor. Thus the cohomological torsion repair has a previously unused physical discriminator.

**Boundary.** One-loop asymptotic freedom is not a proof of confinement, gaugino condensation, SUSY metastability, or flavor. The Spin(9) factor has substantial massless matter, which can alter its infrared phase. U(1) couplings, charged moduli, superpotential and thresholds still require work. The hidden monad is supplied geometry, and selection by asymptotic freedom is an extra physical criterion, not an intrinsic exchange-law derivation. The census can nevertheless eliminate three of four classes if weak-scale asymptotic freedom in the massless supersymmetric hidden sector is required.

## Replay

```
python current_algebra.py > /tmp/current_algebra.json
cmp /tmp/current_algebra.json current_algebra.json
```

Requires Python and SymPy for the exact Smith normal form. The cohomological inputs are frozen values from the prior hidden-bundle exact-rank verifier; this program does not itself redo those ranks.
