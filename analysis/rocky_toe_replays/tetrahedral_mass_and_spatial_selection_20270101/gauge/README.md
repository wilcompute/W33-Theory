# Gauge response, junction statistics and staggered-carrier virtual rings

Four independent replay modules extend the prior native env3/spin-half link/light carrier construction. Run with NumPy/SciPy:

```
python junction_statistics.py
python relative_gauge_response.py
python staggered_ring.py
python mixed_staggered.py
```

The copied `light_link.py`, `native_basis.py`, `cayley_u1.py`, and `cayley_winding.py` are unchanged dependencies from the preceding native gauge pass; they are not counted as new experiments. All results are finite-model statements or exact algebraic identities, not a demonstrated interacting continuum photon or TOE.

## 1. Fermion exchange around a junction without an underlying spatial cycle

For a star of degree d, constrain each leaf's matter occupation plus its outward link bit to one (up to orientation convention), so all incident link bits follow occupancies. Fix k particles on center plus leaves. The center-empty and center-occupied sectors identify with exterior grades k and k−1 on d leaves. The signed fermion hopping block is interior multiplication by the all-ones vector, T=ι_v, on the exterior algebra. Hence the CAR identity T T†+T†T=dI gives the full Hermitian star H³=d t²H. Its nonzero eigenvalues are ±t√d, each of multiplicity binom(d−1,k−1); the remaining multiplicity is binom(d,k)+binom(d,k−1)−2 binom(d−1,k−1). The bosonic unsigned inclusion block instead has singular values t√[(k−j)(d−k+1−j)] with multiplicity binom(d,j)−binom(d,j−1), j=0,…,min(k−1,d−k), from the usual Boolean subset up/down algebra. Thirty-five integer/spectral controls (d=2,…,8, k=1,…,d).

A degree-three active star with two fermions has six allowed configurations and a closed six-hop exchange history. It returns every occupancy and electric bit yet carries a negative CAR sign. This cannot be screened by a configuration-basis rephasing. A closed walk on the Gauss configuration graph must flip each link an even number of times, so a walk of length at most six uses at most three distinct physical edges. Supports contained in paths or disconnected edges cannot exchange fermions. The only six-step negative processes on a simple bipartite graph are these three-arm exchanges, when the local Gauss constraints permit all six configurations. Each active configuration-star occurrence gives two oriented negative histories. No negative closed walks occur at orders two or four. Thus Tr(H_B^6)−Tr(H_F^6)=4N_active in units t=1; the trace coefficient is basis-independent.

| Open native box | Gauss states | Active occurrences | Negative oriented histories | Ground energy E_F−E_B (units t) |
|---|---:|---:|---:|---:|
| 2×2×2 |108|0|0|0 (numerical 3.55e−15)|
| 3×2×2 |9,792|39,240|78,480|0.29749011476|

