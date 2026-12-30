# Pati–Salam completion of the local atom, reciprocal bare gauge hopping, and an exact relocated pole

**Intake.** Master 75944d6 contains the preceding hodge-clock chiral packet: 36-term onsite QQQL interaction, 65,536 Fock states, exact gap >.8 and supplied projected gauge hopping. The earlier chord-information/marked-records chiral work distinguished winding-mode pump from actual lattice mirror removal. We now remove two restrictions: missing weak singlets and absence of ordinary vacuum pair creation. We also expose a precise boundary-relocation mechanism instead of claiming atom gapping solves an interacting chiral regulator.

## 1. The atom is actually a Pati–Salam determinant interaction

Write the four species of the preceding atom as `F_(a,u)` where a=1,2,3,4 and u=(spin,weak) has four values. Three a's were the colors and the fourth the lepton. Define ε=[[0,1],[-1,0]], M=ε⊗ε and

    T_uv wz=(M_uv M_wz+M_uw M_vz+M_uz M_vw)/3.
    A†=Σ T_uv wz F_1u† F_2v† F_3w† F_4z†.
    H4=−g(A+A†).

The tensor T is fully symmetric in the four internal indices, not just the colored three. The CAR antisymmetry makes A† proportional to contraction with the full four-index ε_(abcd). This is invariant under SU(4) acting on all four species, including lepton: an actual enlargement of the prior SU(3) proof. It remains invariant under SU(2) spin and an independent SU(2) doublet action, since both epsilon factors are preserved. The local ground from the previous exact certificate is therefore a singlet under SU(4)×SU(2)_doublet×SU(2)_spin.

Now apply the same atom to the standard Pati–Salam branching

    16=(4,2,1) ⊕ (bar4,1,2).

The first eight Weyl components are the usual Q and L; the second eight are all previously missing weak singlets U^c,D^c,E^c,N^c in color antitriplets/doublets of SU(2)_R. Assign 6Y=(-4,2) for anticolor doublet (U,D) and (0,6) for lepton doublet (N,E). The determinant interaction of the right atom contains precisely the two neutral channels UUD E and UDD N. We independently generated both operators by their color-ε and spin-ε contractions (repeat-flavor pair tensor ε_uw ε_vz+ε_vw ε_uz, divided by the duplicate color permutation factor). Reordering all CAR monomials yields **all 36 exact signed coefficient matches**, 18 of each kind, with the same normalization as the left atom. Integer hypercharge neutrality holds term by term.

This is not merely equal spectra: it is an explicit mode permutation. Two copies of H4 therefore give a genuinely onsite interaction on all 32 spinful CAR modes representing sixteen Weyl components of one family, invariant under Pati–Salam gauge symmetry (or its appropriate quotient) and rotations of the spin index. Both copies have the previous exact integer-congruence inertia certificate, and the product has unique singlet ground and gap >.8g at equal strengths; numerical gap .938221310286533g. All 7,825 component signs were independently replayed, negative inertia 1 at thresholds −5.8 and −5. The determinant construction breaks independent fermion numbers down to Z4. The overall chiral gauge anomaly cancellation is compatible with the supplied full 16 representation, but is not derived from the finite onsite Hamiltonian itself.

For E6 27 broken to Pati–Salam through Spin(10), the remaining 10+1 Weyl components can also acquire invariant onsite gaps in this reduced symmetry: 10 branches as (6,1,1)+(1,2,2), both real representations, and 1 is neutral. The 6 has a symmetric intertwiner from contraction of its two-index antisymmetric tensors by ε_(abcd); the doublet product has symmetric intertwiner ε⊗ε. Choose these symmetric real-representation pairings M, together with the neutral entry. The spin-antisymmetric Majorana pairing between the two spin channels reduces after unitary basis change to eleven independent 2-mode pair Hamiltonians with unique ground and gap g2. This fills the supplied 27 representation at the Pati–Salam-invariant onsite level, not at full E6 or full Spin(10) invariance. It does not derive Yukawas, proton stability, or physical particles. The QQQL/UUD E/UDD N channels are familiar baryon/lepton violating effective operators; their strength in this mirror-model comparator cannot be imported into visible matter.

