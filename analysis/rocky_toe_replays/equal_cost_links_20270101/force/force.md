# Neutral and gauge-active native error excitations, reciprocal finite gauge dynamics and screening mass

This extends the actual repaired S11 syndrome parent in the preceding Life 0.189 transparent-force packet (commit 4aee7b969d81db7b6f3f75674262a5cecc2b4535), where positive local seven-ray projector repair retained a 27-dimensional invariant code and gave both single-transposition syndrome components common energy 2. The preceding all-order single-domain theorem identifies the accessible cyclic syndrome space with End(V), dim V=132, tensor protected logical information: a single-replica operator E acts by left multiplication on the Hilbert-Schmidt syndrome factor; common diagonal ray permutation acts by conjugation; neither reads the logical payload. We use this structure to build actual neutral and gauge-active excitation operators from the same native exchanges. The gauge network follows the established Hamiltonian [Kogut–Susskind lattice gauge construction](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.11.395), here implemented with the finite native tetrahedral permutation group, not a claim of continuous Standard Model gauge dynamics.

## 1. A neutral singlet and gauge-active triplet with exactly equal native onsite energy

Let g_ij be a single-replica spin transposition on eleven ray labels. Define the eleven vertex-star sums
    S_i = sum_(j≠i) g_ij.

On the 132-dimensional V=(6,5) irrep, normalized transposition trace is 4/11, hence Tr(S_i)/132=40/11. Center each star by this scalar. The centered operators sum to zero because the full transposition class sum is 20 I. They transform under conjugation by the standard 10D representation of S11. Their exact Hilbert-Schmidt Gram is

    Tr(S_i_center S_j_center)/132 = (21/22)(delta_ij-1/11).

For example the exact diagonal Gram follows from 10 equal transposition pairs and 90 distinct pairs sharing the center, whose product is a 3-cycle; the character of V is computed as the fixed weight-five minus weight-four bitstring coefficient. Global permutation covariance and zero star sum fix the offdiagonal. This proves an actual standard syndrome representation within the accessible single-domain error algebra.

Choose four ray labels as the tetrahedral frame. Their difference space is 3D, with orthonormal coefficient columns
    (1,1,-1,-1)/2,
    (1,-1,1,-1)/2,
    (1,-1,-1,1)/2.
Apply those coefficients to centered physical stars and divide by sqrt(21/22). The resulting three Hermitian operators E_i are Hilbert-Schmidt orthonormal. Their syndrome states |E_i> form a gauge-active triplet under S4 permuting the four selected ray labels. The normalized difference of the selected four versus remaining seven rays, with coefficients (7,7,7,7,-4,-4,-4,-4,-4,-4,-4), defines a fourth orthogonal syndrome E_N invariant under S4 and its complement S7. This is the neutral mode.

Under the actual previously repaired native seven-ray positive parent, these four syndrome modes are all in the standard 10D global irrep, hence all have onsite energy exactly 2. No distinct onsite mass scale is inserted. Global frame selection (which four ray labels) is a supplied reference. Other degenerate syndrome modes have not disappeared; the network below explicitly selects the neutral and triplet subspace.

The verifier constructs the actual 132D spin irrep as the weight-five kernel of the eleven-spin raising map (462→330), represents all 55 transpositions by their actual weight-bitstring permutations, and independently reconstructs the star modes. Their four-mode Gram residual is 8.88e-16 and the actual tetrahedral conjugation residual is 2.32e-14.

The tetrahedral representation matrices O(p) are exact signed permutation matrices in the chosen coefficient basis, with 576 exact multiplication identities. Transpositions act as real reflections; each traceless reflection Hamiltonian is a rank-one root projector plus a scalar. The six such reflection controls generate `su(3)`: exact Lie-rank calculation modulo257 and509 gives dimension8. Thus continuous 3D control is accessible by supplied independently controlled common diagonal tetrahedral exchanges. The actual lattice gauge model below uses the finite S4 symmetry, whose real self-dual standard representation is **not** the complex chiral color fundamental of physical SU(3). Gauge-active here precisely means transformation nontrivially under a local finite gauge group.

