# Exact finite-record inhomogeneous Einstein sector, nonlinear reconstruction and refoliation obstruction

This pass extends our earlier Cartan directional-history transport and signed reciprocal area action (`composition-foundations`, `history_law_20270101/gravity`, Life 0.200) beyond homogeneous perfect action. It attacks actual inhomogeneous vacuum gravitational fields in the Gowdy T³ symmetry class. The main results are exact finite spectral history gluing, exact nonlinear metric constraints, a genuinely unpolarized nonlinear solution-generating mechanism using finite stored records, and a sharp obstruction to claiming local finite-band refoliation. We derive the reduced action *before* imposing lapse/shift gauge, and also compute the actual previous signed Cartan area response on evolving inhomogeneous coframes. No general TOE, full arbitrary-spacetime constraint algebra, or microscopic selection of this symmetry class claimed.

Replay (from this folder with NumPy/SciPy, all inputs generated; only local imports of gowdy.py):
```
OPENBLAS_NUM_THREADS=1 python gowdy.py
OPENBLAS_NUM_THREADS=1 python -B refoliation.py
OPENBLAS_NUM_THREADS=1 python -B reduction.py
OPENBLAS_NUM_THREADS=1 python -B ernst.py
```
Each writes its own frozen JSON. All four ran successfully.

## 1. Deriving inhomogeneous wave and two constraints from the previous signed curvature action

The previous packet gives, conditionally on the oriented bilinear response and parity-even principle, the leading signed curvature action `∫√−g R_4`. We now reduce this action without putting in the inhomogeneous wave equation or local constraints by hand. Supply two commuting orthogonal spatial Killing directions y,z, and a general 1+1-dimensional base γ_ab, with two scalar coframe records R>0 and P:

    ds² = γ_ab dx^a dx^b + R(e^P dy² + e^-P dz²).

Here R is their area, not the scalar curvature. Let u=ln R. The warped-product scalar identity is

    R_4 = R_γ - 2 □_γ u - (3/2) (∇u)² - (1/2) (∇P)².

This follows by summing the contributions of the two one-dimensional fibers with logarithmic radii (u±P)/2: the Laplacian term is -2□u and the quadratic terms are -(∇u)² -[∇((u+P)/2)]²-[∇((u-P)/2)]². Also √−g=R√−γ. Integrating the Laplacian by parts (with a compatible boundary condition) yields the exact continuum reduced EH action per unit fiber coordinate area

    S₂ = ∫ √−γ [ R R_γ + (∇R)²/(2R) - (R/2)(∇P)² ].

In particular the base lapse and shift are still independent fields, not fixed before variation. Varying the base inverse metric gives

    E_ab = (γ_ab □−∇_a∇_b) R
           + [R_a R_b−γ_ab (∇R)²/2]/(2R)
           − (R/2)[P_a P_b−γ_ab (∇P)²/2] .

There is no 2D Einstein tensor term because it vanishes identically. The reduced variation equals R times the full 4D Einstein tensor on the base components. Check this off shell on arbitrary positive log-area u(t,x), sheared amplitude, and base conformal σ(t,x): the full 4D curvature algorithm (general metric, Christoffel and derivatives) recovers the scalar-reduction identity to 7.78e-16 and E_ab=R G^(4)_ab to 1.12e-16 across 16 controls, including deliberately truncated λ and perturbed σ. This is an independent direct metric-jet check rather than using the proposed reduced equations to calculate curvature.

The base trace gives □R=0. Now (locally in the usual Gowdy patch) choose areal gauge R=t, base conformal γ=e^{2σ} diag(-1,1). This is a supplied embedding choice, not an autonomous choice among all geometries. Let λ=4σ+ln t. The P Euler equation from S₂ is

    P_tt + P_t/t - P_xx = 0.

At zero shift and physical base lapse N=A=e^σ, lapse variation is proportional to E_tt, shift variation to E_tx. Explicitly for general lapse N and spatial scale A and shift V, γ=-N²dt²+A²(dx+Vdt)². At V=0, ∂_N γ^tt=2/N³ and ∂_V γ^tx=1/N², and the symmetric off-diagonal contraction counts twice. Thus the two true variations, before the gauge condition is imposed on a trial value, require

    E_tt = σ_t+1/(4t) - t(P_t²+P_x²)/4 = 0,
    E_tx = σ_x - t P_t P_x/2 = 0,