## 2. Ordinary unprojected gauge hopping genuinely produces vacuum fluctuations

The preceding projected network had an exact product ground but deliberately removed pair creation. Here retain only the 32-mode chiral-family atom (the two quartet factors) at each site and use ordinary nearest-neighbor fermion hopping with a finite quantum gauge link:

    T_xy = c_y† R(g_xy)c_x + c_x† R(g_xy)†c_y,
    H = H0 + t Σ T_xy,
    H0 = Σ H_atom + J Σ (I−|+><+|)_link.

Atomic energies are shifted to zero. Let the finite subgroup G of Pati–Salam include the central minus identity acting as −I on both matter multiplets, and |+> its uniform group-element state. For example the order-two center and finite binary tetrahedral subgroups of the SU(2) factors are admissible. Endpoint gauge covariance is exact by controlled group multiplication; the electric projector is invariant under both regular actions. The uniform group state is a supplied quantum electric ground, not an external measured background.

The product atom ground has one-body matrix I/2, by symmetry and particle-hole, and anomalous two-point matrix zero by its independent fermion-number-mod-four symmetries. On one edge, the two directions of hopping take the endpoint number residues to (1,3) or (3,1) modulo four and are orthogonal. The norm squared of each direction is Tr(I)/4=32/4, including averaging over the unitary quantum link. Hence

    ||T_xy |ground,+>||² = 16

exactly, unlike the previous projector network where it is zero. Moreover group averaging of R(g) vanishes by the central negative element, so the resulting link wavefunction is orthogonal to |+>, with exact electric energy J. Bare hopping therefore produces genuine gauge/matter fluctuations while preserving Gauss. Pair creation here means particle/hole excitations of the interacting atoms, not adding net fermion number to the total system.

The coefficient of t² in finite-volume ground energy is the usual nondegenerate perturbation form −<Tg,(H0|exc)^−1 Tg>. For distinct edges the vectors are orthogonal in their endpoint matter parity or, for parallel edges, their excited link. The H0 resolvent preserves these sectors. All diagonal component spectral measures are identical by gauge, spin and particle-hole invariance. If p_a is the normalized addition (also removal) measure for one canonical local component, the coefficient per edge is therefore

    E2_edge = −16 Σ_(a,b) p_a p_b/(ω_a+ω_b+J).

We calculated the full local Lehmann measure for each of the 16 creation and 16 removal probes, using all required Fock blocks. Numerical agreement across the 32 measures is 8.88e−15. At precision (weights below 1e−14 omitted), the normalized peaks are:

| ω | p |
|---|---|
| 1.471419428861 | .999848798185 |
| 4.455786181605 | .000119966035 |
| 7.319894973499 | .000031232033 |
| 10.304261726243 | .000000003747 |

The resulting coefficient at J=.9 and g=1 is −4.162994960390537 per edge. J=0, .2, 2, 5 give −5.4360443, −5.0901369, −3.2366042, −2.0142078. These are the actual numerical local spectroscopy and perturbative responses, not an all-orders thermodynamic calculation or a massless photon calculation. Strict negativity of the coefficient follows without numerical energies because the excitation norm is nonzero and each denominator positive.

## 3. An ordinary-hopping phase can be proved stable in a controlled lower-dimensional geometry

For an open one-dimensional chain with finite group link Hilbert spaces and the full 32-mode atoms, combine each matter cell with its outgoing link into a finite-dimensional tensor site (dangling boundary link, if kept, is independent and can be assigned a fixed boundary frame). Jordan–Wigner ordering by consecutive cells places the parity string of nearest-neighbor hopping entirely in the two endpoint cells; all onsite even operators remain strictly onsite. Thus the gauge Hamiltonian is an ordinary tensor-product lattice system with decoupled unique onsite ground and onsite gap Δ>=min(.8g,J), and strictly nearest-neighbor perturbations of norm <=32|t| each.

