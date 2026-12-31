# A neutral quantum scale: crossed-quartic confinement, probe mass and spectral-weight obstruction

Baseline: latest master 00f0ee0 (Life v0.85) certifies arbitrary lapse brackets, quiet-birth transport, mobile orientation, phase batteries and W33 capacity. The previous conformal report in this research track found an exact fixed-charge rotating quartic compensator, but it requires a supplied charge density and its Goldstone branch has squared speed 1/3. Here we investigate a different route: quantum zero-point confinement in a neutral cell with purely quartic local interactions. The local scale is rigorously nonzero with no fixed charge or continuous broken symmetry. Its limitations under propagation and refinement are equally explicit.

## 1. Exact neutral quantum cell with a classically open valley

Let two real rescaled scalar coordinates x,y have canonical momenta p_x,p_y. Take the local Hamiltonian

    H=(p_x²+p_y²)/2 + g² x² y², g>0.

At the classical level x=0 or y=0 defines completely flat valleys, including the origin; there is no preferred nonzero amplitude, quadratic mass or energy gap. Quantum discreteness for this type of operator is established by Barry Simon, Ann. Phys. 146 (1983), https://doi.org/10.1016/0003-4916(83)90057-X. We use that mechanism to derive an explicit gap bound and compare its propagating response to a supplied electromagnetic cone.

Hold y fixed. The transverse oscillator p_x²/4 + g² x²y²/2 has mass 2 and frequency g|y|/sqrt(2). Its ground energy is g|y|/(2sqrt(2)). Applying the same in the other direction, with the remaining kinetic part retained, yields the exact quadratic-form bound

    H >= (p_x²+p_y²)/4 + g(|x|+|y|)/(2sqrt(2)).

The right side has compact resolvent. By form embedding, so does H. The heat semigroup of H is positivity improving on the connected plane (real locally bounded nonnegative potential), hence its bottom eigenvalue is simple with strictly positive ground function. The discrete spectrum therefore has a unique vacuum and strictly positive first excitation gap. No U(1) charge, rotating background or spontaneous continuous symmetry is used: the Hamiltonian has only independent sign flips and coordinate interchange, and the ground state respects them.