or

    λ_t = G := t(P_t²+P_x²),
    λ_x = F := 2t P_t P_x.

The variation of the area record R gives R_γ−□R/R+(∇R)²/(2R²)−(∇P)²/2=0. In this gauge it reduces to λ_tt−λ_xx=P_x²−P_t², following from the wave and constraints. This is a genuine inhomogeneous gravitational wave with nonlinear backreaction in the metric, not just a scalar on a nondynamical background.

The resulting polarized vacuum metric is the standard Gowdy T³ geometry. See primary sources [gr-qc/0206083](https://arxiv.org/abs/gr-qc/0206083), [gr-qc/0305023](https://arxiv.org/abs/gr-qc/0305023), and [gr-qc/9209006](https://arxiv.org/abs/gr-qc/9209006). Our contribution here is the explicit reduction of the signed-response action, finite-record treatment and failure tests, not a discovery of the continuum Gowdy equations.

## 2. Exact finite-mode history and nonlinear metric constraints

For a finite Fourier band |k|≤M, evolving P_k and canonical momentum π_k=t P_{k,t} is exact. For k>0 the two independent solutions are J₀(kt),Y₀(kt); k=0 has 1,ln t. The fundamental canonical transfer is

    Y_k(t)=[[J₀(kt),Y₀(kt)],[-tk J₁(kt),-tkY₁(kt)]],
    M_k(t,s)=Y_k(t)Y_k(s)^-1.

The constant Wronskian is 2/pi for k>0 and 1 for the zero mode, so det M_k=1 and M_k(t,s)M_k(s,r)=M_k(t,r). At noncaustic intervals with matrix entries a,b,c,d, b≠0, the exact Hamilton principal action is

    S_k(q0,q1)=(a q0²+d q1²-2q0 q1)/(2b).

It generates the actual oscillator transfer and equals the integral (1/2)∫[π²/t−t k²q²]dt, not a Taylor fit. Intermediate-time gluing by stationary variation reproduces this action exactly. In 144 random interval/mode histories k=0..11 every numerical control passed: gluing residual ≤4.65e-13, independent direct action quadrature ≤2.10e-13, symplectic determinant residual ≤1.12e-15, composition ≤1.34e-15. Thus time subdivisions within this areal-gauge wave system are exactly redundant at the classical action level. Arbitrary slicing is addressed separately below.

The nonlinear metric reconstruction has exact local integrability:

    F_t = 2P_tP_x+2t(P_tt P_x+P_tP_tx) = ∂_x G.

Since products of two M-band functions have band ≤2M, the correct nonlinear record basis must include Fourier coefficients of λ through 2M. For k≠0, λ_k=F_k/(ik), and λ_0(t)=λ_0(t0)+∫G_0 dt. A single global charge F_0=0 is needed for periodic λ, equivalently ∫π P_x=0. Its conservation follows exactly from F_t=∂_x G. If nonzero it cannot be corrected by locally integrating a periodic potential. A deliberately travelling-wave control with charge -0.3 preserves that charge at five times, and no globally periodic λ exists.

All twelve finite-record vacuum configurations tested (M=1,2,4,7 and three times) have maximum wave residual 2.78e-17, coefficient integrability ≤8.45e-17, global-charge residual ≤2.12e-17. The three independent rectangle history-order integrals of G dt + F dx agree within 3.48e-17. Full metric Ricci residual ≤8.05e-16 with nontrivial Riemann components reaching 1.56353. These are actual exact vacuum gravitational waves represented by finite stored Fourier seeds, not linearized 4D curvature or a static metric fit.

### Two distinct finite information failures

1. **Discarding high readout modes:** If one simply projects λ and both of its equations to the same M-band used for P, projected integrability survives (projection commutes with derivative) but the resulting metric is not Einstein vacuum. The omitted source coefficients reach .0349753 and the reconstructed Ricci tensor has entries up to .0293435. This is a concrete nonlinear backreaction failure hidden by weak projected checks.

2. **Aliasing instead of extending the record band:** Suppose one stores the quadratic source on only N=2M+1 equispaced nodes, folds the modes into the seed band, and applies the usual spectral derivative there. Then the exact compatibility defect at alias frequency j is

    (F_t)_alias,j - i j G_alias,j
       = sum_(k≡j mod N) i(k-j) G_k.

Every aliased high mode is differentiated with the wrong wave number. The computed error reaches .376031 with the algebraic defect formula verified to 1.42e-16. Keeping the full 2M nonlinear record or exact dealiased convolutions repairs this; neither simply calling the projected constraint zero nor adding a local penalty restores the missing metric information. This is a specific constructive distinction between finite storage, causal chronological consistency and finite-band truncation.

## 3. Exact symplectic flux across an arbitrary spacelike graph does NOT imply local finite refoliation

The polarized action gives the conserved covariant symplectic current. On an arbitrary spacelike areal-coordinate graph t=T(x)>0, |T'|<1, its flux through the curve is

    Ω_T = ∫ δP(T(x),x) ∧ δΠ_T(x) dx
    Π_T = T [P_t+T' P_x]_slice.

The plus sign comes from flux j^t−T' j^x. Since our finite Fourier-Bessel solutions are *exact* solutions, their entire global solution-space symplectic form is independent of T. In a real orthonormal Fourier basis (normalized measure dx/(2pi)), the map from q,p at t=1 to (P,Π_T) is linear; direct quadrature of this flux on T=1+.19[sin x+.21 sin(2x+.2)] recovers the original canonical form. The maximum slope is below 1, and the explicit M=1,2,4,8,12,24,48 tests (up to 97 configuration modes) give max symplectic-flux residual 2.89e-14.

However this doesn't make the finite Fourier subspace a local canonical field theory on arbitrary tilted slices. At equal areal time the finite field bracket vanishes; the momentum bracket kernel is the Dirichlet kernel

    {P(x),π(y)}_M = δ_M(x-y)=1+2∑_(k=1)^M cos[k(x-y)].

For T(x)=1+ε a(x) with a nonconstant smooth tilt, expanding the actual evolved field gives P_T(x)=P(x)+ε a(x)π(x)+O(ε²) at the reference t=1. Consequently

    {P_T(x),P_T(y)}_M = ε [a(y)-a(x)] δ_M(x-y) + O(ε²).

At a general reference t0 the prefactor is ε/t0. For finite M, δ_M is not a spatial delta: unequal points on a spacelike graph generically have a nonzero field-field bracket. The full continuum hyperbolic field has a causal Pauli-Jordan bracket vanishing for spacelike separated field values. The finite mode cutoff is not invariant under arbitrary local slicing; retaining the exact global symplectic flux cannot repair this by itself. This is a structural, analytic obstruction, not limited to a specific tensor regulator.

At a strongly tilted but spacelike graph, across a grid of 31 sample locations, the largest same-slice *spacelike* brackets for M=1,2,4,8,12,24,48 are approximately .30345,.37442,.42625,.44724,.46221,.47608,.08140, respectively, while constant-areal-time same-slice brackets are zero to numerical precision. These maxima include near pairs; no uniform pointwise continuum convergence claim. Smaller-tilt tests reproduce the first-order coefficient. The underlying complete mode evolution is canonical throughout. It is the assumption that its fixed labels are *local* physical fields under all embeddings that fails. A moving/adaptive covariant record basis would require a new representation of local observables or unbounded generated detail.

### Finite fixed-band smeared lapse bracket

At a fixed areal time, H[N]=1/2∫N(π²/t+tP_x²), D[V]=∫VπP_x. The continuum bracket of these field-energy functionals is H-H=D[N M'−M N']; we use it as an inhomogeneous deformation probe, not as the complete gravity Hamiltonian including the embedding momenta.

With canonical modal truncation the gradients are projected to the M-band. In unprojected notation a_N=-t∂_x(NP_x), b_N=Nπ/t. Hence the finite bracket is

    ∫(Π_M a_N)(Π_M b_M) - (Π_M b_N)(Π_M a_M),

and the exact omitted term in the full bracket is

    ∫[(1−Π_M)a_N][(1−Π_M)b_M] - [(1−Π_M)b_N][(1−Π_M)a_M].

This proves that a fixed Fourier band is not closed under arbitrary local lapses; multiplication by nonconstant lapse modes generates additional frequencies. For lapse polynomials of maximum degree K, computing the bracket with M+K guard modes gives the exact full answer on the initially M-band fields (high-frequency gradients now accessible). But this extends the canonical phase space for the bracket and does not assert the fixed phase space is itself closed. Repeated brackets need not require only K extra modes, and arbitrary smooth lapses have no finite guard bound. Constant time translation/shift remains closed.

Forty tests of two nonconstant lapses with modes ≤3 and field cutoffs M=1,2,4,8,12: fixed-band bracket defects reach .198556; the omitted-mode identity reproduces the actual discrepancy to 4.83e-15. The three guard modes restore the bracket to 3.84e-15. This connects the exact refoliation obstruction to the user's missing-information question: nonlinear metric sources require a richer output record and arbitrary local slicing requires a richer *generator* record. Finite total information must not be silently equated to one immutable list of local Fourier labels.

## 4. Direct prior Cartan signed curvature on evolving inhomogeneous coframes

Rather than merely use continuum Gowdy formulas, I applied the previous local nonlinear zero-torsion solver (24 equations in 24 Lorentz link parameters) to actual t,x-dependent Lorentzian coframes of these exact vacuum wave solutions. Included a deliberately off-shell σ perturbation. Solve all forward neighbor frames and compute full odd reciprocal holonomy K=(W−W^-1)/(2h²); form scalar contraction, Ricci and lapse/shift projections. Sources for the two fiber directions still propagate through the full Cartan link solver, even though their coordinate field dependence is trivial. Compare against the independent full continuum Ricci algorithm.

For vacuum wave cases across two sites:

| h | max scalar error | max Einstein error | max lapse projection error | max shift projection error |
|---:|---:|---:|---:|---:|
| .2 | .0760028 | .222824 | .00466559 | .00260615 |
| .1 | .0392345 | .116415 | .00261273 | .00165359 |
| .05 | .0195716 | .0589777 | .00137124 | .000887386 |
| .025 | .00973271 | .0296208 | .000700816 | .000454952 |

The errors refine consistently, including the σ-perturbed off-shell controls. This verifies the same signed reciprocal action curvature on actual inhomogeneous gravitational fields and their lapse/shift component responses, not only in Bianchi-I time histories.

It also makes the missing nonlinear finite Palatini condition unmistakable. I varied **one physical outgoing link at a single four-dimensional cell**, not all copies of a homogeneous link. The affected six adjacent plaquettes were explicitly recalculated, and the signed action derivative normalized by h³ (coefficient per coordinate volume for a continuum connection perturbation). On exact zero-torsion vacuum coframes the maximum residuals are .154491,.0802825,.0407100,.0204739 at h=.2,.1,.05,.025. This is another finite failure, consistent with prior homogeneous comparisons: the raw Cartan root is not the stationary connection of this naive signed-area action at finite spacing; the local lapse/shift projection doesn't vanish exactly either. It refines toward the continuum result but cannot be reported as exact nonlinear finite first-class gravity. Exact Bianchi and metric-compatibility conditions are insufficient for this particular local variational action. A transported-area perfect action or dynamical connection/correlated record repair remains necessary.

## 5. A nonlinear solution family where finite stored seeds encode infinitely many modes

The previous finite-band obstruction is *not* a general impossibility of finite information in an inhomogeneous curved spacetime. A stronger constructive result uses established hyperbolic-target isometries and the Gowdy-to-Ernst transformation (primary source [Rendall–Weaver related Gowdy transformations, arXiv:gr-qc/0305029](https://arxiv.org/abs/gr-qc/0305029), Eq. 3.20). Starting from our finite polarized seed p,λ, require also zero homogeneous momentum of p, so t∫p_t dx=0. Choose c≠0. In hyperbolic coordinates x=Q,y=e^-P, start x=c,y=e^-p and invert x+iy through the circle. This yields

    P'=p+ln(c²+e^-2p)=f(p), Q'= c/(c²+e^-2p).

It is an isometry of the target metric dP²+e^{2P}dQ², hence preserves original backreaction λ. Crucially e^{2P'} ∂_a Q'=2c ∂_a p. Apply the Ernst map

    P̃=−P'−ln t, Q̃_t=−2ct p_x, Q̃_x=−2ct p_t.

Because p solves the polarized wave, mixed derivatives of Q̃ agree. Periodicity is precisely the added homogeneous momentum condition. Its explicit finite mode reconstruction is Q̃_k=−2c π_k/(ik) for k≠0, with chosen constant zero mode, the same history coefficients used already. And nonlinear gravitational backreaction is exactly

    λ̃=λ+2P'+ln t.

To check, the original target energy and momentum quadratic forms change under this transformation by λ_t→λ_t+2P'_t+1/t and λ_x→λ_x+2P'_x, derived directly by expanding the squared derivatives. Thus the resulting genuinely nonpolarized metric

    ds²=t^-1/2 exp(λ̃/2)(−dt²+dx²)
           +t [e^{P̃}(dy+Q̃ dz)²+e^-P̃ dz²]

obeys the full nonlinear two-component Gowdy equations:

    P̃_tt+P̃_t/t−P̃_xx = e^{2P̃}(Q̃_t²−Q̃_x²),
    Q̃_tt+Q̃_t/t−Q̃_xx = −2(P̃_t Q̃_t−P̃_x Q̃_x).

In general dP̃∧dQ̃≠0, so this is not just repackaging a polarized solution under a constant isometry of the two-dimensional target. The transformed system is a genuine rank-two map in target space. Our 18 cases (M=1,3,6; c=.4,.9; three spacetime points) have map-rank witness |P_t Q_x−P_x Q_t| reaching .44912; nonlinear field residual ≤5.0e-16; λ_t,λ_x residual ≤2.23e-16; and independent full 4D non-diagonal Ricci algorithm agrees to 5.31e-16 while Riemann reaches 2.51358. This proves the family contains genuinely curved nonlinear unpolarized vacuum solutions, not only a linear test wave.

The nonlinear functions P̃ and λ̃ typically have infinitely many harmonics. Already for nonconstant single mode p=a cos x, log(c² e^p+e^-p) has complex x logarithmic singularities where p=−ln c+iπ(n+1/2), whereas every finite trigonometric polynomial is entire at all finite complex x; hence it cannot be a finite trigonometric polynomial. For our actual controls, harmonics beyond even 3M are numerically resolved (max 5.023e-6). The entire nonlinear map nevertheless uses **finite stored Fourier-Bessel seed coefficients and one supplied constant c**. Infinite distinct high-momentum components need not be independently supplied memory. This is a constructive finite-information escape from imposing a fixed finite Fourier cutoff on every geometric quantity.

The family is solution-generated; it has a seeded nonlinear second polarization but not two arbitrary independent polarization initial data. The hyperbolic isometry, Ernst transformation and Gowdy ansatz are known/supplied, not claimed as discovered microscopic rules. Full general unpolarized variational dynamics, local arbitrary refoliation, graviton spectrum about non-symmetric backgrounds and quantum measure still unresolved.

## 6. What this adds to the unification project

1. The signed reciprocal curvature action now leads explicitly to **two genuine local (lapse/shift) continuum constraints and an inhomogeneous wave**, with all four-dimensional metric variations checked.
2. Nonlinear constraint closure is demonstrably sensitive to the record basis. Exact causal gluing and nonlinear backreaction can coexist in finite stored data, but same-band truncation/aliasing of the nonlinear metric is false.
3. Global symplectic conservation and actual local refoliation are separate requirements. An exact finite solution-space map can preserve all global canonical information while breaking spacelike field locality under slicing.
4. The Ernst construction is a positive target: a finite record transformed nonlinearly generates infinitely many constrained harmonics, providing a precise alternative to naive finite-mode truncation.
5. Our actual local Cartan response still has nonzero finite variational and contracted residuals on inhomogeneous vacuum fields. Thus nonlinear action/constraint closure remains a real requirement, not a solved result hidden by continuum symmetry or static Bianchi identities.

Primary sources on perfect actions and discrete gauge symmetry include [Bahr–Dittrich gr-qc/0907.4323](https://arxiv.org/abs/0907.4323) and [Bahr–Dittrich–Steinhaus arXiv:1101.4775](https://arxiv.org/abs/1101.4775); on discrete Cartan torsion [Chamseddine–Mukhanov arXiv:2109.03752](https://arxiv.org/abs/2109.03752). We use the earlier repo signed action and prior exact chronology work as inputs; no external proof of microscopic spacetime selection assumed.
