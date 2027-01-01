# Winding-sector virtual histories, a higher-form ice obstruction and joint current response

Three new standalone replay modules (NumPy/SciPy for the last two):
```
python winding_cycles.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python sheet_twist.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python joint_response.py
```
The unchanged `light_link.py` is the previous native light Gauss-space dependency, not a fourth experiment.

Repository comparison: searches at fa00457ed719165b7ff4966e73e16cdf30b04f15 for higher-form LSM, sheet twist ice, staggered ring Lucas, and joint matter/ring Ward found prior ordinary LSM for neutral mirror cells in Life's local causal phase-seam section, earlier finite response Ward identities, and the pinned coset-Higgs winding-order argument in analysis/2026-11-29_winding_order_tetrahedral_Ward.md. The immediately preceding gauge packet supplied the native heavy coefficient +33t_H^4/(470596J^3), signed light junction census, and all mixed fourth-order coefficients for a staggered gap Δ. The latest parallel Life 0.212 commits concern tetrahedral mass and spatial selection, while Pass 13203 concerns the SU(5) two-cubic model; none is the scope of these new computations. The new results below specialize to the actual spin-half charge-conserving link/hop construction, and distinguish a static winding barrier from a physical massless mode.

## 1. Pascal and Lucas numbers in exactly the same virtual Wilson process

Consider an oriented even simple cycle of length 2m with reference filling of alternate sites. Supply a charge gap Δ for occupying initially empty sites. Each link of the cycle has the arrow permitting the oriented hop. A complete cycle flip changes all its electric bits while returning matter occupancy. At the shortest order 2m, every edge is used once; no proper intermediate subset is in the original matter-occupancy sector.

There are m birth hops, which move an initially occupied site to the next empty site, and m death hops, which move an initially empty site to the next originally occupied site. A death hop is permitted precisely when its two adjacent birth hops have both occurred. The intermediate excitation cost is Δ times the number of births minus deaths. Thus the partial histories are precisely the ideals of a cyclic two-level poset.

Counting legal partial histories, not weighting or ordering them: choose any binary birth-status cycle b. Then there are two possibilities for each death with b_i=b_(i+1)=1, and one otherwise. Consequently the number of partial subsets is

    tr([[1,1],[1,2]]^m) = φ^(2m) + φ^(−2m) = L_(2m),

the even Lucas number! The exact count includes empty and full ideals but no impossible state. It measures the size of the virtual-history space, not a derived physical constant.

The quantum transition coefficient weights each ordered history by its actual inverse cumulative excitation costs. Its sign is (-1)^m: the final particle permutation is one m-cycle, so CAR contributes (-1)^(m-1), the 2m bare negative hops contribute +1, and the 2m−1 negative perturbative denominators contribute −1.

To derive the rational magnitude in closed form, consider the free staggered fermion on the same ring with external phase φ (use a different symbol from golden ratio in this expression). Its filled negative band is exactly

    E(φ) = −Σ_(k=0..m−1) sqrt[(Δ/2)²+2t²+2t² cos((2πk+φ)/m)].

The first possible nonconstant Fourier term is at order t^(2m). Expanding the square root, summing the roots of unity and extracting the coefficient of exp(iφ) gives

    −(Δ/2) m binom(1/2,m) (4t²/Δ²)^m
    = (-1)^m binom(2m−2,m−1) t^(2m)/Δ^(2m−1).

At this first winding order, every virtual path contributing to exp(iφ) uses each oriented edge once. Every one of those paths is exactly allowed by the spin-half link arrows and the virtual matter cost. Hence the frozen-ring calculation extracts the **same coefficient as the dynamical spin-half off-diagonal ring process** at its first order, rather than substituting the frozen problem for the dynamical one at arbitrary coupling. No lower-order normalization term contributes to the nontrivial cycle because its support cannot wind.

| Cycle length | Directed ring coefficient in t^(2m)/Δ^(2m−1) | Lucas partial subsets |
|---:|---:|---:|
|4|2|7|
|6|−6|18|
|8|20|47|
|10|−70|123|
|12|252|322|
|14|−924|843|
|16|3432|2207|
|18|−12870|5778|
|20|48620|15127|
|22|−184756|39603|
|24|705432|103682|

Exact signed CAR and unsigned rational denominators are enumerated independently by subset dynamic programming through 24 edges. This yields a concrete result tying the central binomial (Pascal) and even Lucas (golden-ratio) sequences to two different mathematical aspects of the **same** exchange process. Asymptotically the coefficient magnitude is

    binom(2m−2,m−1) t^(2m)/Δ^(2m−1)
       ∼ Δ (2t/Δ)^(2m)/(4 sqrt[π(m−1)]).

No fit of geometric energy hierarchy is used; Δ and primitive t are supplied.

### Winding protection and the distinction between matter and gauge dynamics