## 2. Logical-syndrome transparency and exact projected excitation hopping

Within one correctable replica's complete operator algebra, use normalized Hilbert-Schmidt vector I as syndrome vacuum, |E_i> and |E_N> as the excited modes. The vacuum projector is the actual common group twirl,

    P_vac = (1/|S11|) sum_p Ad_V(p),

a projection onto scalar operators by Schur's lemma. Physically it is represented by the average of common diagonal ray permutations; equivalently the kernel projection of the native transposition penalty H2. For a normalized Hermitian syndrome operator E_i, define
    b_i† = L_(E_i) P_vac = |E_i><I|,
    b_i = P_vac L_(E_i) = |I><E_i|.

Here L denotes left multiplication, realized by the indicated sum of physical single-replica star exchanges. The analogous neutral creation/annihilation has E_N. These are exact identities on the accessible subsystem, not postulated matrix elements. P_vac acts on syndrome only, as do the common diagonal permutation and one-replica left multiplication. Their products, sums, and intercell couplings therefore act as identity on each encoded logical27. Arbitrary unknown payloads and data entanglement remain intact in this exact coherent subspace. The projected transition does not populate any other syndrome mode.

This also identifies a sharp implementation boundary. Every Hamiltonian acting exclusively on the designated correctable replica at each of several cells acts as left multiplication L_F on their tensor operator algebra. If such a Hamiltonian preserves the all-vacuum identity vector (as required for exact excitation-number conservation), then L_F(I)=F must be a scalar identity, making the syndrome operation trivial. Likewise a nonzero rank-one vacuum→mode transition cannot be a pure left multiplication on one cell (whose nonzero rank is a multiple of132). Therefore **raw left-only locally correctable drives cannot yield an exact nontrivial vacuum-preserving hopping Hamiltonian**. Common diagonal conjugations/right operations, spectral projections, or perturbative/rotating-wave selection are essential. The exact b operators above use the supplied vacuum projection and may have all-ray support; a few-spin microscopic synthesis and leakage analysis remain open.

Choose link register basis |u> with u in S4 and local gauge action at vertex x by h_x∈S4. A triplet transforms O(h_x); neutral is invariant; oriented link u_xy transforms h_x u_xy h_y^-1. The covariant number-conserving hopping is
    H_hop=-t Σ_(xy) Σ_(ij) b_x,i† O(u_xy)_(ij) b_y,j + h.c.
For neutral replace O by1. This is an exchange of protected *syndrome excitations*, not a transfer of the logical payload. The vacuum and triplet no-hop subspaces are preserved exactly in this projected model, and the repaired equal onsite energy 2 supplies identical bare excitation cost. All factors act within the previous one-replica syndrome factor at each cell, so joint gauge-matter evolution is logically transparent at all orders even when the excitation is measured or the gauge field fluctuates. The static gauge links and selected covariant hopping are supplied architectural choices.

## 3. Same quantum gauge network, different response

On each edge introduce electric energy
    H_E(edge)= epsilon [I-(1/6) sum_(tau a transposition in S4) L_tau].
The left-transposition class convolution is Hermitian, positive, and commutes with endpoint gauge action on both sides. The magnetic plaquette term is K times the projector onto nonidentity loop holonomy (a class function, hence gauge invariant). Matter hopping and electric dynamics are reciprocal: hopping changes the energy/phase of configurations with different quantum link values; link transitions transform the charged matter state through their shared Gauss constraint. Neither depends on an external prescribed gauge field.

An open tree with a mobile triplet and a static conjugate triplet source (separate protected cell, even if located at the same spatial vertex) gives an exact electric string energy. After gauge fixing, links between source and mobile carry the nontrivial standard S4 electric representation. Its transposition class-character ratio is 1/3, so each separating edge costs exactly 2 epsilon/3. Unseparated links are trivial and cost zero. Neutral hopping needs no source and has no string cost. This is an exact finite electric force mechanism under the supplied Hamiltonian, not a derivation of Coulomb electrodynamics or a thermodynamic confinement transition.

