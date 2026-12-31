# A positive-exchange, energetically protected exterior clock and mobile rail

Baseline: master 8bf3eaa81c36796ec2fb1b71a020cc424546eb04 Life 0.106, previous clock.md (neutral octet multiplicity and exact signed/positive exchange phase compensation), dual.md (exterior conjugate). This pass removes two supplied state-selection assumptions in controlled comparators. A six-qutrit neutral reference has an exact gapped two-dimensional ground space under strictly positive two-body SU(3) swap coefficients. Separately, the doubled antisymmetric propagation rail can be the energetically preferred one-excitation sector while maintaining a stable vacuum and exactly compensated walk.

## 1. Three-qutrit obstruction and a six-qutrit repair

On three fundamental qutrits, the SU(3)-invariant two-body operators are linear combinations of identity and pair swaps. Thus H=cI+Σ_j J_j S_j has energies c+ΣJ (decuplet), c−ΣJ (singlet), c±r (two octets), where

    r²=Σ J_j² − Σ_(j<k) J_j J_k.

To have the entire octet multiplicity qubit degenerate requires r=0, which forces all three J equal. Unless all vanish, one of the singlet/decuplet then lies strictly below the octets. No such two-local symmetric Hamiltonian can isolate both octets as its degenerate ground space; tested 100 signed-coupling spectra against the formula. One octet can be selected by a positive two-body parent with mixed swap signs:

    H_A = P_sym(3,4)+P_anti(3,5)+P_anti(4,5).

Here indices 3,4,5 are the three auxiliary qutrits and the symmetric/antisymmetric pair projectors are (I±S)/2. Its distinct eigenvalues are 1/2 (rank eight, exterior octet with S34=-1), 1 (decuplet), 2 (singlet), 5/2 (other octet). The selected octet is an SU(3) adjoint, not a single pure color.

Now add three data qutrits (indices 0,1,2). Let C_total be the quadratic Casimir of all six fundamental spins, with tr(T^a T^b)=δ_ab/2. The standard Fierz identity gives

    C_total = 3 I + Σ_(i<j) S_ij.

Take the supplied static Hamiltonian

    H = C_total + H_A − I/2.

All fifteen physical pair-swap coefficients are STRICTLY positive: one is 3/2 (34), two are 1/2 (35,45), and the remaining twelve are 1. The Hamiltonian is nonnegative by the Casimir and H_A lower bounds. They commute by SU(3) invariance. A global singlet exists between either data octet and the selected auxiliary octet because the adjoint is self-dual and its product with itself has a unique singlet. There are precisely two such ground states, corresponding to the data octet multiplicity qubit. The remaining global singlets consist of one singlet×singlet pair, with energy 3/2, and the two data octets paired with the other auxiliary octet, with energy 2. The decuplet has no conjugate decuplet in the three-qutrit auxiliary. All nonglobal-singlet sectors have total center triality zero; their smallest nonzero SU(3) Casimir is 3 (from the (1,1) adjoint, using C2(p,q)=(p²+q²+pq+3p+3q)/3). H_A−1/2≥0. Therefore the exact gap is

    Δ=3/2.

Six qutrits = 729 dimensions, diagonalization confirms rank two and gap 1.5 with these exact coefficients. This construction uses strictly positive exchange coefficients on every physical pair, not merely a positive-semidefinite parent with mixed signs. The auxiliary selects one color-screening octet; the data retains two neutral coherent multiplicity states.

## 2. Native phase control and exact erasure detection with a real spectral penalty

The data multiplicity Pauli operators from the prior pass,

    X=(S12−S02)/sqrt(3),
    Z=S01−(S01+S12+S02)/3,
    Y=iXZ,

commute with H (data swaps commute with total SU(3) Casimir and H_A), and restrict to exact Pauli matrices on the ground. Hence a native exchange rotation under H+gX has no leakage and preserves the parent penalty; pair couplings stay all positive for |g|<sqrt(3). To select one logical orientation, add (I+Z)/4 as a static preparation term. This keeps positive pair coefficients and produces the unique Z=-1 ground, with exact splitting 1/2 to the other ground state. The term can then be switched off. A supplied π/4 exchange pulse prepares Y=+1 exactly from this ground, as in the previous neutral clock reference. It does not spontaneously select an orientation with no reference interaction.

Moreover every global singlet has the same reduced one-qutrit density I/3, and all single-site matrix elements between different singlets are proportional to the Hilbert overlap by SU(3) invariance. Thus on the rank-two ground projector P,

    P O_i P = tr(O_i)/3 P

for arbitrary single-site O_i. This proves exact correction of any single *known-position erasure* (the product of errors on a given site is still a single-site operator). A single unknown-position error can be detected; arbitrary unknown-position correction is not promised. All 48 nonidentity Weyl operators, eight at each of six sites, have compression below 5.2e-16. Two-site swaps act as nontrivial logical operations, so the code has distance exactly two, encoding one qubit in six qutrits. An explicit two-site Weyl product violates scalar KL compression by norm-per-entry residual 0.37467 in the numerical ground basis. This is a passive energy penalty plus active-control compatibility result, not a distance-three fault-tolerance threshold.

