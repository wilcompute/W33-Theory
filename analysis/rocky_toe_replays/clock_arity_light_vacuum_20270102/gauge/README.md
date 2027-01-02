# Finite-spin compensation, geometric parity and a reciprocal tube test

Five new replay modules:
```
OPENBLAS_NUM_THREADS=1 python star_balance.py
python completed_star.py
python alternating_path.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python ice_tube.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python reciprocal_tube.py
```

The last imports the physical tube enumerator defined in the fourth. All calculations use NumPy/SciPy or Python exact rational arithmetic; the longest finite sparse spectra are the tube controls, so allow tens of seconds. Floating spectra are checked with explicit tolerances, not bitwise cross-platform equality.

The earlier native Cayley sea gave transverse removal/addition gaps 16J and 12J, exact heavy virtual gap 28J, one-direction squared norm 12/7, and spin-half ring coefficient λ=33t⁴/(470596J³). The prior paired ±Δ odd mediator path produced charge-one transport but the controlled weak-rotor common cone required very large representation spin. Here we look at actual spin-1/2, use the native gaps, and explicitly test where the finite compact interacting dynamics defeats the bare speed argument. Repository searches (paired native gap 12 16 charge, spin half cubic ice transverse pole, odd degree Gauss half filling) recover older native Ward and finite-link/RK controls; relevant immediate predecessors are the recent gauge packets, in particular jan1s paired-path and prior finite_link_spectra_and_curved_refinement/ice_spectral.md. Primary literature: [Hermele, Fisher and Balents' compact gauge spin-ice construction](https://arxiv.org/abs/cond-mat/0305401), [Wiese's quantum-link review](https://arxiv.org/abs/2107.09335), and the [Benton et al. spectral theory](https://arxiv.org/abs/1204.1325). The last is a spin-ice lattice theory and is not a proof that the present cubic spin-half tube is a bulk Coulomb phase.

## 1. Native 12:16 gap ratio cancels two different perturbative mass orders

Take a retained single fermionic orbital n∈{0,1} on a degree-six vertex with paired positive/negative high orbitals on every incident edge. Let b∈{0,1} be the staggered Gauss background, and orient all incident electric values outward. The constraint is Σ E_e=n−b. Since E_e=±1/2, the number of allowed first hops is

    k(n=0)=3+b,     k(n=1)=4−b.

For n=0 the initially filled high branch can hop into the low empty orbital; for n=1 the low occupied orbital can hop into an initially empty high branch. The leading correction is −k t²/Δ_n. Choose particle/hole excitation gaps

    b=0: Δ_+=16J, Δ_−=12J,
    b=1: Δ_+=12J, Δ_−=16J.

This is exactly the unordered native removal/addition pair, with the complementary assignment on the two sublattices, not a continuously fitted gap ratio. Its realization as paired mediator orbitals is still supplied. Both occupations have Δ_n=4J k and hence the same order-t² energy −t²/(4J). The compensating ratio 4:3 emerges from the sixfold coordination and the spin-half saturation rule.

The order-t⁴ cancellation is independent. In the isolated retained-plus-six-paired-leaf star, each first-hop state has gap Δ_n and can create a second excitation on any of (7−k) distinct allowed nonreturn branches (including the other orbital on the same leaf). The gap of each such state is Δ_++Δ_−=28J. The exact fourth-order Rayleigh–Schrödinger result is

    t⁴ [k²/Δ_n³ − k(7−k)/(Δ_n²(Δ_++Δ_−))]
    = t⁴/(448J³),   for k=3 and k=4.

The positive first term is the normalization subtraction evaluated with the appropriate sign; there is no fitted denominator. Full finite CAR/Gauss sectors have 419 or 448 states depending on n,b. Exact rational series to order 12 independently verify both coefficients. The first difference occurs at order six:

    E_(k=3) − E_(k=4) = −t⁶/(946176 J⁵)+O(t⁸).

The local light-sector mass is therefore postponed beyond the leading order-five odd charge hop. This is a useful mass-hierarchy mechanism but not by itself a full lattice cancellation.

## 2. Actual mediator tails need a coordination repair

A bare odd mediator path adds a fourth-order excursion: after the first hop, the particle or hole can propagate one more edge and return. In spin-half ice the next edge need not align, introducing a configuration-dependent term at an order earlier than the intended charge transfer. We explicitly tested that failure.

Repair each first mediator's onward coordination by supplying same-species paired high-orbital stubs on all five other fine physical edges. Stubs belonging to different arms are distinct orbitals even when their sites coincide. This prevents a fine four-step light loop through two different retained arms, which would otherwise generate a competing local Wilson coefficient. The one designated straight branch continues to the actual coarse path; other stubs stop. The high gap alternates 12↔16 between consecutive steps.

The first mediator initially has zero divergence. After the first allowed hop its charge changes by ±1, and Gauss plus spin saturation makes the number of allowed onward hops exactly three after excluding the return to the retained site. In the completed architecture there is therefore an additional scalar fourth-order excursion

    −3 k t⁴/(Δ_n² Δ_alt) = −t⁴/(256J³),

which is independent of k=3,4. Combining with the isolated star,

    E₂=−t²/(4J), E₄=−3t⁴/(1792J³)

for both n and b. Exact CAR two-hop enumeration with independent randomly chosen admissible electric reference configurations checks 400 completed and 400 uncompleted configurations. The completed result is identical in every case; the uncompleted result takes multiple rational values, as the original bare path argument missed.

This requires the supplied orbital/stub geometry. Adding unrestricted high/high hopping on a fine lattice instead of these separate stubs would allow a four-step closed light circulation around a plaquette touching a retained vertex, with negative coefficient −t⁴/(Δ_n²Δ_alt). Its magnitude can exceed the positive heavy ring and frustrate the assumed π-flux background. The repair is substantive rather than ignoring such terms.

## 3. Exact odd paths using the alternating native gap pair

Along an N-link path with odd N between the complementary retained sublattices, alternate + branch gaps 16,12,16,12,… and swap the − branch gaps. Since N−1 is even, the two oriented virtual trajectories have equal product (12·16)^((N−1)/2) J^(N−1). They add with the same CAR sign at the first possible transfer order:

    h_N = −2t^N/[(12·16)^((N−1)/2) J^(N−1)].

As before, actual spin-half links with initial E=+1/2 and final E=−1/2 have unit midpoint ladder factor. Every link must flip at least once before endpoint transfer. Exact physical Gauss sectors and rational signed virtual amplitudes verify all earlier orders vanish, and the leading coefficients are:

| N | Physical states | h_N J^(N−1)/t^N |
|---:|---:|---:|
|3|18|−1/96|
|5|162|−1/18432|
|7|1458|−1/3538944|
|9|13122|−1/679477248|

These isolated path controls certify off-diagonal coefficients only. Their endpoint diagonals need the completed sixfold environment in Section 2. The unequal alternating gaps do not automatically retain the previous separate reflection/particle-hole even-path obstruction; the new calculation concerns odd N.

## 4. The heavy field generates a real charge penalty, not a free critical point

Let q=n−b. The previous native exact fourth-order heavy diagonal adjacent-arrow coefficients were c00=33/672280, c01=−879/9411920, c11=1/16807, in units t⁴/J³. At a sixfold vertex the plus-arrow count is 3+q. The diagonal polynomial is

    C(q)=c00 binom(3+q,2)+c11 binom(3−q,2)+c01(3+q)(3−q).

The linear term sums to zero for a zero-total-charge periodic system or fixed zero-net-charge boundary; a convention exchanging arrow signs only reverses this linear term. The q² coefficient is exactly (c00+c11−2c01)/2=139/941192.

The prior actual mixed heavy/light same-link calculation gave, with A=28J, w=12/7,

    C_allowed = w[1/(Δ_n A²)+1/(Δ_n A(Δ_n+A))],
    C_forbidden=−w/[A²(Δ_n+A)].

Different-link mixed paths cancel by additivity of heavy/light species excitation energies and commuting even bilinears (the distinct native uniform/transverse species are assumed). There are k allowed and 6−k forbidden links. Substituting Δ_n=4J k gives a charged-versus-neutral difference +9/(301840 J³) at fourth order. Combined with the heavy coefficient,

    μ = (18377/103531120) t⁴/J³,
    μ/λ = 18377/7260 = 2.53126721763.

Thus the compensated light architecture does **not** produce massless matter automatically: the heavy exchange and its mixed paths produce a positive local charge-squared energy. Its normalization is not a separate fit. More complete orbital realization and higher-order terms remain necessary.

The bare N=5 frozen-background physical velocity scale would be 2N|h_N|. Relative to the pure heavy ring λ,

    2N|h_5|/λ ≈ 7.7368(t/J).

A value t/J≈.13 gives order-one relative speed without enormous spin. But λ is a microscopic ring coefficient, not the actual photon velocity, and the staggered charge penalty is comparable to it. This is a scale-proximity diagnostic, not common-cone proof.

### Odd coordination as a symmetry repair

An odd-coordination retained vertex can support half-integer div E literally with spin-half links, allowing b=1/2 and q=n−1/2=±1/2. For z=7 the active count is exactly four for either occupation. Equal paired detunings can be used, for example Δ=14J (supplied midpoint). The local particle-hole transformation exchanges the two reference Gauss sectors and orbital branches, so their full spectra coincide at all t. Exact two 1257-state controls confirm both occupation series through order 12 and the lowest energies at five t values; E₂=−2/7 and E₄=+1/343 in the respective J units. Heavy fourth-order q² is now a constant and the same-link mixed coefficient has equal active counts. Linear q terms vanish for a neutral set of equivalent retained vertices.

One possible geometry is to add a separate longer auxiliary path for each pair in a matching of coarse retained sites, making the retained degree odd while internal degrees remain even; use distinct auxiliary vertices rather than parallel links (which would generate unwanted two-step cycles). This is a proposed geometry, not yet a tested extended lattice. Auxiliary paths introduce private slow flux sectors, may disrupt spatial isotropy, and fixing their flux can itself break particle-hole. The local odd-coordination theorem does not establish a unique symmetric ground or massless extended particle.

## 5. Actual finite spin-half transverse spectral test

To test rather than assume a photon, enumerate the exact Gauss space of a three-dimensional-shaped tube with 2×2 open transverse cross-section, periodic axial length L, and fixed axial electric winding zero. Each transverse layer is a square with circulation-compatible boundary offset. Row-transfer enumeration is exact. The pure ring kinetic sign can be made negative by fine link rephasing because uniform π plaquette sign is compatible with this open transverse, singly periodic topology. The translation-invariant sign-free ground and momentum-q projected Hamiltonian are independently constructed. Two orthogonal transverse electric probes sum corresponding fine edges at momentum q=2π/L. The exact low spectral eigenvectors give the first visible pole and its fraction of total normalized spectral weight.

| L | Physical states | first visible ω/λ (both polarizations) | spectral weight (approx.) |
|---:|---:|---:|---:|
|3|276|2.35048896281|.738|
|4|1682|2.42204832063|.985|
|5|10572|2.13024355677|.917|
|6|67082|2.12638748281|.96|

The two polarization frequencies agree within numerical error, but they do **not** approach zero in proportion to shrinking q over these sizes; the apparent gap remains order λ. This is negative evidence against identifying these finite modes as the desired acoustic pole. Thin open cross-sections can give transverse gaps and cannot test the isotropic three-dimensional thermodynamic phase. Prior pure higher-form sheet LSM bounds also do not imply a pole of these local probes.

## 6. Actual reciprocal fine-link odd-string charge test, and suppression bound

Use the same fine gauge geometry with open axial length N+1 and fixed external end flux, two retained orbitals at opposite ends of one axial string, one fermion total, neutral staggered reference, and the transferred dipole sector. Add the actual fine ring adjacency in both charge sectors, the generated penalty 2μ in the transferred sector, and the coherent odd-path operator h_N: a string transfer is allowed iff all N fine electric bits can be flipped consistently. The reverse operation is its adjoint. This is a compact spin-half **reciprocal effective Hamiltonian** with actual charge and field quantum degrees of freedom, not a frozen link or imposed background. It depends on the leading coefficients derived above and is not the complete microscopic Hamiltonian at finite t/J.

| N | neutral Gauss states | dipole Gauss states | allowed string transitions | magnetic-only dipole cost / λ |
|---:|---:|---:|---:|---:|
|3|341|57|48|2.48344179071|
|5|13825|1407|768|3.39078329275|

For N=5 the generated dipole penalty is 5.06253443526 λ in addition to the magnetic energy difference. At ε=t/J=.1, |h_5|/λ=.07736808186 and the exact finite ground transferred-charge probability is only 1.550406×10⁻⁶. At ε=.2 the corresponding probability is 6.207096×10⁻⁶. The N=3 control, with much faster matter hopping relative to λ, mixes substantial charge (~1/2). Lanczos spectral diagnostics are saved with Ritz residuals; these are finite spectral approximations and the largest-residual values are not certified sharp poles.

A simple exact nonperturbative theorem explains the small transfer in the N=5 finite system. Write the block Hamiltonian as H0 on neutral configurations, H1+2μ on transferred charge configurations and τX between them, where X is the partial permutation flipping the available string. With δ=e1+2μ−e0>0 and ground E≤e0, the transferred block satisfies

    g_1=−τ(H1+2μ−E)^−1 X g_0,
    ||g_1||² ≤ (τ/δ)² ||Xg_0||².

If s=||Xg_0||²/||g_0||² is the conditional ground string availability, this gives

    p_transfer ≤ [(τ/δ)² s]/[1+(τ/δ)² s].

That bound is checked directly. This shows why the bare path hopping rate and fine ring rate being numerically comparable does not suffice: the charged block cost and availability of the entire coherent string matter. The result is a finite-geometry counterexample to the optimistic bare cone comparison, not a general confinement theorem or a bulk photon exclusion.

## Next decisive tests

- Implement the odd-coordination half-background repair on a complete three-dimensional periodic geometry, including full auxiliary-link dynamics, and determine whether the mass term remains absent.
- Construct wider cross-sections for the actual spin-half ring to distinguish transverse confinement from bulk Coulomb correlations, and measure charge-string availability together with a true small-q pole.
- Derive the needed native-paired branch orbitals and coordination completion from a common microscopic parent, rather than choosing them by hand.
- Prove a volume-uniform effective expansion on the resulting sparse retained network. Order matching alone is insufficient and higher-order terms may modify generated magnetic signs.
- Establish an interacting anomaly-free chiral carrier; none of the present finite vectorlike path controls supplies mirror removal.

**Spectral portability refinement.** A fixed-number sparse low-eigenvector block could truncate degenerate momentum multiplets and return arbitrary shares of their probe residue. The registered pure-ice calculation now uses fully reorthogonalized probe-seeded Lanczos (72 and 108 steps for the large sectors), compares the first three visible poles and restores the exact equality of the two transverse residues. Lowest eigenfrequencies are unchanged. For the reciprocal tube only the exact ground-state spectral moments are reported; short-Crylov higher Ritz vectors had substantial residuals and are not treated as resolved poles. The reciprocal Schur transfer-probability bounds, actual transferred charges and ground gaps are unchanged.

The reciprocal sparse eigenvalue solve also now uses two deterministic nonsymmetric starting vectors and a larger Krylov subspace, comparing the first two levels independently. A uniform starting vector can remain in a proper symmetry sector and skip the globally first excitation; the cross-platform discrepancy in that diagnostic exposed exactly this issue. The selected ground state, static charging energies, Schur charge-transfer bounds, and low-density conclusion remain unchanged.