Exact trace-six difference 156,960 and 6,540 unoriented negative cycles in the larger box. BFS verifies sign balance in the small cube, and an exact conflict in the larger connected graph; Perron–Frobenius then gives strict positivity of the ground-energy penalty. No sign obstruction appeared at leading order on the small cube, so its favorable sign-free results do not extrapolate to the next native volume. This is a quantum-link manifestation of the graph braid group fact that trivalent junctions already permit exchange even on a tree. See Byung Hee An and Tomasz Maciazek, [Geometric Presentations of Braid Groups for Particles on a Graph](https://arxiv.org/abs/2006.15256), for the independently established topology (our Gauss and moment census is specific here).

## 2. Static matter twist can be completely screened despite an O(t) current sum

Take H(a) = T(a) + λ P, where T(a) is the actual first-order light CAR hop on dynamical spin-half links with an externally imposed Peierls phase a_e, and P=Σ_p(W_p+W_p†) is the labelled heavy-only ring comparator. Define D=Σ_e a_e E_e. Every matter hop changes E_e by exactly ±1, so T(a)=e^(iD) T e^(−iD). It follows that H(a) is unitarily equivalent to T+λP(−curl a). At λ=0, **all** static relative matter twists are exactly isospectral, whether flat or curved. At λ≠0, all flat twists remain exactly isospectral, even those that could not be a vertex-gradient phase if the graph were periodic.

For a real ground vector of T+λP, taking the expectation of its conjugated comparator yields the finite-volume, all-coupling variational bound

E_0(a)−E_0(0) ≤ |λ| Σ_p[1−cos((curl a)_p)],

since the norm of W_p+W_p† is one for spin-half. This upper bound does not assert nonnegative curvature; positive static relative matter response, when present, is bounded quadratically by |λ|Σ_p(curl a)². For a supplied heavy-only λ/t=33/470596 (at t/J=1) the bound is microscopic even when the light hopping current sum is O(t).

For λ=0 or curl-free probe define J=i[D,H], K=−[D,[D,H]], excitation gaps ω_n>0. Then ⟨n|J|0⟩=−iω_n⟨n|D|0⟩ and

⟨K⟩=2 Σ_n ω_n |⟨n|D|0⟩|²,

with exactly equal zero-frequency paramagnetic weight. The Matsubara response is

K(iν)=2 Σ_n ω_n |⟨n|D|0⟩|² ν²/(ω_n²+ν²).

It is nonnegative and generally nonzero at finite frequency despite zero static stiffness. The time-dependent unitary moving a phase to P also contributes an electric drive proportional to dot D. This distinguishes the leading dynamical matter oscillator response from a positive static photon stiffness; it does **not** equate the external relative twist response with the internal gauge field's stiffness, prove absence of a photon, or account for all higher-order mixed heavy/light terms. 

Verified for both 108- and 9,792-state boxes, uniform x and transverse a_y=x/(L_x−1) probes, λ/t=0,33/470596,0.01, twists 0.07,0.4,1.2 and imaginary frequencies 0.1,0.3,1,3. Ward static residual ≤1.74e−14. Representative transverse phase θ=.4, λ=.01 gives ground energy shifts .00008068867 and .00015808964 t. The native ring ratio gives only O(10⁻⁶)t trial shifts. Reference: Wiese, [Quantum Link Models: A Resource Efficient Approach](https://arxiv.org/abs/2107.09335), and Banerjee et al., [Atomic Quantum Simulation of Dynamical Gauge Fields Coupled to Fermionic Matter](https://arxiv.org/abs/1205.6366). These establish the broader framework; they do not imply this particular conditional twist result.

## 3. Staggered matter can induce the same magnetic ring, with an analytically controlled gap

Supply a staggered positive charge excitation penalty Δ times the number of occupied originally empty sublattice sites. At fixed half filling each matter hop from the reference occupancy creates one pair, cost Δ. Let P0 project onto the complete reference-occupancy Gauss ice, Q=1−P0, T the signed hopping (unit operator coefficients), and A=QTP0. Then W=A†A=aI, where a is the number of initially allowed light links; a is constant in each fixed-divergence reference ice. Every nonzero first-hop state has gap Δ. The matrix B=QTQA only lands on states with two distinct particle–hole pairs, gap 2Δ. The canonical second/fourth-order coefficients reduce to

H₂=−(t²/Δ)W,

H₄=(t⁴/Δ³)[W²−B†B/2].

This follows directly from the fourth-order projected expansion; the normalization term is W² as W is scalar. Nonreturning two-hop histories use disjoint bonds. Disjoint first-hop pairs contribute 4 to the diagonal of B†B. The diagonal fourth-order coefficient is a+2b, b the number of allowed pairs sharing a vertex; these counts depend only on the local fixed divergence in reference ice. An off-diagonal four-step square flip requires alternating occupied/empty sites, an exchange of two indistinguishable fermions, and three virtual denominators (Δ,2Δ,Δ). Four orderings with the same CAR sign give a **positive 2t⁴/Δ³ plaquette coefficient**. Squares are the only nontrivial length-four simple loops in these bipartite boxes.

Exact integer matrix certificate 2H₄ Δ³/t⁴ = 2(a+2b)I+4P_square, where P_square is the actual previous pure-heavy ring adjacency restricted to P0.

| Gauss space | Low ice states | initially allowed links | adjacent pairs | diagonal coefficient | ring matrix entries |
|---:|---:|---:|---:|---:|---:|
|108|9|4|0|4|24|
|9792|54|10|8|26|246|

Also compared the four lowest exact spectra to fourth-order predictions at t/Δ=.02,.04,.08; the normalized remainder error decreases quadratically as the ratio shrinks, consistent with sixth-order corrections.

**Connection to the full native env3 theory.** The previous native heavy virtual coefficient is +33t⁴/(470596J³). Adding a staggered light occupancy gap preserves the heavy parent Hamiltonian, as uniform occupation commutes with it. For a fourth-order off-diagonal square flip, each square edge must flip exactly once; a partial assignment of the four edges to light versus heavy cannot preserve each site's final uniform occupancy, since a degree-one light-edge endpoint would alter it. Thus every off-diagonal square history is either purely heavy or purely light. Their leading *off-diagonal* ring coefficients add, giving 33t⁴/(470596J³)+2t⁴/Δ³, assuming the same microscopic hopping strengths for both species. The mixed diagonal terms can also be derived.

Every closed fourth-order heavy/light mixed path uses two hops of each species. For each species to return to its initial site's occupancy, its two edges must be identical and reversed. If the heavy edge differs from the light edge, these are independent link operators even if they share a vertex: the onsite Hamiltonian factorizes on the uniform versus transverse orbitals, even fermion bilinears commute on the disjoint orbital species, and intermediate gaps are additive. Their connected contribution cancels the normalization subtraction. Thus only one-edge mixed contributions remain.

Let A=28J and w=12/7 denote the exact single heavy-hop gap and squared matrix-element norm from the prior native parent. If the initial arrow allows a light hop, only the virtual ordering L,H,H,L reaches a simultaneous excited state without returning to the low sector or violating spin saturation. Its subtraction is w/[Δ²(Δ+A)]. The normalization term is w[1/(Δ A²)+1/(Δ² A)]. The mixed contribution per initially allowed light edge is therefore

C_allowed = w[1/(Δ A²)+1/(Δ A(Δ+A))].

If the initial arrow forbids the light hop, only H,L,L,H is permitted. No mixed normalization term occurs, giving

C_forbidden = −w/[A²(Δ+A)].

Both are in units multiplying t_H²t_L². The exact rational coefficients are verified against the full native two-cell Hamiltonian resolvent (3,920 allowed and 2,842 forbidden configurations, Δ/J=1,7,28,56), residual ≤2.21e−16. At Δ=28J, the numbers are +0.0001171386922/J³ and −0.00003904623074/J³. Counts of allowed and forbidden light hops are fixed throughout the original ice, so the mixed diagonal is a scalar. Combining with the previous pure-heavy coefficient and pure-light certificate yields a complete leading fourth-order gauge effective operator **after scalar subtraction**, with positive ring λ=33t_H⁴/(470596J³)+2t_L⁴/Δ³. This uses fixed-divergence staggered reference ice and the supplied species-conserving uniform/transverse Hamiltonian. It does not prove the mixed dynamical Coulomb phase, derive the staggered charge gap, establish a volume-uniform perturbative expansion, or recover mobile low-energy massless matter. Gapping the uniform mode can enhance the ring coefficient, but obtaining simultaneously mobile chiral matter and a volume-uniform transverse photon pole remains open.

The prior native comparator lives in the preceding `gauge/README.md` and `light_link.py`; older `constrained_geometry_20261230/induced_response.md` used distinct supplied ring/dimer mediators. Here the light matter and the electric registers are those of the existing elementary native hop. The perturbative emergent-U(1) route has precedent in Hermele et al., [Pyrochlore photons](https://arxiv.org/abs/cond-mat/0305401); its lattice and perturbative order are not the present model.

## Boundaries and independent followups

- Compute the gauge-*internal* transverse response on a sequence of periodic boxes at fixed coupling; separately track diamagnetic and dissipative spectral weight, not just a curl f-sum.
- Allow spin S>1/2, where electric coefficients arise at second order. Compare actual dynamical light matter with the saturated spin-half limit, preserving local Gauss constraints and CAR junction signs.
- Derive a genuinely chiral matter sector with anomaly inflow and dynamical gauge links; test whether mirror removal survives the very different screened static vs dynamical current regimes.
- Determine whether a bare or generated electric stiffness stabilizes the now completely evaluated fourth-order positive ring ice, and whether sixth-order mixed paths induce configuration-dependent diagonal terms.
- Treat graph-braid frustration as a possible physical discriminator between bosonic and fermionic carriers, not a proof that statistics are derived: the CAR representation was an explicit input.