A stronger explicit gap bound uses the separable comparison. For -a d²/dx²+b|x|, the even ground eigenvalue is (ab²)^(1/3)|a'_1| and the first odd is (ab²)^(1/3)|a_1|, where a'_1 and a_1 are the largest negative Ai' and Ai zeros. In our comparison a=1/4, b=g/(2sqrt2). Minmax therefore gives

    E1(H) >= (|a'_1|+|a_1|) g^(2/3)/32^(1/3).

The normalized product Gaussian trial with common width gamma has energy gamma/2+g²/(4gamma²), minimized at gamma=g^(2/3). Hence

    E0(H) <= (3/4) g^(2/3),
    gap >= [(|a'_1|+|a_1|)/32^(1/3) − 3/4] g^(2/3)
        ≈ 0.30735736345 g^(2/3).

This is an analytical lower bound, not extraction of a numerical gap. The exact special-function coefficient is positive (e.g. the standard Airy first zero positions satisfy |a'_1|>1, |a_1|>2.3 and 32^(1/3)<3.2). Coordinate scaling x=g^(-1/3)X and likewise y gives the full spectrum E_n(g)=g^(2/3) E_n(1) exactly.

The harmonic-basis Galerkin computation at N=50 (2500 states split by parity) finds E0=0.69813684213, first odd-in-x and odd-in-y levels E1=1.49844793658, gap 0.80031109445. N=40 and 50 gap difference is 2.24e−8. Couplings g=.5 and 2 verify the exact scaling to within 5.4e−6 of dimensionless gap. These numerical levels are not interval-enclosed.

## 2. A quantum variance gives a probe mass without a classical VEV

The neutral vacuum has <x>=<y>=0 by parity, but <x²>>0. Couple a static probe amplitude z through h(t)=H+t x², t=eta z²>=0. The gapped cell ground energy generates a positive quadratic probe term:

    E0(t)=E0+ t <x²> − t² sum_{n>0}|<n|x²|0>|²/(E_n−E0)+O(t³).

The coefficient shown is the standard formal second-order Rayleigh-Schrödinger coefficient, evaluated here in the finite Galerkin model (which is analytic). For the full operator, the form bound controls only |x| directly, not x², and the above formula is not claimed as a convergent analytic series at t=0. The one-sided linear coefficient is exact by the variational principle and convergence to the unique ground: E(t)<=E(0)+t<x²>_0; normalized minimizing ground states converge to psi0 as t decreases to zero by the positive spectral gap, and lower semicontinuity of the positive x² form bounds the derivative from below. Ground state moments are finite: the form inequality H>=c(|x|+|y|) and the eigenfunction weighted identity q(e^F psi)-E||e^F psi||²=(1/2)||grad F e^F psi||² for bounded Lipschitz F=beta min(sqrt(x²+y²),R) give a uniform exponential tail bound by separating the region c(|x|+|y|)>E+beta²/2+1. Monotone convergence as R grows gives all polynomial moments. The second coefficient is strictly negative wherever the perturbation derivative exists because x² cannot act as a scalar on a positive spatial ground state. More generally strict concavity on positive t follows from the variational minimum of affine energies and uniqueness: equality at two distinct t would require a common ground state, hence x² multiplying that positive function by a scalar, impossible. Thus a dynamical variance produces positive *leading* mass but cannot be replaced exactly by an immutable quadratic coefficient at arbitrary amplitude.

Numerically, with N=32, <x²>=0.599656206, variance of x²=0.846918075 and second-order susceptibility sum=0.623757814. At t=0.0005 the observed coefficient (E0(t)−E0−t<x²>)/t² is −0.622967289. At t=1 the exact projected lowest energy still rises by 0.380293598, while the truncated quadratic predicts a negative shift. This explicitly cautions against interpreting a negative perturbative quartic as an actual unbounded microscopic potential.

A conformally coupled probe can obtain this mass from a weak local interaction with two conformally rescaled quartic scalar fields on a supplied conformal-coordinate graph. Projection onto the neutral background produces uniform leading mass in the common rescaled coordinates on identical cells. But virtual excitations induce response corrections; it is not an exact full quantum factorization nor a physical chiral Higgs theory. No bare mass or classical charged condensate is needed at the cell level.

## 3. A spectral sum rule obstructs automatic universal propagation

Connect identical cells with positive gradient bonds

    H_network=sum_i h_i + (J/2) sum_edges [(x_i−x_j)²+(y_i−y_j)²], J>0.

For a fixed finite graph, the first-order projected degenerate perturbation matrix in J in the one-x-odd local excitation subspace gives hopping −J M per bond, M=|<1_x|x|0>|², and an onsite energy shift J z_deg (r1²−r0²)/2 with r²=x²+y². The two-cell symmetric/antisymmetric splitting is 2 J M+O(J²). On a translational nearest-neighbor lattice with spacing set to one, the corresponding band is

    E(k)=Delta+J z_deg (r1²−r0²)/2 − 2 J M sum_i cos k_i + O(J²).

Here Delta=E_odd−E0, with E_odd the lowest x-odd/y-even level. The formulas are exact matrix-element coefficients of the projected perturbation, with the stated O(J²) in the finite Galerkin network. The corresponding asymptotic band statement is conditional on an isolated one-particle band and controlled perturbative limit as the graph grows. Thus the leading small-k squared-frequency coefficient is 2 Delta J M. Compare with the bare gradient stiffness J, which would give squared-speed coefficient J for a *harmonic* scalar with the same kinetic normalization. The exact canonical sum rule

    [x,[h,x]]=I,
    2 sum_{n>0} (E_n−E0)|<n|x|0>|²=1

implies 2 Delta M<=1. The inequality is strict for the crossed-quartic oscillator. Equality would force x psi0 to lie wholly in one eigenspace, so [h,x]psi0=−partial_x psi0=Delta x psi0. The ground function would have form exp(−Delta x²/2) F(y). Substitution into the eigenvalue equation forces the x² coefficient g²y²−Delta²/2 to vanish on the support of F, contradicting strict positivity. Hence ordinary gradient propagation of the neutral anharmonic cell cannot automatically retain a common bare cone even in the lowest isolated matter band: oscillator strength is spread across higher transitions.

At g=1 and N=50 the lowest x-odd oscillator strength is 0.94405675078 (5.594325% missing from that pole). The first 18 odd levels almost exhaust the sum, 0.9999985544. The exact missing strength remains nonzero, independent of the numerical approximation. This oscillator-strength ratio is invariant under dilation g. In a 256-state two-cell projection onto 16 local eigenstates per cell, the gap splitting/J at J=.005 is 1.175606, approaching predicted 2M=1.179612. The symmetric/antisymmetric shifts are consistent with first-order theory. This is only an isolated finite network and weak-coupling dispersion coefficient; no uniform interacting infinite-volume gap, full Lorentz spectral function or matching Maxwell dynamics is proved.

## 4. Exact cutoff-scaling obstruction in 3 spatial dimensions

To turn the neutral quartic cell into a dimensionless-coupling quantum field, use a spatial lattice with spacing b and physical fields phi_x,phi_y, momenta P_i=b³ pi_i. The rescaling x_i=b phi_x,i, p_x,i=P_x,i/b (and y) is canonical. The full physical lattice Hamiltonian with gradient stiffness J and dimensionless g is

    H_phys(b)=(1/b) [sum_i ((p_x,i²+p_y,i²)/2+g²x_i²y_i²)
                    +(J/2)sum_edges((x_i−x_j)²+(y_i−y_j)²)].

Thus for fixed dimensionless graph and couplings every physical gap is exactly the dimensionless gap divided by b. A neutral nonzero gap in isolated cell units is not an autonomous finite continuum particle mass. If a thermodynamic sequence has dimensionless gap bounded below by a positive constant, refining b drives its physical gap to infinity. To keep a nonzero fixed physical mass M, the dimensionless gap has to vanish as M b (through criticality, size effects, or running couplings). A finite-spectral neutral cell removes the charge-density requirement, but an ultraviolet geometric scale is still doing the work. The verifier tabulates b=1,1/2,1/4,1/8; the g=1 local gap goes from .8003 to 6.4025, and physical variance scales as b^-2. This conclusion does not exclude dimensional transmutation in an interacting renormalization flow; such a flow is precisely what is missing.

## 5. A quantum-anomaly comparator: generating a scale may obstruct conformal mass compensation

Radiative dimensional transmutation can select a nonzero physical VEV without a rotating charge condensate, established already by Coleman and Weinberg, Phys. Rev. D 7 (1973), https://doi.org/10.1103/PhysRevD.7.1888. But it introduces a renormalization scale. Consider the supplied leading local logarithmic potential for a physical scalar v,

    U_phys(v)=B v^4 [log(v²/v0²)−1/2], B>0.

At fixed physical renormalization scale, in conformal-coordinates sigma=a v the local potential density is

    U_coord(sigma,a)=B sigma^4 [log(sigma²/(a²v0²))−1/2].

Minimization pointwise produces sigma=a v0, not the prior desired uniform sigma. Its derivative at fixed sigma is 4B sigma³ log(sigma²/(a²v0²)); if a is nonconstant then no one nonzero sigma is stationary everywhere. Consequently the leading *local-potential* dimensional-transmutation mechanism selects constant physical mass, restoring the variation in conformal mass that previously split the massive scalar band. Keeping a coordinate-fixed renormalization scale would change the prescription or require an additional dynamical dilaton; it is not automatically the same physical theory. Actual curved-space loop effective actions also contain gradient, curvature and nonlocal terms and scheme-dependent contributions, so this is a scoped comparator, not a general theorem about every quantum Weyl anomaly. Five explicit scale factors verify the elementary stationarity identity.

The neutral quantum confinement, rigorous positive gap, strict spectral-weight obstruction, and exact cutoff-scaling criterion are the principal results. Neither this model nor the prior charged compensator derives a stable universal physical mass spectrum or the full microscopic TOE. The path to a true mass-scale solution now requires an explicit renormalization law or other autonomous geometric scale and a physical response showing why lost oscillator strength reappears in the common macroscopic cone.

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python universality.py. NumPy, SciPy. Exact arguments for the operator and sum-rule inequalities; Galerkin finite-cutoff results numerical. All verifier assertions passed.

### Reciprocal homogeneous scale variation

The exact dilation further fixes the pressure of the *unsubtracted finite graph spectrum* under a homogeneous geometrical dilation b->s b at fixed site count and fixed dimensionless couplings. For every eigenlevel E(s)=E(1)/s and physical volume Vol(s)=s³ Vol(1). Its isotropic response at that fixed eigenstate is therefore

    p=−dE/dVol=E/(3Vol)=rho/3.

The same relation holds for an adiabatically carried mixture with fixed spectral weights. Thus this neutral cell zero-point dynamics, like the previous charged Weyl compensator, gives radiation-like homogeneous strain response under the supplied scale law, not dark-energy pressure. This is a thermodynamic/adiabatic homogeneous stress calculation, not a covariant continuum stress tensor. Moreover adding a geometric scalar counterterm proportional to physical volume shifts rho and pressure in opposite directions without changing any within-geometry transition frequency. Subtracting the geometry-dependent ground energy instead leaves the excitation energies but removes the ground contribution completely. A dynamical gravitational law must choose these terms: the spectral gap certificate alone cannot determine the absolute vacuum gravitational response.

## 6. Fermionic cancellation can destroy the neutral quantum gap

The bosonic transverse zero-point proof is especially significant for TOE because adding fermionic partners can cancel it. Consider a two-component supplied Dirac/supercharge model

    Q=σ1 p_x+σ2 p_y+sqrt(2) g x y σ3,
    H_s=Q²/2=H + (g/sqrt(2))(x σ1−y σ2) >=0.

This follows exactly by Pauli anticommutation; H is the earlier bosonic crossed-quartic operator. Use the nonnegative closed quadratic form of Q†Q/2 initially on smooth compact-supported spinors. For x>0 let phi_x(y)=(sqrt(2)g x/pi)^(1/4) exp(−sqrt(2)g x y²/2), and choose fixed spinor s with σ1 s=−s, hence <σ2>=0. Its transverse oscillator energy g x/sqrt(2) cancels the diagonal spin term −g x/sqrt(2) at every x. Choose normalized f_R(x)=sqrt(2/R) sin(pi(x−R)/R) supported on [R,2R], zero outside, and trial Psi_R=f_R phi_x s (in the quadratic form domain, smooth approximations equivalent). Since <phi_x,partial_x phi_x>=0 and ||partial_x phi_x||²=1/(8x²),

    <Psi_R,H_s Psi_R> = pi²/(2R²) + integral |f_R|²/(16x²) dx
                       <= (pi²/2+1/16)/R² -> 0.

Trials on disjoint intervals R_j=3^j are orthogonal and do not cross-couple in the local quadratic form. Thus arbitrarily large subspaces have energy form below every positive threshold. By minmax, the spectral projection near zero has infinite rank; zero is in essential spectrum and there is no positive uniform gap above zero. This is a simple modeled fermionic cancellation, reminiscent of the supermembrane continuum spectrum (de Wit, Lüscher, Nicolai, Nucl. Phys. B 320 (1989), https://doi.org/10.1016/0550-3213(89)90214-9), not a realistic chiral theory. It provides a rigorous warning that the successful bosonic mass selection may fail when attempting to complete the model with fermionic exchange. The verification evaluates the exact trial formula on R=1,3,9,27,81; the energy falls as R^-2, independently of g, in contrast with the bosonic gap.

Replay refinement: the initial 15-state projection cut through a degenerate local doublet, making its finite-coupling results slightly dependent on an eigensolver's arbitrary basis. The final certificate includes the entire doublet (16 states, 256 two-cell states) and fixed starting vectors; both independent replays match exactly. The predicted first-order coefficient and observed value at J=.005 remain unchanged at displayed precision.

Normalization corrigendum (v0.88): the supercharge coefficient sqrt(2) is necessary to match the stated g²x²y² bosonic potential. This has been corrected above; the trial energy bound and frozen envelope calculations are unchanged. See analysis/rocky_toe_replays/causal_memory_embedding_20261231/corrigendum.md.
