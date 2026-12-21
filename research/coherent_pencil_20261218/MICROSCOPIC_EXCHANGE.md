# One local reflection exchange, its reachable operations and its limits

21 December 2026. Follow-up to [Twist and flags](TWIST_AND_FLAGS.md), [the paired-ray problem](MARKED_PERES.md) and [the parallel clock proposal](../../analysis/PASS13029_ROUND.md).

**Result.** A single oriented exchange on three colors supports an exact finite symplectic action. Using its Hermitian generator with individual bond timing gives continuous quantum control on a large invariant subspace. This separates operations that can be programmed from effects that occur in an unprogrammed ground state. The rule does not by itself choose the defects, a gauge background, a code, a mass scale or a spacetime.

## 1. Local law

Write the affine permutations of F3 as (a,s) acting by z -> a+s z, s=±1. These are S3. Its three reflections are t_a=(a,-1). Ordered reflection products are translations by a-b. A two-site, reversible, relabeling-equivariant map preserving the ordered product must fix equal pairs. On unequal pairs equivariance under S3 means the image of (0,1) determines everything. Product conservation gives three possibilities. They are the identity and the two orientations of

    R(a,b) = (2a-b,a) = (a,b) + (a-b)(1,1) mod 3.

This is the ordinary Hurwitz exchange (g,h) -> (g h g^-1,g). R^3=1 and the braid relation holds. [exchange_gauss.py](exchange_gauss.py) checks all 216 product-preserving permutations. The classification assumes classical deterministic relabeling. It cannot select a general complex two-site Hamiltonian uniquely.

Use one Hermitian interaction on every addressed bond, in units where the coupling and hbar are one,

    H = 2I - (1+i) R - (1-i) R†.

Its eigenvalues on R phases 1, omega, omega^2 are 0, 3+sqrt(3), 3-sqrt(3). The ratio of the last two is irrational. The closure of positive-time evolution on one bond therefore contains R, its inverse and every independent pair of phases on the nontrivial eigenspaces. We chose the coefficient of the antisymmetric term. The same argument works for 1+i lambda with 0<|lambda|<sqrt(3) and irrational frequency ratio. At lambda=0 the argument fails.

