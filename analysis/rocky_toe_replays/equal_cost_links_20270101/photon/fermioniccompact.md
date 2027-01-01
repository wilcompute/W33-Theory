# Finite-coupling compact fermion obstruction and dense-charge plasma response

The preceding unbound-matter packet proved a sharp dilute transverse pole for sign-free reciprocal charges along a weak-compactness scaling, together with a fixed-compact-coupling static matter-phase bound based on modulus diamagnetism. That proof explicitly excluded CAR sign frustration and finite density. Here we attack both limitations rather than quietly extrapolating the sign-free result:

1. An exact fixed-coupling CAR counterexample, in a truly reciprocal compact electric-link Hamiltonian, shows why the previous diamagnetic inequality cannot survive unchanged.
2. The exact free-fermion finite-density transverse and longitudinal kernels determine the distinct collisionless Gaussian plasma and screening behavior, including quantitative all-volume bounds above the particle-hole band. An explicit reciprocal quadratic star-oscillator realization and a bounded-source large-flavor expansion distinguish the mathematically controlled polarization calculation from the still-open full interacting compact gauge problem.

## 1. Strict fermionic flux preference even with a dynamical compact electric field

Take four matter sites in a square loop, with oriented edges l=(l,l+1 mod 4). There are two spinless fermions (CAR) and two static opposite charges at sites 0 and 2. Let b=(1,0,1,0), n_v be occupancy, and integer electric link variables e_l satisfy

    e_v−e_(v−1) = b_v−n_v.

A forward matter hop l→l+1 shifts the crossed electric field by +1. The inverse hop reverses it. The Hamiltonian is

    H_F(φ) = U/2 Σ_l e_l² + K[1−(T_loop+T_loop†)/2]
             − h Σ_l [ c_(l+1)† T_l c_l exp(iφ δ_(l,3)) + h.c. ],

with U,K,h>0, electric shift T_l as above and the external Peierls flux φ placed only on the boundary hop. The four-edge magnetic loop shift translates all electric links by +1, so it preserves every Gauss component. Every hopping term is a bona fide fermion transfer with the compensating quantum field shift, not a fixed background or a classical potential. The loop is one supplied square plaquette; its full four-edge operation is local on that cell. A hard electric bound |e_l|<=R is Dirichlet compression, with the same diagonal electric and plaquette costs. The compact fermionic many-body configuration basis is the two occupied sites times their Gauss-compatible integer electric records.

