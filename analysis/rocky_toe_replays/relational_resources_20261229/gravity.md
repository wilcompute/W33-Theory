# Relational rods, reciprocal optical loop generation and the finite scalar spatial symplectic algebra

Baseline 576e50615abb55e0022539b199220321f10a6fc2 (Life v0.47); Pass13137 reserved at intake. Earlier Pass13136 tested spin on causal order, but explicitly did not eliminate all floor-observable record rates. Previous packet established retained Gaussian balance, covariance-defined polar links and internal finite affine gauge closure, with no spatial HDA. Here repair the missing physical metric by material rods, derive actual orientation-dependent loops from locally symmetric optical couplings, test reciprocal tensor backreaction, and derive an exact finite scalar spatial-closure obstruction with a concrete native W(3,3) connection. Standard literature: [zero cotangent bundle reduction](https://www.cambridge.org/core/books/abs/lectures-on-mechanics/cotangent-bundle-reduction/8DD3398F1CC278A5065C044EEFB25DAB), [Brown--Kuchar material references](https://arxiv.org/abs/gr-qc/9409001), [Gaussian quadratic unitary covariance evolution](https://doi.org/10.1088/1367-2630/ab30f4), [discrete hypersurface deformation algebra](https://arxiv.org/abs/1304.5983). Targeted repository searches "edge shift symplectic", "material rod cotangent", "cross covariance triangle holonomy", "scalar sp edge Lie closure" found prior geometric and constraint comparators but not the explicit reduction, dynamic triangle or finite Sp(4,3) generation. No exhaustive historical audit.

## 1. Real material rods salvage the physical metric under internal affine gauge

Previously local internal GL(3) congruences acted transitively on a precision metric G, so G alone could be gauged to I. Introduce an independent invertible oriented rod matrix E per cell (three material labels, columns local affine vectors), transforming E→A E along with G→A G A^T. The invariant material metric is

  q = E^T G^-1 E,            G=E q^-1 E^T.

q is SPD, genuinely independent of internal frames. For a reciprocal optical canonical pair x,p transforming x→A^-T x, p→A p, define material ξ=E^T x, π=E^-1 p. These are invariant, but not automatically canonical when E varies: compute the exact cotangent change. Let Π_G symmetric conjugate to G and P_E matrix conjugate to E. The original one-form
  θ = tr(Π_G dG)+tr(P_E^T dE)+Σ_s p_s^T dx_s
equals precisely
  tr(P_q dq)+tr(T_E^T dE)+Σ_s π_s^T dξ_s,
where
  P_q=−q^-1 E^T Π_G E q^-1,
  T_E^T=P_E^T+2 q^-1 E^T Π_G−Σ_s π_s ξ_s^T E^-1.
This follows by differentiating G=E q^-1 E^T and x=E^-T ξ. The internal affine Gauss moment map is J(a)=tr(E T_E^T a), matching the previous sum of metric, rod and matter generators. Since E invertible, zero Gauss is exactly T_E=0. Quotient by free local affine gauge therefore retains six canonical metric coordinates q,P_q and every material optical canonical pair. This is the standard cotangent reduction theorem applied to an actual proposed rod completion. It solves the specific earlier "metric can be gauged away" issue, not spacetime HDA. All 200 finite cotangent and gauge tests, three optical species per case, residual <1e−14; explicitly chose P_E to satisfy Gauss and verified the result.

Independent affine links survive as material links ℒ_ij=E_i^-1 L_ij E_j. Their conjugate R_ℒ=E_i^T R_L E_j^-T. Exact old 1-form tr(R_L^T dL) equals tr(R_ℒ^T dℒ)+tr(E_i^-1 L R_L^T dE_i)−tr(E_j^-1 R_L^T L dE_j), so both rod momenta receive the expected incident affine charges. On quotient the material links and their conjugates also remain. Verified 200 link one-form and independent frame invariance cases. No link holonomy is assumed in q.

The previous local optical oscillator H=(p^T G^-1 p+x^T G x)/2 reduces EXACTLY to
  H=(π^T q π+ξ^T q^-1 ξ)/2.
This is a shared reciprocal tensor response if all optical species couple to the same G,E. Changing q changes every labeled species' reciprocal energy; changing optical covariance changes the canonical q force. This is not the continuum scalar field gradient Hamiltonian or a proof that all Standard Model matter is optical. It is a direct invariance/backreaction bridge; 600 labeled optical pairs checked to <4e−15.

### Positive metric and rod kinetic reduction

Consider the supplied invariant positive kinetic with local gauge velocity connection A_t:
  T=(a/2)||G^-1/2 D_t G G^-1/2||² +(b/2)||G^-1/2 D_t E q^-1/2||²,
a,b>0; D_t G=dotG−A_tG−GA_t^T, D_t E=dotE−A_t E. At an instant choose gauge G=I,E=q^1/2 via whitening and polar rotation. Let U=D_t G symmetric and V=D_t E E^-1. Then the invariant physical strain S=q^-1/2 dot q q^-1/2=2 sym V−U. The zero Gauss mechanical connection equivalently minimizes the kinetic with respect to gauge velocity (antisym V=0). Direct quadratic minimization gives
  U=−b S/(b+4a), V=2a S/(b+4a),
  T_reduced=(ab/[2(b+4a)]) ||S||².
Thus ordinary positive rod+metric kinetic reduces to a positive affine-invariant metric on the six physical q coordinates, with exact coefficient ab/(b+4a) (200 tested). It cannot produce the negative DeWitt trace direction identified by the earlier scalar-lapse preservation theorem. Positive reduction does not by itself derive the signed off-shell constraint. Additional Hamiltonian gauge/clock structure is needed.

### Optical rod readout without nonzero absolute means

The rod need not be a named absolute displacement vector. Retain three independent materially labeled scalar reference coordinates Y, with zero means. An actual reversible Gaussian controlled-momentum shear (unitary generated by a supplied bilinear x^T E0 Y with sign chosen for positive shift) acts
  p→p+E0 Y, P_Y→P_Y+E0^T x,
keeping x,Y fixed. For initially independent p,Y the rod is read as E=Cov(p,Y)Cov(Y,Y)^-1=E0. Under internal local canonical frame changes p→A p, x→A^-T x this cross-record matrix covaries E→A E exactly. Rank is at most the number of reference channels, so one or two such scalar references cannot define an invertible 3D rod; three suffice for full-rank supplied E0. This is operational preparation from cross-correlation with retained labels, not a proof that independent canonical E emerges from the original qutrit exchange (covariance coordinates have their own symplectic constraints). All 100 actual 12D symplectic shear and covariance inversion checks pass, absolute mean remains zero, direct cross read residual zero, inverse covariance residual 2.3e−16. Prepared material labels and coupling matrix are supplied. Arbitrary unknown states are not copied.

## 2. Exact finite scalar spatial bracket generates nonlocal symplectic closure; W33 appears by mod-3 reduction

The prior geometric gauge action closed only internal GL, not spatial shifts. Here isolate the familiar flat material scalar nearest-edge lapse bracket as a controlled finite comparator, without pretending the metric/rod dynamics is complete. Use real canonical φ_i,p_i on open n-node interval, unit spacing and mass:
  H[N]=Σ_i N_i p_i²/2 + Σ_edges (N_i+N_{i+1})(φ_{i+1}−φ_i)²/4.
Direct canonical differentiation gives exactly
  {H[N],H[M]}=Σ_i (N_i M_{i+1}−M_i N_{i+1}) D_i,
  D_i=(p_i+p_{i+1})(φ_{i+1}−φ_i)/2.
Here substitution of individual adjacent-site lapse masks picks every edge generator independently. 540 exact integer checks (multiply both sides by two). This does not yet give the full finite spatial HDA.

The real linear vector field generated by 2D_i on φ is M_i=u_i v_i^T, u_i=e_i+e_{i+1}, v_i=e_{i+1}−e_i. Let U,V be n×m matrices of those columns, m=n−1. Both have full column rank. Ω=V^T U is skew tridiagonal, upper offdiag +1, lower −1. Map symmetric m×m B to U B V^T, injectively. The exact commutator becomes U(BΩC−CΩB)V^T and BΩC−CΩB is symmetric. The original M_i correspond diagonal E_ii. Adjacent commutators yield U(E_i,i+1+E_i+1,i)V^T, and by nesting rightward along successive edges obtain U(E_ij+E_ji)V^T for every i<j. Indeed the only nonzero consecutive Ω entries are +1,−1. This proves the full generated Lie algebra is all such symmetric B, dimension m(m+1)/2. Checked 1,140 exact nested bracket matrices through n=20. In particular each long endpoint pair generator has support simultaneously on two distant edges, requiring unbounded ranges as n increases. A fixed-range edge-only finite spatial shift algebra cannot close on the exact canonical φ,p transformations in this comparator.

For even m (odd n) the skew tridiagonal Ω is invertible, determinant1 by the alternating two-step determinant recurrence. On span(U), M acts in U-coordinates as BΩ, exactly the real symplectic Lie algebra sp(m,R). For odd m the Ω has a null direction and this is a degenerate variant. This is stronger than just no local Leibniz: the particular exact discrete scalar normal bracket generates a calculable rapidly larger spatial action.

**Native finite geometry from the five-site spatial comparator.** For n=5, m=4. Each generator E_ii Ω is square-zero; its exponentiated shear is I+t E_ii Ω. The scalar canonical flow on p is the inverse transpose, so it is a reversible linear exchange. Reduce the integer shear t=1 mod3. The four transvections preserve the exact same Ω (now alternating F3 form). Standard symplectic basis columns (e1,e3+e1,e2,e4) map Ω to [[0,I],[-I,0]], verified exactly. Breadth-first generation under four elementary transvections enumerates 51,840 distinct 4×4 matrices mod3, which equals |Sp(4,3)|=3^4(3²−1)(3⁴−1). Since all preserve the form and this reaches the full order, the group is exactly Sp(4,3), not an inference from matching counts alone. The projectivized action is transitive on all 40 nonzero-ray classes, and the explicitly enumerated totally isotropic projective lines number 40, each with four points and four lines at each point. All 780 point-pair comparisons confirm collinearity graph strongly regular(40,12,2,4). This is the usual W(3,3) symplectic quadrangle obtained by an actual form/action correspondence from finite spatial scalar shear generators. Choice of five sites and mod3 is supplied; this does NOT select physical spacetime dimensionality, establish a microscopic quantum qutrit Hamiltonian, or identify this scalar field with W33's single-qutrit temporal Choi process. It provides a precise new bridge and a warning: a large exact symplectic symmetry may represent the finite constraint closure problem rather than solve gravity.

If one demands every scalar-only generated moment map vanish as a first-class constraint, p^T U B V^T φ=0 for all symmetric B. Let a=U^T p, b=V^T φ. Then sym(a b^T)=0, which over the reals forces a=0 or b=0 (if a_i nonzero, diagonals force b_i=0, row i then b_j=0). Thus either φ is spatially constant or p is alternating across the open interval. Generic propagating local matter is not compatible with imposing this whole scalar-only closure as gauge. In a true coupled metric/rod theory geometric contributions may compensate the bracket and constraints, or a different regulated action, nonlocal generators and continuum limit could succeed. No general no-go against discrete gravity. The result identifies a concrete finite obstruction that an actual spatial first-class exchange theory must avoid.

## 3. Actual optical evolution generates cross-record holonomy from symmetric positive material couplings

Previous Gaussian triangle constructed covariances with prescribed edge rotations. Instead start with entirely independent pure optical vacua on three cells, three coordinate modes per cell, initial X=P=I_9/2, C=0. Fix material rods and local metric q=I as first control. Use the positive quadratic nearest-triangle Hamiltonian H=(p^T p+x^T K x)/2,
  K=I_9+ε A,
with zero diagonal blocks A and symmetric positive offdiag blocks on the three edges
  S_12=diag(2,1,1),
  S_23=I+.4(E12+E21),
  S_31=I.
Every edge block is real symmetric positive; no directed rotation or complex Peierls phase is supplied. Total K positive for small ε (all tested ≤.08). One could write each cross term as a positive difference/sum spring with suitable positive remaining onsite terms for these small couplings. These supplied material anisotropies break isotropic frame symmetry, but the orientation of the loop is not inserted as a rotation.

Exact optical Gaussian dynamics of this actual time-independent local Hamiltonian gives
  P(t)=[I+(K−I) sin²(t sqrt K)]/2,
  X(t)=[I+(K^-1−I) sin²(t sqrt K)]/2,
  C(t)=(K^-1/2−K^1/2) cos(t sqrt K) sin(t sqrt K)/2.
The global covariance remains pure and energy conserved. Use previous polar link recipe from actual P_ij(t) and onsite balanced precisions G_i(t) satisfying G_i X_ii G_i=P_ii. For small ε at fixed t with sin t nonzero:
  2 P_ij=ε α S_ij+ε² β (A²)_ij+O(ε³), α=sin² t, β=(t/2)sin(2t).
Onsite G_i=I+O(ε²), so normalization has no first-order relative effect. The polar factor of S+ε C is I+ε Ω_ij with skew Ω solving SΩ+ΩS=(β/α)(C−C^T) when C=(A²)_ij. On edges12 and23, (A²)_ij is symmetric since S31=I. On edge31, C=S23 S12, antisym part [S23,S12]=.4 J_z. Since S31=I, Ω31=(β/α)*.2 J_z. Hence the actual small optical loop angle is

  θ_loop = ε (.2 t cot t) + O(ε²).

This is a noncommuting two-step path effect from symmetric material interactions; no orientation parameter fitted. At ε=.001,t=.7 observed θ/ε=.1662028975 versus analytic .1662138565; at t=.3 observed .1937254961 vs .1939636886; at t=π/2 linear coefficient zero and measured θ~3.1862e−7. A commuting control replacing S23 by a positive diagonal gives identically zero polar loop angle. Forty exact global covariance controls across five ε, four t and two edge cases: pure residual <1e−10, constant optical energy; all early links proper. Momentum/position covariances are even under t→−t, cross x-p C odd, so this polar loop alone cannot distinguish time reversal. Actual dynamical holonomy is a relative record observable, not a derivation of smooth Riemann curvature.

## 4. Full reciprocal tensor backreaction on the actual Gaussian graph

Now let the physical material metrics q_i evolve, with independent canonical Π_i. Retain the same anisotropic material couplings A, but local optical kinetic/stiffness responds to q exactly as in the rod reduction:
  H_total = Σ_i tr(q_i Π_i q_i Π_i)/(2I_m) + [p^T T(q) p+x^T K(q) x]/2,
  T(q)=blockdiag(q_i), K(q)=blockdiag(q_i^-1)+ε A.
I_m=1 in replays. This is an explicit local, positive-affine-kinetic, reciprocal Gaussian/metric Hamiltonian comparator, not a controlled GR approximation. Optical variables are fully quantum Gaussian under supplied classical metric trajectories; metric backreaction by expected stress yields the closed Hamiltonian Gaussian/canonical system. At each metric vary the *same* total energy, not externally assign a stress:
  dot q_i=q_i Π_i q_i/I_m,
  dot Π_i=−Π_i q_i Π_i/I_m−(P_ii−q_i^-1 X_ii q_i^-1)/2.
Global Gaussian equations for C=Cov(x,p) are dotX=T C^T+C T, dotP=−K C−C^T K, dotC=T P−X K. The actual canonical metric and optical covariance evolve reciprocally. Case q initially I, Π=0, all optical cells vacuum, ε=.03,.08. Compare truly dynamic and rigid controls. Numerical RK4 dt=.005 through t6; all q remain SPD at output checkpoints, energy residual <2.5e−13 and Gaussian purity identity XP−C C=I/4 residual <3.4e−13. This is not an analytic uniform long-time bound or a fully quantized joint metric.

At ε=.08, dynamic q deformation norm grows from .00050475 at t1 to .0757630 at t6 (rigid zero). At t4 actual cross-covariance loop angle .04437880 dynamic vs .04376051 rigid; at t5 .00591194 dynamic vs .01347459 rigid. The loop is read from optical balanced G_i inferred from covariances, not forcibly identified with q_i^-1 at all times; independently evolving metric can lag. Thus reciprocal metric affects actual generated orientation record even in this simple positive Hamiltonian. There are late times t3,t6 where observed polar links become improper and loop det −1. This is retained explicitly, not replaced by an invented angle or silent sign correction: the cross covariance alone is not a globally stable SO(3) connection. A physical oriented transport needs an extra retained orientation convention/degree and controlled link singular crossings. No Einstein signed Hamiltonian constraint, full first-class spatial algebra or propagating spin-two spectrum is claimed.

## Replay and scope

Node gravity.mjs. All verifier bodies executed in V8, including exact finite group enumeration and actual nonlinear covariance integration. Frozen JSON includes 200 rod/link tests, 100 zero-mean optical rod shears, 1,140 nested exact shifts, 540 exact lapse brackets, 51,840 generated symplectic transformations, full W33 incidence and 780 graph tests, 40 controlled optical spectra and 24 dynamical checkpoints with conserved quantities. Main contributions: operational relational rods and exact six-coordinate quotient, finite symplectic spatial-closure obstruction and its native W33 reduction, actual orientation generation via symmetric material interactions, and explicit reciprocal nonlinear tensor backreaction with orientation failure warning. None is a completed physical TOE or a derivation of GR. The material rods and Hamiltonians are supplied microscopic comparators; next derive their gauge structure and local charge/curvature dynamics from the primitive information system rather than insert them.
