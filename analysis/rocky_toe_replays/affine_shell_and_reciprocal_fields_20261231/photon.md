# Sharp acoustic pole and asymptotic vacuum occupation: a neutral-noise multipole design theorem

This advances packet z, which obtained a fixed-resource acoustic retarded pole but a necessarily hot steady state for its strictly finite-range linear bath. Here a quasi-local vacuum-matched bath and structured local neutral faults give both a sharp pole and asymptotically pure vacuum at each infrared mode. This is a noncompact cubic Maxwell comparator. Primary background: [Koga–Yamamoto pure Gaussian reservoir engineering](https://doi.org/10.1103/PhysRevA.85.022103), [Ciaurri et al. fractional discrete Laplacians](https://arxiv.org/abs/1608.08913), and [Stinga semigroup method](https://arxiv.org/abs/1808.05159). Scoped repo commit search "fractional vacuum bath Wilson noise" returned no hits; this is not proof of absence.

## 1. General exact noise–line-width–occupation identity

On the cubic lattice use packet z's noncompact transverse modes with λ=4Σ_j sin²(k_j/2), ω=v√λ, H_k=(p²+ω²q²)/2. Exclude harmonic and longitudinal modes. Any vacuum-matched scalar linear reservoir of the form

    L_k=√(g λ^b)(ω q+i p)

is proportional to the mode annihilation operator, so its drift damping is Γ=g λ^b ω, and in the absence of noise its unique stationary mode is the exact Maxwell vacuum. This is not true of the mismatched finite-range bath from packet z.

Add symmetric Poisson Wilson kicks that displace p, with diffusion coefficient D_p=r a²λ^s. No Gaussian approximation of the kicks is made; their adjoint first-moment action is exactly identity, and the second-moment energy injection is D_p/2. The exact mode equations are

    d⟨H⟩/dt = −2Γ(⟨H⟩−ω/2)+D_p/2,
    χ_B(ν)=λ/[(Γ−iν)²+ω²],
    n_ss=⟨H⟩_ss/ω−1/2 = r a² λ^(s−b−1)/(4g v²).

Hence the stationary occupation and relative linewidth obey the exact product

    n_ss (Γ/ω) = r a² λ^(s−1)/(4v²).

For ordinary independent residual plaquette Wilson errors U_p=exp(±ia B_p), s=1. At any fixed nonzero r the product is a positive constant, regardless of the choice of passive damping Γ(k). If Γ/ω→0, the occupation must diverge; if n_ss→0, relative linewidth must diverge. Thus merely increasing a vacuum reservoir or reducing linewidth cannot achieve both targets. This restricted no-go applies to vacuum-matched Markov damping with these symmetric displacement kicks; it does not rule out non-Markov feedback, gauge-encoded suppression of r(k), or altered noise.

The constructive escape is s>1 and 0<b<s−1. Then fixed resources give both Γ/ω=g λ^b→0 and n_ss→0. Static magnetic response χ_B(0)=1/[v²(1+g²λ^(2b))] remains volume-uniform positive. These are exact physical transverse probe statements. The stationary state under Poisson kicks need not be Gaussian, but its occupation controls actual vacuum fidelity: Tr(ρ|0><0|)≥1−n_ss and trace distance to vacuum≤√n_ss. Thus this is asymptotic mode-wise vacuum preparation, not just a covariance or effective-temperature assertion. It does not show global vacuum trace-distance convergence across an extensive lattice.

## 2. Two explicit gauge-invariant realizations

Let 𝓛 be the positive scalar lattice Laplacian acting separately on link/plaquette components, C be lattice curl, B=CA. Translation invariance gives C𝓛=𝓛C. Let c_p=(CE)_p. For s=3,b=1, use

    L_p=√g [v√𝓛 B_p+i c_p],
    U_p^±=exp(±ia (𝓛 B)_p).

The noise operator is a strictly local quadrupolar combination of plaquettes and neighbors. Opposite jumps at rates r/2 shift E by ±a C†𝓛 e_p, giving diffusion r a²λ³ exactly, with drift unaffected. The bath produces Γ=g vλ^(3/2), occupation r a²λ/(4g v²), and relative width gλ. It commutes with Gauss since both B and CE do.

A less demanding fault shape is obtained with s=2,b=1/2. Use the stronger but still absolutely summable quasi-local bath

    L_p=√g [v 𝓛^(1/4) B_p+i 𝓛^(−1/4)c_p].

Its longitudinal/harmonic null space is defined to vanish. The corresponding mode is √(g λ^(1/2))(ω q+i p). Use the strictly local dipolar noise operators

    U_(p,j)^±=exp(±ia[B_p−B_(p+e_j)]),

each sign at rate r/2, for the three lattice directions j. The sum of squared discrete difference symbols is λ, so the physical electric diffusion is r a²λ² exactly. Consequently Γ=g vλ, Γ/ω=g√λ, and n_ss=r a²√λ/(4g v²). Both go to zero with fixed nonzero g,r. Pairing neighboring residual errors into dipoles is supplied, not derived from the preceding error-correcting code; ordinary isolated Wilson errors would reintroduce the s=1 obstruction.

Both baths retain a volume-uniform static bound from λ≤12. The physical magnetic static susceptibility is at least 1/[v²(1+g²12^(2b))] on unit probes in the range of C. Harmonic modes are not prepared or damped by these curls.

## 3. Finite total coupling per row, but not uniformly finite range

In three dimensions write 𝓛=6(I−P), where P is nearest-neighbor symmetric random-walk averaging. The exact positive series is

    √𝓛 = √6 Σ_(m≥1) a_m (I−P^m),
    a_m=Γ(m−1/2)/(2√π Γ(m+1))>0, Σ_m a_m=1.

This is the binomial series and is valid even at the spectral endpoint P=−1 by absolute convergence. It supplies a constructive hierarchy of local random-walk kernels with total absolute coupling ∥√𝓛∥_(∞→∞)≤2√6, uniformly in volume. On any periodic lattice its offdiagonal kernel entries are nonpositive and the sum of the row is zero. For radius R, the absolute mass in its offdiagonal tail is at most √6 Σ_m a_m min(1,m/R²)=O(1/R), using the lifted walk's mean squared displacement m and a_m=O(m^−3/2). Thus the first bath is genuinely quasi-local in an absolute coupling sense and can be approximated in operator row norm.

For the second bath's positive power 𝓛^(1/4), the corresponding binomial argument is identical. The negative fractional power alone is not summable, but only its product with C is used. The heat-kernel representation

    𝓛^(−1/4) C = 1/Γ(1/4) ∫_0^∞ t^(−3/4) C exp(−t𝓛) dt

converges absolutely in row norm. Indeed each discrete derivative of the product heat kernel has ℓ1 norm at most 2 times the one-dimensional heat probability p_t(0)=O(min(1,t^−1/2)): the symmetric unimodal one-dimensional continuous-time random-walk kernel has telescoping variation 2p_t(0), and the other coordinate kernels have ℓ1 norm one. Unimodality follows from the one-dimensional heat maximum principle applied to adjacent differences, or standard heat-kernel formulas. For periodic lattices the corresponding periodized derivative norm is no larger. Thus the above integral converges both at zero and infinity with volume-uniform constant. Both fractional bath coefficients are finite in total coupling per row despite infinite support on the infinite lattice.

However this is not a finite-depth strictly local reservoir. If the square-root kernel is spatially truncated at R while restoring its zero row sum, its Fourier symbol f_R(k) obeys f_R(k)≤ const |k|² R: each positive offdiagonal difference contributes at most |k|²|x|²/2, and the truncated second moment is bounded by O(R) from the 1/R tail estimate. Consequently f_R(k)/√λ→0 for fixed R or R|k|→0. A finite-range bath cannot match the Maxwell annihilator at arbitrarily small k. Conversely the omitted Fourier symbol is O(1/R), so R|k|→∞ suffices for relative matching on an infinite lattice. A walk-depth truncation at M gives f_M(k)=√6 Σ_(m≤M)a_m[1−(1−λ/6)^m] and must have Mλ nonvanishing to avoid mismatch. The absolute row norm resource is finite, but the required length or memory scale grows with wavelength.

This matters for vacuum occupancy: with a mismatched restoring coefficient u(k) replacing ω in L=√(gλ^b)(u q+i p), the noise-free steady occupation is exactly

    n_mismatch=(ω/u+u/ω−2)/4.

Thus fixed-range truncation with u/ω→0 gives divergent occupation even at r=0. No finite-depth physical implementation of the exact power kernel is claimed. Additional-dimensional extension methods are relevant but not simulated here.

## 4. Numerical checks

27 mode scans across s=1,2,3 and b=1 at L=8…2048 verify the exact covariance, occupation and susceptibility identities. Nine further dipole scans s=2,b=.5 verify the stronger construction. At fixed g=.7,v=1.3,r=.2,a=.5:

* L=2048, b=1: relative linewidth 6.58867e−6 and susceptibility .5917159763. Ordinary s=1 errors give occupation 1122.60191; dipolar s=2 at this slower bath gives constant .01056636; quadrupolar s=3 gives 9.94546e−8.
* L=2048, b=.5,s=2: ω=.0039883485, linewidth 8.56527e−6, relative width .00214757, χ_B=.5917132473, occupation 3.24172e−5 (mode vacuum fidelity≥.99996758). This achieves the target without reducing the local error rates as L grows, under the engineered noise shape and quasi-local bath.
* Noise-free matched controls at every L have exact vacuum covariance.
* Full square-root torus kernels at L=8,16,32,64,128 verify nonpositive offdiagonals and zero sum; row ℓ1 approaches 4.77520447 at L128 below 2√6. At L128, radius 4 matches only .04027 of the lowest Fourier root, radius32 .32399 and radius64 .68966. 16 random-walk-depth truncations verify the same scale obstruction and mismatch occupation.

The executable JSON labels inverse covariance symplectic area as purity_cov. It is a covariance proxy, not asserted to be actual purity of the non-Gaussian Poisson-driven state. The independent occupation-based vacuum fidelity bound does not assume Gaussianity.

## 5. Honest scope and next gate

This closes a mathematically explicit fixed-coupling sharp-pole plus mode-vacuum target in a supplied noncompact Maxwell model. It identifies the missing mechanism: residual neutral errors must carry extra spatial derivatives (dipole/quadrupole cancellation), and the bath must supply the nonanalytic vacuum frequency matching. The bath has uniform total spatial coupling but not strict finite range, and the fault correlations are engineered. No compact-to-noncompact transfer, native clock, nonlinear gravity, interacting matter, actual reservoir realization, or autonomous emergence of the noise multipoles follows. A next decisive test is whether independent local error-correction hardware naturally forces a neutral defect to appear in a curl dipole rather than as a single plaquette Wilson operator, and whether local coherent bulk ancillas realize the required fractional frequency matching at finite energy/latency cost.

Replay: OPENBLAS_NUM_THREADS=1 python photon.py
