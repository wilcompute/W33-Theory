# Shape gluing, opposite volume clocks and force from virtual syndrome susceptibility

Baseline master 745f8f97c3b556fba2f2a4498dd1426f98957e28 (parallel Pass 13161 reservation), prior tetra_clock.md, tetra_strain.md and screened clock/flux loop. The tetrahedral spin-one volume clock is an SU(2) singlet qutrit. Here couple two of these tetrahedra using actual physical spin exchanges; the coupling creates virtual closure violations, which return and induce quantum shape matching after specified local self-energy terms. This gives a precise limited realization of a geometry-sensitive interaction from a recoverable syndrome sector, and a calculable differential volume-clock response. It does not identify a universal force law or derive gravitational dynamics.

## 1. A native spin coupling gives an exact syndrome-return Hamiltonian

Each tetrahedron consists of four spin-one irreps with supplied closure parent H_A=J_A,total², and H_B similarly. Let P_A,P_B project onto their rank-three singlet ground spaces. Their exact gap is two; the code corrects any single known spin erasure because P_A O_i P_A=tr(O_i)P_A/3. All 36 single-spin matrix units checked on the local full 81D block. This is exact erasure correction, not correction of arbitrary unknown-position errors.

Write M_ij=P_A J_i·J_j P_A, with M_ii=2I. On a singlet,

    P_A J_i^a J_j^b P_A = δ_ab M_ij/3.

For two tetrahedra, take a physical Heisenberg contact V=Σ_ij w_ij J_Ai·J_Bj. Any contact sends the product singlet ground P into joint spin-one excitations at exact cost four (and first-order compression zero). A virtual spin-exchange excursion is not a measurement. Its exact second-order returned operator is

    H_eff^(2) = −P V² P/4
              = −(1/12)Σ_ijkl w_ij w_kl (M_Aik⊗M_Bjl).

This is the same squared-error-amplitude structure as the prior screened SU(3) clocks, now with actual SU(2) geometric face generators. One physical face-to-face contact yields only −I/3 on the code; connecting all faces uniformly is proportional to J_A,total·J_B,total and annihilates it entirely. Thus an identical protected encoding can support no force, a purely scalar shift, or shape-sensitive interaction, depending on the actual allowed physical exchanges. Error correction by itself cannot specify the interaction.

Choose the four positive matching contacts w_ij=δ_ij. Set A_i=P_A J_0·J_i P_A, i=1,2,3, and likewise B_i. On a tetrahedral singlet, opposite pair scalars coincide and Σ_i A_i=−2I. Each individual pair scalar has spectrum −2,−1,+1. Consequently

    K=−4I/3 − (1/3)Σ_i A_i⊗B_i.

The covariance theorem and this formula are checked using actual spin-one matrices, including 144 spin tensor contractions and four additional random contact patterns. Two four-spin blocks have spin-j multiplicities (3,6,6,3,1). Their combined global singlet is dimension 3²+6²+6²+3²+1²=91. The verifier constructs that basis from physical 6561-dimensional eight-spin tensors by magnetic lowering and singlet Clebsch coefficients, and reduces the exact physical Heisenberg Hamiltonian there. This is not a diagonalization of a supplied nine-state interaction.

For a normalized code state ψ write σ²=||Vψ||². To leading order in the supplied contact strength g, its virtual energy shift is −g²σ²/4 and bare-code leakage in the dressed state is g²σ²/16. For a low eigenbranch,

    ΔE = −4 p_syndrome + O(g³),
    g dE/dg = 2 ΔE + O(g³).

Thus the energy gained is precisely related to the excitation cost times the virtual syndrome probability. If g is supplied as a differentiable function of an actual physical separation r, the corresponding conservative force would be −dE/dr=g g'(r)σ²/2+O(g²g'), with σ determined by the encoded state/branch. The functional g(r) and identification of physical r are NOT derived. This gives a concrete response identity, not an identification of all forces with active error correction. Projecting out virtual syndromes repeatedly during the interaction would instead suppress its coherent mechanism (Zeno limit). The numerical full 91D low eigenbranch confirms the energy-over-syndrome ratio approaching −4 and the derivative ratio approaching one in the weak-coupling limit.

## 2. Completion of squares gives a genuine quantum geometric matching energy

The contact supplies the negative cross metric term. Add the local self-energy terms

    H_self=(g²/6)Σ_(i=1..3) [(J_A0·J_Ai)²+(J_B0·J_Bi)²].

These are actual positive two-spin biquadratic interactions within each tetrahedron, with supplied coefficient g²/6. They are not a derived consequence of the original single Heisenberg contact alone. Up to the scalar −4g²/3, the leading effective Hamiltonian becomes

    H_glue/g² = (1/6)Σ_i (A_i⊗I−I⊗B_i)².

This derives an explicit mismatch energy between the three noncommuting native quantum shape observables. In a shared real singlet basis the maximally entangled qutrit state |Φ>=Σ_a |a,a>/sqrt(3) satisfies all three matching constraints, since (A_i⊗I−I⊗A_i^T)|Φ>=0 and A_i are real symmetric. Although the individual shape observables are noncommuting, there is a simultaneous perfect matching state across the two blocks.

