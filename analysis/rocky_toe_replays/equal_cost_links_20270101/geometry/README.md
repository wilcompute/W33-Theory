# Protected intercluster propagation: one virtual exchange law gives hopping, color exchange and a noncommuting-loop interference witness

Use the actual six-mode Bell-triangle [[6,2,2]] register extracted from the genus-six polarized gluing in the previous `geometry` packet. Previous work gave a protected SU3 control algebra on the triplet orthogonal to the permutation-invariant singlet. Here we connect two such registers through physical qubit exchanges, calculate every minimal cross-interface geometry, obtain propagating interacting excitations under a supplied synchronized local control, and test their sensitivity to noncommuting transport. These are explicit finite quantum-dynamics constructions, not a claim that this is already physical QCD or a relativistic continuum.

Context: [Bravyi–DiVincenzo–Loss, Schrieffer–Wolff transformation for quantum many-body systems](https://arxiv.org/abs/1105.0675) for effective low-energy expansions; [Valiente–Petrosyan, Scattering resonances and two-particle bound states of the extended Hubbard model](https://arxiv.org/abs/0903.4574) for the nearest-neighbor bound-state mechanism. The new contribution is the interface-dependent coefficients from the actual protected register and their coherent connection to internal color transport.

## 1. Native parent and a singlet/triplet excitation gap

One block has six ideal encoded qubits, Bell edges (0,3),(2,5),(4,1). The parent is

    H0=−J( X0 X3+X2 X5+X4 X1+Z0 Z1 Z2 Z3 Z4 Z5 ).

Its four-dimensional code has distance two. In the Bell-pair parity computational basis the invariant singlet |s> is the uniform four-component vector. Define the three orthogonal triplet states |ti>=Z_pair_i |s>. In this basis the logical Z_pair_i operator O_i exchanges s with ti and exchanges the other two triplet directions. All are exact, not approximate orthogonal states.

As a local excitation splitting, uniform physical SWAP exchange has exact first-order projection

    P (Σ_{a<b} SWAP_ab) P = diag(15,7,7,7)

in the singlet/triplet basis. Thus negative intra-block exchange −h Σ SWAP selects the singlet with leading triplet gap 8h. The singlet is exactly invariant under every physical permutation. The three triplets can split at higher order unless controlled/averaged; the code parent and local SU3 controllability were established in the preceding packet, not derived from a new microscopic GKP interaction here. One may use a supplied local SU3 average to retain a common triplet energy Δ (the leading microscopic value is 8h). No physical fermion generation identification is implied.

## 2. Minimal reciprocal interface: virtual-error correction gives the first nontrivial interaction

Join two blocks A,B by a physical SWAP between site a in A and b in B. In the finite six-qubit comparator,

    SWAP_ab=(I+X_a X_b+Y_a Y_b+Z_a Z_b)/2.

On a code block every single Pauli projects to zero, so the first-order cross-block interaction is only I/2. Off the joint code, the X_a X_b term violates the global Z-parity check in both blocks, energy cost 4J. The Z_a Z_b term violates one Bell-X check in each block, also 4J. The Y_a Y_b term violates both checks in each block, cost 8J. These are exact energy denominators of the supplied parent. Different Pauli types have distinct syndrome signatures.

For two distinct cross links l=(a,b) and m=(c,d), equal primitive coupling ε, define the exact local projections P_q(a,c)=P q_a q_c P for q=X,Y,Z. X returns to the code on every site pair; Z/Y return only when both endpoints lie on a single Bell edge (including repeated sites). Therefore the mixed second-order interaction is precisely

    H_lm^(2) = −ε²/(8J) [P_X(a,c)⊗P_X(b,d)+P_Z(a,c)⊗P_Z(b,d)]
               −ε²/(16J) P_Y(a,c)⊗P_Y(b,d).

Each isolated physical cross link contributes the scalar −5 ε²/(32J) at second order. The code computes all 108 local Pauli-product matrices and all 630 unordered pairs of distinct links from the 36 available A–B links, exactly in units of 1/(16J). Four representative interface pairs are independently verified by projecting full 4096-dimensional two-block matrices, resolving the denominators by the actual parent. All projection differences are exactly zero (integer/dyadic operations).

A specific minimal motif is special. Link both endpoints of the same Bell edge i in A to both endpoints of an edge j in B (either pairing); then the X cross contribution is scalar and the Z and Y cross contributions add. Up to the scalar:

    H_ij^(2) = −g O_i^A O_j^B, g = 3 ε²/(16J).

The factor 3/16 is the sum of distinct virtual excitation channels, 1/8+1/16. In the unaveraged model this interaction both hops and creates/annihilates pairs of triplet excitations. For i=j, matrix elements between |ti,s> and |s,ti> equal in magnitude those between |s,s> and |ti,ti>. Thus the raw exchange does **not** conserve a particle number; a dynamical selection or control is required.

Independent finite spectrum check: for the matched pair (0,0),(3,3), full 4096D sparse H0+εV has sixteen low-energy eigenvalues. To preserve exact degeneracies the calculation starts a block Krylov iteration from the ENTIRE 16-dimensional code, not a single vector (a single-vector Lanczos run omitted degenerate low states). At all three small couplings the block Krylov subspace closes with dimension40; the extracted 16 eigenvalues have residual ≤7.4e−14, and Weyl's perturbation bound certifies exactly sixteen eigenvalues in that low band because ||εV||≤2ε<1. Maximum second-order spectral errors and off-code weights are:
* ε=.16: 0.001025724, 0.004044527.
* ε=.08: 0.0001283444, 0.0009560078.
* ε=.04: 0.00001602843, 0.0002320070.

Spectral error decreases approximately cubically and leakage quadratically. This is the unaveraged microscopic two-register check, not a volume-uniform or fault-tolerance proof.

## 3. Geometric interface selection and a fixed hopping/color/density ratio

Use the previous supplied local protected SU3 control on the triplet, leaving s fixed. Synchronize identical controls on both blocks and average the effective interaction under U=1_s⊕U3, U3∈SU3. This is an actual implementable finite group-average target (controlled pulse averaging), not an autonomous emergent local gauge constraint. The central cubic phase ωI3 eliminates couplings differing in excitation number by one or two. The SU3 tensor decomposition then leaves the two singlet-triplet triplets, a color-symmetric 6 and color-antisymmetric bar3.

For O_i⊗O_j, the single-triplet hopping block is |ti><tj| under common conjugation, whose average is δ_ij I3/3. The triplet-restriction C_i swaps the other two colors and annihilates ti, with Tr C_i=0, Tr(C_i C_j)=2δ_ij. The two-copy SU3 average is the unique aI+bSwap with these two traces, giving δ_ij(−I/12+Swap/4) on triplet⊗triplet. Thus matched i=j yields the exact effective invariant Hamiltonian (ignoring scalar)

    H_eff = −t Σ_α (|α,s><s,α|+h.c.)
            + (t/4) n_A n_B − (3t/4) Swap_TT,
    t = g/3 = ε²/(16J).

Here n projects onto the triplet and Swap_TT is zero outside double occupation of the two blocks. The density and color interaction are **not independently chosen constants**. Their strengths obey hopping : |color exchange| : density = 1 : 3/4 : 1/4. For different Bell edges i≠j the entire nonconstant averaged motif vanishes. This gives a concrete geometry-dependent permission rule for propagation. It is conditional on the chosen parent, virtual exchange approximation, and synchronized triplet control.

The full pair census has exactly six invariant signatures, with fields (E00,E0T,ET0,hop,E6,Ebar3) in units ε²/J, before adding isolated-link common scalars:

    6   : (−1/8,−1/8,−1/8,−1/16,−5/32,−1/16)
    48  : (−1/8,−1/8,−1/8,0,−1/8,−1/8)
    144 : (−1/8,−1/8,1/24,0,1/24,1/24)
    144 : (−1/8,1/24,−1/8,0,1/24,1/24)
    96  : (−1/8,1/24,1/24,0,−1/24,1/24)
    192 : (−1/8,1/24,1/24,0,0,−1/24).

Only SIX of all 630 two-link motifs permit hopping after the synchronized average: the two bijections on the endpoints of any of the three matched Bell edges. The twelve full Bell mismatches appear among the second scalar signature. Other interfaces can generate energy shifts or color interactions without propagation. This is not just graph degree or edge count; the actual protected Bell incidence determines permitted exchange.

A practical finite averaging certificate: explicitly generate all 216 projective single-qutrit Clifford matrices from shift, clock, Fourier and quadratic phase. Normalize each to determinant one and include its three central phase lifts, yielding 648 four-level (singlet fixed) common controls on the two blocks. Projective qutrit Clifford averaging is a unitary two-design on the triplet; the additional center enforces excitation-number sectors. Independently multiply all 648 conjugations for one example from **every** exact invariant signature, obtaining analytic-versus-finite-average residual 1.14e−15. For a serial toggled-cycle product with total duration δ the operator-norm difference from exp(−iδ H_avg) is 4.91e−6, 1.23e−6, 3.07e−7 at δ=.4,.2,.1 respectively, the expected quadratic scaling. This is an effective-register Trotter model with instantaneous controls. Actual pulse synthesis, hierarchy versus the virtual gap, finite-energy code leakage, and repeated correction remain open. It does not establish that averaging naturally happens without the supplied controller.

## 4. Propagating triplet and geometry-derived two-particle channels

On a graph of such matched interfaces every protected block carries either s or one triplet (hard-core occupation). With local common gap Δ and identity link frames, a periodic d-dimensional cubic comparator then has a one-particle threefold band

    E(k)=Δ−2t Σ_i cos(k_i).

This is a nonrelativistic tight-binding dispersion near its minimum, not the target relativistic Dirac or Klein–Gordon continuum. There is also an important scale distinction: if identical strength h=ε is used for local and inter-block SWAP, the local gap is O(ε) while hopping is O(ε²/J); the excitation is parametrically slow/heavy. Matching the low gap and bandwidth requires a microscopic cancellation or additional higher-order local mechanism, not interpreting their existence alone as relativistic matter.

When two triplets occupy adjacent blocks their color interaction gives two definite contact energies:
* symmetric 6: V6=t/4−3t/4=−t/2 (attractive).
* antisymmetric bar3: Vbar3=t/4+3t/4=t (repulsive).

For a one-dimensional hard-core two-particle model at total lattice momentum K, the relative half-line r≥1 has nearest-neighbor hopping c=2t cos(K/2) and contact V at r=1. Solving the decaying recurrence ψ(r)=z^(r−1) gives z=−c/V, energy E_rel=V+c²/V, and contact probability 1−c²/V². A normalizable isolated bound band exists precisely when |V|>|c|. Therefore the color-6 attraction binds only near ±π with |cos(K/2)|<1/4; the repulsive bar3 branch is above the continuum and bound when |cos(K/2)|<1/2. Neither has an isolated zero-total-momentum bound state in this specific model. At K=2.8, normalized by t, the exact symmetric bound energy is −.7311106373 (contact .5377787), and antisymmetric repulsive bound energy 1.1155553187 (contact .8844447). At K=π the contact probabilities are one. A finite 400-site relative chain independently checks all ten (K, color) cases, with analytic bound energies reproduced to roundoff and all contact probabilities as predicted. These are labeled hard-core excitation states, not a derivation of fermionic exchange statistics or particle masses.

## 5. Noncommuting transport and an explicit joint wave-particle witness

The protected local SU3 controls allow link-frame dressing. For any supplied G∈SU3 between two local triplet frames define H(G) by conjugating the matched averaged pair interaction by I⊗(1⊕G). Then hopping transports color by G, and Swap_TT becomes a twisted color swap. For independent local changes A,B∈SU3,

    ((1⊕A)⊗(1⊕B)) H(G) ((1⊕A)⊗(1⊕B))† = H(B G A†).

32 random independently sampled SU3 triples verify the full 16-dimensional covariance, including the two-particle interaction, to numerical precision. A changing link field is not supplied in this test; G is a controlled transport frame, not yet an autonomous quantum gauge degree of freedom.

Use a square cluster graph with vertices 0,1,2,3. Two shortest paths 0→1→3 and 0→2→3 each have two edges. Supply the same primitive strengths, link matrices A=diag(1,ω,ω²), B=cyclic qutrit shift with AB=ωBA. The respective path transports are BA and AB. Their relative holonomy is ω^-1 I (a central Z3 commutator), obtained from the noncommuting local controls rather than assigning a separate scalar flux. The leading arrival amplitude at opposite corner, for any initial color, is proportional to (BA+AB)/2. In the commuting comparison choose B'=A (same link eigenvalues and unit norms), so path amplitude is A². Hence the leading s^4 arrival probability coefficient in dimensionless time s is respectively 1/4 and 1, ratio **1/4**, despite equal geometrical path counts, hopping strengths, and each link's spectrum. This is a direct interference witness of noncommuting ordered operations, in the actual protected excitation model.

Full 12-dimensional one-particle propagation on this square also has exact Wilson-line spectrum E_(m,a)=−2t cos[(2πm+φ_a)/4], where exp(iφ_a) are the holonomy eigenvalues. With commuting links levels −2,0,0,2 (each color tripled), with noncommuting central phase levels −sqrt3,−1,1,sqrt3 (each tripled). The finite matrix eigenvalues verify this, and six finite-time transition probabilities approach the predicted 1/4 short-time ratio. This supplies a testable wave-versus-path-content contrast within ordinary quantum mechanics; it is not a new optical/QED deviation. No confinement, dynamical Gauss law, emergent Maxwell field or intrinsic non-Abelian gauge dynamics follows without quantizing and reciprocally coupling link frames.

## Replay and limits

Run `OPENBLAS_NUM_THREADS=1 python geometry.py` (Python, NumPy, SciPy, SymPy). Standalone: the only prior premises are the published six-qubit Bell-triangle code and its supplied local triplet control, reproduced directly as explicit code vectors here. results.json freezes exact coefficient signatures, finite twirl and pulse diagnostics, full two-block projections/spectra, relative bound bands and noncommuting square transport. No simulation at unbounded volume, full interacting relativistic chiral fermion theory, fault-tolerance threshold, measured empirical mass or complete TOE is claimed. The central advance is a geometry-conditional virtual exchange law deriving hopping/color interaction ratios together and a concrete falsifier for treating coherent path count as an adequate description of transport.
