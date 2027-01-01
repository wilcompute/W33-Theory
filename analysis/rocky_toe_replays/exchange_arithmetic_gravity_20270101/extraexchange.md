# Recursively protecting oriented four-volume: three distinct distances

This extends the [actual Lorentz-congruent four-spin volume observable](../reciprocal_volume_witness_20270101/volumecode.md). We checked the latest parallel commits through e40153cad9. The [coherent growth/sign alignment packet](../coherent_growth_20261231/README.md) preserves an initial coherent sign reference in a separate determinant architecture; the [orientation-index packet](../orientation_index_20261231/README.md) supplies a conditional clock and Weyl-sector sign correlation; the [record-flux work](../record_flux_20261231/README.md) counts qutrit growth capacity. The new construction here is different: concatenate the exact 4-spin-singlet orientation isometry with itself and classify every possible erased subsystem by the logical observable span it can access. It does not assert spontaneous sign or a cosmological time direction. The single 4-spin DFS and use of concatenation have established precedent: [Bacon et al., arXiv:quant-ph/9909058](https://arxiv.org/abs/quant-ph/9909058) and [Lidar et al., arXiv:quant-ph/9809081](https://arxiv.org/abs/quant-ph/9809081). The directional distance, access-span recursion and count theorem below concern the specific repeated singlet embedding.

## 1. Exact six access types

Choose a real orthonormal two-column isometry E into the four-spin singlet space. The first column is two pair singlets, and the second is the spin-one pair singlet:

    |0L> = (|0101> − |0110> − |1001> + |1010>)/2,
    |1L> = (2|0011> + 2|1100> − |0101> − |0110> − |1001> − |1010>)/(2√3).

The oriented four-volume from the earlier packet is ±8√3 Y in this basis; complex conjugation reverses its sign. Repeat the isometry at each of four child positions, so depth ℓ has 4^ℓ physical spin halves and one logical qubit. This recursively encoded logical volume is not claimed to equal a classical determinant of 4^ℓ vectors.

For a retained or erased subsystem A, consider the **real linear span** of Hermitian compressions E†O_A E, not a presumed commutant algebra. A region can distinguish the two logical oriented signs iff the span has a nonzero Y component. It reveals no logical information at all iff its span consists of scalars. Equivalently an erased region of scalar type can be exactly corrected by its complement, by Knill–Laflamme for known erasures.

There are exactly six attainable types (including the single-leaf scalar/full cases):

  0. Scalar I.
  1,2,3. I plus one of three unit real (X,Z)-plane axes separated by 120 degrees, the compressed pair swaps.
  4. The entire real span I,X,Z but no Y.
  5. The full Hermitian span I,X,Y,Z.

At a single four-spin node, compression of a physical Pauli product follows collective rotation invariance. Weight one gives zero. Weight two is nonzero only for equal axes, then it is a scalar plus the appropriate pair direction; the six pairs split into three directions, two per direction. Weight three survives only when the three axes are all distinct; that contraction gives scalar triple chirality, entirely proportional to logical Y with no real-plane part. Weight four has even count of each axis (π rotations enforce all counts same parity); it therefore has real entries and its compression cannot reveal Y. The verifier tests all 256 products, their weights, and pair axes.

For a tensor product of arbitrary child observable spans, call a child **active** if its span is nonscalar. The complete recursion is:

* Zero/one active child -> scalar.
* Two active children -> pair line of those positions.
* Three/four active children -> at least the real plane, since at least two distinct pair directions can be generated; every pair of available line axes has nonzero dot product.
* Promote to full iff some active child provides Y (type 5) and two other active children have nonparallel accessible real-plane vectors. Thus a full child and a real-plane or full child plus another active child suffice; if all other active children only have mutually parallel pair lines then orientation remains hidden.

Proof: expand accessible child observables into scalar, real-plane and imaginary Y components. For a Y output the only available odd imaginary contraction occurs at weight three, the signed triple of linearly independent axes. A weight-four product cannot do this. Every active child has a real direction; contracting two such directions always gives nonzero scalar product since the only lines are separated by 120 degrees. As soon as three children are active there are at least two distinct pair directions. This proves the rule inductively, including absence of any Y-only type. The replay independently computes each of 6^4=1296 span projections directly from the 256 base compressions (max residual 1.4e−15). This is an observable-span statement; full span alone is not sufficient for perfect recovery or perfect sign discrimination.

## 2. Three exact distances at every depth

Let R_ℓ be the least number of physical sites capable of any logical leakage. Let Y_ℓ be the least number of physical sites capable of any nonzero oriented-sign leakage. The recursion gives

    R_0=Y_0=1,
    R_ℓ=2R_(ℓ−1),
    Y_ℓ=2R_(ℓ−1)+Y_(ℓ−1).

The first is both a lower bound and attainable by the two-active-child construction. To get Y requires a Y-accessible child and two other active children supplying independent real vectors. At minimal weight there is exactly one full child and two line children of distinct directions. Each of the three possible line types is attainable with minimal support, so the lower bound is saturated. Consequently

    quantum distance = R_ℓ=2^ℓ,
    sign privacy through every arbitrary subset of size < Y_ℓ=2^(ℓ+1)−1.

Perfect sign read has a third distance, distinct from nonzero leakage. For the two orthogonal pure codewords |±Y>, their reduced states on region A have orthogonal supports iff the off-diagonal operator Tr_A(|+Y><−Y|) vanishes on its complement B: represent the two states by matrices and use orthogonality of their column spaces. This means that no B observable has off-diagonal element between Y eigenstates, i.e. its compressed span lies in span{I,Y}. But the six types never contain a nonscalar Y-only span. Thus perfect oriented sign read occurs iff B has scalar type, precisely iff A can recover the entire coherent logical qubit. By recursion A must fully recover at least three of the four child qubits. Minimum perfect sign-read support is therefore 3^ℓ.

| Depth | Physical sites | Unknown-erasure distance R | First sign leakage Y | First perfect read |
|---:|---:|---:|---:|---:|
|1|4|2|3|3|
|2|16|4|7|9|
|3|64|8|15|27|
|4|256|16|31|81|
|5|1024|32|63|243|

Here distance R means correction of any R−1 **known locations** of erased spins; unknown arbitrary errors are not covered by that same number.

The first-leak support census is also exact. For ℓ≥2, each target real line has two possible top-level active pair choices; a minimal child can have any of its three line axes (all mutual dot products nonzero). The number r_ℓ per line obeys r_1=2, r_ℓ=18 r_(ℓ−1)^2. Minimal sign leak chooses three active positions, one of those to provide Y, and two distinct real line axes in the others: y_1=4, y_ℓ=72 y_(ℓ−1) r_(ℓ−1)^2. Perfect-read minima count 4^((3^ℓ−1)/2), by choosing three children recursively. At depth two there are 1152 minimal sign-leak subsets and 256 minimal perfect-read subsets. Depth three has 429,981,696 minimal sign-leak subsets.

## 3. Actual 16-spin readout and privacy

At depth two each first-generation child channel is equivalent, for distinguishing the logical states, to one of: a constant state (zero/one available sites), a projective measurement of its pair line (two sites), or perfect quantum recovery plus an irrelevant fixed syndrome (three/four). The pair-channel statement follows from SU(2)-invariance of its reduced density matrix: its singlet versus uniform-triplet weights are the corresponding rank-one logical pair projectors. The constant one-site syndrome and recovery for the complement are the base Knill–Laflamme result.

We therefore evaluate Helstrom trace distance of |+Y> vs |-Y> for all 5^4=625 first-generation channel types, all classical outcomes, retaining the full quantum output sites. Weighting each type by the subset-count polynomial gives a census of **all 65,536 physical erasure sets**, including 16 leaves, without diagonalizing every large reduction. As an independent control, the actual 65,536-dimensional level-two encoded vector is built and one representative of each of the six different trace-distance bins is reduced directly. All agree within 10^-10.

* For seven accessible leaves, all 1152 nonzero distinguishing cases have trace distance .5; all other such subsets are perfectly private.
* For eight leaves some trace distances reach .75, but none are one.
* The first perfect reads are at nine leaves, exactly 256.
* At 20% independent loss the mean orientation trace distance available to the lost environment is .00310963, probability of any orientation access .00585680, and probability that all logical information is protected .84794337.

Integer support counts and the six access spans are exact. Trace-distance bins and their weighted averages are computed numerical spectral values, not claimed as all algebraic closed forms. No real hardware noise or recovery thresholds are inferred.

## 4. Exact i.i.d. erasure recursion and critical privacy

Let a be scalar probability, b the common probability for each of the three pair lines, c the real-plane probability, and f the full-span probability. Start with a=1−p, f=p, b=c=0 on a physical spin, where p is the probability the spin is erased and available to an environment. Let s=1−a. From the rule,

    a'=a^4+4 a^3 s,
    b'=2 a² s²,
    f'=∑_(k=3,4) binom(4,k) a^(4−k)
                     [s^k−(s−f)^k−3 k f b^(k−1)],
    c'=1−a'−3b'−f'.

The subtraction removes configurations with exactly one full child and all other active children the same real line. Direct enumeration of the 1296 possible child-type patterns independently verifies this recurrence. The nontrivial unstable scalar fixed point is a*=(1+√13)/6, so p*=1−a*=.232408120756. For p<p* the probability scalar→1, hence protection of arbitrary quantum information and sign privacy→1. For p>p*, a→0, b→0. In that case f→1: for f positive and f≤1−ε the contribution of the all-active case alone gives

    f'/f ≥ s³+s²(s−f)+s(s−f)²+(s−f)³−12 b³,

which eventually exceeds 1 by a fixed amount for any ε>0; its monotone lower bound for f≥1−ε also eventually stays above 1−ε. Thus the environment's formal sign-access threshold matches p* asymptotically.

At p=p*, a remains constant and b equals 2 a*²(1−a*)² after one layer. The f-map is concave and vanishes at zero; its derivative at zero is ≈.43269382434 <1. Thus f contracts geometrically even at the exact quantum-erasure critical point. At depth 16 the formal scalar protection fraction is .767591879, but oriented-sign access probability is only 9.84×10^-8. This indicates a sharp directional form of protection not visible in a scalar code distance; it is not a noisy physical circuit fault-tolerance threshold. The probability of any nonzero signal is not the mean trace distance, as the level-two census illustrates.

## 5. Cost of orientation-selecting forces

Let a microscopic Hermitian H be a sum of physical terms with support strictly less than Y_ℓ. Project onto the exact encoded sector. Every term has zero logical Y coefficient by the derived support bound, so its diagonal expectation cannot distinguish oriented sign eigenstates. It may still mix them through X or Z. For two such blocks, any term with total support <2Y_ℓ has zero projected Y⊗Y coefficient, because a term capable of simultaneous sign correlation must contain a Y-accessible support in both blocks. This applies to arbitrary operator terms since Pauli products span the operator space on any support. It is a direct Hamiltonian coupling obstruction, not a theorem about all effective virtual interactions or all finite-time controls.

Hence protection of an encoded geometric orientation introduces a precise locality price for a direct energy term selecting it, and an even larger price for perfect read. This is a constructive connection between the previous geometric volume-Pauli identity and protected orientation feedback. It also explains why a recursive protected reference is not spontaneously aligned merely because its signs can be compared. No absolute arrow, physical time dilation, gravity or matter CP sign is claimed here.

Replay: `OPENBLAS_NUM_THREADS=1 python extraexchange.py > extraexchange.json`. The complete output includes all 17 subset sizes, ordinary trace-distance bins, six actual encoded-vector controls, all-depth recurrences and independent erasure trajectories.

**Exact code-preserving versus projected force.** Suppose a Hermitian physical operator on support A implements pure logical Y and maps the code exactly into itself. Its eigenvalues on the two codewords can be ±1 only if their reduced supports on A are orthogonal (they lie in different eigenspaces of the A operator). By the perfect-read theorem A must have at least 3^ℓ sites, not merely 2^(ℓ+1)−1. The bound is attainable: on a perfect-read region the two supports are orthogonal, and their difference of support projectors implements Y on the code without leakage. Similarly an exactly code-preserving operator implementing parity Y⊗Y on two blocks must have a perfect-read support on **each** block, by fixing one block's input sign and varying the other. Its total support is at least 2·3^ℓ, attainable by tensoring the two operators. Thus already at depth three, the minimum weight for a direct projected parity coefficient is 30, while exact code-preserving parity requires 54 physical sites. This is not a lower bound on a time-dependent circuit depth or an effective Hamiltonian mediated by virtual excursions.
