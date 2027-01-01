# Gauge-clock information accounting, local current-preserving phase recovery, and multivariate obstructions

This investigation takes the finite quantum electric-link ring of [the previous gauge-neutral history pass](../../causal_holonomy_20270101/history/history.md) as an operational comparator, not an assumed theory of spacetime. It independently addresses the latest parallel six-clock construction (d8c844ed, clock_alternatives_20270101) and five-blank transport (02f92615), whose phase/holonomy transports are distinct from an operational clock measured on a dynamical gauge state. The latter has a finite register with infinite-order phases but recurrent records, no universal monotone clock or determined time orientation. These observations and our earlier clock entanglement defect point to a missing **physical clock calibration**, rather than an additional count label.

## 1. Exact complementary time information

Use a ring of L sites, one charge-one composite moving carrier, static opposite background charge at site 0, and q-level compact electric links. Gauss law is

    E_(i-1)-E_i = δ_(i,x)-δ_(i,0) mod q.

Its sector has N=Lq gauge/position records g. The gauge shift S acts by g→s(g), moving x→x+1 and E_x→E_x+1; s is a *single* cycle of length N. The internal directional pair has dressed qubit operators X,Y,Z and both directions carry the same net gauge charge. The supplied split step is

    U = exp(-i ε H_E) [n diag(D,D†)-i m C⊗I],
    D=exp(-i(k+δ)) S, C=cosδ X+sinδ Y, n=cos a,m=sin a,
    H_E(g)=Σℓ min(Eℓ,q−Eℓ)^2/2.

This is the actual reciprocal ring from the prior report, not independently derived from exchange eligibility. Define twist current V=i U† ∂_k U. Then

    V = (Z+U†ZU)/2
      = n² Z + [[0, -i mn exp(-iδ) D†],
                  [i mn exp(iδ) D, 0]],
    V²=n² I.

Thus every stationary eigenstate Ψ, with directional z=⟨Z⟩, has current v=z. Write amplitudes a_+(g), a_-(g). Let p_g=|a_+|²+|a_-|², c_g=2 conjugate(a_+)a_-, c=Σg c_g, C0=|c|, and D0=√(1−z²). Earlier we proved the clock metric defect D0²−C0² equals twice the reduced directional linear entropy. Here it becomes an explicit **quantum Fisher information (QFI) transfer**.

For the hypothetical physical clock phase encoded by exp(−i θ Z/2) on the directional system A, QFI of the pure joint state is D0². Reduced directional output has QFI C0² (direct Bloch SLD formula). Consider instead the normalized imaginary-time filter exp(η Z/2) of the same pure state and look only at gauge/position B. Reduced gauge density derivative at η=0 is

    dρ_B/dη = Σ_{s=±1} (s−z) |a_s><a_s|,

where |a_s> is the unnormalized gauge vector. The quantum Fisher information of this complementary filter equals **D0²−C0²**.

