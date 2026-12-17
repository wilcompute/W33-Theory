# Local anomaly cancellation, split flavor, signed cubic and checked output

17 December 2026. Base a482c6925. These are independent tests. No identification between the circuit states and the spacetime fields is assumed.

## From integrated charge to local equations

Use the [curved wall](TOE_20261216_CURVED_RESPONSE.md) with exactly its free volume-preserving quotient, ample root, determinant characters, six line summands and trace normalization. Write V for the sum of visible and hidden bundles. Here is the additional step needed to use [Andreas and Garcia-Fernandez, Theorem 2.1](https://arxiv.org/pdf/1011.6246#page=5).

* The anticanonical divisor is ample in the product of the two simply connected del Pezzo surfaces. Lefschetz gives a simply connected smooth cover. Adjunction gives trivial canonical bundle and the invariant volume descends. The Ricci-flat metric in the wall class has restricted holonomy SU(3). Indeed a nontrivial product decomposition of the compact simply connected Ricci-flat cover in complex dimension three would require a flat one-dimensional factor, which is impossible. Irreducible hyperkahler holonomy is excluded in odd complex dimension. The global volume form keeps the full holonomy inside SU(3).
* The [wall verifier](toe_20261216_curved_wall.py) gives zero slopes and the required equality of second Chern classes in real cohomology by pairing with the full six-dimensional invariant basis. Both determinants are trivial. Rank-one summands are stable, including when a summand occurs twice, so V is polystable. At the Ricci-flat limit the harmonic line curvatures are primitive because their contractions are constant with zero mean. The difference of the degree-four Chern-Weil representatives is exact of type (2,2), hence is a dd-bar source by the Kähler dd-bar lemma. This last observation alone would leave the metric and instanton equations coupled.
* Applying the theorem as stated gives a large-radius curve solving the local Strominger system with tangent instanton, including pointwise Bianchi and HYM, preserving the holomorphic bundle up to isomorphism. The rescaled metrics converge to the starting metric. This is an existence argument in the theorem's perturbative system. It supplies neither an explicit finite-radius solution nor a prescribed Hull connection, higher-order completion or stabilized compactification.

### How many geometric directions are fixed?

[Calculation](toe_20261217_wall_flavor.py) and [data](toe_20261217_wall_flavor.json). Let W=J³/6, M_ab=J E_a E_b and Q have rows equal to the six line classes. At zero normalized slope Q grad log W=0 the derivative is A=QM/W. Hard Lefschetz makes M invertible, and Q has rank exactly three. Thus the local wall is smooth of dimension three by the constant rank theorem, including radial scaling. In dual coordinates grad log W it is simply a linear section since K=−Hess log W is positive definite by Hodge index. For the illustrative potential half the sum of squared normalized slopes, the Hessian relative to K has three positive eigenvalues 5.551918, 24.357991 and 47.382206 at the chosen scale. The cross-check is A K⁻¹ Aᵀ=−Q M Qᵀ/W, from Q grad log W=0. Changing positive gauge weights preserves rank. These are dimensionless curvatures with charged fields held fixed.

## Sharp obstruction for the split cubic

Use the [nonzero xyz coupling](TOE_20261211_TIANYAU_BALANCED_YUKAWA_COMPUTED.md). With three distinct split charges and diagonal positive kinetic factors K_i for the three entire multiplets, canonical normalization changes y to y/sqrt(K_1 K_2 K_3). In units of this coefficient and a unit canonical Higgs vector h, put M_12=h_3, M_13=h_2, M_23=h_1, M symmetric with vanishing diagonal. Separate left and right normalizations after breaking need not obey this ansatz. The actual harmonic metrics and Higgs alignment are unknown.

Diagonal unitary congruence makes all three entries real nonnegative by solving the three pairwise phase-sum equations. The trace then vanishes, so ordered singular values satisfy m₃=m₁+m₂, including zero modes. Equivalently 2 tr[(MM†)²]=(tr MM†)². There is a sharp converse. For b,c nonnegative choose entries (a,a,b) with a²=c(b+c)/2. The eigenvalues are −b,−c,b+c.

For any ordered target t with excess d=t₃−t₁−t₂ positive, the smallest Frobenius change allowing that spectrum, optimizing over split textures and target bases with free overall scale, is d/√3. The singular-value distance lower bound follows from the trace inequality for matrices and orthogonal projection to the plane. The projected triple t+(d/3,d/3,−d/3) remains ordered, is realized above, and sharing singular vectors attains equality. The illustrative 1:10:100 spectrum therefore needs at least 51.13% of the target Frobenius norm. No small correction can bridge that example.

Taking the earlier maximum as a test direction x with signs (+,−,+) gives masses (0.286741,0.825306,1.112047). Compare a second sector cyclically shifted by one position. Relative phases (0,0,0) and (0,0.7,−0.4) give identical masses but Jarlskog invariants 0 and 0.023206. The data include both absolute mixing matrices from ascending left singular bases. This demonstrates underdetermination, without fitting any measured parameters.

## Scalar sensitivity and range

Assume an angular potential −Λ⁴ log D with D the earlier absolute charged response, kinetic coefficient F² and unit tangent v=(1,1,1) cross x divided by √3. Every linear weight l contributes n_l[1+(l(v)/l(x))²] to the dimensionless curvature by differentiating along a great circle. With exponents (54,54,54,16,16,4) this gives 1105.733 and mθ=√1105.733 Λ²/F. This potential is an assumption subject to the earlier UV subtraction issue.

In fact no interior stationary angle with all six weights nonzero can make the three fractional mass derivatives universal in this benchmark. Their common value would be zero since the sum of squared masses is fixed. Then the derivative of the product 2|x₁x₂x₃| would vanish. Lagrange multipliers on the traceless unit circle require 1/x_i=A+B x_i, so three distinct x_i would solve one quadratic, impossible. The calculated derivatives (−0.96403,0.24183,−0.06910) explicitly show this failure.

For a conditional range estimate take a uniform sphere of radius R=6371 km and a probe 710 km above it. Assume unit absolute product of source charge and differential test charge in Newton-relative Yukawa normalization, no screening, weak perturbation. Integrating exp(−s/λ)/s over the sphere and differentiating gives the force factor

    3(y cosh y − sinh y)/y³ × (1+ry) exp(−ry), y=R/λ, r=1+710/6371.

Use |central value| plus twice the quadrature uncertainty from [MICROSCOPE](https://pubmed.ncbi.nlm.nih.gov/36179190/) as a heuristic tolerance 6.99e−15. The benchmark needs λ below about 25.73 km or mθ above 7.67e−12 eV, giving Λ above 23.7 MeV for F=2.435e27 eV. Actual Earth and alloy charges require composition and binding-energy matching. These are conditional scales only.

## The signed cubic admits two inequivalent Heisenberg actions

[Verifier](toe_20261217_signed_fourier.py) and [coordinates and coefficients](toe_20261217_signed_fourier.json). Differentiate the signed memory quartic at slot 27. On its 45 triples multiply the signs over the regular 27-element group to get invariant signs. Solving the binary incidence equations gives rank 21 and one site sign mask 85843168. Order the sites by X^a Z^b C^c acting on 0 with ZX=CXZ. After the signs, use the nine scalar characters with denominator √27 and the two nontrivial central matrix coefficient blocks with denominator 3. Orthogonality gives a unitary transform. The exact cubic expansion uses integer pairs p+qω, ω a primitive cube root of unity, divided by the product of the three corresponding denominators.

For Fourier coordinates y, add ω^[u(v−r)] y₀(u,v)/√3 to A_(r+v,r) for every u,v,r mod 3. Put B_rj=−y₁(j,r) and C_js=y₂(−j,s), reusing C here as a matrix. The polynomial becomes

    det A + det B + det C − tr(ABC).

The neutral determinant expands into nine cubes and twelve affine lines. Indeed the normalized Weyl basis elements before dividing by √3 have determinant one. Translation of the three labels by one common displacement multiplies the matrices by a common determinant-one matrix and phases whose product on a line is one. Thus each line reduces to I,P,P⁻¹, with coefficient −3 from the three-point Fourier product. Conjugation by displacements kills every triple of nonzero total label. Two charged determinants contribute six terms each and the trace contributes 81. The script checks all 114 terms in the cyclotomic ring and separately checks the determinant identity on ten seeded inputs.

For cyclic left-right action M_i ↦ L_i M_i L_(i+1)† take R the qutrit shift-clock representation. The signed address action becomes (R,R,I) and the operator action is (R,I,conjugate R). Both preserve the same cubic by determinant and trace invariance. The code checks the address conjugation and all 729 operator products. The center has multiplicities (9,9,9) versus (0,27,0), so an intertwiner has rank at most nine, attained by embedding the shared isotypic component. This realizes the [earlier obstruction](2026-09-22_address_operator_h27_intertwiner_obstruction.md) concretely. A shared invariant alone does not identify the actions.

## Circuit fault audit and a second-order ambiguity

[Original audit and generator](toe_20261217_checked_factory.py), [results](toe_20261217_checked_factory.json), [replacement QASM](toe_20261217_checked_factory.qasm), [suffix test](toe_20261217_suffix_pairs.py), [counts](toe_20261217_suffix_pairs.json). Run the four Python files in this report with NumPy, SciPy and SymPy, generating the circuit before running the suffix test. Inputs are the committed December 16 JSON and QASM files.

The original 169-wire batch has 49,858 single Pauli cases, with all 15 nonidentity outputs per CX, three per one-wire slot including conditional idles, and measurement flips. Propagate binary frames, retaining X before T-dagger, readout flips and X before conditional S-dagger. Random injection bits change phases by binary characters, so averaging over their generated span on 32 logical labels implements the branch average. The reported loss is acceptance minus accepted overlap with the ideal output. Triples in the JSON give cases, cases with loss above numerical tolerance 1e−10, and summed loss divided by choices per location.

| Original circuit evaluation | harmful CX | harmful conditional | CX first-order coefficient |
|---|---:|---:|---:|
| bare output | 10330 | 24 | 605.3667 |
| ideal residual correction | 917 | 14 | 8.8167 |
| demand trivial output syndrome | 0 | 0 | 0 |

The 6,306 extra cases apply a persistent Z kick to one CX participant and Z to subsequent CX partners until reset. Their coefficients are 770, 2.5 and 0 respectively. This proxy has no third level, relaxation or coherent leakage.

The new export shares 3,734 prefix slots. Decode the four destructive 28-bit check blocks with the previous seven-bit correction table, rejecting unknown syndromes and either negative logical parity. Require every verify bit zero and even parity in each consecutive cat group, seven groups of twelve then nineteen of four in increasing register index. These are external acceptance rules. With a clean suffix these checks implement the zero-syndrome condition on prefix faults. The discarded original output syndrome rounds never change data ideally. The new circuit parses in Qiskit with 169 wires and 5,070 slots.

An independent binary propagation through all 1,336 new suffix slots on clean encoded input gives 10,164 single cases. Of 1,566 accepted cases, 472 have nontrivial residuals and all are correctable by an ideal trailing recovery. Thus under independent slot failure probabilities at most p, accepted logical failure conditional on acceptance is bounded by 12,849,915 p²/(1−p)^5070 by the union bound and the clean-run acceptance probability. This loose bound assumes ideal input initialization and trailing recovery, with no unlisted storage or classical faults.

For pairs within the suffix, match equal reported error syndromes and subtract same-location pairs. Reduce data frames modulo the 26 stabilizers. Of 1,374,139 accepted unordered distinct-location Pauli pairs, 117,478 lie outside radius one. None coincide with a nontrivial logical times a radius-one representative, so an ideal final radius-one decoder with rejection can flag all of these. If forced to return a correction, grouping residuals by ideal final syndrome modulo the 16 logical Paulis gives 54 ambiguous syndromes. Even the most frequent correction per syndrome loses 17,432 pairs under equal case counting for arbitrary encoded states. Counts are unweighted, and state-specific logical stabilizers could reduce infidelity. Prefix pairs, mixed pairs and physical leakage remain open. This is finite-circuit evidence, without a scalable threshold claim.