On a periodic lattice, each species' final occupation is restored in the low staggered subspace (heavy transverse occupation separately from the uniform light mode). The signed spatial net hop histories are therefore integral cycles separately for each species. A nonzero change of a harmonic electric sheet flux requires at least one noncontractible cycle. Its minimum number of elementary hops is the corresponding shortest period L. Therefore **all virtual coefficients changing harmonic electric flux vanish at order n<L**, including mixed heavy/light histories. At the first order for a shortest straight winding cycle, there is no room for multiple species or tree excursions; all contributing hops are of one species. For an alternating light winding, its contribution is exactly the binomial coefficient above.

This does not show exponential suppression of interacting dynamical sector mixing at fixed coupling in the infinite-volume limit: the perturbation series has no proved volume-uniform radius, and other longer paths contribute. It is an exact all-order selection rule and an exact shortest-winding coefficient.

### Separate all-coupling frozen-ring bound

The staggered free-ring spectrum yields a rigorous finite-coupling bound even outside the small-t expansion. Let d=Δ/2,

    C=(d²+2t²+sqrt(d⁴+4d²t²))/2, r=t²/C < 1.

Then the square root of d²+2t²+2t²cosθ is sqrt(C)(1+r exp(iθ))^(1/2)(1+r exp(−iθ))^(1/2). The triangle inequality on the convergent binomial series bounds its nth Fourier coefficient by sqrt(C)r^n(2−sqrt(1−r²)), for n≥1. Summing multiples of m and comparing phases gives the all-coupling frozen reference result

    |E(φ)−E(0)| ≤ 4m sqrt(C)(2−sqrt(1−r²)) r^m/(1−r^m).

Tested cycles 4–256 and t/Δ=.1,.3,.5,1,2,5, 48 phases per test. Tiny shifts below numerical precision are labelled. This is a genuine exponentially decaying magnetic-flux sensitivity at fixed positive Δ for the **free frozen ring**, not a proof of topological sector protection once links themselves fluctuate.

## 2. Higher-form sheet twist at fixed ring coupling

In a pure spin-half ring model on a periodic cubic lattice, let n_e=E_e+1/2, and restrict to a fixed harmonic electric flux. A closed x-oriented yz sheet at x=x0 has fixed N_x=Σ_yz n_(x0,y,z), due to Gauss and closed-ring transport. Suppose N_x=L_y L_z/2 (zero electric flux), L_y is even, and L_z odd. Construct the diagonal unitary

    U = exp[(2πi/L_y) Σ_yz y n_(x0,y,z)].

On translating by one cell in y, boundary wrap factors are integral multiples of 2π, and the phase difference is 2πN_x/L_y=π mod 2π. Thus T_y U T_y⁻¹=−U exactly on this sector. For any T_y eigenstate |g> of the ground energy, both U|g> and U†|g> are in an orthogonal momentum sector.

Every xy plaquette crossing the selected x-sheet receives a phase ±2π/L_y; all other plaquettes are unchanged. There are L_y L_z such modified terms. For λ times the unit spin-half plaquette raising/lowering pair, its norm is |λ|. Taking the symmetric average of the two twist expectations cancels the imaginary term, giving

    min(E_trial+−E0,E_trial−−E0)
      ≤ |λ| L_y L_z [1−cos(2π/L_y)]
      ≤ 2π² |λ| L_z/L_y.