Proof: in Schmidt coordinates with directional eigenvalues λ±=(1±r)/2 and r=|Bloch vector|, write matrix Z in Schmidt basis as diagonal ±u and offdiagonal magnitude √(1−u²), z=ru. In gauge support ρ_B=diag(λ+,λ−). Its derivative has diagonal ±(1−r²)u/2 and offdiagonal magnitude √(λ+λ−)√(1−u²). The symmetric logarithmic derivative QFI, 2Σ_ij |dρ_ij|²/(λ_i+λ_j), is (1−r²)u²+(1−r²)(1−u²)=1−r². At rank one the derivative is zero and the conclusion follows directly. Thus no interpretation of the deficit as a free additional clock speed is justified: it is exactly gauge-side distinguishability of a complementary energy parameter. The imaginary-time filter defines a local distinguishability comparator, not an asserted physical free operation. This is a project-specific specialization of the established [Faist et al., Time-Energy Uncertainty Relation for Noisy Quantum Metrology](https://doi.org/10.1103/PRXQuantum.4.040336); we do not claim the general tradeoff as new.

## 2. Decompose the lost clock information into recoverable phase and distinguishable records

On measuring full electric/position record, conditional chirality is pure with

    z_g=(|a_+|²−|a_-|²)/p_g,
    D_g=√(1−z_g²)=|c_g|/p_g.
    R=Σ_g p_g D_g=Σ_g |c_g|.

Readout distributions for the complementary filter have p'_g=p_g(z_g−z); their classical Fisher information I_E=Σ p_g(z_g−z)². The triangle inequality gives the largest transverse clock magnitude achievable by any diagonal chirality-conditioned phase correction as R (always attainable if arbitrary relative phases are allowed). Equivalently

    R = 2√(p_+ p_−) Σ_g √(P(g|+)P(g|−)),

where p_±=(1±z)/2, and P(g|s)=|a_s(g)|²/p_s. This is the classical conditional-record Bhattacharyya coefficient times ideal D0, so full ideal recovery occurs iff the two directional electric-record distributions are identical (assuming 0<p±<1).

There is a useful exact decomposition, not merely an inequality:

    D0² − R² = I_E + Var_p(D_g),
    D0² − C0² = (R²−C0²) + I_E + Var_p(D_g).

The first term in the second equation (R²−C0²) is coherent clock phase cancellation, in contrast to actual directional distinguishability and the variability of conditional scalar rates. This also shows I_E≤gauge complementary QFI. A subset/grouping of electric records permits at most Σ_y|Σ_(g→y)c_g|, by the triangle inequality, and the maximum increases upon refinement. That maximum assumes arbitrary grouped phase control; current conservation may constrain it further.

## 3. Local current- and electric-energy-preserving exact phase recovery

Our previous assistance in the Schmidt basis could restore D0 but generally changed the electric distribution and actual step current. In the *same* ring there is a stronger exact construction for the diagonally recoverable part R. Seek W=diag(f_g,h_g) on the two directional sectors, |f|=|h|=1. The offdiagonal current V connects plus record g to minus s(g), so

    [W,V(k)]=0 for all twists k  iff  h_(s(g))=f_g.

This is an operator commutator, not only expectation conservation. To align the clock set ξ_g=arg c_g (arbitrary if zero), seek common final phase φ and

    h_g/f_g=exp(i(φ−ξ_g)).
    f_(s(g))=f_g exp(i(ξ_(s(g))−φ)).

Because s is one cycle of length N, these equations close iff exp(iNφ)=Π exp(iξ_g), and one of N roots can always be chosen. This is a constructive proof; the verifier evaluates all roots and chooses the highest unchanged-state fidelity, not an externally imposed common phase. Then W preserves Z, the actual current distribution (even all moments), all electric/position diagonal observables, and H_E exactly. It attains R, the proven optimum among all electric-diagonal corrections.

The control is not necessarily nonlocal. In this **one-charge 1D ring**, (x,E_x) uniquely identifies g because the Gauss equations determine every other link. Therefore choose a site-dependent table F_x(E_x) giving f_g. The minus-direction multiplier is h_g=f_(s^-1(g))=exp(i F_(x−1)(E_(x−1)−1)). The diagonal Hamiltonian generating W is the sum of commuting local terms

    Σ_x n_x [P_+ F_x(E_x) + P_- F_(x−1)(E_(x−1)−1)],

where n_x is local carrier occupation and P_± are the dressed internal direction projectors. (Overall signs are set by the evolution convention.) Each operation touches the carrier and one adjacent electric degree, commutes with Gauss, and has no classically observed phase path. The actor must know the site-dependent table; the table has not been generated autonomously by microscopic exchange. The local statement is particular to the single mobile charge plus background ring sector.

### Actual disturbance and the missing calibration

For a nondegenerate eigenstate UΨ=λΨ with nearest other quasiphase chord gap Δ, the recovery disturbance relative to the original update obeys

    ||(U−λ)WΨ||² ≥ Δ² (1−|⟨Ψ|WΨ⟩|²).

The spectral decomposition proves this. Thus preservation of E and V does not imply unchanged quasiphase/stationarity. More generally the squared fidelity of ANY recovered pure product with specified recovered conditional direction z and transverse phase aligned with the original c is at most (1+z²+D0 C0)/2, by maximizing over the purifying subsystem. An arbitrarily large eigengap cannot make maximal clock purification nondisturbing.

There is also a rigorous inverse ambiguity: W is independent of comparison twist. The conjugated local law U'(k)=W U(k) W† has the same spectrum and **the identical current operator** V'(k)=W V(k)W†=V(k). In WΨ all time-correlation statistics of electric, position, direction and current observables equal those in Ψ under U, since all these observables commute with W. Nonetheless the fixed laboratory X,Y clock quadratures now have increased magnitude R. If one *also* conjugates the clocks the original physics is restored, which is exactly why the clock coupling calibration must be specified. We have not derived physical removal of gauge phases while keeping the whole Hamiltonian and every clock/resource invariant.

The earlier finite phase register cannot supply a universal fixed calibration for free. An independent two-state bound strengthens that observation in this model. Normalize coherences a_g,b_g of two states to L1 norm one. For a fixed common relative phase profile u_g with |u|=1, define the fractions of their individually optimal rates ra=|Σu a| and rb=|Σu b|. Set m_g=|a_g||b_g|/(|a_g|+|b_g|) and δ_g=arg(a_g/b_g). Then

    (ra+rb)/2 ≤ √(1−Σ_g m_g + |Σ_g m_g exp(iδ_g)|).

Proof: choose a global relative phase χ to align the two sums and bound their sum by Σ|a_g+exp(iχ)b_g|. Apply weighted Cauchy-Schwarz with weights |a_g|+|b_g| to this sum, whose total weight equals 2. Maximizing cosines over χ gives the expression. Full simultaneous recovery is possible only if relative coherence phases agree up to a common constant wherever both states have nonzero coefficients. This bound concerns any fixed diagonal correction, even one not conserving V. It is consistent with broader finite-reference no-broadcasting and WAY limits ([Lostaglio–Müller](https://arxiv.org/abs/1812.08214), [Ozawa](https://arxiv.org/abs/quant-ph/0112154)); it is not a proof about arbitrary non-diagonal operations or adaptive physical feedback.

## 4. More currents make alignment genuinely obstructed

For any family of Hermitian currents on a finite physical basis, make a graph whose edges are the nonzero offdiagonal couplings of any current. A diagonal W commutes with every current iff its phase is constant on each such connected component. Collapse these components. For each onsite directional coherence g, draw an edge from component(+,g) to component(−,g). To align clock phases one must solve component angle differences = φ−ξ_g. Every oriented closed walk enforces the signed sum of these differences. Thus extra current channels can prohibit the perfect phase alignment, even if electric-record information itself is sufficient.

With C current components and k connected components after adding coherence edges, the real space of attainable coherence phases has dimension rank = C−k plus one if the all-ones edge vector is not in the image of the oriented incidence matrix. This is just incidence rank and a one-column extension; the verifier independently checks modular rank and exact integer cycle obstructions. The corresponding U(1) image is a closed connected subtorus of that dimension. A sparse integer cycle combination of signed length zero with nonzero prescribed phase sum is an obstruction over actual U(1), not only finite-field arithmetic.

For the ring C=N, k=1 and the common phase column adds one; all N directions are attainable. On the 3×5 ordinary coordinate torus with two translation comparators, the joint current graph on 30 basis states is connected because the difference translation is one cycle. Only a single common clock phase direction is possible: W must be scalar. On 3×3 or 4×4 the dimensions are 3/9 and 4/16.

To include dynamical gauge data instead of a classical displacement control, the verifier constructs actual one-charge Gauss sectors on rectangular tori with q-state fluxes on directed positive coordinate links. Each shift in either axis moves the charge along its link and increments its electric record. These two supplied directional split-step *comparators* (not one fully interacting 2D walk) have offdiagonal current matchings of the form above; requiring both to be preserved gives:

| Toroidal Gauss geometry | physical gauge records N | independent calibration phase directions |
|---|---:|---:|
| 2×2, q=2 | 128 | 32 |
| 2×2, q=3 | 972 | 162 |
| 2×3, q=2 | 768 | 64 |

For the q=3 case an exact four-row integer left-null combination of the component-incidence + common-phase map is (46,48,82,84) with weights (1,-1,-1,1). Setting relative phase π/2 on row 46 and zero elsewhere violates this constraint; no diagonal unitary preserves both currents while aligning all those coherences. This is a true U(1) obstruction. It does not show that a more general non-diagonal, degenerate or dynamically coupled 2D scheme fails; it pinpoints the new transport requirement.

## 5. Verified numerical results

`clock_recovery.py` tests 890 stationary eigenstates in 25 settings, L=3,4,5, q=3,5,7, ε=0,.02,.1,.4,1; all identities and local gate, current, QFI and finite-time correlation checks pass, max residual <4.1e−14. Largest carrier+field matrix size is 56. Representative most defective branches, deterministic quasiphase tie-break:

| (L,q,ε) | Clock before | Maximal aligned R | Ideal D0 | unchanged current |
|---|---:|---:|---:|---:|
| (3,3,1) | .0045536 | .9837512 | .9858306 | .1677440 |
| (4,7,.1) | .1687441 | .9851883 | .9917774 | .1279749 |
| (4,7,1) | .0537707 | .9947396 | .9985554 | −.0537320 |

For (4,7,1) the residual D0²−R²=.0076060 consists of electric Fisher information .0072566 and conditional rate variance .0003494. Squared clock phase recovery .9866155 accounts for almost all the original defect. This is not a perturbative improvement. The original step return infidelity after correction remains .9983087, despite exact energy/current invariance. The homogeneous control restricted to outgoing electric value but no absolute site table has aligned upper bound .4350558; if both adjacent link values are available .5147558. Applying the best fixed state-specific control to other branches can even decrease their clock norms. The two-state universal diagonal control fraction bound is .72679244 in the (3,5,1) comparator: some pair of eigenstates demands at least 27.3% loss of individually recoverable clock magnitude in one member for any common static phase profile.

## 6. Reproduce and limitations

Both scripts pure NumPy, JSON written to stdout:
    
    OPENBLAS_NUM_THREADS=1 python clock_recovery.py > clock_recovery.json
    OPENBLAS_NUM_THREADS=1 python current_components.py > current_components.json

The first freezes gauge QFI, physically local conditional phase profiles, exact current/energy commutation, stationary disturbance, isospectral transport ambiguity and two-state bound. The second freezes exact phase component/rank/cycle witnesses, including actual constrained compact flux sectors on tori. The new constructive theorem specializes to a single cyclic gauge record shift, and the multivariate comparison is a family of directional comparators. No external phase reference, readout or state-specific table is derived autonomously; no physical gravity, interacting photon, chiral matter or universal continuum proper-time law is claimed. The main missing structure is a **dynamical calibration law for physical clock observables**: neither energy/current transport data nor count/memory geometry fix it. The two-state and multivariate constraints show why adding a conventional fixed reference alone does not solve it. A next approach should retain clock records coherently with a state-dependent relational or process-level operation, and quantify its energetic/physical backreaction rather than identifying an observed clock signal with proper time automatically.