### Triangle with mobile triplet and compensating static source

On the actual three-edge triangle, gauge fix the first two tree links to identity, leaving loop h∈S4. A residual global gauge operation conjugates h and rotates the mobile and static triplet indices. The gauge-fixed ambient dimension is 3×24×3×3=648. Exact signed-orbit projection onto invariants gives dimension36. For neutral mobile without a source the corresponding physical dimension is15.

All THREE original electric link terms are constructed, not just the residual holonomy-link term. A left transposition on tree edge 01, followed by re-fixing the tree, left-shifts h and rotates any mobile at positions1,2; a shift on 12 rotates mobile only at2; a shift on edge20 acts on h without moving the mobile reference. The executable explicitly constructs these matrices and verifies they preserve the residual invariant basis, as do hopping and magnetic energy. Thus the reduced model is the gauge-fixed exact physical dynamics of the supplied finite link Hamiltonian.

At fixed holonomy h, the physical triplet+source matter fiber has dimension dim(V_trip⊗V_trip)^{Z_h}. The five S4 conjugacy classes (identity, transpositions, 3-cycles, double transpositions, 4-cycles) give respective dimensions 1,3,3,2,3 per position. The charged ring energies are Wilson-phase shifted values -2t cos((2 pi k+phi)/3), selecting color phases allowed by the static-source centralizer invariant. For example the 4-cycle flux sector has exact t=1 spectrum {-sqrt3,-sqrt3,-1,-1,0,0,sqrt3,sqrt3,2}; the neutral spectrum is {-2,1,1} in EVERY flux class because its link representation is trivial. Flux changes physically different charged excitations despite identical bare hopping amplitude.

Start the mobile at the source and flat gauge holonomy, color singlet. Exact 36D and 15D constrained matrix dynamics over five coupling settings and three times verify reciprocity. At t(time)=2, hopping=.8, epsilon=.7, K=.4:

- Charged mobile site probabilities (.51215522,.24392239,.24392239).
- Neutral (.59444399,.20277800,.20277800).
- Charged flux probabilities over the five conjugacy classes (.15216787,.20398813,.29639899,.02297441,.32447060).
- Neutral flux probabilities (.08596452,.17348293,.12277865,.02494972,.59282419).

The charged joint position/flux distribution has mutual information .07629870 nats (maximum .07802397 within tested configurations), while neutral has exact product factorization and zero mutual information to numerical precision. Varying charged hopping changes the flux distribution, whereas neutral flux evolution is independent of hopping. These are gauge-invariant reciprocal observables (position and holonomy conjugacy class), not a gauge-dependent entanglement diagnostic. Maximum full energy-conservation residual 4.71e-14, and the exact gauge-invariant subspace is preserved.

## 4. An isolated charge cannot be flat, but can screen itself with a quantum flux

A single unsourced standard triplet on a closed connected flat link configuration fails Gauss invariance: the global residual S4 representation has no singlet, so flat one-triplet physical dimension is zero. But S4 has trivial center and a real triplet; this does not imply an absolute unscreened-charge prohibition in a fluctuating gauge field.

Repeat the triangle projection without the static source. Each fixed-flux orbit contributes dim(V_trip)^{Z_h}. This is 0 for identity, 1 for a transposition, 1 for a 3-cycle, 0 for double transposition, 0 for 4-cycle. Thus only the transposition and 3-cycle holonomies can screen a single triplet. The exact physical constrained space has six states (three positions times two normalized flux classes). The flux itself supplies the compensating transformation.

On those centralizer-fixed color vectors O(h)=1, so the screened composite propagates with exactly the neutral ring hopping, even though its internal matter excitation carries nontrivial gauge transformation. Every original link's electric operator on this screened six-dimensional space is identical and factorized:
    E_edge = I_position tensor [[1,-1/3],[-1/3,1]]
up to an irrelevant relative flux basis sign.