In the ordered occupation basis the CAR sign of every allowed forward nonboundary hop is +1. The sign of the boundary 3→0 hop is (-1)^(N_f−1)=−1 for two fermions; the reverse has the same sign. This is the ordinary fermionic parity effect behind spinless-ring flux preference (see the interacting spinless ring discussion of [Stafford et al., Z. Phys. B 103, 323–325 (1997)](https://stafford.physics.arizona.edu/pdf/zphysb.pdf)). Our construction includes actual quantized compact gauge degrees, and its sign obstruction can be established directly in the physical transition graph.

At φ=π the external phase on the boundary hop cancels the CAR sign. All matter shifts and the magnetic loop shift then have nonpositive real off-diagonal entries, including in the exact Gauss basis. Therefore the fermion Hamiltonian at arbitrary φ has the same diagonal and same off-diagonal magnitudes as H_F(π), and the elementary modulus inequality gives

    E_F(φ) >= E_F(π).

It is not just a weak-field perturbation or a vanishing-matter sector. In particular H_F(π) is the sign-free reference, **not H_F(0)**. For any supplied diagonal occupation interaction the parity relation remains exact: H_F(φ)=H_HCB(φ+π) in this two-particle sector, where H_HCB uses hard-core bosons with identical electric/matter constraint.

### Strictness from a physically closed exchange history

Start with matter occupancy {0,2}, electric field zero (a legitimate neutral configuration). Execute four forward transfers,

    0→1,  2→3,  1→2,  3→0.

All are allowed by Pauli exclusion. The matter occupancy returns exactly to {0,2}, while the electric links have all increased by one. A single inverse magnetic plaquette shift then returns every electric link to zero. This is a closed loop of five **actual gauge-invariant** elementary transitions. Its normalized hopping-phase product (strip the common negative off-diagonal coefficient) is −exp(iφ), including the CAR boundary sign. At φ=0 this product is −1; at φ=π it is +1.

The infinite integer physical graph is connected: magnetic loop shifts span each integer winding fiber, and consecutive-site fermion moves connect all two-site occupation configurations; a required matter shift is never blocked in the unbounded rotor. The positive electric quadratic cost U>0 is confining in the single integer winding coordinate; all hopping operators are bounded, so the ground exists. At φ=π the positivity-preserving semigroup on a connected graph has strictly positive unique ground vector. Equality in the above modulus bound would require every hopping phase be removable by vertex phases of an eigenvector with this strictly positive modulus. The exhibited loop forbids this unless −exp(iφ)=1. Therefore

    E_F(φ) > E_F(π) for φ != π mod 2π

throughout U,K,h>0 in the infinite compact ring. For the hard electric finite models the same proof holds when the configuration graph is connected and the displayed path is retained (both verified exhaustively for every cutoff used below). The path stays in electric records 0 or 1 and thus is retained even at small R. The exact inequality does not assert that φ=0 is always a smooth local maximum; zero-flux curvature is computed numerically for our controls.

This is a sharp **fixed-compact-coupling obstruction** to extending the previous sign-free external matter-phase bound to generic fermions: at U=K=h=1, for instance, the physical ground energy decreases rather than increases on twisting toward π. Treating the phase term as an ordinary positive diamagnetic hopping stiffness would fail. The theorem does not rule out photons with fermions; it rules out one proposed proof technique without addressing exchange phase frustration.

## 2. Exact finite-density free-fermion transverse response: two distinct limits

We next calculate a bulk free-fermion response, independently of the ring. Use spinless fermions on a periodic L³ cubic box with nearest-neighbor hopping t>0,

    ε(p)=−2t Σ_i cos p_i,     occupation n_p=1_(ε(p)<μ),

at a nontrivial filling (−6t<μ<6t). Let the applied transverse vector potential point in y and have wavevector k along x. Use a normalized real cosine mode sqrt(2/N) cos(k x) on y-links, N=L³, with nonzero generic k=2π j/L (the controls use j=1,2 and L>=16). The first derivative of the Peierls band Hamiltonian gives the current matrix element j_y(p)=2t sin p_y for transitions p→p±k, with Fourier normalization 1/sqrt(2N); the second derivative expectation is

    D_y = (2t/N) Σ_occ cos p_y = −E_kin/(3N)>0.

The equality uses cubic symmetry of the Fermi sea. The inequality holds for the nontrivial band filling: by particle-hole symmetry the total band energy is zero and the occupied energy is negative, whether the chemical potential is negative or positive. Our finite cubic boxes have even side so the symmetry holds exactly. In the thermodynamic limit the Riemann sums converge to a positive D_y at fixed μ.

For every p occupied with p+k empty, let Δ_p=ε(p+k)−ε(p)>0 and w_p=2Δ_p |j_y(p)|²/N. The factor two incorporates the inversion-related −k transitions of the normalized real mode. The causal free-fermion transverse Peierls response including its diamagnetic term is exactly

    Π_T(ω,k) = D_y + Σ_cross w_p/[(ω+i0)²−Δ_p²].

This is the lattice spectral Kubo formula evaluated in the **exact free** Fermi sea; all particle-hole transitions are retained in the code. We make no relaxation-time, small Fermi surface or continuum electron-gas approximation. The general transverse dielectric/current relation and importance of its pole term are discussed, e.g., in [Levine and Cockayne, The Pole Term in Linear Response Theory (2008)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4652879/).

### A. Exterior-band response is uniformly positive

The exact dispersion gives

    Δ_p = 4t sin(k/2) sin(p_x+k/2),
    0<Δ_p<=Δ_max=4t |sin(k/2)|.

All particle-hole weights are nonnegative. Therefore for real ω>Δ_max,

    Π_T(ω,k) >= D_y > 0.

In particular if a proposed undamped lightlike mode has ω~c k with c>2t (above the maximum projected free particle group speed), its fermion response cannot vanish as k² at nonzero density. This is the opposite of the static external-response order of limits; at finite k and exactly zero frequency,

    Π_T(0,k) = D_y−Σ w_p/Δ_p².

Finite Fermi shell effects are present in that static small-k subtraction, which we report without artificially rounding to zero. At k=0 and nonzero frequency the free band current commutes with the free Hamiltonian, so Π_T(ω,0)=D_y exactly. The numerical controls explicitly separate these orders of limits.

The transition weights obey another exact finite-volume identity. Because j_y is unchanged by a shift in x and the occupied sea is inversion-symmetric,

    W(k)=Σ_cross w_p
        = (1/N) Σ_occ |j_y(p)|² [ε(p+k)+ε(p−k)−2ε(p)]
        = (4t/N)(1−cos k) Σ_occ cos p_x |j_y(p)|²
        <= 16 t³ ρ(1−cos k),    ρ=number occupied/N.

The equality follows by shifting the negative-occupation term in Σ_p(n_p−n_(p+k)) Δ_p |j_y|² and pairing reversed transitions. W≥0 from its crossing definition. Thus W=O(k²) with a concrete coefficient independent of volume. This identity is checked numerically on every exact finite band enumeration.

## 3. Reciprocal quadratic plasma oscillator and quantitative no-vacuum-cone result

The free-fermion kernel above is an exact response of a prescribed free gas, not yet an exact two-point response of interacting dynamical compact QED. To see its consequence under a precise additional assumption, take the stated reciprocal quadratic (collisionless/RPA) closure for the transverse gauge coordinate. Let g=U q² and bare gauge speed c=sqrt(UK). With λ_k=4 sin²(k/2), its pole equation is

    ω² = c² λ_k + g Π_T(ω,k).

This is a genuine coupled quadratic oscillator theory if the static Schur stiffness is positive: for U=1 one can construct the star stiffness matrix with central entry c² λ_k+g D_y, one auxiliary diagonal Δ_p² per exact particle-hole transition, and central/auxiliary couplings √(g w_p). Eliminating those oscillator coordinates gives exactly the above equation. Its positivity condition is the elementary Schur complement c² λ_k+g Π_T(0,k)>0. All our numerical comparator cases satisfy this condition; the L=16 star matrices are constructed and their highest eigenfrequencies and central-mode spectral residues are independently diagonalized. This identifies the quadratic approximation as an actual reciprocal Hamiltonian, not merely a chosen refractive index.

For c>2t, the bare gauge frequency c√λ_k is above Δ_max. In this region Π_T is positive and decreases monotonically with ω (strict unless all weights vanish). Thus there is a unique root ω_pl above the bare frequency and all particle-hole energies. More generally for sufficiently small k the exterior-band root is separated from every Δ because D_y>0. Define

    ω_lo²=c² λ_k+g D_y.

The exact exterior-band bounds are

    ω_lo² <= ω_pl² <= ω_lo² + g W(k)/(ω_lo²−Δ_max²).

The second follows by substituting the lower root bound in each positive denominator (the denominator is positive under the stated condition). Since W=O(k²), the quadratic model's upper pole obeys

    ω_pl² = g D_y + O(k²),       ω_pl -> sqrt(g D_y)>0.

So a finite-density normal free gas and unscreened vacuum acoustic exterior-band photon cannot coexist under this quadratic reciprocal closure. A candidate ω~c k outside the particle-hole continuum would make the left and bare right stiffness vanish as k² while g Π_T>=g D_y remains finite. No such branch. Possible low or damped modes inside the particle-hole continuum, alternate hydrodynamic regimes, superconducting states, or many-body effects are not excluded by this theorem.

The normalized transverse central-coordinate residue of the upper mode relative to an oscillator at its own frequency is

    Z = [1+g Σ w_p/(ω_pl²−Δ_p²)²]^(-1) = 1−O(k²),

from the eigenvector of the explicit star matrix or differentiating its self-energy. Although Z approaches one, the magnetic probe is √λ_k times the photon coordinate; with U=1 its magnetic pole weight is λ_k Z/(2ω_pl)=O(k²), and **L times that residue tends to zero** at k=2π/L. This differs decisively from the nonzero L-scaled magnetic vacuum residue in the dilute photon theorem. The finite positive plasma frequency and its magnetic residue are different experiments, and the previous vacuum normalization cannot be silently reused at finite density.

The result is exact **for the quadratic response closure**, not an assertion that the full interacting compact lattice fermions have exactly this plasma frequency. Deriving their actual polarization and its pole remains open.

## 4. Independent static screening bound at finite density

The corresponding free static density susceptibility at the same nonzero k, with the same normalization, is

    χ_rho(k,0)= (2/N) Σ_cross 1/Δ_p > 0.

For the smallest longitudinal reciprocal momentum k=2π/L this has a robust volume lower bound. Fix transverse momenta p_y,p_z. Along p_x the occupied values are a contiguous circular interval (possibly empty/full). Every partially filled transverse slice has exactly one forward occupied-to-empty transition at this k. Denote the number of such slices by M_L. Then

    χ_rho(k,0) >= 2M_L/(N Δ_max).

At any chemical potential strictly inside the band, there is an open positive-area set of transverse momenta with −μ/(2t)−cos p_y−cos p_z strictly between −1 and 1. For sufficiently large L each transverse momentum in a compact subset of that set is partially filled, so M_L≥c_μ L² for some c_μ>0. With Δ_max≤4πt/L this proves a positive uniform lower bound on χ_rho(k,0). No differentiability of the Fermi-level density of states or exact compressibility limit is needed for this lower bound. The code counts the actual slices and verifies the finite inequality.

Under the standard static quadratic screening closure, a bare Coulomb Fourier kernel g/λ_k becomes

    V_screen(k)=g/[λ_k+g χ_rho(k,0)] <= 1/χ_rho(k,0),

which is bounded at k=2π/L instead of growing as L². This is a precise distinction between the sign-free dilute reciprocal correction force, where the Coulomb kernel survived, and a finite-density Fermi sea which can screen it. It is a free-band plus quadratic-response screening statement; actual interacting compact screening and the relevant phase diagram remain separate tasks.

## 5. A controlled but limited origin for the quadratic response kernel

A precise large-flavor **bounded-source** statement helps identify what is assumed by the quadratic closure. At fixed finite lattice and fixed finite imaginary-time interval, take M independent identical free fermion flavors, each coupled to a prescribed Peierls path A(τ) with charge q/sqrt(M). For piecewise continuous bounded paths, the one-flavor imaginary-time propagator is the finite time-ordered exponential of a bounded Hermitian one-particle band matrix, and its grand-canonical influence functional is the determinant det(I+T exp(−∫H_f(A(τ))dτ)). Near zero source it is analytic, with a nonzero constant partition function. The log expansion for an inversion/time-reversal-symmetric zero-current finite thermal state has vanishing first-order source term. The second derivative is precisely the diamagnetic plus paramagnetic imaginary-time Kubo response, obtained either by differentiating the time-ordered exponential or connected current contractions.

Multiplication by M in the log influence makes the quadratic term independent of M, while the third and higher source orders vanish as O(M^-1/2) on any fixed bounded path (uniform on sets bounded in fixed finite volume/time). For the palindromic external path used numerically the time-ordered propagator product is Hermitian positive and time reversal makes the log even, improving the leading remainder to O(M^-1). This is a controlled source-kernel statement, not yet proof of a self-consistent Gaussian path integral over **unbounded** dynamical field configurations or uniformity as β and volume tend to infinity. Establishing global saddle stability and exchanging limits would be required to obtain a full interacting large-flavor theorem. For an actual compact U(1) rotor the microscopic charges are integer; charge q/sqrt(M) is not an allowed exact integer Gauss charge at fixed normalization. Rescaling the link record normalization can realize this small physical phase per integer charge only at a changed, typically weak compactness scaling. We therefore do not use the flavor argument to claim fixed-coupling compact dense matter has the exact quadratic plasma pole.

## 6. Reproducible evidence

Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python fermioniccompact.py > fermioniccompact.json` (NumPy/SciPy). The compact fermion ring verifier builds every Gauss-compatible integer state and CAR transfer, checks connectivity, the exact frustrated-loop holonomy −exp(iφ), nonpositive off-diagonal matrix at φ=π, and the parity equivalence to the hard-core-boson spectra. All 16 controls across eight coupling triples and two cutoffs are connected and have strict E_F(0)>E_F(π). Total physical basis states across those controls: 1,168. Representative R=8 results:

| U,K,h | E_F(0)−E_F(π) | numerical zero-flux curvature estimate |
|---|---:|---:|
| 1,.2,1 | .099606 | −.0590653 |
| 1,1,1 | .411852 | −.485444 |
| .2,1,1 | .657352 | −4.92350 |
| 4,1,1 | .0679452 | −.0361843 |
| 1,8,2 | 1.444821 | −6.21124 |

The proof of strict flux preference on the infinite rotor does not require extrapolating these finite cutoffs or curvature estimates.

The exact free-band polarization enumerates 9,842,688 momenta over 15 boxes/fillings, through L=128, each with two nonzero reciprocal momenta. All W(k) identities, upper bounds, particle-hole bandwidth and plasma-root inequalities are checked, and the actual quadratic Schur stiffness is positive throughout the listed controls. The L16 independently diagonalized star matrices reproduce the exterior pole to <=1.83e-14 and its central residue to <=4.45e-16. At finite density and increasing volume, the root approaches its predicted plasma gap but cannot remain the bare acoustic branch.

At L=128, k=2π/L, t=1, c=3, g=.8:

| filling rho | diamagnetic D_y | bare-light-frequency Π_T | external-band pole | limiting-gap predictor sqrt(g D_y) |
|---:|---:|---:|---:|---:|
| .052058 | .0836947 | .100747 | .301882 | .258758 |
| .177838 | .212993 | .289997 | .443427 | .412788 |
| .514585 | .333890 | .460782 | .541966 | .516829 |

For the middle filling the finite static transverse kernel is .00467569, very different from the bare-light-frequency value .289997. Its quadratic exterior photon-coordinate residue is .976509, while the wavelength-scaled **magnetic** residue is .339537 and decreases toward zero under further refinement, unlike the vacuum limit. The static density susceptibilities for the same three fillings are .0474533, .105309, .147091 respectively; the independent partial-slice lower bounds are .0276781, .0673931, .100395. Bare Coulomb Fourier kernel is 332.076 in each case; the quadratic screened values are 19.8158, 9.23190, 6.66210. These are response calculations in lattice units, not calibrated measured plasma frequencies.

Finally the 3x3 finite-temperature palindromic bounded-source determinant control gives quadratic log-influence estimate −.05272123. With M=1 the scaled log is −.05198507; at M=1024 it is −.05272051, difference 7.28e-7, consistent with the even-source expansion. The quadratic coefficient is now evaluated with the analytic block-exponential Taylor identity and log-determinant derivative, avoiding cancellation from small symmetric differences on different platforms. The numerical matrix arithmetic is not interval certified.

The fixed-compact fermionic sign theorem is exact, including quantized electric reciprocity. The bulk density kernels are exact for free fermions; their reciprocal plasma/screening consequences belong to the specified quadratic response model, supported by the limited flavor expansion. None of these claims establishes the interacting fermionic compact Coulomb phase, a universal finite-density photon pole, emergent chiral matter, or a completed TOE. The central advance is to distinguish two real physical obstacles that the dilute sign-free theorem did not address: irreducible exchange signs alter even the reference flux ground energy, and dense conducting matter converts vacuum light response into a finite plasma scale in the controlled quadratic response.
