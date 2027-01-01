# Signed reciprocal area action and a finite curved cosmological constraint

This packet advances the previous `cartans.py`/ `lorentz.py` torsion and chronological Bianchi experiments from prescribed static coframes to actual action variations and homogeneous gravitational dynamics. It is a **conditional derivation of the leading parity-even coframe action** under a precise signed-response principle; it is not yet an autonomous action-selection quantum dynamics or a solution of nonlinear inhomogeneous refoliation. In particular we find a finite-spacing failure of Palatini stationarity even where the earlier exact zero-torsion identity holds, and construct a perfect-action repair in homogeneous Bianchi I including genuinely curved positive-cosmological-constant solutions.

Replay: `OPENBLAS_NUM_THREADS=1 python coframe_action.py` (NumPy, SciPy, SymPy). The script is self-contained, solves all local connection links again, writes `coframe_action.json`, and requires no earlier files. All action and curvature checks compare to independent continuum or algebraic formulas rather than fitting them.

## 1. Independent physical principle: the leading oriented reciprocal response, not probability of correction

The prior local chronological proof furnished an exact metric-compatible link U and curvature holonomy W_ij=P_ij P_ji^-1, where P_ij transports along two reordered primitive steps. A return-fidelity score is even under W→W^-1 and, near identity, starts quadratically in curvature. This cannot be turned directly into the signed Einstein-Hilbert action by minimizing errors.

Consider instead the **signed difference of the two reciprocal return maps**, measured by interferometric/tomographic response in an oriented frame:

    K_ij = (W_ij-W_ij^-1)/(2h²).

It lies exactly in so(1,3) because W preserves eta=diag(-1,1,1,1). Its limit is the curvature F_ij, since W_ij=I+h² F_ij+O(h³). Measuring this requires the two directed amplitudes or tangent maps, not just their absolute return probabilities; for boosts it does not assert that the real Lorentz vector operator is an ordinary positive-Hilbert-space unitary.

The **supplied signed-response principle** is to use a local, additive action phase, initially linear in the area record and linear in the oriented reciprocal return defect, invariant under change of internal Lorentz frame and even under spatial parity. Here spatial parity is a reversal of the three spatial tangent directions in the local Lorentz frame. Near the continuum it allows a zero-point term, the response linear in curvature, boundary terms, and terms of higher curvature or derivative order; it does not prescribe their coefficients. It is not a minimization of a nonnegative mismatch. The following calculation identifies the possible linear responses uniquely.

Order six oriented area records (01,02,03,23,31,12). Let H=diag(-1,-1,-1,1,1,1) be the area inner product from eta, and Q=[[0,I],[I,0]] the split area pairing of signature (3,3). Their invariant linear Hodge structure is J=QH, J²=-I, directly comparable to the parallel six-clock Hodge construction. For any Lorentz generator G, its action L(G) on areas is obtained by differentiating the induced 2x2 minors.

An invariant bilinear form B (not assumed symmetric) must obey all six sets of linear equations

    L(G)^T B+B L(G)=0.

I built all 36 columns of this system explicitly over the rationals. Its rank is 34. The symmetric subspace alone has dimension 21 and rank 19. Its two-dimensional invariant kernel is exactly span(H,Q); there is no additional skew invariant. A spatial parity reflection acts on the area coordinates by diag(-I,I), so H stays even and Q flips sign. Therefore only H is allowed by the supplied parity-even condition. The result is not a coincidence of six-dimensional signatures; it is an exact classification of all bilinear pairings for the chosen response.

For a coframe E with columns e_i, put b_i=E^-T unit_i (reciprocal covector) and b_i^sharp=eta b_i (tangent vector). Represent the area s_ij=b_i^sharp wedge b_j^sharp by its six components, and r_ij=(K_ij eta) in matching antisymmetric components. Direct contraction gives

    2 sum_(i<j) s_ij^T H r_ij 
       = 2 sum_(i<j) b_i^T K_ij eta b_j
       = R_h.

These identities follow by expanding the antisymmetric components. This is the curvature scalar comparator built from the actual reciprocal return map, not a supplied extrinsic-curvature or ADM tensor. A coordinate-invariant continuum volume measure formed from the four oriented coframe records is |det E|. Hence, with equal leading response weights in the six coordinate planes, the only parity-even such local bilinear action at first curvature order is

    S_h = sum_cells h^4 |det E| R_h.

