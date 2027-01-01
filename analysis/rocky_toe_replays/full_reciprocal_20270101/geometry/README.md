# Exchange dynamics from the genus-six polarized winding bridge: fourfold rational realizability, six oscillators, and a protected qutrit algebra

This uses the actual integral S3/2-adic glue and monad arithmetic of the preceding `triplication` packet (frozen in prior.json and monad.json). The previous result gave an exact conditional rational polarization correspondence by Galois descent but did not generate physical dynamics. Here we construct two explicit Hamiltonian comparators and a new protected finite exchange code. We do not assume the rational descent is automatically a native physical compactification.

Context: [Milne, Class Field Theory, quadratic forms and Hilbert symbols](https://www.jmilne.org/math/CourseNotes/CFT310.pdf); [Lattice perspective on GKP codes](https://arxiv.org/abs/2109.14645); [Lattices, Gates, and Curves](https://arxiv.org/abs/2407.03270) relates lattice symplectic automorphisms to GKP Clifford gates and mapping classes; [Complex abelian varieties and quantum error correction](https://arxiv.org/abs/2605.28784) discusses the polarization/theta-code dictionary. These are established frameworks; the present native arithmetic, exchange spectra, subcode and Lie closure are new model-specific certificates.

## 1. The actual fourfold winding multiplicity is minimal for rational Euclidean realization of this positive trace metric

Let K=Q[t]/P(t) be the actual monad cubic field, with t the multiplication operator Y0^-1Y1. Its three distinct real conjugates are approximately −415.405766910567, 0.308184460274, 0.387356780826. In power basis (1,t,t²), construct exact multiplication matrices A=t and B=Y0^-1Y2 after the same power-basis change; they commute. The unweighted field trace metric

    T_ij=Tr_K/Q(t^(i+j))

is real positive definite by the three real embeddings, and both multiplication operators are T-self-adjoint. This is a supplied arithmetic metric, **not** the unknown physical monad Kähler metric. Its exact determinant equals the irreducible polynomial discriminant

    Δ=44591900892125701824097360585301/238103309831267944845000.

The prior genus-six polarized winding representation has multiplicity four per family. Here that number acquires a precise arithmetic role: it is the *minimum number of repeated copies of this unweighted trace metric* for a rational Euclidean basis.

Proof:
* One or three copies have nonsquare determinant Δ or Δ³, so no rational matrix can take that metric to identity.
* For two copies, let T=L D L^T be rational LDL, D diagonal positive. The Hasse invariant at odd prime p of T⊕T is (det T,−1)_p: the within-copy factors square away, while cross-pair factors reduce to (d_i,d_i)_p=(d_i,−1)_p. At the actual prime 4447≡3 mod4 the valuation v_p(Δ)=1 (exactly checked). Hence (Δ,−1)_4447=−1, whereas the Euclidean six-dimensional metric has Hasse invariant +1. Two copies are not rationally Euclidean either. The verifier evaluates every local Hilbert-symbol factor from the actual LDL entries, not merely the determinant obstruction.
* Four copies always suffice for a positive rational diagonal metric: by Lagrange's four-square theorem write each d_i as sum of four rational squares. Quaternion left-multiplication matrix Q_i for those four components has Q_i^T Q_i=d_i I4. Then
    F=diag(Q_0,Q_1,Q_2)(L^T⊗I4)
    satisfies F^T F=T⊗I4 exactly.

The code supplies the four-square rational components (and verifies their sums), the full F matrix and all quadratic identities. Thus the *specific* 3×4 structure lets us turn the actual residue arithmetic into an ordinary real symmetric Hamiltonian **with rational couplings**. This does not mean all possible kinetic metrics of the monad require four copies; other field trace weights or irrational basis changes may evade the obstruction.

## 2. Actual passive twelve-mode exchange Hamiltonian and flat quaternion links

Apply the same rational isometry to both monad multiplication operators:

    H_t=F(A⊗I4)F^-1, H_s=F(B⊗I4)F^-1.

They are exact rational symmetric 12×12 matrices and commute. Their spectrum is that of the three actual residue evaluations with multiplicity four. The complete characteristic coefficient vector of H_t is P^4, verified without numerical diagonalization.

Take the illustrative supplied positive energy shift E=416+t (not a fit to particle data). Its positivity follows by an exact LDL of T(416I+A), and its 12-mode Hamiltonian H_E=416I+H_t has frequencies/one-particle energies

    0.594233089432976, 416.308184460274, 416.387356780826,

each fourfold. It can be realized as a number-conserving quadratic exchange H=Σ_i H_ii a_i†a_i+Σ_{i<j}H_ij(a_i†a_j+a_j†a_i) with dimensionless coefficients supplied by the monad and trace orthogonalization. It has 32 nonzero pair couplings and onsite terms; all pair couplings are between distinct four-site blocks, none within a block offdiagonally. If the modes are placed on K12 vertices grouped into the three cosets of V4 in A4, each block has four sites and all required edges are already available. This mode assignment is a model choice, not an identification of vertices with physical fermion masses. Finite one-particle evolution was run at four dwell times; exact Hermiticity guarantees norm conservation, and tests show numerical normalization residuals within 1e−12.

This quaternionic exchange representation has a potential pitfall. In the trace-diagonalized family basis C=L^T A (L^T)^-1, each hopping block is C_ij Q_i Q_j^-1. The normalized orthogonal factors are therefore O_i O_j^-1 with O_i=Q_i/sqrt(d_i): their product around every three-family loop telescopes to identity. The verifier checks the exact unnormalized quaternion product identity (positive normalizations cancel along the loop). These can be noncommuting matrices on a particular link representation, yet the connection is flat. The rational real Hamiltonian also has complex-conjugation symmetry. It does not spontaneously produce CP violation. Nontrivial gauge curvature needs extra independently dynamical transport, rather than treating a quaternion factorization of a scalar trace metric as physical flux.

The 12-mode one-particle carrier here is deliberately distinct from the following 12-real-dimensional phase-space oscillator comparator.

## 3. Positive six-oscillator dynamics on the actual twisted polarization, and no exact protected finite step

Use the Galois-twisted rational polarized module of the preceding packet, K²⊕K². In the actual rational internal-involution eigenbases, the ± alternating coefficients are κ+=1/2 and κ−=−1/3; the minus block is multiplied by Δ under sign-twisted descent. Thus

    Ω=diag(c+ J2⊗T,c− J2⊗T), c+=2κ+, c−=2Δκ−.

Choose a compatible rational complex structure J=diag(−sign(c+)J2⊗I3,−sign(c−)J2⊗I3), so ΩJ is positive definite. For the same E=416+t, let M_E multiply by E on every K factor. The stiffness K_H=ΩJ M_E is symmetric positive definite (exact LDL). Define the Hamiltonian vector field D=−Ω^-1 K_H (sign convention). It obeys

    D^T Ω+Ω D=0,
    D^T K_H+K_H D=0,
    char_D(λ)=det(λ² I3+(416I+A)²)^2.

All verified exactly rational. This gives six stable normal oscillators with the three actual arithmetic frequencies above, each twice. The unit of time, energy shift, trace metric and positive compatible complex structure are supplied comparator choices; these are not observed masses, and equality of the rational spectrum with the residue evaluations is the exact result.

A strong obstruction then follows for any full-rank displacement lattice, including any GKP lattice one tries to place in this phase space. The three positive frequencies are conjugates of a shifted irreducible cubic element, with Galois group S3. Their distinct pairwise ratios cannot be rational: applying the Galois transposition to a hypothetical E_i=r E_j, r∈Q, gives r²=1, and positive distinct values contradict it.

If a nonzero-time real Hamiltonian update exp(Dt) preserved a full-rank lattice, it would be conjugate to an integer unimodular matrix. Its eigenvalues are exp(±i E_i t); all lie on the unit circle. Every algebraic conjugate of each eigenvalue also occurs in its integer characteristic polynomial and has modulus one. Kronecker's theorem (elementary proof via finitely many integer polynomials of bounded roots for successive powers) forces every eigenvalue to be a root of unity. Thus all E_i t/(2π) would be rational, requiring rational frequency ratios. Impossible for t≠0.

Consequently the supplied physical frequency splitting **cannot be an exact single lattice-preserving finite exchange step at any nonzero time**, not even on an alternative full-rank lattice. The Galois-twisted model has a stable oscillator Hamiltonian but cannot implement exact passive logical gates of an ideal displacement code by just waiting for its natural oscillator evolution. Approximate returns remain possible; scanning complete slow-mode turns through 10^2,10^4,10^6 yields best maximum phase mismatches .0643, .00489, .000251 cycles, respectively. This is illustrative finite search, not a Diophantine bound. Active correction, driven piecewise exchange or approximate finite-energy coding might bypass the exact natural-evolution obstruction. A rational Galois permutation also does not commute with a nondegenerate Hermitian spectrum, and a real Hermitian adiabatic loop with isolated eigenvalues cannot arbitrarily permute their energy ordering. The arithmetic twist alone is not a physical mass-exchange trajectory.

## 4. A new native protected [[6,2,2]] code and faithful non-Abelian family gates from the actual genus-six glue

Return to the *native* integral transfer lattice S before twisting. Its intersection form is 2 diag(Ω0)^3 with Ω0 integral symplectic. In the recorded integral Bell-plane basis of the preceding packet it gives the standard product of six ideal GKP qubit lattices (dimension 2^6). Its ambient principal overlattice corresponds to three Bell stabilizer pairs, one on each family edge:

    physical edge pairs (0,3), (2,5), (4,1).

Here each physical qubit is one ideal GKP logical qubit, two per genus-two sector. This is separate from the preceding 66 physical edge-qubit surface code and the composite discriminant register. The preceding integral matrices R,U are conjugated into this actual Bell-plane basis. They are precisely passive permutations of the six canonical oscillator modes:

    R=(2,3,4,5,0,1),
    U=(1,0,5,4,3,2).

These are implemented as Gaussian mode permutations at gate endpoints, up to the conventional phase-cleanup of the ideal GKP logical frame. Rather than impose every Bell stabilizer (unique state), retain three X-edge checks and one product of all three Z-edge checks:

    X_a X_b per Bell edge,
    Z_0 Z_1 Z_2 Z_3 Z_4 Z_5.

The four independent commuting stabilizers encode two logical qubits on six. The code has distance exactly two: every one of the 18 nonidentity single-qubit Pauli errors is detected, while a single Bell-edge Z operator has weight two and is logical. Therefore it corrects any located single-qubit erasure, not arbitrary unflagged single error. Its supplied commuting-projector/Pauli parent has fourfold ground dimension and gap 2J for equal stabilizer energy J.

Select Z_L0=Z_pair0, Z_L1=Z_pair1, with Z_pair2=Z_L0 Z_L1 on the code. Select X_L0 on one endpoint of edges0 and2, X_L1 on one endpoint of edges1 and2. The exact canonical logical commutators are verified. R cycles the three Bell pairs; U reverses their labels and exchanges endpoints. Endpoint swap on logical X representatives changes them only by X-edge stabilizers. On logical Z coordinates R acts as order3 GL(2,F2) matrix and U as involution, verified by explicit physical Pauli conjugation. The four-dimensional logical Hilbert representation is a literal permutation of the three nonzero logical computational labels, fixing the zero label, and is noncommutative. It generates all six GL(2,2) operations, not the full Clifford group.

Enumeration of all 2825 subspaces of the six-dimensional Bell stabilizer space finds 25 invariant under both family gates. Among them the smallest logical dimension allowing single-Pauli detection and faithful S3 action is two qubits (three such choices); the specified code is one. All 4096 Pauli words were checked for its distance. No nontrivial subcode using only Bell-supported stabilizers can have distance above two: any omitted individual Bell Pauli is a weight-two commuting logical representative. This is an intrinsic limitation within the supplied subspace family, not a universal coding bound.

The resulting native geometry supplies non-Abelian *protected gate endpoints*. A passive Gaussian route implementing a mode permutation need not preserve the lattice/code at intermediate times; finite GKP energy, displacement propagation, gate imperfections and repeated active correction remain open. The code result is an exact stabilizer/ideal-erasure statement, not a complete hardware threshold.

## 5. Virtual exchange generates an actual controlled qutrit algebra, with exact singlet obstruction

Can the above protected register support more than the six discrete family permutations using a primitive ordinary exchange interaction? Work in the finite six-logical-qubit comparator, with commuting parent

    H0=−J Σ_(Bell edge) X_a X_b − J Z_all.

Supply independently controllable two-qubit SWAP Hamiltonian terms V_i on all 15 pairs. (A continuous Hamiltonian equal to logical SWAP is a supplied interaction; ordinary Gaussian beamsplitter evolution is not asserted to equal its fractional logical action for finite-energy GKP.) This comparator connects the ideal native code to an ordinary controllable quantum-spin exchange problem.

Let P project onto the four-dimensional code. A SWAP within a Bell edge projects to identity. Across Bell edges the first-order part P V_i P has only identity and logical X-type terms; all first-order traceless matrices span a commuting three-dimensional Lie algebra. The discarded Y/Z error terms violate exactly two Bell X checks while preserving the global Z check, so every off-code component Q V_i P has energy exactly E0+4J. This is verified directly on the full 64-dimensional parent matrix for every pair. Hence the second-order effective Hamiltonian, for small supplied exchange strengths, is exactly

    H_eff = E0 P + P V P − P V Q V P/(4J) + O(||V||³/J²),

with Q=1−P. Compute all 120 unordered exchange-pair quadratic coefficients by exact rational projection; 18 have nonzero traceless part. Virtual correction provides the missing noncommuting terms. The first-plus-second linear operator span has dimension6, and its Hermitian-commutator Lie closure has dimension9.

Why not su(4)? The exact code vector

    |s>=(|++++++>+|------>)/sqrt(2)
       = (1,1,1,1)/2 in the encoded computational basis

is the ground state of H0 and an eigenvector of every physical permutation SWAP with eigenvalue +1. Every supplied exchange Hamiltonian and the parent preserve it, including all virtual corrections and all finite pulse compositions. Thus no exchange control of this kind can couple |s> into the other three code dimensions. Exact all-orders obstruction. Every computed first/second traceless operator preserves that singlet, and dimension9 saturates the entire allowed traceless block u(1)⊕u(3) with total trace zero: full su(3) control of the protected orthogonal triplet together with relative phase. The triplet is an actual three-level encoded quantum carrier generated by virtual excursions of ordinary exchange, rather than an independently assigned family qutrit. It is a control-algebra result on a supplied code, not an identification with QCD or observed matter. Nor does it establish exact universal control of the full six-qubit system without leakage.

An explicit first/second-order commutator yields the oriented Hermitian logical operator

    [[0,-i/4,i/4,0],[i/4,0,0,-i/4],[-i/4,0,0,i/4],[0,i/4,-i/4,0]],

rank two. It can be generated by time-ordered controlled effective exchanges, flips sign when their order is reversed, and has no independently introduced imaginary static exchange. The singlet remains annihilated. This gives a concrete oriented information-operation mechanism, but time ordering is supplied and reflection-symmetric equilibrium still does not select an absolute sign. Individual second-order cross coefficients are obtained by polarization of the quadratic form via sum/difference control settings; accessing their control Lie algebra assumes independent effective controls in the perturbative regime, rather than claiming arbitrary independently adjustable bare second-order couplings.

A finite ED check uses five simultaneously supplied physical exchanges and compares the exact four lowest full-system energies to the second-order effective spectrum. As ε decreases .08,.04,.02,.01, maximum errors are 2.04e−5,2.56e−6,3.20e−7,4.01e−8, and maximal low-state leakage 3.82e−4,9.68e−5,2.44e−5,6.11e−6. This checks the expected cubic spectral and quadratic amplitude-weight corrections. No uniform large-array bound, noisy correction gadget, arbitrary local fault stability or physical particle interpretation is claimed.

## Replay and limits

Run `OPENBLAS_NUM_THREADS=1 python geometry.py` (Python, NumPy, SciPy, SymPy). The exact inputs are the prior integral triplication/monad certificates; the verifier builds rational trace forms, four-square isometry, all actual exchange matrices and protected code calculations, and records the complete control certificates in results.json. The algebraic quadratic identities, Pauli commutation, subcode census and perturbation coefficients are exact; only finite-time oscillator/one-particle and finite ED checks are numerical. The two constructed Hamiltonian comparators have supplied positivity/energy normalization; the encoded SWAP dynamic model does not derive microscopic GKP stabilizer preparation. These results provide concrete arithmetic, protected exchange and dynamical constraints on the TOE hypothesis, not a derived continuum spacetime, empirical particle-mass prediction or validated TOE.
