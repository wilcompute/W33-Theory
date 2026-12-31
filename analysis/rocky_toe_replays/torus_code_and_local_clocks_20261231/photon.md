# Loss-transparent composite matter and reciprocal compact gauge scattering

This packet connects two previous Life v0.128 results: the affine three-fermion, four-logical-direction E8 Cartan memory and the shortest-path Wilson Gram formula for matter transport in a compact field. The latest parallel pass 13164 (645fbf9) investigates a common static Wilson sampling weight for the full S(U(3)×U(2)) group, and reports that adding matter to its sampling problem does not lift the estimated electromagnetic-strength ceiling. Here the different question is coherent Hamiltonian evolution with explicit electric fields and a charged loss channel; no claim concerning the value of the fine-structure constant is made. Background: [Kogut and Susskind's Hamiltonian lattice gauge theory](https://doi.org/10.1103/PhysRevD.11.395), [Gruson and Sam's Vinberg E8 model](https://arxiv.org/abs/1301.5276), [Vy, Wang and Jacobs, error-transparent evolution](https://arxiv.org/abs/1210.8007), and [Raychowdhury and Stryker, quantum error correction with gauge symmetries](https://arxiv.org/abs/2112.05186). The last paper addresses a different setting involving redundant gauge constraints and explicit fault-tolerant procedures. A repository commit search for "loss charge" retrieved earlier SM-code and qutrit-caging work, not this particular construction; this limited search is not a novelty proof.

## 1. Exact joint Hamiltonian intertwining

Place nine fermionic orbitals at each site of a finite connected graph. Work in the invariant subspace in which **exactly one site** contains the N=3 particle cluster. A basis for its occupied site x is the determinant basis of Λ³ C⁹. Let C be the prior affine parallel-line encoding, of dimensions 84×4, satisfying

    C† a_i† a_j C = δ_ij I_4/3.
    D = (√3 a_0 C, ..., √3 a_8 C)

where D is a 36×36 unitary. Thus an internal one-fermion loss is recoverable exactly, even when the internal logical state is entangled with another system.

The actual intersite N-fermion transfer is

    T_yx^(N) = Σ_(I, |I|=N) c†_(y,i1)... c†_(y,iN)
                              c_(x,iN)... c_(x,i1).

On the specified one-cluster sector this maps all determinants I at x to the *same* determinant I at y with unit amplitude and no fermion-dependent sign. For each N=2,3 the verifier checks all determinant transfers in six oriented pairs of sites, 720 CAR sign tests. The term is an engineered N-body composite hopping operator, not a derived effective transition from a one-body kinetic term. It does not require a nonlocal operator across more than the two endpoints of a graph link; body order and spatial range are distinct.

For a charge-Q cluster, minimally couple the transfer to U_e^Q on the corresponding oriented compact U(1) link. This raises its integer electric flux by Q; its reversed transfer lowers flux by Q. Use a static opposite source at site 0, so physical electric configurations at x satisfy G E=Q(e_0−e_x), the chosen incidence sign convention. Define H_mot^(Q) to include the electric energy, plaquette magnetic shifts and these coherent transfers. For arbitrary site-dependent Hermitian logical h_x, use the previously derived transparent control

    H2(h_x) = D (I_9 ⊗ h_x) D†
    H3(h_x) = (Σ_a a_a† H2(h_x) a_a)/3.

Both H3 C=C h_x and H2 a_a C=a_a C h_x hold exactly. We can therefore implement an interacting internal potential at each site, not just transport of inert internal labels. Define J3=I_mot⊗C and J2,a=I_mot⊗√3 a_a C. Provided the two sectors have identical effective total charge Q, the encoded joint Hamiltonian is

    Hg = H_mot^(Q) ⊗ I4 + Σ_x |x><x| ⊗ I_field ⊗ h_x
    H_N J_N = J_N Hg.

Here J_N denotes J3 or any of the nine maps J2,a. Each is an isometry and the latter have orthogonal ranges. At all times this intertwines the joint dynamics of the complete position/field/logical system, so arbitrary logical entanglement or coherent superpositions of loss orbitals are not restricted by the proof. Optional positive three-body code parent from the preceding work commutes on the code and is zero there; it is not needed for this exact invariant-subspace simulation.

The key physical qualification is the common Q assumption. When the mobile carrier is made of three unit-charge fermions, losing one decreases its charge from Q=3 to Q=2. The internal 3-to-2 transparency multiplier does not restore the electric source or its transport field. The following exact obstruction and repair address this distinction.

## 2. Charge loss changes the Wilson operator, not just a logical syndrome

For two alternative routes P,Q' between the same endpoints, the short-time cross term in target probability measures their closed loop holonomy to the power Q, W^(Q). If the carrier loses one unit of charge, it measures W^(Q−1). This is not removable by changing only an internal control operator. Indeed on the untruncated compact U(1) loop angle θ,

    || W^Q - W^(Q−1) || = esssup_θ |e^{iQθ}−e^{i(Q−1)θ}| = 2.

A balanced two-arm interferometer with fixed holonomy θ=π illustrates the sharp distinction: the normalized output intensity is [1+cos(Qθ)]/2. At Q=3 it is zero; at Q=2 it is one. These are ordinary charge-sensitive Wilson interference effects, not new physical constants, and a sharply fixed continuous angle is an idealized limiting state (arbitrarily narrow normalizable neighborhoods suffice for the norm test).

There is also an independent Gauss-law obstruction. The annihilation a_(x,i) without a charge record changes the matter charge at x while leaving G E unchanged. On a closed graph a compensating charge, or a Gauss-respecting Wilson dressing transporting that charge to a reservoir, must be included. Logical error correction alone cannot change this constraint.

In the constrained occupation model one explicit repair is to introduce a **co-moving** unit-charge record b_x†, distinct from the nine fermion orbitals. Replace the loss jump by

    L_i = Σ_x b_x† a_(x,i).

The loss is taken from the logical carrier but its charge has not left the joint system. The q=2 mobile sector consists of the two surviving fermions together with one such record. Transfer the record with this sector's two-fermion hop, using the same U_e³ as before: this is again exactly a charged three-object composite transfer. In the no-loss sector the record is vacuum. Both sectors then satisfy the same Gauss constraint, and their gauge dynamics and effective h_x coincide.

The loss event must not record the location x in an *additional* uncontrolled environment. Under the spatially coherent jump L_i, the internal information syndrome can be read at final recovery without revealing where the moving cluster went. Consequently

    e^(−iH2(T−τ)) L_i e^(−iH3 τ) J3
       = L_i J3 e^(−iHg T)

for every unknown loss time τ and every orbital i (up to the normalization 1/√3), with the record implicitly included in H2,J2. This is exact transparency of logical state, position, and gauge field jointly. It is compatible with position-dependent noncommuting logical gates, flux dynamics, and charge–field correlations.

If the environment instead resolves the loss location, the KL product on the joint encoded space is (1/3)|x><x|⊗I_field⊗I4, rather than a scalar multiple of identity. Exact correction of arbitrary position wavefunctions is then impossible under this same encoding. An unobserved position-resolving jump dephases spatial sectors. For a pure pre-loss state with probabilities p_x, the fidelity of that dephased mixture to the ideal joint pure state is Σ_x p_x². Subsequent common loss-transparent evolution preserves this fidelity. This is distinct from protecting the internal logical four-state information. A physically escaping charged particle or a local emitted photon carrying which-site information is NOT repaired by the prescribed flag construction.

## 3. Actual compact ladder and noncommuting internal scattering

Use a genuine 3×2 spatial ladder (6 vertices, 7 links, cycle rank 2), fixed source at (0,0), mobile cluster initially at the source. There are three shortest routes to (2,1), each of length three. In a spanning-tree charge-sector parametrization,

    E = Q p_x + B n,   n ∈ Z²,

where B is the fundamental-cycle matrix and p_x is the integer tree path. Electric energy is e||E||²/2, e=.2, magnetic energy −K Σ_p(W_p+W_p†)/2, hopping h=.7. The program explicitly verifies Gauss on all retained basis states. Open cutoffs n_i∈[−M,M] drop shifts at boundaries, not periodic wrap; the proofs above concern the untruncated compact rotor and remain algebraically valid for the common projected Hamiltonians. Numerical cutoff convergence is separately checked. On-site h_x are noncommuting Pauli-like matrices, chosen independently of the gauge field, ensuring joint logical-position scattering.

For the three routes, two of the unordered pairs close a four-edge loop and one pair closes a six-edge loop. The leading probability coefficient multiplying (h t)^6 is

    (3+4 mean Re⟨W_4^Q⟩+2 Re⟨W_6^Q⟩)/36.

At K=0 both charge sectors have 1/12, because the strings are orthogonal in the electric vacuum. At finite compact magnetic coupling the charge sectors differ: higher Wilson harmonics matter. The directly computed three-path Gram matrix, closed-shift expectation, full short-time dynamics, conditional field state, and longer-time transport are all retained. Direct/path discrepancy at finite cutoff is included in the JSON.

At K=4, M=15:

| Observable | Q=2 | Q=3 |
|---|---:|---:|
| Leading three-path coefficient | .177335031936 | .131146042565 |
| Actual t=.025 scaled probability | .177296820296 | .131106542356 |
| Short-time conditional joint-state fidelity | .999913081 | .999645329 |
| Target probability at t=2 | .335332503915 | .209694665176 |
| Target-conditional electric energy at t=2 | 1.352234347 | 2.061997679 |
| Reduced logical-state purity at t=2 | .922719634 | .923945606 |

M=11 to M=15 changes the displayed transport coefficients and probabilities by less than 4e−15; M=7 exhibits explicit cutoff variation. The neutral Wilson ground expectation .888985222 becomes .875792076 and .871337032 on the two plaquettes conditioned on the arriving Q=3 carrier at t=2. At K=1 the maximum absolute conditional Wilson shift is .220004837. This is reciprocal quantum field backaction conditional on actual carrier motion, not a background flux assumption. The reduced logical purity below one also certifies entanglement across the internal-vs-position/field bipartition, rather than a single internal rotation independent of motion.

For the loss test, the program uses actual sparse matrices on the full specified occupied-site determinant spaces, not only the 4-dimensional logical transport model. M=5, K=1 gives dimensions 60,984 before loss and 26,136 after loss with the charged record. At three loss times and all nine orbital labels, 27 physical replays recover the same desired complete coupled wavefunction to maximum absolute amplitude residual 7.15e−16 (no-loss comparator 6.77e−16), with worst decoded fidelity 0.9999999999999998. By contrast, a loss at the source with charge record left parked there permits a bare Q=2 cluster; the overlap with the intended Q=3 solution **in their common cycle-coordinate convention** is .928218346 (not an overlap between physical charge superselection sectors). For a position-resolving loss at t=.8 the ideal pure-state fidelity after dephasing is .370978958, even with internal syndrome perfectly corrected.

## Conclusion and verification boundary

There is now an explicit bridge from protected exceptional information to charged composite propagation, coherent Wilson visibility, reciprocal compact-field backaction, and interacting motion-dependent logical dynamics. The proof also shows why internal loss transparency is insufficient: **charge transport and coherent spatial information must both survive**. The supplied co-moving charge flag repairs the specified coherent loss but retains charge, so it does not evade charge conservation. The local environment no-go identifies a concrete failure of using a stationary loss record as a universal repair.

We have not derived the composite transfer from microscopic primitive single-fermion hops, dynamic binding, a loss-record mechanism from native geometry, two-carrier scattering, SU(3) dynamics, chiral physical fermions, a three-dimensional fixed-coupling acoustic photon, or a physical TOE. The gauge charge, local scatterers, electric and magnetic Hamiltonian, constrained one-cluster subspace and loss model are all supplied. This is an exact algebraic extension and finite-volume numerical comparator, not an experimental particle model. Replay: `OPENBLAS_NUM_THREADS=1 python photon.py`.