There is a sharper perturbative consequence on data sites. A traceless one-site perturbation F_i sends any singlet to a global adjoint, and commutes with H_A, so H F_i P=3 F_i P exactly. Its second-order virtual shift is

    H_eff^(2) = −P F_i² P / 3 = −tr(F_i²)P/9.

No logical splitting occurs at second order for a single such data-site field, not just no first-order split. For F=diag(1,−1,0), the shift is −2/9. But two data fields F_0+F_1 produce a non-scalar second-order shift with exact eigenvalue splitting 1/3. The reason is singlet invariance twirls F_i F_j into a multiple of S_ij−I/3, and S01=logical Z on the ground. In detail the twirl is (tr F²/(d²−1))(S_ij−I/d)=(S_ij−I/3)/4 for d=3. Thus the second-order pair cross term is −S01/6 plus scalar. Exact finite-matrix checks give normalized splitting .3332600, .3333150, .33332875 at perturbations .05,.025,.0125, converging to 1/3. This identifies a genuine correlated-noise vulnerability without denying the passive gap or erasure property.

## 3. Vacuum stability and exact energetically selected antisymmetric rail

The preceding positive rail phase compensation involved two parallel swaps P and two rung swaps R. It had the exact prescribed code action but the all-polarized reference was not energetically stable under the positive swaps alone. Let N count nonzero-color physical rails, a supplied conserved occupancy relative to polarized color 0. Add a positive local chemical potential μ=4π and choose the physical (vacuum-normalized) Hamiltonian of a four-rail matching bond

    K= μ N + θ(P−2I) + (π−θ/2)(R−2I), 0<θ≤π/2.

Each swap satisfies S_ij−I≥−2(n_i+n_j), since it is zero on the joint polarized vacuum, with lower eigenvalue −2 elsewhere. Each site belongs to one parallel and one rung swap, so

    K ≥ [μ−2(θ+π−θ/2)]N = (2π−θ)N.

Hence the polarized state is the unique global vacuum and the full many-body excitation gap is at least 2π−θ. Equality is attained by the one-excitation odd-rail state on the lower bond eigenbranch. In the single-excitation sector, each transported color has:

    K_odd  = (2π)I+θσ_x,
    K_even = (4π−θ)I+θσ_x.

Thus the odd rails are energetically preferred and separated from even rails by a band gap 2π−3θ≥π/2. The exact thermal symmetric fraction conditioned on one excitation in a single bond is 1/(1+exp[β(2π−θ)]), since both branches have identical hopping spectra. This is a sector-conditioned Gibbs statement, not a full many-body thermodynamic claim. At unit duration the odd evolution is exp(−iθσ_x), precisely the phase-compensated walk with sign-reversed convention for physical exp(−iK). It is continuous in the prepared invariant subspace and all vacuum-relative phases are retained. The local chemical potential is itself 2π-periodic at the tick and does not add phase at that time.

For perfect matching layers with spatially varying angles θ, the uniform odd-band offset remains 2π while the even offset varies. The layer Hamiltonian preserves global rail interchange exactly and separately each total occupancy. In the one-excitation sector the two rail parity subspaces thus remain invariant through all supplied matching switches. The worst instantaneous interband gap remains 2π−3 maxθ. A sequence of odd layers produces the same symmetric-frame chiral interface as before, now with a common energy band separating it from the even comparator and a stable polarized vacuum throughout each layer. Three physical one-excitation ring sizes 8,16,32 cells show zero rail leakage and chiral residual near 1e−15. Full 81-dimensional four-qutrit tests at five angles independently check vacuum uniqueness, exact excitation gap and exact compensated gates. The supplied color chemical potential explicitly reduces SU(3) symmetry; a reference-free polarized vacuum is not claimed, nor is independent rail parity guaranteed for generic multiple excitations. Local errors changing rails can mix parities or shift logical information, so this is not a full fault-tolerant propagation scheme.

## 4. What was achieved and what remains

The six-qutrit construction is a genuinely SU(3)-invariant, energetically favored neutral phase reference with native in-gap control, single-site erasure correction and a calculated correlated perturbative splitting. The mobile odd-rail comparator is a positive-swap, occupancy-conserving gapped excitation sector having exact vacuum-relative propagation. They are complementary: the former screens color into a global singlet, the latter assumes polarization and occupancy selection. No native interaction has yet combined them into one autonomous coherent propagating screened excitation, selected the couplings or generated the matching schedule. No physical speed or relativistic coupling has been derived.

Primary context: exchange-only energetic suppression https://arxiv.org/abs/quant-ph/0408037; coherence-preserving encoded bits https://arxiv.org/abs/quant-ph/0012018; SU(3) trimer and adjoint VBS parents https://arxiv.org/abs/cond-mat/0701354. Standalone clock.py replay with NumPy/SciPy passed.
