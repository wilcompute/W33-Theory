# Finite quantum-link polarization: a qutrit all-orders photon bound and quantized Fibonacci memory

## Scope and prior reconciliation

Jan01l proved a nonperturbative elementary-dipole acoustic theorem in a physical **unbounded** integer polarization record; Jan01m realized its penalty by gauge-electric capacitors and obtained the Fibonacci hierarchy. This pass removes the unbounded *polarization* record assumption by using genuine finite quantum links, while retaining the noncompact transverse photon coordinate/lifted U(1) holonomy of the previous model. It is not a fully finite-dimensional photon on every link. The resulting finite qutrit record does not use a naive cyclic truncation of a rotor. The analytic proof below is distinct from compact cosine gauge theory.

Primary literature: [Chandrasekharan–Wiese, Quantum Link Models](https://arxiv.org/abs/hep-lat/9609042) and [Confinement, chiral symmetry breaking and continuum limits in quantum link models](https://arxiv.org/abs/hep-lat/9809084) provide the established finite-spin U(1) link algebra. We use the established spin representation and prove a specific positive-path convolution property that transfers the Jan01l Gaussian-domination theorem to finite memory. Background for the Villain lift remains [Sulejmanpasic–Gattringer](https://arxiv.org/abs/1901.02637).

Repo searches "quantum link spin-1", "finite polarization", "spin path convolution", "Fibonacci capacitor" recovered prior Pass12783 finite cubic qutrit quantum-link calculations (146343-state spin-1 sector), and Pass12785 generalized-RK soft photon bound ω~q² on L=12 with the linear photon still open. That is a *pure finite quantum-link* system, not the current enlarged hybrid photon/polarization design. The current result does not settle the pure finite quantum-link linear photon. Latest substantive commits 61cf1f1 Life v0.142 and 74f4220 replay fix integrate prior physical capacitor, protected records and joint verification; Pass13168 230e052 reserved. Prior finite Euclidean compact Wilson Monte Carlo is complementary, not this local Hamiltonian. No priority claim for quantum links or general positive-definite Fourier machinery.

## 1. Exact finite local quantum-link polarization, native ternary operator form

Replace each physical polarization flux integer r by a spin-1 quantum link with three states r=−1,0,+1 and noncyclic raising/lowering S^±. These satisfy [r,S^+]=S^+, [S^+,S^-]=2r, and no raising at r=+1. The transverse photon and integer-gauge lift are as before. In the simplest one-link physical capacitor, with endpoint charges N_s=r,N_t=−r, an elementary gauge-invariant charge transfer raises r and both endpoint charges appropriately. It creates the adjacent opposite-unit magnetic charge pair through b=Cx+2πr. The finite direct three-charge product basis has three Gauss-constrained states and four allowed signed shifts; each preserves Gauss exactly.

There is an exact logical ternary Pauli representation. Let X cyclically shift j∈{0,1,2}, Z=diag(1,ω,ω²), P_j=(1/3)Σ_k ω^(−jk) Z^k. Then

    r=−P_0+P_2,  r²=I−P_1,
    S^+=sqrt(2) X (I−P_2),    S^-=(S^+)†.

Thus the finite physical record gate is a native H27/qutrit Weyl conditional exchange rather than a cyclic wrap. Diagonal charging terms r_i² and r_i r_j are finite polynomials of Z phases, and spin-1 hopping is a finite sum of XZ^k terms plus conjugates. All commutator and isometry checks pass to <4e−16. This is a logical operator dictionary, not a compiled fault-tolerant H27 circuit. Ordinary cyclic shift X would permit +1→−1, changing monopole charge by two and violating the claimed U(1) raising commutator.

The key constructive representation is the symmetric subspace of two spin-½ variables. Write r=(σ_z^1+σ_z^2)/2, and S^++S^-=σ_x^1+σ_x^2 on the triplet. For h>0 the spin Hamiltonian

    H_hop=−h(σ_x^1+σ_x^2)

flips one underlying spin, changing r by a single unit. The symmetric triplet is exactly the physical spin-1 three-state record; the antisymmetric singlet has r=0 and no spin hopping. If all other interactions depend only on the sum r, the full double-spin Hamiltonian commutes with swapping the two spins independently at each record. At finite volume with h>0, confining Gaussian transverse potential and irreducible single-spin flips, its heat semigroup is positivity-improving in the x and spin-Z basis. Its unique positive ground must be symmetric under every independent swap, hence lies in the triplet product sector. The photon, all r observables and their time evolution preserve that sector. The full-model zero-temperature bounds therefore hold for the **actual qutrit record ground state**, without requiring the unphysical singlet as an extra low-energy degree. At h=0 one can take h↓0 or use the explicit r=0 Gaussian vacuum in the qutrit sector.

## 2. The essential positive-definite finite-memory path lemma

The Jan01l domination proof requires the non-Gaussian factor F on the lattice of record histories to be both nonnegative and positive definite. Merely clipping the rotor to three integer values does *not* guarantee this. A uniformly weighted one-time triplet has Fourier symbol 1+2cosθ, negative at θ=π. The two-copy construction repairs this exactly.

For one spin-½, the periodic N_t-step Trotter path history s_t∈{−1,+1} has strictly positive weights from exp(δ h σ_x), whose matrix elements are cosh(δh) and sinh(δh). The weight of a history is invariant under simultaneous sign reversal of all its time slices; its joint characteristic function

    φ(θ)=Σ_s w(s) exp[(i/2) Σ_t θ_t s_t]

is therefore real for every θ (not necessarily nonnegative). Before adding the quadratic magnetic/polarization energy, the two copies have independent identical path weights. Summing their histories into r_t=(s_t+s'_t)/2∈{−1,0,+1} yields a nonnegative finite-support weight F(r_path) with Fourier transform

    Fhat(θ)=φ(θ)^2 ≥ 0.

The square is periodic because r_t is integer. This proves positive definiteness of the **joint temporal record weight**, not merely positivity of a one-time distribution. Independent copies at different faces or different chain sites give products of such positive-definite factors. For any integer spin S, use 2S copies (even number) and the same argument, with unique positive ground in the maximally symmetric spin-S sector. This establishes a whole family of finite odd-dimensional polarization quantum links.

All quadratic electric charging, capacitor couplings and lifted magnetic energy are assigned to the Gaussian part of the Trotter path integral; no interacting terms are incorrectly factored into the independent spin paths. The positive-definite factor required by Poisson summation therefore holds despite the subsequent full quantum interactions. The full two-copy finite-temperature trace is used to prove the inequality and then β→∞ selects triplet. We do not claim the triplet-restricted finite-temperature trace alone has that same positivity. This distinction is why the result is not a blanket statement that all finite rotor cutoffs preserve the theorem.

Eight finite spin path controls through three time steps and three qutrit fluxes verify the doubled-spin characteristic identities and the full Gaussian covariance/Wilson inequalities (up to 3^9=19683 summed record paths). Each tests 25 random temporal Fourier phases and 8 real/imaginary source controls. These are controls of the exact lemma; the positivity proof holds for every number of time steps and full spatial volume.

## 3. All-orders finite polarization acoustic response, now with actual elementary dipoles

Take a finite qutrit per physical face, or a finite chain of such qutrits per face. With one flux r the Hamiltonian is

    H=U||E||²/2+K||Cx+2πr||²/2+μ||r||²/2
           −hΣ_p(S^+_p+S^-_p).

The lifted photon is still continuous; the physical magnetic record and associated local charge storage are now finite-dimensional. A single raising or lowering creates/annihilates or moves elementary opposite-unit monopoles while staying within the three-level record. It changes x's magnetic energy nontrivially. The model has actual elementary magnetic pair dynamics, not only screened coexact clusters.

The Jan01l weighted Gaussian proof applies with the finite-support nonnegative positive-definite F just established. For clarity, integrating the continuous x Gaussian path conditional on r gives G0 and mean −G0 B_xr r. The record Schur matrix A is bounded below by δ μ I. Poisson summation on the integer lattice with finite-support F and positive Fourier measure gives Cov(r)≤A^-1 and characteristic lower exp(−t^T A^-1 t/2). The oscillator covariance is therefore squeezed between the bare Gaussian and the covariance obtained by replacing r by a continuous Gaussian auxiliary. Taking continuum time and ground-state limits in the double-spin model, then using the triplet property, gives

    K_eff=K μ/(μ+4π²K),
    1/(ν²/U+Kλ) ≤ χ_x(iν) ≤ 1/(ν²/U+K_eff λ).

Canonical [H,x_f]=−iUE_f and m1(x_f)=U/2 are unchanged by finite record dimension. Hence

    K_eff λ/(ν²+U K_eff λ) ≤ χ_E(iν) ≤ Kλ/(ν²+UKλ),
    (1/2)sqrt(K_eff/U) sqrtλ ≤ Var(E_f) ≤ (1/2)sqrt(K/U) sqrtλ.

This proves fixed-h, volume-uniform acoustic spectral weight with finite physical monopole-polarization memory; previous restricted coexact and infinite-record assumptions are no longer needed. The prior moment-band and Fisher arguments yield positive acoustic-band weight and a quantitative near-cone concentration bound. It does not establish an isolated sharp pole at fixed h, or a full finite-dimensional qutrit-only gauge field. It still requires the separate physical capacitor and positive cost μ. The lifted photon coordinate x remains noncompact, despite compact Wilson holonomies.

For any spacetime transverse Wilson current J, the same finite-source characteristic calculation proves

    exp(−J^T G_eff J/2) ≤ <exp(i J⋅x)> ≤ exp(−J^T G0 J/2).

Thus the charged worldline influence and positive projected local charged hopping overlap of Jan01l are retained with physical polarization qutrits. Neither this bound nor integer charge Gauss compatibility enforces equality of dressed matter and photon dispersion. Coupled matter on-shell self-energy and full native common cone remain open.

Eight direct position-grid Hamiltonians with finite spin-1 records verify these inequalities independently for one and three fluxes, two λ values and h=.4,2. The three-flux λ=.25,h=2 case has 9369 states, nonzero record variance .03594317, electric variance .231876 between .0493393 and .25; at ν=.25 its χ_E=.77268 lies between .13480 and .8. The finite-difference moment m1(x)=.49901 differs slightly from exact .5, recorded explicitly. All 32 frequency bounds pass within stated grid tolerance. These finite projected-mode controls are not the basis for the spatial-volume theorem.

## 4. Quantizing Fibonacci capacitor: actual susceptibility differs from the relaxed response

Use the Jan01m soft-interior capacitor chain with ℓ main fluxes z_i and local quadratic electric memory

    U/2 Σ_i z_i² + U/2 Σ_i (z_i−z_(i+1))² = U z^T Q_ℓ z/2,

r=z_1. Replace each main flux by a spin-1 link and use independent local shifts −hΣ_i(S_i^++S_i^-). Adjacent charge stores take values −2..+2 (a finite charge quintit, or a pair of physical qutrit labels), with the same Gauss bookkeeping and bounded-support composite charge transfer from Jan01m. This quantizes the whole physical memory chain without unbounded electric records.

The quadratic Schur coefficient in the continuous auxiliary bound is

    μ_ℓ=U / (Q_ℓ^-1)_(11)=U F_(2ℓ)/F_(2ℓ−1).

All finite-spin convolution arguments apply to the joint chain histories. Thus K_eff(ℓ)=K μ_ℓ/(μ_ℓ+4π²K) remains the constructive all-orders bound at arbitrary spin hopping, independent of spatial volume and uniformly bounded below as ℓ increases. The theorem is valid for every finite ℓ, not a claim to have built an infinite internal-dimension Hamiltonian limit.

The golden-ratio Schur coefficient is a *continuous relaxation response bound*, not in general the actual finite-qutrit susceptibility. To distinguish them we computed the **fully quantized** chain with all 3^ℓ flux states, no oscillator projection, and the entire ground-state source susceptibility matrix χ_ij from the exact spectral resolvent. The same positive-definite path lemma with no x field gives χ≤(U Q_ℓ)^−1 as matrices. The numerical computation passes all 24 cases ℓ=1,2,3,4,6,8 and h=.1,.5,1,3 (6561 states at ℓ=8).

For U=1,ℓ=8 the relaxed boundary susceptibility is near 1/φ≈.618034. Actual χ_11 is .0711334 at h=.1, .3870674 at h=.5, .3176390 at h=1, and .1426139 at h=3. Thus it is suppressed relative to the classical Fibonacci bound, with nonmonotonic response. The actual susceptibility profile χ_j1 is recorded alongside the classical attenuation profile. We should not equate the numerical golden-ratio relaxation value to the quantum physical charging coefficient or a measured constant. Finite memory adds an experimentally meaningful dependence on hopping strength to the exact geometry bound.

## 5. A sharper analytic finite-record *onsite* relaxation bound

Even independently of the field-theory proof, the qutrit has a special two-level-plus-dark spectral response. At fixed local lifted flux B, the polarization cell Hamiltonian is

    H_cell=a r²−h(S^++S^-)+2πK B r+K B²/2,
    a=(μ+4π²K)/2.

At B=0 the antisymmetric state |−>=(|−1>−|+1>)/sqrt2 has energy a. The symmetric |+> and |0> span matrix [[a,−2h], [−2h,0]]. Its ground E0=(a−d)/2, d=sqrt(a²+16h²). The odd operator r connects the symmetric component to the antisymmetric state, and the squared component is (1−a/d)/2. Thus its exact static susceptibility is

    χ_r=2(d−a)/(d(a+d)).

It tends to zero both h→0 and h→∞. The maximum over all h is at d/a=1+sqrt2 and is 2(3−2sqrt2)/a. The adiabatically relaxed local quadratic magnetic stiffness is K−(2πK)²χ_r, hence for all μ≥0

    K_cell_relaxed ≥ [1−4(3−2sqrt2)]K ≈ .3137085 K.

This is a new exact *local static* obstruction to arbitrarily complete magnetic relaxation by a finite three-state record, even when μ=0. The bound is attained at μ=0 and the indicated finite hopping. Eighteen direct qutrit diagonalizations, including μ=0 and the maximizer, reproduce χ and stiffness bounds. This does not prove a volume-uniform dynamical μ=0 photon when cells and field fluctuate together: the prior Schur proof degenerates at μ=0 and the local adiabatic bound alone cannot replace it. It identifies a concrete further angle: finite qutrit saturation gives a response mechanism fundamentally different from an unbounded Gaussian record.

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python photon.py > replay.json. All inputs self-contained. Finite physical polarization memory and actual elementary pair acoustic weight are now simultaneously certified in the proposed gauge-lifted hybrid model. Pure finite photon links, finite native code-level implementation, removal of the physical capacitor, universal matter cone and complete TOE remain unresolved.