Yarotsky [math-ph/0411042, Theorem 1](https://arxiv.org/abs/math-ph/0411042) proves exactly the required product-gap stability: after rescaling onsite gaps to at least one, a sufficiently small uniform finite-range perturbation has unique finite-volume ground and volume-independent positive gap. Its bound has constants depending on interaction range. Applied here this proves a nonempty open interval of fixed nonzero **unprojected** hopping strengths in which the complete gapped interacting gauge-matter chain remains stable as length tends to infinity. The theorem does not give us a useful explicit numerical threshold; no threshold value is claimed. Exact gauge invariance of each H and the unique continuously connected ground imply it stays in the trivial gauge character sector (finite-group character discrete and unchanged from t=0). Restricting to Gauss-invariant states cannot lower the gap.

This differs substantively from the preceding supplied projected construction: the bare link now produces virtual charged excitations and still admits a rigorously gapped interacting phase in this 1D comparator. It does not prove stability in three-dimensional CAR lattices where naive Jordan–Wigner strings are long range, nor for the gapless physical boundary of a four-dimensional Wilson slab. It also does not establish a massless gauge sector. The explicit finite-G link electric projector favors a strong-electric product phase. Interactions are supplied and no full many-cell simulation was performed.

## 4. Boundary relocation exposed by an exactly paired extra mode

A local gapped quartet is no guarantee that coupling it to the next ungapped layer removes that layer's zero modes. Attach one zero-energy canonical fermion d at a neighboring cell to one canonical atom component c via conventional t(d†c+c†d). This 17-mode comparator at trivial gauge link has two exact symmetries:

- total N modulo four, since the atom changes N by four and the hopping conserves N;
- particle-hole unitary sending all atom c_i→c_i† and d→−d†. The four creation operators' reversed order has positive sign, and hopping maps to its adjoint. On total occupations, N→17−N.

Consequently the particle-hole maps N mod 4 sector r to 1−r, and there is no fixed point. Every level, including the ground, is at least twofold degenerate **at all t**, not merely in perturbation theory. The 17th mode's ordinary hopping has norm |t|; at |t|<.4, Weyl's perturbation bound and the exact .8 atom gap ensure the two-dimensional ground doublet is isolated by gap >.8−2|t|. We constructed the actual two ground-connected blocks with dimension 356 each. For t=.02,.1,.2,.3 the ground splitting residual is below 3.56e−15 (exactly zero by symmetry), and the creation operator d† retains the following zero-frequency transition weight between the two ground sectors:

| t | zero pole weight |
|---|---|
| .02 | .9998153083 |
| .10 | .9954030651 |
| .20 | .9818621755 |
| .30 | .9600938841 |

Thus an added zero mode remains a genuine accessible zero pole; it is not hidden behind an elementary Green zero. Even the perturbative self-energy of such a probe is odd: the local atom's particle-hole symmetric Green function is G(z)=Σ p_a z/(z²−ω_a²), so no constant mass shift appears at order t². This is a controlled obstruction to killing a single ungapped neighbor by ordinary linear hopping into an atom. It does NOT claim all even-mode boundaries are protected by this argument; the pairing relies on the odd total 17-mode count and supplied particle-hole/mod4 symmetries. A full chiral slab still needs coupled mirror and bulk interactions that avoid such relocation, with both elementary and composite Green poles examined.

## Source context

- [Pati–Salam symmetry and chiral 16 decomposition in the SMG programme](https://arxiv.org/abs/1505.04312), especially Appendix A.
- [Operators through dimension seven with sterile neutrinos](https://arxiv.org/abs/1612.04527) and [Proton decay and light sterile neutrinos](https://arxiv.org/abs/1803.00035), established effective operator background for the UUD E/UDD N channels.
- D. A. Yarotsky, [Quasi-particles in weak perturbations of non-interacting quantum lattice systems](https://arxiv.org/abs/math-ph/0411042), Theorem 1 (strict local product-gap stability).
- [Constraints on symmetric mass generation](https://arxiv.org/abs/2505.20436), elementary/composite interpolating fields and limitations of a zero-frequency Green singularity.

Replay OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python chiral.py. Full entrypoint executed successfully; prior exact integer signs, right-field signed correspondence, full local Lehmann distribution, and added-probe block spectra are frozen. No full CI, interacting 3D slab or hardware result; these mechanisms do not establish a complete physical TOE.