In the smooth limit it is the Einstein-Hilbert action up to an overall coefficient, cosmological term, boundary terms and higher-order corrections that the principle leaves undetermined. Distinct analytic odd functions of the finite return maps (for example log W in an appropriate chart) agree at leading order but differ at finite h. The coefficient sign, Newton's constant, cosmological constant, quantum measure, action principle itself, dynamical generation of oriented reference/coframe and Lorentzian signature are still inputs/questions. This is not a uniqueness theorem for arbitrary information laws. It is an exact uniqueness result in the stated bilinear response class.

The other Q pairing is the standard parity-odd Holst comparator, not a new physical coupling; Holst's curvature-linear tetrad action and its torsion-free limitation are established. We now show a warning in going to finite resolution.

## 2. Exact tangent-frame covariance, and a missing finite Palatini identity

For the previous local Cartan zero-torsion solver we impose

    e_i(x)+U_i(x)e_j(x+h i)=e_j(x)+U_j(x)e_i(x+h j).

This is the established discrete torsion equation of [Chamseddine–Mukhanov, arXiv:2109.03752](https://arxiv.org/abs/2109.03752), with our previously derived local uniqueness certificate. All scripts solve the 24 nonlinear equations for 24 Lorentz rotation/boost parameters instead of inserting the continuum Levi-Civita connection. A time-varying independent boost and rotation G(x) sends E→GE and U_i→G(x)U_i G(x+h i)^-1. Both response densities are exactly invariant. Solving from the transformed data rather than merely applying this identity to existing links on a 16-time-cell test gives max link covariance residual 6.67e-16, even-density residual 9.05e-15 and odd-density residual 3.73e-16.

There is an important finite-resolution distinction between recovering a torsion root and varying an independently supplied link in the curvature action. I independently varied each of the 24 outgoing rotation parameters at two selected time slices, keeping all coframes fixed, even though the original links exactly satisfy local torsion. In the continuum Palatini first variation with respect to the connection vanishes at the Levi-Civita connection. The finite curvature action here is *not* stationary there.

| time cells | maximum local connection variation over test slices |
|---:|---:|
| 12 | .11330696 |
| 24 | .06003301 |
| 48 | .03051458 |
| 96 | .01532988 |

This is the derivative with respect to the link rotation/boost parameter of the total action per unit spatial coordinate volume, at fixed coframe; the normalization is such that the corresponding continuum connection variation vanishes. The residual decreases under refinement but is not zero at finite resolution. Thus exact first/second Bianchi and even exact internal Lorentz gauge symmetry do not imply finite Palatini/metric equivalence or the local gravitational first-class constraints. One needs a different placement of response records, an explicit constrained action, or a perfect/refined action. No exact interacting four-dimensional constraint algebra asserted. This fits established discrete diffeomorphism obstructions in curved Regge models ([Bahr–Dittrich, arXiv:0905.1670](https://arxiv.org/abs/0905.1670)).

## 3. A new exact transported-area parity-odd identity

The continuum torsion-free Holst scalar is identically zero by the first Bianchi identity: in coframe variables it is proportional to epsilon^{lijk} e_l^T eta F_ij e_k. But the finite coincidence-point contraction using K_ij above, 2 sum s_ij^T Q r_ij, does not generally vanish even though the previous shifted chronological first Bianchi holds exactly.

Use instead the actual path mismatch A_ij,k=(P_ij-P_ji)e_k(x+h i+h j) (here e, not the h-scaled displacement t). The six permutation histories of each cube prove exactly A_ij,k+A_jk,i+A_ki,j=0. Contract with the remaining local direction and sum all permutations:

    H_shift = -[2 h² det E]^-1 sum_(l,i,j,k) epsilon^{lijk} e_l^T eta A_ij,k = 0.

Group terms in triples with l fixed to see the cancellation. The normalization and sign use the selected cyclic area basis and orientation: in the coincident continuum limit the ordinary Q contraction is -1/(2 det E) times this epsilon contraction with F_ij e_k and no h factor. So the shifted quantity is a consistent exact parity-odd version respecting the chronological identity. This is a precise local case where retaining the transported coframe relative to the return paths removes a finite artifact that would otherwise look like a physical parity-odd signal. It is not a construction of the entire discretized curvature tensor satisfying every continuum algebraic relation.

On two genuinely inhomogeneous sheared 4D tetrad profiles, all eight cell controls are compared:

| h | max raw coincidence-point odd scalar |
|---:|---:|
| .2 | .00168737 |
| .1 | .000814697 |
| .05 | .000398337 |
| .025 | .000196731 |

The shifted chronological expression vanishes to roundoff (max 1.23e-13). No parity-odd physical field or CP prediction follows from the raw finite error.

## 4. Actual time-dependent coframes: sign and coefficient of the homogeneous kinetic action

Take the homogeneous time-dependent coframe diag(N(t),a1(t),a2(t),a3(t)), with physical lapse N>0, q_i=log a_i, V=a1a2a3. The finite algorithm sees the current and next tetrads only, and solves the full Lorentz link system without an ADM input. The computed action is h sum_k N_k V_k R_h(k) per unit coordinate spatial volume, the spatial plaquette loops being fully evaluated rather than discarded. I use smooth periodic controls, so a boundary term integrates to zero.

The independent continuum geometry benchmark is 

    R = 2 [sum_i(ddot q_i+dot q_i²)/N²
            - (dot N/N³) sum_i dot q_i
            + sum_(i<j)dot q_i dot q_j/N²].
    integral N V R dt = integral (V/N)[sum_i dot q_i²-(sum_i dot q_i)²] dt.

The second line is exactly the homogeneous ADM kinetic term, with its indefinite DeWitt signature and trace coefficient; it follows here by integration by parts of the reconstructed curvature limit, not a fitted ratio of couplings. On 12,24,48,96 time cells the actual computed actions converge to that independent benchmark:

| trajectory | continuum EH/ADM | signed action at n=12 | n=96 | absolute final error |
|---|---:|---:|---:|---:|
| anisotropic, variable lapse | +.001438139 | -.007971528 | +.001302976 | .000135163 |
| pure conformal, variable lapse | -.155964523 | -.111666320 | -.155299647 | .000664876 |
| volume-preserving shear | +.051435460 | +.036875189 | +.051194264 | .000241196 |

This recovers both signs from the same loop response: no relative kinetic sign was tuned. The anisotropic near-cancellation even has the wrong tiny sign at coarse resolution; the convergence matters. All local torsion residuals <=2.26e-16. Center-differencing the actual action under independent smooth variations of each of the three logarithmic scale fields and lapse, and comparing weak Euler variations, gives decreasing worst derivative errors .730698, .205323, .052335 at 12,24,48 slices respectively. For the independent lapse variation the error decreases .0043642→.0004517. This is an actual coframe dynamics benchmark, not merely a static scalar estimator.

The raw finite action parameterizes time in a chosen address mesh and is not exactly invariant under time redistribution: replacing the sampled history by t'=t+.2 sin t and N'=N(t')dt'/dt gives the same continuum physical geometry/history and action, yet on the anisotropic trajectory the computed difference is .0048002 at 12 cells and .000069826 at 96. Do not identify local tangent gauge invariance with refoliation symmetry.

## 5. A perfect homogeneous correction, now with dynamical lapse

Suppose the continuum signed action principle above supplies the leading coframe dynamics with zero spatial curvature. In logarithmic variables introduce alpha=(q1+q2+q3)/3, beta+=(q1+q2-2q3)/6, beta-=(q1-q2)/(2 sqrt(3)). The kinetic form that was actually recovered from the loop action diagonalizes as

    S = 6 integral (-dot alpha² + dot beta+² + dot beta-²) dt / n(t),
    n(t) = N(t) / V(t).

The negative-volume direction is required by the derived response; no nonnegative least-cost rule can simply replace this action. Write X=(alpha,beta+,beta-), M=diag(-1,1,1), and ell_k=integral_(k interval) n(t) dt. This is a densitized proper-time interval, not the raw number of primitive exchanges (its physical calibration remains open).

For zero cosmological constant the exact fixed-ell interval action obtained by eliminating internal motion is

    S01 = 6 (X1-X0)^T M (X1-X0)/ell.

This is Hamilton's principal function of the homogeneous free constrained system, with the lapse left to variation. No large-n approximation occurs. On arbitrary fixed endpoint pairs and a split ell=ell1+ell2>0, varying the intermediate X gives Xmid=(ell2 X0+ell1 X1)/ell, and the two actions sum exactly to the unsplit one. It is a saddle, not a positive minimizer. The 120 arbitrary split-plus-endpoint replays agree to 2.85e-14. This realizes the constructive perfect-action principle studied by [Bahr–Dittrich, arXiv:0907.4323](https://arxiv.org/abs/0907.4323) and [Bahr–Dittrich–Steinhaus, arXiv:1101.4775](https://arxiv.org/abs/1101.4775), now on our reconstructed homogeneous coframe action.

The canonical momentum is p=12 M ΔX/ell from endpoint differentiation (column convention). Variation of every interval ell gives C=p^T M p/24=0 exactly, while intermediate vertex variation gives p_in=p_out. The one homogeneous Hamiltonian constraint is first-class; exact redistribution of ell along the stationary trajectory is a gauge freedom. This is not the full local ADM constraint algebra, whose brackets between independently spatially varying lapses are still open. The null trajectory (alpha,beta+,beta-) velocity proportional to (1,.6,.8) has proper-time Kasner exponents (0.99521355,0.07145312,-.06666667), summing to 1 with squared sum 1. Momentum and constraint residuals <=8.9e-15; redistributing intervals changes its action only 2.61e-17. The complete action gluing is exact for arbitrary positive ell, even off the null constraint before lapse variation.

## 6. A perfect action on a genuinely curved, positive-Lambda homogeneous branch

A zeroth-order density term proportional to volume is compatible with the signed-response principle, so fixing its coefficient to -2 Lambda (not deriving Lambda) gives the ordinary cosmological term. With N=n V the action becomes

    S=integral [6 dot X^T M dot X/n - 2 Lambda n exp(6 alpha)]dt,
    C=(-p_alpha²+p_+²+p_-²)/24+2 Lambda exp(6 alpha)=0.

The anisotropy momenta k are constant. On expanding alpha, p_alpha=-sqrt(|k|²+48 Lambda exp(6 alpha)). For Lambda>0, the exact constrained endpoint action after solving the lapse and intermediate histories has an especially simple closed form.

Let a0=alpha0<a1=alpha1, b=the two anisotropy components, r=||b1-b0||, m=||k||, u(a)=sqrt(48 Lambda)exp(3a). For endpoint pairs with r<a1-a0, solve the one-dimensional implicit relation

    r = [asinh(m/u(a0))-asinh(m/u(a1))]/3.

Its right side increases strictly from 0 to a1-a0 as m rises from 0 to infinity (differentiate explicitly). Thus m is unique for all such endpoints (m=0 at r=0). The physical momentum direction is (b1-b0)/r when nonzero. The Hamilton principal function is

    S01 = m r - [hypot(m,u)-m asinh(m/u)]_(a0)^(a1)/3.

This follows directly by integrating p_alpha d alpha + k·db on the constrained solution; differentiation w.r.t m vanishes exactly at the matching equation. Hence endpoint gradients are exactly the corresponding momenta and solve C=0 at each endpoint. Splitting at any arbitrary internal alpha and choosing its beta by the same matching relation yields exact action additivity and momentum continuity; variation of the intermediate alpha on this solution leaves total action unchanged. This closes the finite homogeneous vertex-time redundancy even when the physical spacetime is genuinely curved. No insertion of an external time schedule. The action already has the lapse eliminated; it is currently a branch-specific classical principal function, not a quantum propagator with a derived measure or a global clock across turning points.

Tested 80 random Lambda>0 expanding anisotropic endpoint histories with independent numerical quadrature of the principal integral and independently chosen subdivisions. Max errors: direct integral 1.43e-14; gluing 5.33e-15; endpoint constraints 2.28e-13; interior momentum matching 2.43e-13; endpoint finite-difference gradient 8.20e-9. In proper time tau Hamilton's equations give

    V(tau) = (m/sqrt(48 Lambda)) sinh(sqrt(3 Lambda)(tau-tau0))  (m>0).

The script tests the exact volume/time relation to 1.43e-14. At m=0, alpha grows at rate sqrt(Lambda/3), the isotropic de Sitter branch, checked exactly for Lambda=.3. These are known classical Bianchi-I solutions; the specific point is that the coframe-exchange curvature response leads to the kinetic action and then a finite perfect-time construction whose constraints and gluing hold exactly instead of only extrapolating the raw sampled loops. They do not derive observed Lambda or Newton's constant, nor choose a cosmological state.

## 7. Main boundary and new target

The prior six-clock Hodge geometry now admits a uniquely selected parity-even linear action response *conditional on the physical choice of oriented reciprocal amplitude law*. The positive correction fidelity alone cannot choose it; the area pairing Q is distinct, and a naive parity signal even violates exact torsion-free cancellation until transported direction records are retained. The reconstructed action carries the correct indefinite time-dependent gravitational sign, but straightforward finite sampling fails independent connection stationarity and raw coordinate-time redundancy. Perfect-action subdivision resolves the latter for a complete homogeneous vacuum system with anisotropy and positive Lambda. Full spacetime-dependent (local) lapse/slicing constraints, exact inhomogeneous first-order variation, quantum measure, two propagating tensor modes under this action, microscopic coframe selection, and physical coupling normalization remain to be derived. No verified TOE is claimed.
