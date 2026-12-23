# Spatially streaming radiation shell with complete local collision invariants

This extends the prior `microscopic_polar_exchange_20261222/gravity.md` conformal RWA angular shell and kinetic stress closure. Primary context: [Weinberg, Damping of Tensor Modes in Cosmology](https://arxiv.org/abs/astro-ph/0306304) and [relativistic Boltzmann tensor damping](https://arxiv.org/abs/1707.05192). The model below supplies an exact discrete local reversible streaming/collision architecture, then a separately specified dilute kinetic closure. It is not a derivation of molecular chaos, full relativistic QFT, or cosmological perturbation matching.

## 1. Exact local collision obstruction and an improved shell at the same species cost

The old radius-three shell has six axis momenta and 24 signed permutations of (1,2,2), with respective species counts 52 and 27; 960 directed modes, 480 opposite pairs. For each shell enumerate every unordered incoming direction pair and outgoing direction pair sharing total momentum. Equal radii imply equal free energy (2R): every reaction conserves number and integer vector momentum exactly. There are 327 total-momentum groups and 267 distinct nontrivial binary reactions at R=3. Let reaction vector v=e_i+e_j−e_k−e_l.

The exact rational rank of all reaction rows is **23**, not 26. Mod-1009 elimination gives a rank lower bound, while seven independent exact integer annihilators give the upper bound: 1, p_x,p_y,p_z and the three signed parity charges s_j(p)=sgn(p_j) if |p_j| is odd, 0 otherwise. These extra odd invariants are lattice artifacts, not physical energy or momentum.

Replace this shell with **radius nine**. Its complete integral sphere has 102 directions, orbits sorted absolute coordinates (0,0,9), (1,4,8), (3,6,6), (4,4,7), multiplicities 6,48,24,24. Per-direction species counts [12,11,7,8] give **exactly 960 directed labels (480 opposite pairs)**, same as the old design. All 9 second and 81 fourth moment identities checked in integer arithmetic:
⟨n_i n_j⟩=δ_ij/3, ⟨n_i n_j n_k n_l⟩=(δ_ijδ_kl+δ_ikδ_jl+δ_ilδ_jk)/15.
3,691 momentum groups, 3,435 distinct reactions. Exact collision rank **98**, nullity **four**. The only additive invariants are therefore the constant and three momentum coordinates. Shell energy is fixed, so number and energy are proportional here. This is not a claim that energy and number are proportional in a broadband bath. It shows one can remove the three artificial conserved angular charges at unchanged total species budget by changing the momentum geometry.

## 2. Actual discrete spatial streaming and reversible collision layer

At each site of an integer cubic lattice place the shell direction/species occupation registers. Stream label p from site x to x+p per tick of duration R in lattice units: an exact bit-register permutation with reverse shift, speed |p|/R=1. Apply local number-conserving pair rotations between distinct allowed channels |ij⟩ and |kl⟩, U=e^{-iθ(|ij⟩⟨kl|+h.c.)}, or their fermionic/bosonic occupation-algebra versions. Every such local gate commutes with total momentum and free on-shell energy and preserves unitarity. The directions are bounded-step (R fixed). This is an explicit discrete stream/collide architecture, not continuum Lorentz covariance or a claim that its closed many-body unitary realizes a Markov collision operator. A supplied layer schedule or local simultaneous generator is required; exact total discrete translation may be viewed on a periodic lattice, with labels p also retained as conserved collision momenta.

In the dilute linearized molecular-chaos closure choose identical per-species transition strengths, so each direction reaction has multiplicity w_i w_j w_k w_l (four distinct directions; proved in replay). Write deviations of per-species occupation f_i and weights W=diag(w_i). The direction-level linearized collision generator is L=W^{-1}Σ_R w_iw_jw_kw_l vvᵀ up to common positive rate; weighted self-adjoint and nonnegative. This is a specified reversible detailed-balance kinetic reduction (linearized around uniform per-label occupation), not proven from coherent repeated gates. Collisionless streaming for Fourier wave number along z gives i k μ with μ=p_z/R. The tensor response `φ' + (Γ L + ik diag μ)φ = S γ'` and `π=-4ρ⟨S φ⟩` uses S=p_x p_y/R² or (p_x²−p_y²)/(2R²). Their equal K(0)=⟨S²⟩=1/15 reproduces old long-wave Weinberg normalization.

For k≠0 and Γ>0, all eigenvalues of −ΓL−ik diag μ have strictly negative real part in this closure for either shell along z. Proof: weighted dissipativity; an undamped eigenvector must lie in ker L and be supported on a single μ slice. The replay proves that every restriction of the integer nullspace basis to the complement of such a slice has full column rank mod 1009, hence full rational/complex rank. Therefore no such vector exists. This proves irreversible-looking finite-wave-number relaxation in the supplied collision closure; the globally unitary stream/collide system remains reversible and may recur. For k=0 tensor source is orthogonal to all collision invariants (exact parity and cubic symmetry), so the anisotropic stress also relaxes with collisions; other conserved hydrodynamic modes remain.

## 3. Fourth moment isotropy does not imply transport isotropy

For collision operator normalized to maximum diagonal one (a common choice of inverse time scale, separately for each shell), compute zero-frequency homogeneous shear response ⟨S,L^+S⟩ with weighted inner product. We solve the symmetric constrained linear equations after lifting the exact kernel and check residual below 1e-9. Same per-species microscopic rates on all allowed channels:
- R=3 cross .06136785706, plus .04225221141, plus/cross **0.6885072**.
- R=9 cross .06089889273, plus .05635664353, plus/cross **0.9254133**.

Thus replacing the shell improves polarization split from ~31.15% to ~7.46%, but does not erase it. These ratios are independent of common rate normalization. Exact fourth moments are sufficient for the zero-delay stress, not transport coefficients depending on inverse collision operator. More directions or a symmetry-constrained collision law are needed; not assume actual isotropic viscosity.

Likewise collisionless K_S(u)=⟨S² cos(μu)⟩ has exact recurrence at u=2πR (all μ rational); at u=3π radius-three cross=−1/45 and plus=1/15. At u=6π radius-nine values −.0074074 and −.00972222, whereas old shell has exact full recurrence at 1/15. Radius nine recurs at 18π. Neither finite collisionless shell realizes Weinberg's decaying continuum kernel indefinitely. The larger shell delays recurrence and removes artificial additive collision invariants, but cannot make actual finite-dimensional closed unitary dissipative without coarse-graining/thermodynamic limits.

Run `gravity.js`. Exact shell moment identities, all momentum/number conservation and rank proofs via mod-1009 elimination, full-precision static transport response with residual tests, finite propagation kernel tests. No full repository CI, no physical TOE claim.
## 4. Finite-wavelength tensor evolution (separate extended replay)

The full linearized radiation-era tensor equation was integrated in u=kη: h''+2h'/u+h=−24 f ⟨S φ⟩/u², φ' = S h' −(ΓL+i diag μ)φ. Set f=.405, initialize at u=.05 by leading regular superhorizon series h=1+a u², h'=2au, φ=S a u², a=−1/(6+24f/15), and evaluate u=32 amplitude sqrt[(uh)²+(h+uh')²]. Collision strength Γ normalized to max diagonal L=1 and supplied as constant in wave-time; initial conditions/prefactor assume pure radiation-era transfer, not winding matching. RK4 at dt=.025 and .0125 agreed within 3e−8. Results (cross, plus amplitudes):

| R | Γ=0 | Γ=.5 | Γ=2 |
|---|---|---|---|
| 3 | (.784472,.817243) | (.848344,.875196) | (.950579,.967845) |
| 9 | (.797685,.800647) | (.850994,.856128) | (.949706,.954004) |

The new shell substantially reduces polarization splitting in actual finite-wave tensor response; collisionless result is close to Weinberg's ~.80 standard radiation-era amplitude, but still not exactly isotropic. Collisions reduce damping in this supplied closure. Numbers are numerical controls, not asymptotic amplitudes or exact physical predictions; finite shell recurrent kernel, finite end-time and supplied Γ limit interpretation. Extended replay `gravity_transfer.js` takes roughly a minute in isolated JS; earlier `gravity.js` is quick.
