# Continuous phase stabilizers, hypercharge, and a light-coupling obstruction

17 December 2026. Base 72ad802f4. Uses [thermal cubic](TOE_20261217_THERMAL_CUBIC.md) and the earlier [E6 singlet construction](TOE_20261213_COMMON_DISPERSION_E6_SM_VACUUM.md). The latter used a separate symmetric tensor to remove twelve components. Here the deformation changes the cubic itself. For broader context see [trinification from E6 breaking](https://doi.org/10.1007/JHEP07(2023)011). The statements concern a finite family of tensors. Gauge dynamics, Higgs content and a potential selecting the vacuum require additional input.

## All continuous phases

A flat here is a connected phase subtorus on which a specified set of infinitesimal root pairs survives. Counts refer to distinct subtori in fixed coordinates, before dividing by finite automorphisms. The generic stratum of a flat excludes all proper enhancement subtori. The Lie algebra has a six-dimensional Cartan throughout. Add one central U(1) for each unused rank.

| Semisimple type | Free phases | Flats |
|---|---:|---:|
| None |24|1|
| A1 |14|36|
| A1² |8|270|
| A2 |6|120|
| A1³ |5|540|
| A1⁴ |4|135|
| **A2 + A1** |**3**|**720**|
| A2 + A1² |2|1080|
| A3 |2|270|
| A3 + A1² |1|270|
| D4 |1|45|
| A2³ |1|40|
| E6 |0|1|

[Enumeration](toe_20261217_phase_flats.py) and [certificate data](toe_20261217_phase_flats.json). The previous tangent calculation gives 36 opposite root pairs, each controlled by the 20 triangle phases of a six-vertex block. The oriented grid matrix R has 24 unit Smith factors and kernel precisely site phases. For each block, impose its specified rows of R equal to zero modulo 2π. Binary row-space sums provide a fast candidate list. To justify this for arbitrary real angles one must prove primitivity, since a binary calculation could miss disconnected components.

For each candidate the script lifts its pivot coordinates to an integer basis U with identity pivot columns by solving and checking exact integer identities. For each of 3528 × 36 additions, it checks that the parent lattice and new rows lie in the proposed child. Clear the parent pivots and perform unit-pivot elimination on the new rows. Every jump supplies exactly the required rank in unit pivots. Thus the sum contains a unimodular minor of full child rank and equals the child lattice. Induction from zero proves completeness and connectedness. Every proper subtorus is lower dimensional, so each generic stratum exists. The projected root Gram is checked over the rationals and its nonorthogonal components classify the surviving simply laced algebra.

## The three-phase coordinates

[Phase lifts](toe_20261217_standard_flats.py) and [all assignments](toe_20261217_standard_flats.json). For each of the 720 rank-three semisimple examples choose the Euclidean transverse lift θ=Ux. The saved integer matrices are 30U. Null spaces are proposed numerically and validated by integer multiplication. The 120 rows of RU up to sign are

* 66 zero rows
* 12 copies of each coordinate e_i
* 6 copies of each difference e_i−e_j for i<j.

Coordinates x are individually 2π-periodic in the quotient because the grid map is faithful and the three unit characters occur. The image exhausts the connected three-torus by dimension. The kinetic metric is UᵀU=I−J/5 where J is the all-ones matrix. For every extra root pair the verifier finds a required equality of coordinates. For every coordinate pair it also finds a root pair for which that equality suffices. Hence the semisimple type is exactly A2+A1 iff all three phases are distinct modulo 2π.

This gives **720 q(q−1)(q−2)** gauge classes of exact A2+A1 type among q-torsion points. No binary sign choice works. At q=3 there are 4320. These counts alone give no mechanism favoring them. The previous all-temperature three-boson criterion favors the enhanced E6 point.

[Triad verification](toe_20261217_triad_fibers.py) and [map](toe_20261217_triad_fibers.json). For each Steiner grid flip its six signs, evaluate the 36 root conditions, and group by the prior 40 triads. Every A2+A1 root set lies in exactly one of these A2³ root sets. Each receives 18 families. Independently, grouping the 120 grid qubits by identical binary hull-check columns recovers precisely those same 40 triples, verified by matching site sets. This is a shared partition across the two constructions.

## Hypercharge and the connected group

For each flat, join the 27 sites along surviving infinitesimal transitions. The component sizes are 6, four 3s, three 2s and three 1s. Impose the conventional target multiset of y=6Y on these components. The six gets 1, the threes get permutations of (−4,2,2,−2), the twos get (−3,−3,3), and singlets get (0,0,6). Of 108 permutations per flat exactly three obey A y=0, with A the 45 by 27 line incidence. This is a test of a supplied charge pattern. It does not derive the pattern uniquely. All 2160 site vectors are distinct.

[Higgs and center checks](toe_20261217_neutral_higgs.py) and [results](toe_20261217_neutral_higgs.json). Each root string has length one. Signed endpoint sums give coroot diagonals. Choose the orientation of color so that the six transforms as (3,2). The color triality and weak parity on every site are y mod 3 and y mod 2 respectively. The trace and cubic trace of y vanish, and tr y²=180. The mixed SU(3)² and SU(2)² sums vanish by the displayed multiplets. The center acting trivially on the 27 is generated by (exp(2πi/3) I₃,−I₂,exp(iπ/3)) in integer-y normalization. The kernel has order six.

Assume a Higgs copy with both neutral entries v₁,v₂ nonzero. For all 216 distinct neutral pairs the line incidence with those two coordinate rows appended has rank 23 and only unit nonzero Smith factors. This leaves a connected rank-four diagonal torus. The non-Abelian roots are neutral on the two singlets. The surviving faithful connected group on this 27 is therefore

    (SU(3) × SU(2) × U(1)) / Z₆.

This does not classify non-diagonal disconnected automorphisms. The two independent singlet weights cannot cancel their own D terms without other contributions. Opposite conjugate spectators can cancel them if supplied. No F-flat potential or dynamical selection of the two VEVs is asserted.

## Mass and interaction test

With the same tensor coupling two matter fields to a Higgs copy, each neutral VEV pairs one of two compatible light candidates with a shared heavy partner. There are five disjoint three-site stars, three colored and two weak. Each has two nonzero singular values √(|v₁|²+|v₂|²) in unit coupling and canonical site metric. The rank is ten. The kernel contains Q, Uᶜ, Dᶜ, L, Eᶜ and two neutral singlets, in total 17 components. This degeneracy is a strong physical limitation.

Project the original cubic on the remaining light combinations. In a star with row (a,b), the normalized light vector is (b,−a)/√(|a|²+|b|²). For each Q component there are two QLDᶜ terms. After substitution their products carry the same v₁v₂, opposite signs, and an exponent difference x_i−x_j. The phase-lift script checks those integer differences and signs for all 2160 assignments. The Higgs script independently evaluates complex contractions. In units of the original coefficient,

    |λ'| = 2 |v₁ v₂| / (|v₁|²+|v₂|²) × |sin((x_i−x_j)/2)|.

The three assignments on each flat use the three different coordinate pairs. **With both VEVs nonzero the projected coupling cannot vanish anywhere in the exact A2+A1 stratum.** At primitive ternary spacing the sine magnitude is √3/2. It can approach zero near enhancement or a vanishing VEV. This is a conditional lepton-number issue if interpreted as the supersymmetric matter superpotential. Extra selection rules, different tensors or independent field sectors would change that test. No proton decay rate or measured family spectrum follows.

## Replay

Run toe_20261217_phase_flats.py, then toe_20261217_standard_flats.py and toe_20261217_neutral_higgs.py. The triad check also reads toe_20261217_grid_memory.json. Use Python with NumPy, SciPy and SymPy. See [dynamics and memory](TOE_20261217_ROTOR_MEMORY.md) for the independent tests.