Exact combinatorial proof of magnitude 1/3: each of six transpositions h has four left-transposition shifts sharing one moved vertex and producing a 3-cycle c, for 24 ordered paths. The normalized fixed color vector of h is (+,+,-,-)/2 on its moved pair versus complement. For c use the normalized (-3,1,1,1)/(2 sqrt3) with -3 at its fixed vertex. Their dot product is 1/sqrt3. The shift fixes that vertex, so the extra tree re-gauge color rotation leaves the overlap unchanged on every link. Divide 24 by the six shifts and normalized class sizes sqrt(6×8), and multiply by1/sqrt3: the result is1/3. All other flux outputs are projected out by Gauss invariance; transposition multiplication changes permutation parity, so there are no diagonal shift terms. The verifier checks all24 overlaps and the complete reduced electric-block and hopping identities.

The two electric eigenvalues per link are 2/3 and4/3, and since their matrices are identical the total electric ground penalty is exactly 2 epsilon. Both allowed flux classes have nonidentity holonomy, so their magnetic cost is exactly K. The screened composite energy is therefore
    E_screened = 2 - 2t + 2 epsilon + K.
Let E_g be the ground energy of the pure quantum gauge vacuum on the triangle (five-dimensional class-function sector). The neutral excitation gap relative to vacuum is 2-2t, while the isolated screened triplet gap relative to vacuum is E_screened-E_g. Their dressing-induced gap difference is exactly
    Delta_mass = K + 2 epsilon - E_g.

A flat trial gauge state gives E_g≤3 epsilon. A normalized equal superposition of the transposition and 3-cycle class functions gives electric overlap1/sqrt3 per link (same 24 paths without color dot suppression), hence E_g≤K+(3-sqrt3)epsilon. Therefore the sharp supplied-model lower bound
    Delta_mass ≥ max(K-epsilon, (sqrt3-1)epsilon)
is positive whenever epsilon>0 or K>0 (when epsilon=0 vacuum flat has E_g=0, shift K). Thus identical native onsite cost and bare hopping acquire a distinct gauge dressing energy purely because an isolated triplet must satisfy Gauss invariance. No independent matter mass is assigned to the two syndrome species.

Example t=.8, epsilon=.2, K=2: E_g=.5693639796, neutral gap .4, screened triplet gap2.2306360204, exact shift1.8306360204 with rigorous lower bound1.8. The numerical 6D ground eigenvalue agrees with the analytic formula to <1.4e-15 for every tested setting. The fixed single-particle sector can also be calculated at hopping large enough that neutral gap becomes negative; then a genuine many-body vacuum would need stability checks. The meaningful positive-gap examples here are finite nonrelativistic spectra, not real particle masses or an interacting continuum Coulomb phase. The screened composite in this small loop is not a color-visible propagating free charge; its gauge dressing neutralizes the observable state.

## 5. Summary and evidence boundary

The same protected native correction parent supplies degenerate neutral and tetrahedral triplet error excitations. Exact syndrome-factor control allows them to propagate without disclosing stored logical information. A finite S4 gauge network then distinguishes them through Gauss's law, reciprocal Wilson-link dynamics, string force and an exactly calculable screening gap. This is a concrete "forces acting on information error syndromes" architecture. It still supplies the selected tetrahedral frame, projected excitation gates and link registers, rather than deriving them from a single microscopic exchange rule. The S4 triplet is real, no physical chirality or SM color has been claimed, and full low-support unprojected hopping, quantum continuum gauge field and relativistic dispersion remain open.

Replay with Python NumPy/SciPy:
- python triplet.py writes triplet.json; actual spin-irrep orbit reconstruction and exact 3D Lie certificate.
- python gauge.py writes gauge.json; full reciprocal source+triplet and neutral 3-link constrained dynamics.
- python isolated.py writes isolated.json; exact screening sector, electric overlap/block identities and gauge dressing gap.

The group action, rank certificates, electric/string identities and spectral bounds are exact analytic/integer statements. Native irrep matrix compression and finite quantum gauge eigenspectra/evolution are numerical with independently checked invariance and conservation.