This is exact, independent of ring sign, and remains true after adding any diagonal translation-invariant potential on ice. It proves a low orthogonal state at fixed nonzero λ in a fixed-cross-section long cylinder, or L_z=o(L_y). It does not prove a unique ground, isotropic 3D gaplessness, two photon polarizations, linear dispersion about zero momentum, or mobile-matter dynamics; the momentum shift here is π. The theorem is a native realization of established higher-form LSM reasoning, see [Kobayashi et al., Higher-form LSM and quantum dimers](https://arxiv.org/abs/1805.05367). A mobile charged hop crosses the sheet and explicitly breaks its winding conservation. Section 1 identifies the precise finite-order condition for its emergent recovery when charges are gapped.

### Large exact physical ice controls

Use periodic square ice width 3 (transverse L_z=1 stand-in), fixed N_y=1, N_x=L_y/2, and sign-free unit ring adjacency with negative off-diagonal matrix elements. Row-transfer recursion enumerates exactly the selected divergence/winding sector. The exact translation permutation, full plaquette adjacency invariance, and phase conflict U T_y = −T_y U were verified. Projecting onto translation momentum π gives an independent sparse eigenproblem.

| Length L_y | Physical winding states | Lowest π gap / |λ| | Twist trial cost / |λ| |
|---:|---:|---:|---:|
|4|132|0.76826872284|1.91965541243|
|6|1740|0.51054913703|1.41604526861|
|8|24276|0.38252327962|1.09972253454|
|10|348912|0.30587512389|0.89400370095|

L_y times the π gap approaches a value around 3.06 in these small-aspect-ratio controls. This is consistent with the bound, not an identification of its branch as a photon. In particular the exact finite quantum numbers prevent silently treating it as the desired local q≈0 optical mode.

## 3. Joint reciprocal matter/ring response beyond the static twist obstruction

In the actual leading projected CAR light sector, add the labelled ring λP and optional staggered matter penalty M, both supplied. Let D=Σ a_e E_e. Apply two independently tunable source phases: θ_m dresses the matter term via exp(iθ_m D), θ_r dresses the ring via exp(iθ_r D). The common direction c=(1,1) is a unitary conjugation of the entire Hamiltonian since M commutes with D.

Assume a real nondegenerate reference ground, gaps ω_n>0, and let d_n=<n|D|g>. Write j_(a,n)=i<n|J_a|g> for the real amplitudes of source currents, a=m,r. With real H and D, J_a is imaginary and

    j_m+j_r = ω d,
    <K_a> = 2 Σ_n j_(a,n)d_n.

For the real symmetric Matsubara source Hessian

    K_ab(iν)=δ_ab<K_a>−2 Σ_n ω_n j_(a,n)j_(b,n)/(ω_n²+ν²),

the complete Ward identity is

    K(iν)c = 2ν² Σ_n j_(a,n)d_n/(ω_n²+ν²),
    K_cc(iν)=2ν² Σ_n ω_n d_n²/(ω_n²+ν²) ≤ ν Var(D).

Consequently at ν=0 the matrix is exactly κ[[1,−1], [−1,1]], not merely a zero in one scalar probe. Cauchy–Schwarz yields

    |K_rc(iν)|² ≤ K_cc(iν)[K_rr(iν)−K_rr(0)].

With κ=K_rr(0)≥0 (local stability to the supplied relative static phase), K_rr(iν)≤<K_r>≤|λ|Σ_p(curl a)_p². Since K_mm=K_cc+K_rr−2K_rc, the pointwise finite-frequency bound is

    K_mm(iν) ≤ [sqrt(|λ|Σ_p(curl a)_p²)+sqrt(ν Var(D))]².

This is valid at any finite size and coupling under the explicit static stability assumption; the constants are directly normalized by link probe shape, not extensive operator norms. No bound on Var(D) uniformly in volume has been proved. For normalized transverse plane-wave probes with finite electric variance, the inequality forces small positive relative-source response at small frequency/wavenumber; if the actual electric variance has the desired Maxwell scaling O(|q|) then it bounds the response along ν~|q| by O(q²). This is a necessary consistency diagnostic that does not prove that scaling or identify external matter-phase response with internal photon stiffness.

The exact finite native light Gauss spaces at 108 and 9792 states are tested at λ/t=.001,.01,.1; Δ/t=0,1,2,4; normalized transverse phase profile a_y=x/(L_x−1). Four imaginary-frequency probes .03,.1,.3,1 for each configuration. Static relative stiffness κ is positive in all supplied controls, ranging from 5.11138e−5 to 9.54522e−3 t. Full independent sparse resolvent Ward residual <1.98e−14. Both bound inequalities and static rank-one identities pass.

## 4. Common-cone diagnostic in the perturbatively gapped branch

In the previous and this gapped construction the effective pure magnetic rate is

    λ = 33 t_H⁴/(470596 J³) + 2 t_L⁴/Δ³,

and electric energies are scalar through this order. Each cubic plaquette contains four links, each link belongs to four plaquettes, so a plaquette intersects at most 12 others. The standard interaction-chain Lieb–Robinson estimate (see [Nachtergaele and Sims](https://arxiv.org/abs/math-ph/0506030)) bounds growth between local observables supported on links at plaquette-chain distance d by a constant times Σ_(n≥d)(26|λ| |time|)^n/n!, and hence by C exp(−d+26e|λ| |time|). The prefactor can absorb the initial number of plaquettes touching the local support. This is a volume-uniform bound for the actual finite-range **fourth-order pure gauge effective Hamiltonian**, even if the ground state is critical. It bounds causal propagation by O(λ), not the bare O(t) matter scale.

Meanwhile the staggered free carrier in a frozen one-dimensional background has E(k)²=(Δ/2)²+4t_L²cos²k, whose quadratic expansion around k=π/2 has relativistic speed 2t_L. It is not a valid low-energy carrier of the projected pure ice because it has deliberately been eliminated by the positive gap. Thus in the controlled limit t_H/J,t_L/Δ→0 (with comparable primitive t_H,t_L), the fourth-order effective gauge cone shrinks parametrically relative to the frozen carrier's velocity scale. Adding a charge gap can enhance the heavy-only ring but does not by itself supply a common cone. One cannot extrapolate this perturbative velocity comparison to fixed strong microscopic coupling of the full heavy/light/field model.

## Limits and next experiments

- The new all-coupling low-energy evidence is a higher-form obstruction and finite thin-cylinder excitation at nonzero ring coupling, not an isotropic three-dimensional photon.
- Find volume-uniform transverse electric variance and dynamical pole residue bounds in actual 3D zero-divergence ice; perform even×even×odd volume scaling without conflating momentum π twist states with local photons.
- Reintroduce mobile matter via a controlled quasi-local block diagonalization, rather than assuming the winding-order barrier proves a fixed-coupling emergent one-form symmetry.
- Extend the shortest-cycle virtual determinant identity to intersecting cycles at order six and eight and determine the first connected mixed local operator changing effective electric stiffness.
- A separate spin-S (S>1/2) dynamical link may permit an electric conjugate stiffness; seek an actual microscopic common-cone phase rather than assigning equal effective speeds.
