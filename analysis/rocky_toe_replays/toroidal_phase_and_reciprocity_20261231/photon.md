# Quantum time of non-Abelian repair: exact coherent string screening on an open SU(2) lattice

This is an actual non-Abelian quantum-dynamical comparator to the repair Gibbs prices and their RK completion from Pass13162 / packet b. It does not infer an acoustic photon from a static cost, and 1+1 dimensional pure Yang–Mills has no transverse photon to extract. Primary context: [SU(2) loop-string-hadron Hamiltonian](https://arxiv.org/abs/1912.06133), [real-time string and hadron dynamics](https://arxiv.org/abs/2009.13969), [SU(2) hadrons on quantum computers](https://doi.org/10.1038/s41467-021-26825-4), and [Kogut–Susskind Hamiltonian](https://doi.org/10.1103/PhysRevD.11.395). The repo-scoped commit search "string breaking screening" gave no matches; prior Pass13162's Wilson-loop tests refer to a different Euclidean gauge system. This is not a claim of originality of SU(2) string breaking itself.

## 1. Actual open-chain compact gauge Hamiltonian and exact axial reduction

Consider N even sites, open boundaries, one staggered color-doublet fermion per site (two color modes), total fermion number N, plus static spin-1/2 color sources at the first and last sites. Set lattice spacing and electric coupling units so g²=1. In an open 1D gauge theory we can set the spatial links to the identity by an axial gauge transformation; the residual Gauss constraint is global SU(2) singlet. Let

    Q_x^a = (1/2) ψ_x† σ^a ψ_x + static endpoint spin (when present),
    E = (1/2) Σ_(l=0)^(N−2) (Σ_(x≤l) Q_x)^2,
    M = Σ_x (−1)^x ψ_x†ψ_x,
    T = −Σ_(x,c) (ψ_xc† ψ_(x+1)c + h.c.),
    H = E + m M + h T.

The electric energy is the exact prefix-Casimir solution of the non-Abelian Gauss law; original link variables are solved, not replaced by an Abelian field. The hopping is the axial-gauge image of the genuinely local gauge-invariant fermion transport ψ_x†U_x ψ_(x+1)+h.c. The Fock-basis fermionic signs and static spin raising operators are included. The model has no periodic holonomy and no magnetic plaquette term in one spatial dimension. Because matter number is finite, every allowed prefix representation is retained; no artificial j_max electric truncation is used. Couplings, static sources, mass, lattice and Hamiltonian time are supplied.

The executable constructs the full fixed-number Hilbert space and projects exactly to the total-color singlet by diagonalizing its Casimir in the zero-color-z subspace. It verifies that E and T commute with the total Casimir. N=2 and N=4 physical singlet dimensions with sources are 4 and 35, versus neutral dimensions 3 and 20. This is an SU(2) representation-valued recovery, not a classical path choice.

## 2. Static repair prices and center screening

For h=0, the neutral ground fills each odd site with two color fermions and leaves each even site empty; all local occupied pairs are color singlets. Its energy is −mN for m>0. With sources, the same staggered occupancy forces their color-singlet string, prefix j=1/2 on each of N−1 links, energy E_string=3(N−1)/8. Alternatively transfer one fermion from the occupied right endpoint site to the vacant left endpoint site, and couple each remaining endpoint dynamical spin-1/2 to its static source into a local singlet. Every prefix then has j=0, electric energy zero and mass penalty 2m.

These two alternatives give the exact static source cost for every even N at h=0:

    V_static(N,m)=min[3(N−1)/8, 2m].

Proof: the unexcited matter mass sector is unique in its occupation and imposes the first string energy. Every other occupancy costs at least 2m relative to the neutral mass minimum, and E≥0. Both bounds are attained by the described string and screened states. Their crossing mass is m*=3(N−1)/16.

The representation selection is exact: a fundamental hop changes prefix spin only by j→j±1/2, with electric energy increments (j+3/4)/2 or (−j−1/4)/2, respectively. The center charge (−1)^(2j) distinguishes the two. With only integer-spin dynamical charges a single external half-integer charge at the left enforces half-integer prefix spin on every interior cut until the opposite external source; each electric link then costs at least 3/8. Fundamental dynamical charges can change this center parity and remove the string. This is an operator statement about the electric sector, not a proof of the interacting potential for arbitrary additional energy terms, nor a conclusion on 3+1 non-Abelian confinement. It clarifies why screening depends on the allowed representation content, not just the repair scalar price or number of charge labels.

## 3. The exact local quantum transition length governs screening time

The minimum of two static energies contains no time law. The local hopping term T gives it.

The two crossing configurations differ by one net fermion transported from right endpoint to left. For every interior cut, their prefix fermion numbers differ by one. Every elementary term in T changes the prefix fermion number across at most one cut, so every product of fewer than N−1 hops has exactly zero string-to-screened matrix element. Insertions of H0 resolvents or mass/electric terms cannot change local occupation numbers. This proves the leading offdiagonal order is at least N−1 for any even N, not a fitted power.

At the bare crossing h=0, the degenerate ground subspace is spanned by the string and the fully screened vectors, with other states higher. Let R=Q(E_*−QH0Q)^−1Q, Q orthogonal to these two. Leading coherent mixing between them is given by h^L ⟨screen|T(RT)^(L−1)|string⟩ for L=N−1 if nonzero. Diagonal shifts move the avoided crossing (the mass is tuned in the tests); fewer-hop offdiagonal terms remain forbidden for all masses, so the leading coefficient is not generated by the crossing shift. In these finite examples the leading nonzero coefficient is computed exactly:

    N=2: |⟨screen|T|string⟩|=1/√2,
         Δ_min=√2 h+o(h).
    N=4: |⟨screen|T R T R T|string⟩|=8√2/9,
         Δ_min=(16√2/9) h³+o(h³).

The exact arithmetic certificate uses the original integer Fock-spin basis. At the rational bare crossing 16(H0−E_*) is an integer matrix. The normalized string and screened vectors are respectively integer vectors divided by √2 and by 2. The code constructs rational spectral-projector polynomials in 16(H0−E_*) to evaluate the resolvent on every encountered vector; the exact annihilating polynomial identity is checked before each use. The scaled unnormalized offdiagonal numerators are exactly 2 for N2, and 0,0,32/9 for the three successive orders of N4. This supplements the floating spectral calculation, rather than inferring those coefficients from a fit.

The local-cut selection rule gives a lower bound on required coherent repair order, not proof that its coefficient is nonzero or uniform at arbitrary N. Additional intermediate degeneracies, resonant matter channels, nonperturbative dynamics, or a bath can change large-distance screening time. No universal causal maximum speed or external clock origin is inferred.

## 4. Actual dynamical test

For five hopping rates h=.2,.1,.05,.025,.0125, the full source Hamiltonian's two lowest level gap is minimized by tuning the mass near m*. Start in the bare string, evolve under the entire Hamiltonian at that tuned mass for time π/Δ_min, and calculate the fully screened state's probability (no artificially isolated two-level simulation).

At h=.0125:

* N2: tuned mass .18743495, gap .0176798941, gap/h=1.41439153 (exact leading √2), coherent half-period 177.692956; screening probability .9996216140.
* N4: tuned mass .56235119, gap 4.91092289e−6, gap/h³=2.51439252 (exact leading 16√2/9), half-period 639715.32879; screening probability .9990665169.

At these same couplings, the longer string takes ~3,600 times as long to screen coherently despite the static screened configuration being allowed and energetically competing. This is an actual quantum bottleneck of ordered local repair amplitudes. At h=.05 the respective gaps .07085259 and .00031472895 yield the same limiting linear/cubic scaling; the residual higher-state occupation accounts for the departure from exact unit screening. The neutral-sector source energy is also independently calculated at each avoided crossing.

The ten full spectral/dynamical scans and four exact h=0 static controls pass, as do the global color, integer matrix and rational perturbation checks. Smaller-gap N=6 exploratory scans were not retained because ordinary floating mass minimization becomes inadequate relative to the h^5 scale; no unsupported coefficient is reported.

## 5. Consequence for forces as error correction

Gauss specifies which repairs are permitted; representation content decides whether a string can be screened at all; electric Casimir and mass set the energy competition; and the *local quantum Hamiltonian* decides the transition amplitudes and time. These are four logically distinct layers. In a stochastic RK completion of the same static probability ensemble the response would reflect classical relaxation, not the coherent resonant oscillation just tested. This explicit non-Abelian comparator is evidence that summing allowed repairs or choosing the cheapest one does not by itself supply the physical time law.

The model is a controlled open-chain SU(2) example, not a derivation of SU(3) QCD, production-rate phenomenology, 3+1 tensor response or a compact acoustic pole. A further route is a genuine 2+1/3+1 local matter+plaquette Hamiltonian retaining representation-resolved screening and simultaneously passing the transverse spectral test of earlier packets. That quantum mechanism must be selected from the native exchange law rather than assumed.

Replay: OPENBLAS_NUM_THREADS=1 python photon.py
