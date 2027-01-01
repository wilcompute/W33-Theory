# Six clocks and a duality operator

## Input beyond the walk

Add a blank register to four distinct labels. Exchange the blank with each label once in any order. A sweep is a five-cycle, and all 24 five-cycles occur. Ignoring generator choice leaves six cyclic subgroups. These are actual permutations. They are distinct from the diagonal charge assignments in clocks.py, which would require choosing Fourier coordinates for a generator.

The 24 orders are a reversible control experiment. No exchange schedule is derived. The question is what structure the six subgroups carry if one retains their orientation information.

## Two independent constructions

**Signed relabeling.** Conjugation by S5 acts on six objects. Ask for a real symmetric hollow scattering matrix with equal magnitudes, covariant under this action up to port signs and with odd permutations reversing the scattering sign. After fixing the first row positive, six.py exhausts 1024 sign choices. Twelve give orthogonal rows. Two respect the full specified action, equivalent under sign reversal and port rephasing. Each unnormalized matrix C squares to 5I. Both have split signature (3,3). This is a form on six amplitudes, not six spacetime coordinates.

**Harmonic planes.** Give five slots the ordinary permutation inner product and remove their average. In the resulting real four-space W, each five-cycle g has two orthogonal invariant planes, its first and second real harmonics. The unordered pair is intrinsic to the cyclic subgroup. Each plane determines a line in the six-dimensional space of oriented areas. Out of 64 ways to pick one plane per clock exactly two give orthonormal area bases. The two choices are complementary. Equivalently select a reference generator and transport its first harmonic by even permutations. Any odd permutation exchanges the choices. The stabilizer of a generator is cyclic of order five and contains only even permutations. Inversion preserves the harmonic plane.

In either basis the ordinary Euclidean area duality operator is exactly C/√5 up to sign conventions. Thus the second construction recovers the equal-magnitude matrix from a different starting point. For a reproducible exact check see exact.py. It projects with

    P = (g + gᵀ + (1+√5) I/2) (I − 11ᵀ/5)/√5.

The antisymmetric matrix (g−gᵀ)P gives area coordinates above the diagonal of squared norm (5+√5)/2. A contraction with the unit constant vector in five dimensions gives the ambient duality matrix on W. All 64 cases and the following signed identities use arithmetic in Q(√5). hodge.py separately checks them by real eigendecomposition.

The ± eigenspaces of C give two triplets. Their even signed lifts have inequivalent A5 characters, with squared norms one and mutual inner product zero. On fixing one slot, both become the same irreducible A4 triplet as the four centered exchange counts. six.json includes explicit isometries from the contrasts. These facts do not identify particle generations.

## Recovering a Lorentzian duality without initially selecting a metric sign

In the six-clock basis seek a nonzero real **skew** operator commuting with all even signed relabelings. With no preferred slot the solution dimension is zero. Hold one slot fixed and the dimension is exactly one for each of the five choices. inverse.py solves this by rational group averaging on the 15 independent skew entries, without using a time metric in the linear system. The normalized solution J is unique up to sign, J²=−I. The sign ambiguity remains even with a preferred slot. Skewness is a physical hypothesis, equivalent here to asking for the generator of an orthogonal continuous internal rotation.

Independently, let n be the normalized projection of the chosen slot into W. Reflect n by R=I−2nnᵀ. Its action K on areas anticommutes with Euclidean duality H. The product HK agrees up to sign with the symmetry-derived J. It is precisely the duality for a metric with that slot direction timelike and the other three directions positive. The Hodge operator fixes the conformal class, not the volume. The signature (3,3) on the area pairing is consistent with a (1,3) spacetime metric.

Each 2J is integral skew with four ±1 entries per row. The three missing unordered pairs form a perfect matching. For the five choices of blank these matchings are disjoint and cover all 15 pairs. A blank can thus be read back from the missing interactions. This is a finite one-factorization of K6.

Assuming the source-free Maxwell symbol q ∧ F = q ∧ JF = 0, the first equation implies F=q ∧ a for nonzero q. The second gives q² a − q(q·a)=0 using the recovered metric. Non-null q therefore gives F=0. Null q leaves two polarizations after removing multiples of q. inverse.py checks ranks on null, timelike and spacelike examples. Compare [Rubilar on premetric electrodynamics](https://arxiv.org/abs/0706.2193). A constitutive operator alone supplies neither these field equations nor sources.

## A failed physical identification

In common count units let τ=sum N_i and x=XᵀN. Identify each exchange with the literal transfer from the blank to slot i, e_i−e_blank. The squared time component of this displacement sum is 5τ²/4, and the spatial norm squared is |x|²/4. Hence the recovered null condition reads |x|²=5τ². By contrast the isotropic walk has small-momentum ω²=|k|²/3, so its speed squared is 1/3. The discrepancy in squared speeds is a factor of 15. For the alternative assignment projecting (0,N) orthogonally to W the first speed squared is 1/5, also unequal.

More generally project (bτ,N) to W. The clock speed squared becomes (1−4b)²/5. Equality requires (1−4b)²=5/3, impossible for rational b. The same obstruction applies to rational linear maps respecting ordinary permutations of the four slots and nonzero contrast scale, since the time and contrast subspaces then scale independently by rationals relative to the transfer map. One can choose an irrational relative normalization by hand. The bare identification fails. The dynamical law would need to fix the normalization or change the propagation operator.
