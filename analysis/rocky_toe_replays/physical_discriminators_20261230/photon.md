# Two-frequency spectral certificate, compact neutral dressing and native reciprocal polaritons

Baseline 136acf3fb6af88070677a1bd6c733e5bc0bcf9ba. Parallel Passes 13148–51 concern sourced gravitational waves, spacetime Regge blocks, entanglement-area curvature and curved-block evolution; they do not establish compact photon spectral weights. Earlier Rocky packets constrained_geometry_20261230/photon.md and response_signs_20261230/photon.md proved rare monopoles/perimeter despite a finite-Higgs magnetic-visible gap log(2) per isotropic Euclidean tick, while reciprocal_constraints_20261229/photon.py supplied the native Freudenthal curl symbol. The following gives a direct sharpness criterion for *any* suitable transfer spectral measure, an exact finite-coupling full compact neutral dressing (unitarily removable, benchmark only), and a genuinely coupled linear neutral polarization model in the unwrapped no-monopole sector. It is not a proof of interacting charged compact QED at fixed nonzero physical elementary coupling.

Primary sources: [Osterwalder–Seiler, Gauge Field Theories on a Lattice (1978)](https://doi.org/10.1016/0003-4916(78)90039-8) for positivity/transfer; [Fröhlich–Spencer (1982)](https://doi.org/10.1007/BF01213610) for the known massless pure 4D compact gauge phase (not re-proved here); [Garban–Sepúlveda (2021)](https://arxiv.org/abs/2107.04021) for Villain Gaussian/defect corrections; [Hopfield, Phys Rev 112, 1555 (1958)](https://doi.org/10.1103/PhysRev.112.1555) for the established coupled electromagnetic-polarization oscillator method. The specific measurable Jensen diagnostic, exact subgap neutral dressing measure, and native combined static/magnetic response are this packet's results.

## 1. Three Matsubara measurements give a rigorous gap and sharpness certificate

Fix spatial momentum and a Hermitian spatial magnetic mode (or use the paired momentum adjoint), subtract its vacuum expectation. Positive transfer gives C(t)=integral exp(-E |t|) dw(E) with positive measure, E in positive tick-energy units. A nonnegative local zero-time contact c may be included, e.g. from integrating auxiliary Villain integers. Assume S(0)=sum_t C(t) finite and nonzero at the chosen nonzero spatial momentum. Sum the geometric series:

    S(omega) = c + integral [sinh E / (cosh E-cos omega)] dw(E).
    S(0) = c + integral coth(E/2) dw(E).

Let a=4 sinh²(E/2), x=4 sin²(omega/2), normalized static susceptibility measure dμ = coth(E/2) dw(E)/S(0), including c/S(0) as an atom a=infinity. Then

    R(x)=S(omega)/S(0) = integral z dμ,  z=a/(a+x) in [0,1].

A finite x at positive ω has deficit δ=1-R(x)=integral x/(a+x)dμ. Any spectral lower edge m implies δ <= x/(4 sinh²(m/2)+x), hence

    E_min <= 2 asinh(|sin(omega/2)| sqrt((1-δ)/δ)).

More strongly, for threshold m let b=x/(4sinh²(m/2)+x). The fraction of static susceptibility below m is at least max(0,(δ-b)/(1-b)). Sharp: a two-point distribution at a=0 and a=4 sinh²(m/2), interpreted by limit when needed, saturates the extremal lower bound. A uniform nonzero δ along ω proportional to |k| implies visible spectral weight at energy O(|k|), not merely a rare defect bound. δ alone cannot prove a sharp pole.

Now choose a second frequency such that x2=ρ x1, ρ>1 (both in lattice-frequency range). Then z2=f(z)=z/[ρ-(ρ-1)z]. Since f''=2ρ(ρ-1)/[ρ-(ρ-1)z]^3 >=2(ρ-1)/ρ², Jensen yields

    J=R(x2)-f(R(x1)) >= (ρ-1)/ρ² Var_μ(z) >= 0.

This is a direct *three* Matsubara measurement criterion (zero and two nonzero). Equality is precisely a single transfer energy in static-susceptibility weighting, including the pure-contact degeneracy. Every measured J bounds the variance; with threshold u, Chebyshev gives μ(|z-R1|>=u) <= ρ² J/[(ρ-1)u²]. This interval converts monotonically to an energy band using a=x z/(1-z). If x1(k) tends to zero, R1→r strictly between 0 and 1 and J→0, then the normalized static susceptibility spectrum concentrates at E/omega1→sqrt(r/(1-r)). This is a sharp *rescaled* acoustic spectral limit, not a guarantee of an isolated atom or stable exact lifetime at every finite k. The finite-gap case instead has R1→1. The diagnostic is independent of gauge fixing; spatial gauge-invariant magnetic observables have positive transfer. It does require connected vacuum (or appropriate positive symmetric finite-temperature spectral representation), real nonnegative contact, and careful finite-time truncation; not arbitrary signed temporal cross-correlations. Amplitudes of S(0) and real-space locality are separate checks.

The earlier finite compact Higgs theorem E_min>=log2 implies a>=1/2, so δ<=x/(1/2+x). At ω=.1,.05,.025,.0125 the respective upper bounds are .01959183,.00497409,.00124837,.000312398. The acoustic comparator below has δ→.51077, so the two hypotheses differ at arbitrarily small k even though Higgs Wilson perimeter/monopole indicators can look better.

## 2. Exact fixed-coupling compact neutral dressing, with subgap magnetic spectrum

Keep the full compact link rotor A_e, integer E_e, Gauss D E=q, and the pure Wilson Hamiltonian H_W=U/2 sum E_e²+K sum (1-cos (C A)_p) (or any compact physical Hilbert where the following unitary is defined). Add a neutral real oscillator x_e,p_e of positive gap Ω per link. With W=exp(i g sum E_e x_e) at any fixed real g, define H_g=W(H_W+H_osc)W†. Since W is a product of on-link unitaries, translations of compact angles are exactly legitimate, and [W,D E]=0. The displayed local Hamiltonian becomes

    H_g = U/2 sum E² + K sum [1-cos(CA+g Cx)]
          + 1/2 sum[(p-g E)²+Ω² x²].

This retains the entire compact rotor space, including all winding/monopole configurations; no assumption of flat sectors. The original field sin(CA)_p is measurable and no longer a pure field observable in the decoupled presentation. Projecting W† sin(CA)_p W=sin(CA-gCx)_p onto the neutral oscillator vacuum gives

    <0_osc| W† sin(CA)_p W |0_osc>
       = exp(-g² ||C_p||²/(4 Ω)) sin(CA)_p.

At translation-invariant fixed plaquette shape ||C_p||² is constant (4 for unit square, 3 for triangle). Calling this nonzero factor α, the original magnetic spectral measure of H_g, on the interval [0,Ω), is exactly α² times the pure magnetic measure there. For a fixed-momentum sum the factor is common. Other terms create at least one neutral quantum, so cannot cancel or contaminate subgap contributions. The bound is uniform in volume and at finite nonzero couplings. Electric E has *exactly* its pure spectral measure; oscillator momentum p below Ω has spectral measure g² times that of E, whereas x has no subgap weight. This gives a concrete model where apparent shared photon-matter spectral response can be entirely an on-link change of variables. If the pure sector exhibits a massless magnetic pole, as sought in the project, this full compact model preserves it with nonzero explicit residue. Known pure weak-coupling deconfinement/massless result is cited, not independently translated here into a sharp magnetic-pole theorem. The dressed model is unitarily equivalent to a decoupled one, thus no new genuine scattering or electromagnetic induction is claimed. It is a fixed-coupling control and warns against mistaking identical spectra or mixed correlators for genuine interaction.

Six finite square-plaquette controls use physical rotor m=-8..8 (E=m times oriented plaquette boundary) and the coupled normalized oscillator coordinate X=(sum signed x_e)/2; the other three oscillator modes are spectators. The unitary is evaluated directly in a truncated oscillator basis (18 or 20 states), not by assuming its truncated CCR is exact. Diagonalization confirms full unitary spectrum residual <4.84e-13, magnetic vacuum projection residual <8.1e-16 and four subgap moments residual <2.59e-13. For g=.9, Ω=3, bare weight below Ω is .3660701, dressed .2133267, exactly the Gaussian factor α²=.5827483 to numerical precision.

## 3. Reciprocal neutral polariton on the actual native incidence geometry

Go beyond unitary dressing in the noncompact/unwrapped zero-monopole, zero-global-flux gauge sector. Supply a neutral material displacement X_e with conjugate p_e on each link, Maxwell vector A and displacement E, gauge transformations A→A+D^Tχ, Gauss D E=q. Consider the positive Hamiltonian

    H = ||E-gX||²/(2ε) + K ||C A||²/2 + ||p||²/2
        + Ω² ||X||²/2 + v² ||C X||²/2,

with ε,K,Ω positive. It is gauge invariant since C D^T=0; X is neutral but induces bound charge -g D X; the physical electric field is (E-gX)/ε. Both field and matter exert forces, and there is a genuinely changed spectral dispersion, not the removable coupling of section 2. This is a lattice Hopfield-type comparator, not a new general polariton mechanism or a derivation of the primitive exchange. On contractible spacetime a closed Villain integer 2-form is exact and can be unwrapped together with A; on periodic lattices restrict also to zero global flux, with harmonic sectors treated separately. Thus the real-variable model is a controlled comparison to hard-constrained compact theory, **not** general finite-monopole compact dynamics.

For any nonzero transverse eigenmode C†C with eigenvalue λ>0, set Ω_k²=Ω²+v² λ, c²=K/ε, G=g²/ε. Equations for canonical (A,X,E,p) give characteristic polynomial

    (ω²-c² λ)(ω²-Ω_k²)-G ω²=0.

Both roots x±=ω±² positive for λ>0, Ω>0; product c²λ Ω_k² and sum c²λ+Ω_k²+G. At λ→0, lower mode x−/λ→(K/ε)/(1+g²/(εΩ²)), upper x+→Ω²+G. Longitudinal polarization has gap sqrt(Ω²+G); Gauss removes the longitudinal photon. Two acoustic gauge branches on native Freudenthal come from the two small positive C†C eigenvalues, and the four optical gauge branches do not disappear. At k=0 reserve harmonic/gauge nulls separately.

The magnetic Euclidean frequency kernel of one transverse mode is

    S_B(ν) = λ/ε / [ν²+c² λ+G ν²/(ν²+Ω_k²)]
           = λ/ε [Z−/(ν²+x−)+Z+/(ν²+x+)],
    Z−=(Ω_k²-x−)/(x+-x−),  Z+=1-Z−.

Both residues nonnegative, static S_B(0)=1/K exactly, and Z−→Ω²/(Ω²+G)>0. With Hamiltonian transfer exp(-a_t H), magnetic spectral weights are λZ/(2ε√x) at tick energies a_t√x. Therefore the soft pole is visible and sharp in the infrared, with effective propagation speed c_eff²=K/(ε+g²/Ω²) in normalized spatial metric and no need to send g→0. This gives controlled time sampling/refinement of the supplied Hamiltonian, not a derivation of it from compact matter ticks.

There is also an exact electrostatic consequence. In unwrapped fixed charge sector E_L=D†(DD†)^+q, longitudinal X minimizes at X_L=g E_L/(ε Ω²+g²). Its displaced oscillator has the same excitation frequencies and vacuum energy as neutral case; the transverse sector is unchanged. Hence

    E_ground(q)-E_ground(0) = q† (DD†)^+ q / [2(ε+g²/Ω²)],
    -g D X = -g² q/(εΩ²+g²).

That is *partial dielectric polarization*, not a Higgs gap. The exact Green function is long ranged in the growing 3D native graph and its coefficient is the same ε_eff governing c_eff. This proof is for real unwrapped E, not integer compact rotor longitudinal twists. It makes the distinction quantitative: neutral gapped charge rearrangement can slow light and reduce Coulomb energy without producing a mass, whereas charged condensed matter induces a gap.

## 4. Numerical replay and scope

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python photon.py. All assertions pass: six compact controls, 256 independent random positive transfer mixtures (with contacts) for gap / low-weight / variance inequalities, 64 charged constrained minimizations, 48 native deterministic modes (six positive modes at eight refinement levels) and 1200 random native modes. Canonical linearization residual 5.33e-15, dielectric kernel residual 3.34e-16, static Coulomb energy residual 1.43e-14 and polarization charge residual 1.19e-15. Parameters ε=1.4, K=1.8, Ω=1.3, g=.9, v=.6 give ε_eff=1.87928994, residual unbound field-charge fraction .74496222 and c_eff=.97867695 in normalized native q_eff=sqrt(k^T S k/8). For native period refinement m=128, both branches have speeds .9786623,.9786643, lower energy .0133977 vs optical 1.50622; static susceptibility of lower pole ≈.999972. At tick .4 and frequency ω1=.4 q_eff the ratio R1=.489233 and Jensen excess 6.38e-6; certified variance <=2.56e-5, soft spectral edge <=.00535925 per tick. No hardware or full CI. Fixed elementary coupling *genuine* reciprocal charged compact photon, all monopole sectors with non-removable coupling, and induced constants remain open. The sharpness diagnostic supplies a particularly economical decisive target for a future interacting compact simulation.
