# Reciprocal Wilson-Dirac vacuum: radiative cone locking and its residue cost

The preceding dense-fermion calculation produced a finite plasma scale in the free Fermi sea quadratic response, and a fixed compact CAR sign obstruction. It is not the appropriate vacuum comparator for relativistic matter at zero density. Here a filled negative-energy Wilson-Dirac band supplies a charge-neutral, lattice-gauge-invariant relativistic vacuum, and its exact interband response is computed without putting a photon polarization tensor in by hand. A direct Clifford/angular calculation gives the distinct leading logarithms of electric and magnetic response, their common-cone consequence, and a crucial raw-residue obstruction.

Parallel context: I reviewed f3a0287 (strict neutral-Higgs/up-coupling obstruction and corrected winding messenger normalization) and 03ff7d6 (rank-five monad candidate giving three families, no colored twins, top-only coupling and zero ten-fivebar-fivebar cubic). They motivate a relativistic charged vacuum check, but neither supplies a solved dynamical spatial CAR gauge regulator or all physical masses. The present Wilson comparator is vectorlike and is not an identification of these particular compactification multiplets with its bands. In particular three distinct charged families need not a priori have the same limiting microscopic velocity. We examine precisely what the vacuum polarization can and cannot align.

The general logarithmic vacuum polarization and electromagnetic charge renormalization are established QED; see e.g. [QED beta function, Peskin/standard field theory logarithm](https://oup.silverchair-cdn.com/book-minimal/57152/chapter-minimal/457411184) and [anisotropic effective QED emergent Lorentz symmetry example](https://link.springer.com/article/10.1007/JHEP01%282024%29143). The result below derives the electric and magnetic leading coefficients directly from the actual continuous-time Wilson lattice vertices, not from assuming a Lorentz-invariant continuum tensor.

## 1. Gauge-covariant reciprocal Wilson regulator

Use four spinor components and four Hermitian Clifford matrices Γ=(α_x,α_y,α_z,β), with {Γ_a,Γ_b}=2δ_ab. On the spatial cubic lattice set

    H(p)=h(p)·Γ,
    h=(v sin p_x,v sin p_y,v sin p_z,m+r Σ_i(1−cos p_i)),
    E(p)=||h(p)||,
    P_±(p)=[I±H(p)/E(p)]/2.

Here v>0 is the supplied low-momentum fermion velocity, r>0 is Wilson coefficient and m>0 is a supplied regulator gap. The energies ±E have multiplicity two. With m,r positive, E>=m globally; as m->0 the only small-energy node is p=0 because the other momenta with all sin p_i=0 have Wilson masses m+2r n, n>=1. Fill exactly the negative-energy states and keep a compensating positive background (two filled orbitals per site), so this is an insulating neutral Dirac vacuum, not the finite-density Fermi-sea case of the previous packet.

The exact real-space matter Hamiltonian uses onsite β(m+3r) and oriented spinor hopping matrices v α_i/(2i)−rβ/2, with their adjoints. On an oriented compact electric link, replace each charged transfer by the same CAR bilinear times the appropriate integer link translation, as in the reciprocal Gauss-record construction. For electron transfer from x to x+e_i the link shift carries the negative charge forward, preserving every site divergence-plus-matter charge exactly. The electric and magnetic fields are dynamic operators in that microscopic Hamiltonian; positive electric costs and local magnetic loop shifts commute with matter Gauss generators. The subsequent polarization study evaluates the **free** Dirac band as a response to a weak external link phase. The exact reciprocal operator construction justifies the Peierls vertex; it does not make the free response equal to the polarization of the full interacting compact ground.

For a link phase at midpoint momentum transfer k, the current matrix vertex is

    J_i(p,k)=v α_i cos(p_i+k_i/2)+r β sin(p_i+k_i/2).

The lattice momentum is k_hat_i=2 sin(k_i/2). Trigonometric addition gives the exact finite-momentum Ward vertex identity

    Σ_i k_hat_i J_i(p,k)=H(p+k)−H(p).

Multiplication by P_+(p+k) and P_−(p) gives the exact interband continuity matrix
    P_+(p+k) Σ_i k_hat_i J_i P_−(p)
       =[E(p+k)+E(p)] P_+(p+k)P_−(p).

Thus charge conservation is exact before taking a continuum limit. The executable checks 1200 random four-component momentum/mass/velocity/Wilson choices and the actual matrix traces; a separate integer Gauss/CAR test checks charge-changing orbital hopping and adjoint fermion signs on a finite square. The latter is a generic two-orbital gate calibration. The final executable also tests all three actual four-spinor Wilson bond matrices in a half-filled two-site exact CAR/Gauss basis (70 physical matter states; 160 gauge-shift checks per direction, exactly Hermitian). Neither gate calibration is an independent full four-spinor interacting vacuum simulation.

## 2. Exact neutral-band Peierls response and distinction from plasma response

Select momentum k along x and transverse y polarization. Write p±=p±(k/2)e_x, n±=h(p±)/E(p±), Δ=E(p−)+E(p+). The transverse midpoint link vertex is j·Γ with j=(0,v cos p_y,0,r sin p_y), independent of k. For the filled two-fold negative band, the exact interband transition trace is

    W(p,k)=Tr[P_−(p−) (j·Γ) P_+(p+) (j·Γ)]
          =|j|²(1+n−·n+)−2(j·n−)(j·n+) >=0.

The second derivative of the y Peierls link Hamiltonian has spinor vector h_yy=(0,−v sin p_y,0,r cos p_y), giving the diamagnetic expectation

    D = ∫_BZ Tr(P_− h_yy·Γ) = −2∫_BZ n·h_yy,

where n=h/E and normalized Brillouin measure is d³p/(2π)³. The exact free-fermion transverse Kubo kernel below threshold and its analytic continuation are

    Π(ω,k)=D−2∫_BZ W(p,k) Δ/[Δ²−(ω+i0)²].

Each interband gap Δ>=2m. There are no low-energy intraband particle-hole excitations: all negative states are filled and positive ones empty. This is why the finite plasma term derived from the dense free Fermi surface is absent here.

At k=0, W_0=2(|j|²−(j·n)²), Δ=2E. The pointwise identity

    −2 n·h_yy− W_0/E = −2 ∂²_(p_y) E

follows directly by differentiating E. The integral of that periodic total derivative is zero. Thus the exact diamagnetic contribution cancels the static uniform-angle paramagnetic response in the thermodynamic Brillouin integral:

    Π(0,0)=0.

This cancellation is the vacuum masslessness constraint in the supplied quadratic response, and would be lost by omitting the second derivative vertex. A finite periodic torus may have a small static uniform twist sensitivity, since a constant angle is not generally a removable gauge phase on its noncontractible loops. We do not claim that this finite-size residual is exactly zero. Below we give a controlled thermodynamic/mass scaling where it is negligible.

## 3. The two independently calculable quadratic response coefficients

Define n_x=∂_(p_x)n, n_xx=∂²_(p_x)n, E_xx similarly, and a=j·n, a_x=j·n_x, a_xx=j·n_xx. Symmetric expansion of the exact interband trace gives

    W(p,k)=W_0 + k² W_2 + O(k⁴),
    W_2=−[|j|²|n_x|²+a a_xx−a_x²]/2,
    Δ=2E+k² E_xx/4+O(k⁴).

Therefore the independently derived electric and magnetic coefficients are

    χ_E = ∫ W_0/(4E³),
    χ_B = ∫[−W_2/E + W_0 E_xx/(8E²)],
    Π(ω,k)=χ_B k²−χ_E ω² + O((|k|+|ω|)^4/m²).

The displayed remainder is uniform for fixed v,r and |k|+|ω| <= c(v,r)m sufficiently small (velocity factors absorbed into its constant). Indeed near the origin E>=C(m+|p|) and lattice h has uniformly bounded integer-order derivatives. Differentiating the normalized n up to fourth order gives |∂^s n|<=C_s(m+|p|)^(-s); E derivatives satisfy |∂^s E|<=C_s(m+|p|)^(1−s) for s>=1. Fourth spatial derivatives of W/Δ, fourth frequency derivatives of the rational interband term, and mixed derivatives are consequently bounded by C(m+|p|)^(-5). Their three-dimensional radial integral is O(m^-2). The remainder away from the origin is uniformly bounded, since r removes all other nodes. Exact inversion parity in k and time-reversal/real-frequency evenness in ω eliminate odd terms. The Taylor coefficients are ordinary real analytic response for each positive m. No claim is made at the exactly massless branch threshold.

The executable evaluates these analytical derivatives, without requiring subtraction of two large nearly equal finite-k quantities. For finite-difference checks at moderate m it independently evaluates the exact shifted projectors and finite-frequency denominators. We use geometrically refined Gauss quadrature in each coordinate to resolve the shrinking mass core.

## 4. Direct derivation of the common logarithm

The nontrivial point is whether χ_E and χ_B share a common divergent ratio, despite the microscopic Wilson lattice violating continuous spatial rotations. At fixed positive v,r, split the BZ into three regions: |p|<=C m/v, C m/v<|p|<p0 with small fixed p0, and the outside. The inner region contributes O(1), since second-response integrands are bounded by C(m+|p|)^(-3). The outside is also uniformly bounded as m->0, since the Wilson regulator gaps every other node. On the middle shell write h=v(p_x,p_y,p_z,0) plus terms with relative magnitude O(m/(v|p|)+|p|). The derivatives of its normalized direction and energy are perturbations of the homogeneous massless Dirac derivatives by that same relative order (applying the stated derivative bounds and expanding in h/E). In the coefficient integrands this produces absolute error bounded by C |p|^(-3)[m/|p|+|p|]. Its radial integral over the middle shell is O(1). Thus the logarithmic coefficients are exactly the angular averages of the massless isotropic cone, not fitted lattice numbers.

For p=|p|, a=p_x/p, b=p_y/p, the massless leading electric integrand is

    W_0/(4E³) = [1−b²]/(2v p³).

Its sphere average uses <b²>=1/3 and gives 1/(3v p³); the normalized radial measure is p² dp/(2π²). Hence

    χ_E = (1/(6π² v)) log(v/m)+O(1).

For the magnetic coefficient, symmetric p± shifts give (in the same massless approximation)

    n−·n+ = 1−(1−a²) k²/(2p²)+O(k⁴),
    n−,y n+,y = b²[1−(1−2a²)k²/(4p²)]+O(k⁴),
    Δ = 2vp[1+(1−a²)k²/(8p²)]+O(k⁴).

The k² coefficient of 2W/Δ is consequently

    (v/p³)[−3/4+3a²/4+3b²/4−5a²b²/4].

Using <a²>=<b²>=1/3 and <a²b²>=1/15 gives average −v/(3p³). The sign reversal in Π then yields

    χ_B = (v/(6π²)) log(v/m)+O(1).

Therefore χ_B/χ_E -> v², with relative discrepancy O(1/log(1/m)) for fixed regulator parameters. In contrast to the previous dense-charge Drude term, the vacuum adds diverging polarization **stiffness and inertia**, not a residual plasma mass. Positivity of both coefficients is guaranteed for sufficiently small m by their positive leading logs; no sign claim about every arbitrary Wilson mass/regulator combination is necessary.

## 5. Conditional radiative locking of the photon cone, with an unavoidable residue caveat

Take the quadratic reciprocal electromagnetic closure supplied in earlier packets: bare transverse inverse kernel K λ_k−ω²/U, with λ_k=4 sin²(k/2) and U,K>0. Coupling the above neutral free-fermion vacuum response with physical charge q adds q²Π(ω,k). For fixed m sufficiently small and k with |k|=o(m), this yields the unique sub-threshold transverse pole

    ω² = c_eff² k² + o(k²),
    c_eff²=(K+q²χ_B)/(U^(-1)+q²χ_E).

The bare c=sqrt(UK) need not equal v. This pole is well-defined because the inverse kernel is positive at ω=0 for sufficiently small nonzero k (χ_B>0) and strictly decreasing in ω² below the interband gap (all W>=0); the Taylor error places its zero near the displayed acoustic slope before 2m. The exact ω² derivative has negative magnitude A_eff=U^(-1)−q²∂_(ω²)Π=U^(-1)+q²χ_E+O(k²/m²), supplying positive spectral residue in this closure. In the ordered m->0, k/m->0 limit with fixed finite nonzero q,

    c_eff² -> v².

Thus a neutral relativistic vacuum can dynamically pull a discrepant bare light cone toward the matter cone in this controlled quadratic response. This is not imposed by setting c=v at the microscopic level. At any finite m the agreement is generally approximate, and the result is not a coupled renormalization-group derivation of v itself.

There is a price: the **unrenormalized** magnetic phase probe √λ_k A has weight λ_k/(2ω A_eff), so weight divided by |k| is asymptotic to 1/(2v A_eff) -> 0 as m->0. This is qualitatively different from the previous nonzero *raw* L-scaled photon residue in the dilute no-fermion comparator. A field renormalization (or an independently derived charge running) is necessary to speak of a physically normalized nonzero residue in the massless limit. We have not derived it from primitive exchange. A radiative cone-locking result alone cannot establish a finite-coupling interacting massless-photon theorem. The low-k condition keeps the probe below the interband pair-production threshold; no assertion is made at m=0 exactly, where damping/nonanalyticity may matter.

**Cone-lock/residue tradeoff even with a running supplied charge.** Set X(m)=q(m)²χ_E(m) and keep finite positive U,K. Since χ_B/χ_E→v², the pole ratio can be rewritten

    c_eff²−v² = (K−v²/U)/(U^(-1)+X) + o(1).

If the bare cone differs from v, exact limiting radiative locking forces X→infinity. The raw magnetic residue per |k| then necessarily vanishes, as shown above. If X remains bounded (for example q² decreases as 1/log(1/m)), the raw residue may remain nonzero, but the photon cone interpolates between the two bare/matter values and does not exactly lock when they differ. If X→0, it remains at the bare cone. This is a no-go tradeoff **within the unrenormalized quadratic vacuum-response architecture**, not a theorem against a renormalized interacting fixed point. Deriving both a shared cone and a nonzero raw residue from this polarization alone is impossible when their bare velocities differ.

The lattice finite-volume comparison is also controllable in an ordered joint limit. For h(p) analytic and fixed v,r, h(p+i y)−h(p)=O(|y|); since E(p)>=m, for |y|<=c m the relative perturbation of h·h is uniformly small. The analytic square-root branch and normalized projectors, and the needed response derivatives, therefore extend to a strip of width c m with polynomial inverse-mass norm bounds. Fourier contour displacement gives periodic trapezoid errors bounded by C m^(-P) exp(−c' m L) (for fixed derivative order and dimensions). Taking for example L of order m^-2 and k=2π/L makes this error negligible even after division by k² and ensures k/m->0. This gives a finite Wilson-site route to the exact integral Ward identity and below-gap quadratic response without demanding an exponentially large lattice. The numerical high-resolution integrals are not an explicit simulation of those astronomically large full many-body systems.

## 6. Multiple species: connecting to the unresolved family architecture

If several neutral Dirac seas have speeds v_i, charges q_i and masses m_i=O(ε^a_i) with positive exponents a_i and nonzero proportionality constants, the free interband responses add. In the ordered small-frequency regime below the smallest interband threshold the leading quadratic transverse ratio becomes

    c_eff² -> [Σ_i a_i q_i² v_i]/[Σ_i a_i q_i²/v_i].

For a common v this equals v² exactly in the limit even when charges and regulator exponents differ. But for different v_i it is a positive weighted average of v_i², with weights a_i q_i²/v_i. It is strictly between distinct lowest/highest contributing squared speeds. For example two equal-charge, equal-exponent velocities .5 and 2 yield c_eff=1, neither fermion velocity. Therefore vacuum polarization alone cannot create a universal common cone across independently nonrelativistic species. It aligns a photon with one universal matter cone, if such a matter cone has already been obtained, or with a weighted mean otherwise. This directly constrains the parallel three-family programme: computing family multiplets and gauge charges is not enough to derive their shared physical velocity. Cubic and linear anomaly cancellation do not set the positive q² sum to zero. The actual vectorlike Wilson comparator is anomaly-safe by pairing, not a solution of the chiral mirror problem.

One may obtain the displayed quadratic closure as a finite-order response approximation or in an appropriate large-flavor weak-source scaling of the kind established in the preceding fermionic packet. It is not the actual full interacting compact vacuum at fixed microscopic coupling. In particular an exact integer Gauss charge cannot be continuously divided by flavor number without rescaling the record charge normalization and its compact parameters. A dynamical gauge-plus-chiral-fermion theorem, physical regulator selection, and all masses remain unresolved.

## 7. Computational controls and reproducibility

Replay `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python diracvac.py > diracvac.json` (NumPy). The verifier constructs the Clifford matrices, evaluates finite-k Ward vertices and interband trace identities, tests exact gauge-resolved CAR hopping, and integrates the independently differentiated χ_E and χ_B over the full periodic Wilson Brillouin zone. Both logarithmic core and lattice-scale portions are included by a geometric Gauss-quadrature partition. Deep mass evaluations are compared to a higher quadrature order. Finite-k differences at the tiniest masses have cancellation error and are diagnostics only; the analytic differentiated response is the primary coefficient. Numerical quadrature precision is not interval-certified.

The strongest mathematical outcomes are the independently calculated leading coefficients, the exact thermodynamic static Ward cancellation, the controlled below-gap cone-lock pole in the neutral quadratic response, its raw-residue obstruction, and the multiple-species weighted-cone limitation. The distinction between actual finite integer gauge covariance of the elementary CAR hopping and response evaluated in the supplied free Wilson band is preserved throughout.


### Frozen numerical evidence

The 30 full BZ integrations cover five (v,r) choices with m=.2,.05,.01,.002,.0002,.00002. Five additional higher-order integrations independently verify χ_E and χ_B to maximum absolute discrepancy 1.44e-12. The random finite-momentum matrix checks have Ward vertex residual <=3.56e-15, interband continuity residual <=2.23e-15 and direct Clifford-trace formula discrepancy <=2.67e-15. The integrated diamagnetic minus uniform static paramagnetic residual is at quadrature level; the higher-order checks reduce it below 3.4e-16.

The measured logarithmic slopes between m=.0002 and .00002 isolate the coefficient from its regulator-dependent finite additive part:

| v,r | measured χ_E/log slope | predicted | measured χ_B/log slope | predicted |
|---|---:|---:|---:|---:|
| .5,1 | .03391340 | .03377373 | .00849109 | .00844343 |
| 1,.5 | .01690267 | .01688686 | .01690361 | .01688686 |
| 1,1 | .01690906 | .01688686 | .01691487 | .01688686 |
| 1,2 | .01692546 | .01688686 | .01693912 | .01688686 |
| 2,1 | .00844761 | .00844343 | .03379162 | .03377373 |

Every tested slope approaches the regulator-independent leading coefficient without fitting the BZ response. In the v=1,r=1 series the response ratio χ_B/χ_E decreases from 1.24007 at m=.2 to 1.05995 at m=.00002. With U=1,K=4,q²=1 the measured quadratic photon speed decreases from 1.97818 to 1.87472 over these masses, toward the analytic limiting v=1 but far from exact equality at the tested masses; logarithmic locking is slow. The corresponding raw magnetic residue per k decreases from .244808 to .222672 and analytically tends to zero in the divergent-log limit. The finite-k magnetic difference at m=.01 is .102634 versus differentiated .102650, a useful independent below-gap expansion check.

For equal charges and velocities .5 and2, the summed numerical χ_B/χ_E changes from 1.95233 to 1.22450 between m=.05 and .00002, toward the analytic limiting speed squared 1, neither matter cone (.25 and4). These numbers distinguish regulator effects at accessible masses from the logarithmic theorem. Exact reciprocal CAR controls include 320 site/orbital square forward transfers (144 negative CAR signs, 176 positive), plus 480 actual four-spinor Wilson bond transfers with exact local charge-link shift correspondence and Hermiticity residual zero. No sign-free assumption is made in the free-fermion Kubo calculation.