An exact finite proof uses real-vector Cartesian spin-one irreps. The three local singlet pairings are δ01δ23, δ02δ13, δ03δ12; their Gram matrix has diagonal nine and off-diagonal three. The pair generators are actual swap minus contraction in that basis. Their exact integer matrices are

    A1=[[-2,-1,-1],[0,0,1],[0,1,0]],
    A2=[[0,0,1],[-1,-2,-1],[1,0,0]],
    A3=[[0,1,0],[1,0,0],[-1,-1,-2]].

They have scalar common commutant (eight independent linear equations on nine matrix entries, exact SymPy matrix rank). Thus Φ is the unique common matching state. The exact characteristic polynomial of H_glue/g² is

    x(2x−3)²(3x−10)(3x−4)(3x−1)²(6x−17)² /11664.

The exact spectrum is 0,1/3 twice,4/3,3/2 twice,17/6 twice,10/3. The geometric matching gap is precisely g²/3. Since every product state has squared overlap at most 1/3 with Φ, every separable state has mismatch energy at least 2g²/9. Perfect matching of these shapes certifies genuine entanglement rather than classical agreement of a list of labels.

The repaired microscopic eight-spin Hamiltonian was diagonalized in the entire 91D global singlet space with the physical biquadratic terms and cross contacts both present. At g=.025, bare-code weight .9994686174, conditional geometric matching fidelity .9999980162, and numerical low splitting divided by g²=.35315995 (approaches 1/3). At g=.005 matching fidelity .9999999279, bare weight .9999790802, normalized gap .33726965. The exact bare matching result is leading order; finite microscopic dressing changes it at higher orders. A single known physical erasure is exactly correctable for the bare two-intertwiner code; the dressed physical ground manifold does not automatically inherit exact recovery.

## 3. Perfect geometric gluing forces opposite oriented tetrahedral volume

The volume-clock generator of the prior pass is Y=i[A_1,A_2]/sqrt(3), up to orientation convention, with eigenvalues −1,0,1. It is imaginary antisymmetric in the shared real singlet basis. Shape matching implies the commutator matching equation with a reversed sign under transpose. Thus the unique geometric ground satisfies

    (Y_A+Y_B)|Φ>=0.

The stationary relative-energy state of equal volume clocks is not a separate supplied tensor of labels here: it is the unique ground of the noncommuting geometric matching Hamiltonian at leading order. In each volume eigenbasis the state is the maximally entangled anti-correlated history. This is an algebraic orientation-matching result; it does not prove spacetime tetrahedral gluing, a continuum gravitational constraint, or actual physical shared faces with metric triad identified.

Use the previously derived tetrahedral ring-flux energy coefficient to parameterize the two local clocks, and work in units of the geometric matching scale. Add a common volume bias ω(Y_A+Y_B). The ground Φ is an exact eigenstate at zero for ANY ω. It is still the unique ground for |ω|<1/6 because the geometric gap is 1/3 and ||Y_A+Y_B||=2, giving lower gap 1/3−2|ω| on the orthogonal complement. Three tested common biases confirm exact fidelity. This is a genuine common-mode protection result within the designed geometric comparator.

In contrast a differential coefficient δ(Y_A−Y_B) excites an exact geometric syndrome eigenvector. Let b=(Y_A−Y_B)Φ. Then

    ||b||²=8/3,   (H_glue/g²)b=(4/3)b.

The eigenvalue follows also by exact rational calculation of the double commutator superoperator of the three A_i acting on their volume commutator. Consequently the ground energy shift at small δ in units of the matching scale is

    E(δ)=−2δ²+O(δ⁴),
    <Y_A−Y_B>=−4δ+O(δ³),
    <H_glue/g²>=2δ²+O(δ⁴).

Here the even expansion follows complex-conjugation symmetry. A differential clock/flux source can therefore lower total energy by generating a precisely related geometric mismatch, whereas a common source leaves the matched state untouched. At δ=.005 the exact finite nine-state results give E/δ²=−1.99994, volume difference −.0199988 and mismatch .0000499955. This quantifies the distinguishable clock source response rather than conflating elapsed phase, geometric strain and energy.

Relative phase offset states e^(−i 2π k Y_A/3)Φ are orthogonal ternary references. Their matching energy is measured by the same shape penalty, but the two opposite offsets have identical expectation by reality. This echoes the previous need for an oriented detector. The report's stationary common phase is a relative reference, not a perpetual autonomous tick from a global stationary state.

The physical coupling between two tetrahedra and local biquadratic self-energy are supplied, as is the SU(2) closure penalty. The flux-dependent volume coefficient itself was derived in prior bosonic tetrahedral model, not dynamically recomputed with the extra intertetra spin contact. The present eight-spin calculation freezes the local spin lengths and checks the chosen contact model; it does not solve the full fluctuating Schwinger boson gauge dynamics. Nonetheless it gives a precise operator-level link between virtual recoverable closure syndromes, quantum shape mismatch, and common/differential clock response. The analogy to forces as repair is valid for this energy susceptibility mechanism; it cannot replace a derivation of the source, distance dependence or gravitational field law.

Primary context: quantum tetrahedron intertwiner geometry https://arxiv.org/abs/gr-qc/0606074, quantum polyhedra volume and angles https://arxiv.org/abs/1009.3402, coherence-preserving spin encoding https://doi.org/10.1103/PhysRevLett.87.247902. Standalone clock.py replay passed with NumPy/SciPy/SymPy.
