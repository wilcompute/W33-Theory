# Infrared magnetic pole in genuinely reciprocal compact charge dynamics

The previous polynomial photon theorem proved a nonzero first-shell magnetic spectral pole for finite, nonlinear compact link Hamiltonians when record size and mixer strength scale jointly with spatial volume. It did not include mobile interacting matter. Merely adding a bounded matter hopping perturbation fails the earlier low-level gap test, since the photon gap shrinks as 1/L. Here we instead use a selected-mode, position-dependent phase that makes the *soft-mode commutator* small even at fixed nonzero reciprocal charge hopping. This yields a spectral measure bound directly from the interacting ground, with no matter excitation-gap assumption.

We use a well-known infrared idea, the Pauli-Fierz position-dependent transformation which removes the constant vector potential from a localized charged particle. See, for example, the pull-through and Pauli transformation discussion in [Spectrum of the semi-relativistic Pauli–Fierz model II](https://ems.press/content/serial-article-files/33847), and the microscopic charged-system dipole-gauge treatment in [Waveguide QED in the dipole gauge, PRA 109 033715 (2024)](https://zaguan.unizar.es/record/133447/files/texto_completo.pdf). The project-specific result is the controlled mode-by-mode magnetic pole in the native finite Gauss-record construction, including the explicit polynomial compact scaling and a direct bound for its genuinely interacting Hamiltonian.

## 1. Exact reciprocal model with a localized mobile charge

Take a periodic cubic graph of side L>=4, N=L³ vertices, integer edge electric fields, incidence B and plaquette boundary F. As in the preceding theorem, retain the zero-harmonic-winding cycle lattice Lambda=im_Z F; the longitudinal correction and any source-dependent harmonic electric flux constants are kept separately. Fix a positive source at o, and allow an oppositely charged particle to move quantum mechanically in a finite contractible trap graph of nearest-neighbor vertices in an ordinary coordinate box of diameter D. It does not cross a periodic seam. The box and a path from o to each allowed site remain contractible; for the proof D is fixed, though the Gaussian bound below allows D=o(L). This trap is supplied, not a spontaneously confined or freely propagating charged particle in the bulk.

For each position v choose a reference integral path e_v of length O(D) from o to v, multiplied by charge integer Q. Physical states have Be=Q(δ_o−δ_v) and e−Q e_v in Lambda. A hop from v to w along oriented edge l shifts e by σ Q u_l, where σ is the traversed orientation. The difference between the reference paths plus that edge is a contractible integer cycle, so the exact reciprocal hop preserves the chosen winding convention and Gauss. Its inverse is included. The infinite record Hamiltonian is

    H_C = U/(2S)||e||² + KS Σ_p[1−(T_p+T_p†)/2]
           + V_trap(v) − h Σ_(trap edges)(|w,e+Q u_l><v,e|+h.c.),

in Gauss-resolved basis. h>0 and q=Q/sqrt(S) in the scaling are fixed nonzero; a bounded supplied V_trap>=0 may be omitted. Every term acts in the actual charge/field joint space. Finite hard link range |e_l|<=R is its Dirichlet compression. For a growing Q, one such spatially local hop shifts many elementary unit records; no fixed-arity autonomous implementation or duration is asserted.

The trap hopping norm is bounded by h d_max, where d_max<=6 is its maximum coordination, including the contractions in the finite model. Adding an irrelevant positive constant h d_max therefore makes the field form plus source constants positive. This is essential when adapting localization/min-max to the interacting Hamiltonian.

Fourier transforming Lambda in each source sector gives a twisted transverse torus as previously. The difference of source twists and the exact shift of cycle coordinates give the phase exp(i Q a_l) where a is the transverse angle vector. In the rescaled local chart y=sqrt(S)a, this is exactly exp(i q y_l). So in the Gaussian comparison the full reciprocal Hamiltonian, including all transverse modes, is

    H_G = U||P||²/2 + K||F^T y||²/2 + C_v + V_trap(v)
            − h Σ_(l:v->w)(|w><v| exp(i q y_l)+h.c.).

C_v is the constant energy from the orthogonal complement of im_R F in Q e_v/sqrt(S), i.e. graph Coulomb plus the fixed source-dependent harmonic electric value. Its size is bounded by U q²||e_v||²/2=O(D) (the integer reference path may be chosen simple). Thus it does not upset the O(N) field ground energy controls. No independently supplied photon-source interaction is inserted here: the phase is the same integer Gauss shift as the reciprocal correction model.

## 2. Remove the leading soft vector potential by an exact matter-dependent phase

Select a real normalized first-shell cubic transverse mode u in edge space. For example wavevector k=(2π/L,0,0) and y polarization with a real cosine profile has |u_l|<=sqrt(2/N), and changes between neighboring sites by <=k sqrt(2/N). Either first-shell polarization and either sine/cosine standing wave has the same bound. Its real coordinate A=u·y and momentum P_u are canonical, its frequency

    ω=2 sqrt(UK) sin(π/L).

Write y_l=u_l A+y_(remaining,l), retaining all remaining transverse oscillators and all their interactions. At a reference site v0 define χ(v)=u_const·(v−v0), where u_const is the local three-vector of the chosen normalized mode at v0. On the trap,

    ||χ|| <= C D/sqrt(N),
    r_l = u_l−[χ(w)−χ(v)],  max_l |r_l| <= C k D/sqrt(N),

for all positively oriented local edges (sign reverse similarly). These are direct Lipschitz bounds on the actual lattice plane-wave coefficients. Apply

    W = exp(i q A χ(v)),

so H'_G=W† H_G W. This exact unitary preserves the chosen magnetic quadrature A and all source position probabilities. Its soft oscillator kinetic is now U(P_u+qχ)²/2 (including the positive dipole self-energy), and the soft hopping phase becomes exp(i q r_l A). All other transverse couplings remain fully interacting and commute with the chosen A,P_u apart from the explicit matter factors. No small h, q, or hard-mode amplitude is assumed.

With

    b=sqrt(ω/(2U)) A + i sqrt(U/(2ω)) P_u,

the exact operator identity on the oscillator form core is

    [H'_G,b] = −ω b + R_soft,

where the remainder is a bounded operator with

    ||R_soft|| <= |q| ( sqrt(Uω/2)||χ||
                  + h d_max sqrt(U/(2ω)) max_l |r_l| )
                = O(D/L²).

The kinetic cross term gives the first bound from [P_u,b]=−i sqrt(ω/(2U)); the self-energy commutes with b; the derivative of the residual hopping phase times the row-sum hopping bound gives the second. Before the transformation the naive bound on the soft Peierls commutator is O(1/L), the same order as ω, and is insufficient. The explicit matter phase gains a factor D/L in the relative error. This is a controlled infrared replacement of the earlier finite-gap Feshbach argument, not a perturbation by the entire matter Hamiltonian.

## 3. Nonzero pole for the interacting Gaussian Hamiltonian, no matter gap required

Let Ω be any Gaussian interacting ground state, in the transformed gauge, of energy E_G. Pulling b through the ground equation gives

    (H'_G−E_G+ω)bΩ=R_soft Ω,
    ||bΩ|| <= ||R_soft||/ω = O(D/L).

Since the mode's vacuum quadrature is m_0(b+b†), m_0²=ω/(2K), the norm of the magnetic probe applied to this actual joint ground is m_0[1+O(D/L)]. The same commutator gives

    ||(H'_G−E_G−ω)(b+b†)Ω|| <= 4||R_soft||.

Indeed [H'_G,b†]=ω b†−R_soft†; use the preceding annihilation norm. By the spectral theorem the magnetic-probe normalized mean-square frequency error is O(D²/L^4). Thus for fixed D and fixed arbitrary finite hopping and charge, the photon pole at frequency ω~2π sqrt(UK)/L retains nonzero normalized residue. Even with other modes and matter fully coupled, a normalized magnetic spectral measure on frequencies scaled by L has variance about Lω tending to zero. No isolated matter band or matter excitation gap is assumed. A finite number of localized charges can be included with ||χ|| and residual hopping bounds summed over them. If their relevant total charge-weighted trap size grows like L or faster, this proof ceases to certify a pole. In particular it gives no finite-density or unbound propagating charged-particle theorem.

## 4. Transfer to actual finite compact nonlinear, interacting Hamiltonians

The preceding pure-field photon proof used a uniform compact magnetic chart and energy form localization. We now make the record powers even more conservative so that an **operator** commutator, rather than only low spectrum matching, can be controlled in the interacting ground, without assuming any many-body spectral gaps. Fix D,h,U,K and choose

    S=L^32,    δ=L^(-8),    R=ceil(L^76),
    Q=nearest integer to q_phys sqrt(S).

These enormous powers are sufficient mathematical bounds, not efficient implementations. The bare ratio U/(K S²) tends rapidly to zero; this is a weak-compactness scaling, **not a proof at fixed compact coupling**. The interaction h and charge q=Q/sqrt(S) remain physically finite in the displayed unscaled Hamiltonian and the Gaussian comparison retains their full Peierls phases at finite L.

### A. Localize the actual interacting compact ground

Use the exact cubic chart of the earlier theorem: if the principal face-angle norm is <δ, integer wraps have zero cube coboundary and zero flux periods (norm bounds sqrt(6)δ and Lδ respectively), hence are an exact integral coboundary. The configuration is one Euclidean transverse chart. The source twist phases are removable locally for every trap position and leave precisely the Gaussian Peierls hopping, with no Taylor expansion of that hopping. Scalar angle cutoffs are the same in all position components and commute with this entire hopping matrix. Adding the constant h d_max makes the interaction plus trap/source diagonal positive, so the preceding IMS proof applies with unchanged O(N) energy scale.

In particular use χ_cut, ζ_cut with χ_cut²+ζ_cut²=1, χ_cut supported ||b||<δ and equals one for ||b||<=δ/2. The derivative is O(1/δ) in unscaled angle and O(1/(sqrt(S)δ)) in y. Bound compact angle loss by O(N/(Sδ²)), compare potentials with relative error O(δ²), and use IMS localization cost O(1/(Sδ²)). The finite electric cutoff proof also goes through: loop shifts change ||e|| by O(1) and the charge shifts by O(Q)=O(sqrt(S)), so the latter add only O(h S/R²) to the electric cutoff form error. The angular-data cutoff energy discrepancy is O(Nδ²+N²/(Sδ²)+1/(Sδ²)), and electric cutoff energy discrepancy O(S N²/R²). At the displayed powers both ground energy comparison and cutoff-form energy comparison are O(L^-10) or better.

Map the angle-localized finite compact ground to the Gaussian chart and apply W†, obtaining x. Then

    ||x||² = 1−O(L^-13),
    <x,(H'_G−E_G)x> = O(L^-10).

Also the complement ζ_cut times the compact ground has positive shifted compact energy O(L^-10), not just small norm: use the angular IMS identity, the ground energy upper bound and the harmonic ground lower bound for the localized component. The same statement holds when the compact eigenvector is embedded from its hard electric truncation because the forms agree exactly under Dirichlet compression. All constants may depend on fixed h,q,D,U,K.

### B. No Gaussian ground-state gap is needed to control the localized state's soft occupation

Let P_low be the Gaussian spectral projection onto [E_G,E_G+η] with η=L^-3<ω. Even if there are arbitrarily low matter excitations, the commutator is sufficient. On this subspace,

    (H'_G−E_G+ω)bP_low − bP_low(H'_G−E_G)P_low = R_soft P_low.

Using the positive-gap Sylvester equation's integral solution (integrate the exponentially decaying e^(−t(H'_G−E_G+ω)) on the left and e^(t(H'_G−E_G)) on the right, bounded by e^(−(ω−η)t)) gives

    ||bP_low|| <= ||R_soft||/(ω−η).

The norm existence of bP_low follows first from the positive oscillator form and bounded source/hopping energy; the equation may equivalently be justified on its standard form core and extended to that spectral subspace. The Gaussian comparison x has energy excess ε=O(L^-10), so its discarded high-energy norm squared is <= ε/η=O(L^-7). The shifted interacting kinetic controls the bare oscillator form: use P_u²<=2(P_u+qχ)^2+2q²χ², with bounded χ, and positivity/boundedness of remaining terms. Thus ω b†b<=C(H'_G−E_G+CN) as forms. For the high component its occupancy is at most O((ε+Nε/η)/ω)=O(L^-3). Combining both parts yields

    ||b x|| = O(1/L)

for fixed trap parameters. The Gaussian magnetic quadrature M_h=m_0(b+b†) therefore satisfies

    ||M_h x||=m_0[1+O(1/L)],
    ||(([H'_G,M_h]−ω M_h)x)||=O(L^-5/2).

This avoids any projection onto an assumed unique interacting matter or photon ground. The first estimate uses ||b†x||²=||x||²+||bx||²; the second uses the exact bounded remainder and annihilation norm.

### C. Direct compact magnetic commutator and hard electric boundaries

Use the original exact local gauge-invariant sine probe M=√S f·sin b, where F f=√λ_1 u. In the local chart M_h=√λ_1 A. Their difference on the localized state is bounded by O(δ² sqrt(N)), from the cosine energy bound. Their gradients in y coordinates satisfy

    ∇_y M = F diag(cos b) f,
    ||∇_y M−∇_y M_h|| <= C δ²   (on the chart),
    ||∇_y M|| <= C everywhere,
    Δ_y M = −4 M/S,

because each face has four distinct edge coefficients of magnitude one. The scalar M commutes with all angle-dependent hopping terms, including the matter matrices, and with its own potential. Its kinetic commutator is thus the exact differential operator

    [H_C,M]=−U(∇_y M·D_y + (Δ_y M)/2),

where D_y is the covariant derivative carrying the source twist (and, on the chart after W, the additional matter-dependent phase in the chosen mode). The kinetic norm of the chart state is O(sqrt(N)), so the difference of this local commutator from [H'_G,M_h] contributes O(δ² sqrt(N)); the Laplacian term is negligible. Moving χ_cut across the differential operator adds O(1/(sqrt(S)δ))=O(L^-8). On the angle complement the covariant gradient norm is O(L^-5) by the positive complement energy bound plus the cutoff derivative; also ||ζ_cut M Ψ||=O(L^-5) because |f·sin b|²<=||sin b||²<=2Σ(1−cos b_p). This controls the nonharmonic region without assuming it empty.

Finally account for the finite link boundary *operator* error, not just energies. On a finite-model ground Ψ, ||e Ψ||²=O(S N) by positivity after the bounded hopping shift. Any omitted plaquette or matter hop must originate within O(Q+1) of a hard boundary |e_l|=R, hence that boundary shell norm is O(sqrt(SN)/R). In the comparison to the infinite operators, only off-diagonal terms cross the boundary. The full off-diagonal Hamiltonian norm is <= C S N+O(1); the sine probe norm is <=sqrt(S)√(3N)=O(sqrt(SN)). Writing P_R for the hard cutoff, the exact finite commutator difference P_R H_C P_R M P_R − P_R M P_R H_C P_R − P_R[H_C,M]P_R consists of the two boundary-crossing products. Their norm when applied to Ψ is bounded by

    C (SN)^(3/2) sqrt(SN)/R = C S² N²/R = O(L^70/R)=O(L^-6).

The large electric diagonal never crosses the boundary. Compression of the probe itself discards at most O(SN/R) in norm. These elementary conservative bounds explain the large but polynomial R used here.

Combining A–C and the Gaussian estimate gives the following direct finite-Hamiltonian result:

    ||M_R Ψ||² = ω/(2K) [1+O(1/L)],
    ||(H_R−E_R−ω) M_R Ψ|| = O(L^-5/2),

where M_R is the actual compressed gauge-invariant sine probe. The second relation follows from the exact finite commutator [H_R,M_R] on its true ground and the estimates above. Dividing its squared norm by the probe's O(1/L) weight yields normalized spectral mean-square frequency deviation O(L^-4). Therefore, without selecting a matter eigenband or isolating a compact photon eigenvalue from the many-body spectrum,

    L Σ_j |<Ψ_j,M_R Ψ>|² δ_(L(E_j−E_R))
        -> π sqrt(U/K) δ_(2π sqrt(UK))

weakly as a finite positive measure. In particular a window |E_j−E_R−ω|<=L^-3/2 captures all but O(L^-1) of its normalized magnetic weight by the second moment bound. This is a sharp magnetic pole even if other excitations coexist near it. Every first-shell polarization of the cubic mode can be treated by its own exact phase; the frequency and residue are the same, even though the local trap breaks global translation invariance. It establishes a common transverse cone for those photon polarizations, not a universal relativistic velocity of mobile matter. The matter trap is finite and its hopping is supplied; an unbounded relativistic charge band is not derived.

## 5. Numerical controls

Replay `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python softmatter.py > softmatter.json` (NumPy/SciPy). The first test family constructs a nonperturbative four-position square trap coupled to a normalized soft first Fourier mode at volumes L=4..128 and a strongly coupled hard oscillator. The hard oscillator is a deliberately supplied finite bath comparator, not the full huge cubic photon lattice. The trap Coulomb energies use the actual periodic cubic Green function (FFT-symbol sum); the phase gradient, dipole transformation and soft momentum term are retained in the actual truncated two-mode matrix. It reports exact full probe-norm and frequency moments by matrix action on the ground vector, actual soft annihilation and creation residuals, soft/hard truncation boundary probabilities, ground matter probabilities and the analytic mode commutator bounds. Large finite hard-mode occupation may coexist with an increasingly sharp soft magnetic probe.

Representative two-mode interacting control at strong h=1.5,q=3:

| L | bare soft commutator bound/frequency | dressed bound/frequency | measured magnetic relative RMS width | probe weight / harmonic weight |
|---:|---:|---:|---:|---:|
| 8 | .454334 | .519577 | .0656068 | .9991818 |
| 16 | .441302 | .233233 | .0379674 | .9998648 |
| 32 | .438118 | .109040 | .0209010 | .9999794 |
| 64 | .437327 | .0525167 | .0110214 | .9999971 |
| 128 | .437129 | .0257445 | .00566647 | .9999996 |

At L=128 the genuinely dressed ground has residual soft occupation 2.27868e-6, hard occupation .0969072, annihilation residual .000299329 and creation residual .000223611. The analytic dressed bound on each commutator residual is about .0012637; the finite oscillator cutoffs are 12 soft and 18 hard levels. Hard upper-boundary ground probability is 2.92e-11 and the soft boundary probability is in the recorded certificate. The bare bound does not become small relative to the frequency; the dressed bound does. The softer h=.8,q=1 control has relative RMS width .00225606 at L=128, versus .0278553 at L=4. These are actual magnetic full-spectrum RMS quantities, not fits to isolated eigenvalue gaps.

The second independent family uses the actual compact integer link model on the periodic two-dimensional 2x2 zero-winding chart with four mobile positions on a contractible square, exact plaquette and reciprocal integer charge shifts, hard electric cutoffs, and nonzero interacting hopping .3 or .8. It measures the full magnetic probe moments, not merely the lowest eigenpairs. It is a small geometry stress test of the interacting finite-record rule, not an implementation of the enormous L^32, L^76 scaling. The six exact integer sectors/model controls contain 248,386 physical basis states and 236,944 forward charge shifts checked against the exact electric displacement. At fixed hopping h=.8, S=1,4,16 the magnetic relative residues are .495762,.838479,.948272; full probe mean frequencies 2.25952,1.95764,2.00233; full spectral mean-square errors to the harmonic gap 2 are 2.04464,.213892,.0368922. At S=16 the actual matter position ground probabilities are [.346277,.238213,.238213,.177297], demonstrating nonzero coherent mobile-sector population, not a static source calculation. The full spectral weight within frequency distance 1 of the harmonic gap is at least .963108 by the numerical second-moment control. At h=.3 the corresponding S=16 relative residue .955471 and mean-square error .0211545 show the same tendency. No interval certification of the finite eigensolver precision is asserted. The growing three-dimensional result is analytic as proved above.

The supplied trap, charge scaling, couplings and cubic geometry remain assumptions. No mobile finite-density Coulomb phase at fixed compact coupling, autonomous confinement, observed physical mass or gauge coupling, gravity, or complete TOE is claimed. The important advance is that a sharp magnetic pole can now coexist with a genuinely reciprocal quantum localized charge at fixed nonzero h and q in a controlled compact-to-continuum scaling, without assuming a matter gap or treating the charge merely as a prescribed background.

## 6. Why a common cone is still a nontrivial demand at finite density

The localized-matter theorem does not imply that an extensive quantum dielectric has the empty-vacuum speed. As an explicit supplied comparator, retain one transverse Fourier oscillator a,P with bare frequency c sqrt(lambda) and couple it to a collective harmonic dipole x,p at gap Delta through the very same positive momentum square U(P+g x)^2/2. With matter oscillator mass M, the homogeneous normal-mode determinant is

    [c² lambda−ω²][Delta²−ω²] − (U g²/M) ω² = 0.

This follows from the exact canonical equations ddot a+c² lambda a=U g dot x and M ddot x+M Delta² x=−g dot a. The self-energy term is retained; no independent negative mass term is required. Let G²=U g²/M. The low polariton branch has limiting phase speed

    c_eff/c = Delta/sqrt(Delta²+G²),

and the upper mode remains gapped at sqrt(Delta²+G²). A nonzero collective coupling can therefore change the speed even while locality, reciprocal interaction, and the positive dipole square hold; the localized theorem's volume normalization was essential. The executable verifies the analytic roots at 16 controls up to L=512, where Delta=1.3 and G=2 give speed ratio about .545. This is a hypothetical supplied harmonic dielectric, not a derivation of finite-density dielectric response from the finite compact matter model. It prevents overclaiming a universal cone from the single localized-charge pole. A further independent obstruction is that the graph hopping coefficient h is still free: already the free nearest-neighbor tight-binding band has adjustable group speed and quadratic low-momentum dispersion, whereas the transverse field wave speed is sqrt(UK). Deriving a relativistic matter spectrum and its common cone requires additional microscopic constraints.

## Reproducibility refinement
The periodic 2x2 magnetic first shell is degenerate. Its probe is now the exact normalized Fourier vector (1,1,-1,-1)/2 with curl squared eigenvalue 4, instead of taking an eigensolver-dependent first vector of the degenerate subspace. This changes the finite probe numbers slightly (not the analytic scaling theorem). The above numbers refer to this fixed physical polarization.
