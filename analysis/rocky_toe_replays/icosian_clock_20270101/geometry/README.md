# Integer-geometry Wilson regulator, optimal residual color interactions, and the fermionic exchange obstruction

This continues the actual genus-six protected six-mode [[6,2,2]] block and its two-block exchange packet. Previously exactly six of 630 unsigned minimal interface motifs produced synchronized SU3-averaged triplet hopping, with fixed density/color coefficients. Here the **same virtual exchange law and equal primitive cost** generate a massless, free-vectorlike Wilson one-particle comparator from integer interface counts, with a sharp remaining interaction obstruction. Independently, an exchange cycle on a tree proves that local coherent triplet hopping is not yet fermionic; a local fermionization repairs the sign at the price of supplied parity degrees of freedom.

Parallel context: [Pass 13195](https://github.com/wilcompute/W33-Theory/commit/03ff7d6d59c0fe03f83772163fe1003706d7dfdc) reports an actual rank-five monad with three chiral families and lowest-order proton-coupling zeros, while bottom/tau masses are absent and light Higgs pairs remain. [f3a0287](https://github.com/wilcompute/W33-Theory/commit/f3a028783cb78795980bf9fb4f244f60e79d8396) independently isolates the neutral Yukawa obstruction and conditional charged radical, with supplied family deformation needed to lift the zero. These chiral/cohomological results are distinct from a local vectorlike hopping model: the latter does not solve their chirality, light-pair or Yukawa issues. References: [Harrison–Keating–Robbins, Quantum statistics on graphs](https://arxiv.org/abs/1101.1535); [Bravyi–Kitaev, Fermionic quantum computation](https://arxiv.org/abs/quant-ph/0003137); [Setia et al., Superfast encodings for fermionic quantum simulation](https://link.aps.org/doi/10.1103/PhysRevResearch.1.033033); [Bravyi–DiVincenzo–Loss, Schrieffer–Wolff transformation](https://arxiv.org/abs/1105.0675). Project-specific inputs and novelty are identified below.

## 1. Primitive signed link census and an analytic optimality bound on residual interaction

Reconstruct the native Bell-triangle code from explicit six-qubit support words (no imported certificate). The previous local parent H0 has excitation denominators 4J (cross X or Z exchange) and 8J (cross Y exchange). As established previously the mixed second-order Hamiltonian for any two distinct cross-cluster physical SWAP links l=(a,b), m=(c,d), with equal magnitude coupling ε, is

    H_lm = −ε²/(8J) [P_X(a,c)⊗P_X(b,d)+P_Z(a,c)⊗P_Z(b,d)]
           −ε²/(16J) P_Y(a,c)⊗P_Y(b,d),

where P_q(a,c) is the projection of the two-site Pauli product into the protected block. Independent self-terms are scalar and can be omitted for dispersion/interactions. With a signed real SWAP coupling s_l ε (s_l=±1), every mixed term multiplies by s_l s_m.

Compute the exact protected Pauli product matrices in the local singlet+triplet basis, and SU3-synchronized averages of all 630 distinct link pairs on the 36 possible physical cross links. Use the previous finite synchronized SU3 control (supplied, not autonomous). For each invariant interface let E00,E0T,ET0,hop,E6,Ebar3 denote its singlet-singlet energy, one-triplet energies, color-preserving hopping and symmetric/antisymmetric two-triplet energies. Define residual contacts V_R=E_R−E0T−ET0+E00; these remove vacuum and individual on-site contributions.

All primitive mixed pair signatures, scaled in units ε²/(96J), of (hop, E0T−ET0, V6, Vbar3) are exactly:

    (−6,0,−3,6):    6 cases
    (0,0,−20,−24): 192 cases
    (0,0,−24,−16):  96 cases
    (0,16,0,0):    144 cases
    (0,−16,0,0):   144 cases
    (0,0,0,0):      48 cases.

This immediately gives a nontrivial exact impossibility theorem. To obtain twice the prior minimal hopping, hop=−12 in these units, the signed count of matched motifs must be exactly 2. Therefore, for ANY collection of equal-magnitude signed real cross links, regardless of its support size,

    V6 ≡ −6 ≡ 2 (mod 4),
    Vbar3 ≡ 12 ≡ 4 (mod 8).

In particular neither residual contact can vanish. The simultaneous lower bound is |V6|≥2 and |Vbar3|≥4 in these units. One-body spectator shifts cannot remove these residual contacts.

We found explicit geometries:
* Naive two positive matched Bell motifs on different Bell edges: hop=−1/8 in units ε²/J, but strong contacts V6/hopping_magnitude=−17/2 and Vbar3/hopping_magnitude=−13/3. This would be very far from weakly interacting free matter.
* Signed checkerboard on the four links of one Bell-edge K2,2: links (0,0),(0,3),(3,0),(3,3) with signs (+,−,−,+). Same doubled hop and contacts V6/T=−1/2, Vbar3/T=+1, recovering the earlier minimal-motif ratio. For this pattern the cross terms between the opposite checkerboard diagonals are scalar after averaging apart from their matched hoppings.
* **Optimal simultaneous contact magnitude:** use links (0,0),(1,4),(3,3),(3,5),(4,1),(4,2),(5,1),(5,3) with signs (+,−,+,+,−,+,+,+). The exact invariant signature has symmetric one-triplet shifts, hop −1/8, contacts V6=+1/48, Vbar3=−1/24 in units ε²/J. Therefore V6/T=+1/6, Vbar3/T=−1/3. These are both the absolute global minima compatible with the proven congruences, not just a favorable random sample.

The optional search program records discovery: exhaustive signed supports of size4 (471240) and 5 (6031872), and 200000 seeded random supports at each size6,7,8. Global inversion of all signs is redundant, so the first sign can be fixed in the exhaustive cases. It finds the checkerboard at size4 and the optimum at size8; the proof of optimality is the pair-signature congruence, not the randomized discovery. The standalone core verifier reconstructs and checks the actual optimum and all congruences. It does not derive the negative SWAP couplings from an autonomous microscopic rule; independently controllable signs, synchronized control, and second-order perturbation are model inputs. Nor does it cover unequal magnitudes or extra interactions.

## 2. Massless vectorlike Wilson one-particle regulator using integer motif counts

Build a cubic orbital comparator with four protected clusters per translation cell, each singlet empty and triplet carrying a color coordinate. Use Dirac matrices

    β = τ_z⊗I,    α_i=τ_x⊗σ_i.

The nonzero entries of each 4×4 matrix −β−iα_i are all equal magnitude one (phases ±1,±i; diagonal β and off-diagonal α supports disjoint). Choose hopping scale T=2t=ε²/(8J) from one of the doubled interface designs above (use the contact-optimal eight-link design for the final comparator). Every nonzero nearest-cell orbital hopping is implemented with that same interface magnitude, and its indicated phase is supplied by a link-specific relative singlet/triplet phase dressing or control. These phases are not generated by a single scalar static frame choice on every loop. The construction uses the same link amplitudes for both the sine kinetic term and cosine Wilson regulator, rather than selecting two continuum couplings.

There are exactly eight nonzero orbital links to each forward neighbor cell in each axis; four diagonal and four off-diagonal. Including both directions every orbital has exactly 12 outgoing/incoming links. Cross-interface second-order virtual terms involving distinct pairs of blocks cannot return to the joint code: a block belonging to just one of the two interfaces has an unpaired single-Pauli syndrome. Thus second-order contributions of distinct interfaces add even when they share orbital blocks or physical sites. The identical degree gives a common chemical shift from the kinetic interfaces. This can legitimately be subtracted only in the fixed one-excitation dispersion calculation, not as an irrelevant energy for arbitrary particle number.

To obtain the onsite β splitting with *no continuous Wilson mass adjustment*, use the exact single-orbital spectator motif (0,0),(1,0), same primitive magnitude. Its averaged interaction contributes a chemical shift ε²/(6J) to the first block, independent of whether the other block is occupied, and no residual interaction/hopping. Prior two-block signature verifies this. Attach nine such motifs to each β=+ orbital (and zero to β=−). Then the difference is exactly

    9 × ε²/(6J) = 12T.

After subtracting the common kinetic shift and half the spectator difference, the two orbital groups have onsite ±6T. All active orbits may have the same underlying local singlet/triplet gap supplied from the earlier intrablock exchange; it merely adds a common one-particle energy reference. Thus the massless Wilson point (m=0) fixes an integer difference of motif counts within this supplied controlled architecture, not an independent real scalar adjustment.

The exact leading one-particle Bloch Hamiltonian is

    H(k) = 2T Σ_i α_i sin k_i + 2T β Σ_i (1−cos k_i),

with squared spectrum

    H² = [4T² Σ_i sin² k_i + 4T² (Σ_i(1−cos k_i))²]I.

Only k=0 can annihilate both nonnegative terms; the other seven Brillouin corner nodes are lifted. At small k, E_±≈±2T|k|, so the vectorlike Dirac cone has slope 2T in dimensionless lattice-coordinate units. This is the ordinary Wilson mechanism, but now its equal kinetic/regulator coefficients and m=0 onsite combination have an explicit integer-interface realization in the protected model. The verifier scans 37,467 momenta over L=3,4,8,16,32, finds exactly one zero at each size and max squared-spectrum residual below 9e−16. An independently built 108-orbital real-space periodic matrix at L3 matches the full Bloch multiset to 4.56e−15.

Caveats are crucial. This is a leading Hamiltonian on the effective one-triplet sector, not an exact finite-step local update with all-order protection. The integer cancellation is not yet radiatively protected; higher-order virtual excursions alter both coefficients and may generate a mass. The relative negative branch lies below the chosen common chemical energy, not proof of a relativistic Dirac sea. The four orbital clusters, link signs/phases, cubic cell and twirling controls are supplied. Equal-cost spectator and hopping motifs are an explicit architecture, not evidence that gravity dynamically selects them. The nonvanishing residual color interactions established above obstruct an exactly free multi-excitation theory even at leading order. Single occupancy per orbital is a hard-core color constraint, not three unconstrained fermionic modes. In particular the regulator is vectorlike, not a derivation of chiral families or the rank-five monad's proton/mass selection.

## 3. The fermionic obstruction is already exact on a tree: exchange statistics versus path flux

The protected triplet creation operator c_i†(α)=|α><s| at an orbital acts on a tensor-product block. Different sites' operators commute. It cannot satisfy cross-site CAR merely because its one-particle dispersion is Dirac-like. On one site it is also a constrained Hubbard operator, not the CAR of three independent fermion species (the unconstrained local Fock space of three flavors has dimension 8, versus 4 here). A projection to single occupancy is allowed but must be distinguished from the full CAR algebra.

Consider the minimal Y-junction with central site0 and leaves1,2,3, two same-color identical excitations, and six-step exchange:

    1→0, 0→3, 2→0, 0→1, 3→0, 0→2.

The same occupation configuration is restored, but the two particle labels are exchanged. In the occupation configuration graph (six vertices forming one exchange hexagon), unmodified bosonic block hopping has product sign +1. Fermionic hopping in the fixed site-ordered occupation basis has each sign (-1)^(number occupied strictly between the hopped sites). The actual sequence signs (+,−,+,+,−,−) multiply to −1. Every physical edge of the Y tree is traversed once forward and once backward, so any static U(1) physical-link connection has Wilson phase +1 on this configuration cycle. No choice of static one-particle link phases or rephasing of occupation basis states can fix its statistical sign. It is not an ordinary magnetic flux; it is a different many-body path invariant. This is an explicit obstruction to obtaining Fermi statistics merely from the earlier color Wilson-loop operation or hard-core triplet hopping.

Use the same prior minimal-interface contact V6=−t/2 (same-color symmetric case) as a simple comparator, t=1. The six two-particle energies of the unmodified bosonic and CAR-signed Hamiltonians differ exactly. Since every other hexagon vertex has adjacent occupation (contact −.5), the analytic eigenvalue pairs for m=0,1,2 are

    E_±(m,φ)=−1/4 ± sqrt(1/16+4 cos²((2πm+φ)/6)),

with φ=0 boson and φ=π fermion. The code independently constructs both six-dimensional occupation matrices and compares all eigenvalues. Fermion energies are (−2,−2,−.5,0,1.5,1.5), while bosonic approximate energies are (−2.26556,−1.28078,−1.28078,.78078,.78078,1.76556). The largest sorted spectral discrepancy is .7807764. The sign witness survives with no physical cycle, unlike the previous one-particle square Wilson phase. This is a controlled finite model experiment, not a claim about new real-world statistics on graphs.

## 4. Exact local parity/edge repair for colored constrained fermions, including imaginary Wilson hopping

Use established Bravyi–Kitaev superfast encoding (BKSF) for the even-parity fermionic occupation algebra: one qubit per physical graph edge. For site Majoranas γ use B_i=−iγ_(2i)γ_(2i+1) (occupation parity), A_ij=−iγ_(2i)γ_(2j) (antisymmetric orientation). Encode B_i by the product of Z on all incident edges; encode A_ij by X on its own edge and Z on earlier incident edges at the endpoints with a fixed local ordering and orientation. Loop products i^ell∏ A along every independent graph cycle are +1 stabilizers. There is one qubit per edge, with loop constraints reducing the space to dimension 2^(nv−1). This is a representation of the **even** CAR sector, not a new derivation of CAR from ordinary exchange. Its additional edge ordering, Clifford algebra and parity operators are real supplied resources.

Construct an explicit isometry from ordinary even occupation Fock states to the edge code for the Y-junction (3 edge qubits, no extra loop) and square (4 edge qubits, one loop check). Project the edge vacuum into the loop code and traverse the occupation configurations using A_ij toggles. Match complex phases to an independently generated Jordan–Wigner Majorana representation at each step. This verifies the full A/B operator intertwiner (all 10 and 12 ordered edge/vertex operators, respectively). Both isometries are exactly orthonormal to numerical precision. The two local Hermitian link operators are

    T_ij = c_i† c_j + c_j† c_i = (i/2) A_ij (B_i−B_j),
    K_ij = i(c_i† c_j−c_j† c_i) = −(1/2) A_ij (1−B_i B_j).

Both are verified against the independently derived Majorana operations. Thus real and imaginary reciprocal hops have a local edge representation, needed for the Wilson link phases.

Extend the encoding to the constrained triplet model by placing a qutrit color register at each orbital: vacuum uses a fixed color label 0, occupation permits any of three labels. On a hopping edge the encoded T or K acts on occupation parity; simultaneously SWAP the local color registers to transport the occupied color into the destination vacuum. The subspace with a fixed vacuum color is preserved because the occupation moves with the color. An independently constructed colored constrained CAR comparator with canonical site ordering has precisely the same sign; no second color occupation at a site is allowed. Test every one of the 54 actual two-particle colored configurations on each graph, and every real and imaginary hopping matrix, through the explicit edge-plus-color isometry. All residuals are zero in these finite computations (roundoff representation exact for these cases).

This local repair illustrates how additional quantum parity memory can implement the statistics *that were absent* in the unmodified protected cluster hopping. It is not a derivation of that memory from native geometry. It uses a supplied independent edge-qubit register and loop constraints; a general bounded-degree orbital graph fits the known even-fermion encoding, but the whole Wilson lattice with protected physical code, all loop constraints, and reciprocal gauge dynamics was not jointly implemented. The repair gives a conditional interacting constrained even-fermion model with local imaginary/real hops, not unconstrained 3-color Fock space or a nonperturbative chiral Standard Model.

## Replay and limits

Run `OPENBLAS_NUM_THREADS=1 python geometry.py` (Python, NumPy, SciPy, SymPy). Standalone code reconstructs the previous native protected block via explicit code supports. Optional `python search.py` reproduces the signed-interface discovery search; the core exact verifier establishes the optimality by congruences independently of search. Main results.json includes exact signatures, optimum links/signs, Wilson dispersion and real-space checks, exchange-loop spectra and local CAR repair. search.json freezes the exhaustive/random search counts. No measured particle mass/fundamental constant, empirical statistics deviation, interacting chiral theory, gauge backreaction or validated TOE claimed. The new achievements are an integer geometry regulator with optimal residual interactions and a precise statistics obstruction with constructive local parity repair.