This is a dynamical coupling constructed from a braid. Arbitrary positive timings and bond selection are controls. Bare braid words are finite permutations, consistent with the finite-image distinction in [Cui, Hong and Wang](https://arxiv.org/abs/1401.7096). There is no demonstrated topological protection of the timings.

## 2. Gauss projection changes the count

The preceding model put twelve missing magnetic checks in a fixed charge-conjugation background. Here instead assume twelve identical transposition punctures at the marked positions and flat S3 transport elsewhere. This is a new physical assumption. With handles A,B and punctures C_i impose

    [A,B] C_1 ... C_n = 1

and divide by simultaneous conjugation. In a specified pair of handle signs the n+2 translation coefficients satisfy one independent linear equation for even n>0. Conjugation by a translation shifts every reflection coefficient by twice that translation and acts freely. The remaining reflection takes the negative. Thus the physical orbit count per sign sector is (3^n+1)/2. For n=12 this gives 265,721 per sector, 1,062,884 total. Direct enumeration at n=2,4,6 gives 5,41,365 per sector, and at zero punctures recovers the separate closed-torus count 8 from [the earlier audit](../../analysis/TOE_20261203_HOLONOMY_NOT_CONFINEMENT.md).

The four sign sectors label flat transports with puncture signs fixed. Disk exchanges preserve them. A puncture winding can change the sign on a transverse loop. As a control, [exchange_gauss.py](exchange_gauss.py) tests the sector-only Hamiltonian diag(1,0,0,0) minus g times the complete-graph adjacency. For g>0 the ground state is unique by positivity, while a two-dimensional sum-zero subspace of the three nontrivial labels remains degenerate. This extra tunneling matrix is a test assumption. Neither the earlier vacuum-energy bias nor the tunneling strength follows from R.

For a negative A sign choose A=t_0 by translation conjugation. For B=(b,s) the commutator is translation by -2b. If h is the alternating sum of puncture colors, then b=-h mod 3. One can cut at A and describe the colors by the ordered list (0,c_1,...,c_12,-h) of fourteen reflections with identity product. The end entries are the two cut boundaries. For geometric background see [twist defects and higher genus](https://arxiv.org/abs/1208.4834). An adjacent interior exchange uses R. Winding the first puncture around the left end uses R^2 on (0,c_1) followed by removal of the new common offset. It fixes c_1 and subtracts c_1 from every other c_i. A double winding uses R^4 so the transverse sign returns. The finite algebraic certificate uses that doubled word and squared interior exchanges. It is a calculation on based color labels before the final inversion quotient.

## 3. Exact symplectic compilation

[hurwitz_orbit.py](hurwitz_orbit.py) independently visits all 531,440 nonzero color vectors from one initial vector by forward operations. In [exchange_compile.py](exchange_compile.py) the antisymmetric matrix P has +1 above its diagonal and -1 below. The twelve generators preserve J=P^-1 and include a transvection. The orbit of its direction under signed generators has radius 23 about the chosen source and contains all nonzero vectors. Conjugation supplies every symplectic transvection. These generate Sp(12,3). This is an action on color coordinates, distinct from a claim that the gauge Hilbert space has dimension 729.

Choose the recorded Darboux matrix and embed each old row action M in column coordinates as diag(M^T,M^-1). Fix the section in flag_register.json. Six generator lifts and central inversion were compiled using only the exchange locality above. Word symbol ±1 means four oriented crossings with the cut end, ±k for k>=2 means two oriented crossings of physical punctures k-1,k. [exchange_replay.py](exchange_replay.py) checks every word on all basis columns directly on the fourteen labels without the compiler matrices. The crossing counts are 856,920,1158,1114,644,616,1244. They are upper bounds.

A limitation is exact. The previous 24 ternary codes cannot all be Lagrangians for one nonsingular alternating form on the twelve original coordinates. Pairwise vanishing on their generator rows imposes 36 independent constraints, exhausting every alternating form on their common nine-dimensional span S-perp. A totally isotropic nine-space cannot exist in a symplectic twelve-space. The chosen symplectic embedding is an additional encoding.

On the flag orbit inversion is exactly rank move r3. Gauging it pairs the flags, leaving 96 addresses. r0,r1,r3 descend, but r2 fails the descent test on all 192 flags. For oriented flags each rank map needs exactly 96 arbitrary two-level transpositions when fixing all other basis labels. The explicit lists attain the cycle-count lower bound. This cost model does not measure hardware-local depth.

[exchange_lie.py](exchange_lie.py) computes the real dynamical Lie dimension of i times the four flag permutation matrices as 374. Complexification permits ordinary commutator closure of the real matrices. Two representative rows suffice by the free two-orbit automorphism action. Modular independence gives the lower bound, and a lifted integer row space containing the generators and closed under each adjoint gives the upper bound. These four controls are distinct from the color Hamiltonians below.

## 4. Controllability theorem in a charged disk sector

Consider m=d+2 reflections, d even. Fix total translation h=1 and take the common translation coordinate uniform. Global inversion exchanges h=1 and h=-1. Their equal superposition implements conjugation invariance without identifying different states inside the h=1 chart. This sector needs a compensating exterior product, supplied for example by the nontrivial handle above.

Use differences z_i=c_i-c_(i+1), i=1,...,d. The remaining difference is z_(d+1)=1-sum of odd z_i through d. Exchange i subtracts z_i from its preceding neighbor and adds it to its following neighbor, if present. The first d operations are linear transvections with directions P e_i for the skew tridiagonal P with subdiagonal 1 and superdiagonal -1. P is nonsingular for even d. [exchange_control.py](exchange_control.py) verifies full nonzero direction orbits at d=2,4,6,8,10,12. Thus the first d generate the symplectic group. The last move is a symplectic linear shear followed by a nonzero translation. Conjugacy supplies all translations. This proves the affine symplectic action at the tested sizes.

**Claim.** With independently timed H pulses the closure on this 3^d-dimensional module fixes the uniform vector and contains U(3^d-1) on its orthogonal complement. Here is a Lie proof.

1. The irrational-frequency argument puts the affine group in the closure. Conjugate H by it. For every nonzero direction v one obtains transvections with three affine offsets c along v.
2. In additive Fourier coordinates k the permutation becomes a shear of k by a multiple of Jv, with phase omega^(±c k.v), where J=P^-1. The shift is zero exactly for k.v=0. Averaging the three offset Hamiltonians kills every moving term and gives twice the diagonal indicator of k.v nonzero.
3. Those indicators span all projectors on the pairs {k,-k}, k nonzero. Indeed the incidence matrix indexed by projective points has row norm squared 3^(d-1) and off-diagonal inner product 2 times 3^(d-2). Its Gram matrix is nonsingular.
4. In the complexified Lie algebra, double commutation with two different pair projectors isolates the cross blocks. One more commutator separates their directions. For k,l with nonzero dual symplectic pairing, take Jv proportional to l-k. The shear or its inverse connects k to l. The other possible target -l is excluded by independence of k and l. The two remaining entries k to l and -k to -l have opposite nontrivial characters in c. Fourier weighting the three offsets isolates each matrix unit.
5. This nonorthogonality graph is connected. For any two vertices choose a vector outside their two orthogonal hyperplanes. Commutators therefore supply every off-diagonal matrix unit, and the diagonal projectors include the identity on the nonzero modes. The compact real algebra has the full unitary dimension. No generator moves the uniform vector.

For m=4, an independent exact commutator rank calculation modulo 101 with i mapped to 10 reaches 64, the upper bound. For m=6 the result gives U(80) and for m=12 it gives U(59048). Large Lie dimensions are analytic consequences of the finite orbit tests, not explicit matrix enumeration. This proves approximability under external controls. It gives no efficient general compiler or autonomous circuit selection.


## 5. Four-defect clock and six-defect entanglement

For four defects write the differences as (x,y,1-x). Use the three states with amplitudes omega^x/sqrt(3) at fixed y. In these coordinates the end exchanges shift y by x and x-1, and the middle exchange sends x to x-y. Thus R1 R3^-1 acts as X and R2 as Z. The middle Hamiltonian is diagonal with entries 0,3+sqrt(3),3-sqrt(3). At time pi/9 its unitary is non-Clifford. Ratios of consecutive phases do not have constant cubes, which would be necessary for conjugating X to a Pauli.

The encoded qutrit lies in the complement of the uniform vector. [exchange_pulses.py](exchange_pulses.py) fits 44 positive times per gate on the same bond sequence (1,2,3,2) repeated eleven times. The JSON uses zero-based indices. [exchange_bench.py](exchange_bench.py) replays the stored parameters directly on the 81 color states, including the inversion and translation averages. The shift, diag(omega,1,1) and reflection errors are each below 2e-14 in Frobenius norm on the three input columns. These generate the controlled order-162 group of [the previous triplet test](twist_triplet.py). This is a numerical synthesis. A simultaneous timing offset 0.0001 gives errors near 0.0115. Pulse counts are upper bounds, not optimality claims.

The geometric C3 mismatch remains. Tensor both sides with the same spectator representation. Equality of characters forces its nonidentity trace to vanish because one original trace is zero and the other is nonzero. Its three multiplicities must be equal. One regular qutrit is the minimum. In diagonal coordinates (i,a) map a to a+i-q_i with q=(1,0,0). This preserves total charge and the i label, hence arbitrary aligned diagonal profiles in that basis. The permutation is in the pulse JSON. The spectator can become correlated with i. This does not derive a physical spectator, the localization profiles of Pass 13029, or any strong-CP bound.

For six defects take differences x,y,1-x-u,t,u and phase omega^y uniform in y,t. Use logical labels x,u. The middle Hamiltonian at time pi/9 gives a phase depending on 1-x-u. On the equal product input the reduced density eigenvalues are approximately 0.594777,0.273221,0.132001. This establishes entanglement in this encoding. The test uses a different encoding from a pair of independent four-defect devices.

## 6. A coherent optimal instrument using paired flags

For each earlier input the 27 logical labels comprise zero and thirteen sign pairs. Work on the 364 nonzero pairs in the six-dimensional logical space. Set X to the 364 by 24 matrix with sqrt(2/27) on these thirteen entries. The zero ket is common and is routed to failure. Center each column to obtain X0.

On each set of twelve rays, take the graph of distinct nonorthogonal pairs. It is K(4,4,4). Orient edges cyclically between the three parts. Its 48 edges per side give 96 addresses, one per inversion pair of flags. This is an explicit addressing choice, not an equivariance theorem. Put +1 and -1 on the endpoints of each oriented edge, giving an incidence matrix F embedded in 364 rows. The column sums vanish. Set Y=F/sqrt(27). Then

    Y†Y = (8I - adjacency)/27.

This is exactly the optimal success Gram of [Marked Peres](MARKED_PERES.md). Unlike the previous displacement, coherent relative signs are essential. Let K=Y X0^+ using the Moore-Penrose inverse. The nonzero squared singular values are 1 (nine), 1/2 (four), 1/5 (nine). To check analytically, use the five commuting projectors in [Peres copies](PERES_COPIES.md). Centering and removing the common zero affect only the uniform block. Off that block the eigenvalues of 27 X0†X0 on L,U,Q,D are 8,40,24,0 and those of 27 Y†Y are 8,8,12,0. Y kills the uniform direction. X0 can have a nonzero uniform-label image orthogonal to the other blocks. The pseudoinverse maps this image to zero after multiplication by Y.

A singular-value rotation from input to success arm by arcsin(s) gives exactly K on that arm. [exchange_instrument.py](exchange_instrument.py) verifies the isometry and factors the successful states into the target rays and environment, with errors below 2e-15 in the server run. Two banks of 364 addresses and a spare zero fit in the 729-color charged eight-defect module. The rotation fixes both constant vectors and the spare, so it lies in the reachable unitary group from section 4. This is a reachability result and a matrix-level dilation. The full pulse schedule for this larger operation, the preparation, terminal decoding and nondestructive readout are separate engineering tasks.

## 7. What static exchange does and does not select

Since H is positive with kernel exactly the R-invariant vectors, the ground sector of a positive sum over bonds consists precisely of constant amplitudes on each connected permutation orbit. In particular the charged affine module with all bonds has one uniform ground state. In the capped color calculation the zero and nonzero orbits are separate. Arbitrary exchange words preserve the number and conjugacy classes of punctures. The bare model cannot nucleate the twelve eta defects from an empty lattice. Neither uniform ground state selection nor controllability explains a preferred marked seed.

[exchange_space.py](exchange_space.py) uses an open eight-site cubic cell and enumerates the six orbit sizes 1,1,1,2184,2187,2187. It also tests the same two-site H on bonds oriented in the three positive coordinate directions of a periodic cubic lattice of side at least four. Around the all-zero vacuum a single nonzero color can create a neighboring pair. On a bond, (a,0), (0,-a), (-a,a) cycle under R. A sign eigenmode with sign sigma=±1 and momenta k can avoid pair creation only when sigma exp(i k_j)=-i along every axis. The two isolated solutions have energy 6. Away from them the one-site excitation space leaks. The projected energy is bounded below by 12-6 sqrt(2). This does not exclude other collective sectors.

As a separate control take a spatial array of flag registers with internal Laplacian 4I-sum r_i and exchange 2(I-SWAP) between cells. The internal uniform mode is unique with gap about 0.345683. A mobile internal excitation has its internal energy plus 4 sum(1-cos k_j), quadratic at small k. The uniform internal eigenvector is the reference vacuum if a single register state per cell is used. There is no pair of gapless tensor polarizations in that test. The hard-core two-level restriction gives a nearest-neighbor diagonal contact correction -4 in hopping units. It supplies no gravitational self-coupling. Neither calculation establishes a relativistic continuum or a no-go for all interacting theories.

## Reproduction

Use Python, NumPy and SciPy in this directory. Each exchange_*.py and hurwitz_orbit.py prints JSON. For the compiler use the existing lift_split.json and flag_register.json. Generate exchange_compile.json before exchange_replay.py. Use exchange_pulses.json as committed when running exchange_bench.py. Reoptimization can change the timings with the numerical backend. The exact checks in exchange_lie.py and exchange_control.py do not use the pulse optimizer. All calculations assume assertions enabled.
