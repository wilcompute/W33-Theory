# Boundary-conditioned two-mass records, chart gluing and calibrated spatial curvature

## Summary and prior context

Life v0.34 (415247b2) records the previous odd-cycle theorem: a Gaussian precision Q_s=K+sW, s=m², W diagonal positive, becomes identifiable from normalized correlation matrices of two masses when kinetic off-diagonal entries are calibrated on a connected nonbipartite graph. The kinetic calibration determines the otherwise unknown local field gains. This packet addresses a serious obstacle to using that theorem on *local records of one underlying field*, then constructs an exact chart synchronization criterion and tests a conformal spatial curvature functional on refined native Freudenthal tori. None of these results derives the physical matter mass convention, the spacetime metric or Einstein dynamics from the exchange rule.

## 1. Hidden boundary modes bias the ruler

Start with a positive definite global Gaussian precision Q_s=K+sW, W positive diagonal, and an attractive graph kinetic kernel K. Partition vertices into patch A and outside B. Let V=K_AB. Integrating out B gives the exact marginal precision

    M_A(s)=K_AA+sW_A−V (K_BB+sW_B)^{-1} V^T.

This is generally not affine in s. Write T=K_BB+sW_B. Differentiation gives

    dM_A/ds = W_A + V T^{-1} W_B T^{-1} V^T >= W_A,
    d²M_A/ds² = −2 V T^{-1} W_B T^{-1} W_B T^{-1} V^T <= 0.

The inequalities are in Loewner (positive-semidefinite) order, because all factors between V and V^T can be written as positive squares by conjugating with T^{-1/2}. Therefore true marginal precision mass differences always inflate the underlying W_A by a PSD matrix; this exists even when the original graph edges remain unchanged. A finite mass interval gives the same inequality by integration, and the second equal-step difference is negative semidefinite. This statement requires the same physical precision/gain chart before subtracting; arbitrary calibration errors can otherwise mask it.

An exact hidden-mode witness: use a tetrahedron K4 with K_ii=5, K_ij=−1 on all six edges, attach one leaf 4 to vertex 0 by edge −1, K_44=2, and take W=I. Positive definiteness is immediate from strict diagonal dominance at s>=0. For masses s1=1,s2=2, the marginal on the K4 changes only diagonal 0 by −1/(2+s). Every off-diagonal passes the previous calibration test. The previous two-mass formula infers

    W_naive = diag(13/12, 1, 1, 1),

although actual W_A=I. No local off-diagonal check or two-probe subtraction alone can detect this error; unknown boundary mass modes are the missing causal/measurement condition. Three or more calibrated mass probes can test for nonlinear mass dependence but do not generally recover the bare W without extra structure.

## 2. Repair: condition only the immediate boundary

Let C=∂A be all graph neighbors outside A and D the remaining vertices. K_AD=0. The joint Gaussian factors so that the conditional law of x_A given x_C does not depend on x_D. Its precision is exactly Q_AA(s), independently of the actual value of the boundary coordinates; the conditional mean can vary. In the attractive graph Gaussian, pair classical mutual information gives signed normalized covariance R (positive correlations). From local statistics on A∪C alone, compute

    H_A = R_AA − R_AC R_CC^{-1} R_CA,
    R_A|C = diag(H_A)^{-1/2} H_A diag(H_A)^{-1/2}.

This is the normalized conditional covariance. In fact H_A is the true conditional covariance conjugated by the unknown inverse positive standard-deviation gains of the full A marginal. Renormalization cancels those gains. Invert R_A|C and apply the earlier odd-cycle calibration, with the supplied K_AA off-diagonals, then subtract masses. This method does not require a full global covariance matrix or actual improbable postselection: the conditional covariance is computed from local joint Gaussian moments. It also does not require an amplitude-calibrated detector. It is conditional on access to all A∪C pair statistics with known positive signs and exact Gaussianity. Non-Gaussian, quantum reduced density operators and real noisy circuit sampling are not covered just by this identity. The coordinates used here are simultaneous commuting Gaussian position records, not arbitrary incompatible observables.

A deterministic replay uses 24 heterogeneous *global* 27-site Freudenthal Gaussian fields and translated tetrahedral A patches, conditioning only the immediate boundary vs every outside node. Worst conditional precision residual 4.44e−16; conditional mass recovery 7.46e−14; boundary-only vs all-outside covariance difference 1.39e−17. Across these cases, unconditioned diagonal mass inflation as large as 0.301577; smallest inflation eigenvalue over all samples 0.011426, and largest second-difference eigenvalue −0.001371 (all consistent with the exact inequalities). The K4+leaf witness recovers 13/12 to roundoff. In general an unconditioned patch with multiple shared outside couplings also develops off-diagonal mass dependence and can fail the old edge test.

## 3. Local chart gluing is a scale-holonomy problem

When kinetic reference calibration on each chart p is known only up to a positive constant a_p, the recovered scalar ruler is W_p(i)=a_p W(i), where W is the conformal scale Ω² after dividing out the known reference volume convention. Suppose common vertex identities and compatible reference coordinate charts are supplied. On nonempty intersections, determine

    t_pq(i)=W_p(i)/W_q(i).

There exists a single positive global W and positive constants a_p realizing all patch records if and only if (i) t_pq(i) is constant over each overlap, and (ii) the product of the directed transitions t_pq is 1 around every closed path in the connected overlap graph. Necessity is immediate. For sufficiency choose a root chart with scale 1 and propagate a_q=a_p/t_pq along a spanning tree. The cycle constraints make propagation path independent. Set W(i)=W_p(i)/a_p in any chart containing i; pairwise conditions make the choice immaterial. On a disconnected overlap graph one common scale per component remains. In the connected case the remaining freedom is one global positive multiplier, removed only by a physical reference convention. This is the positive-multiplicative discrete scale-connection integrability criterion, not a claim to derive affine transport or physical Weyl curvature.

The same theorem applies to local SPD metric fields after known Jacobian pullbacks: require proportional local tensors on every overlap with the *same scalar* on all overlap vertices, and require coordinate transition compatibility. Otherwise shape disagreement cannot be repaired by clock scaling. This is an analytic generalization; numerical replay below uses the supplied common reference chart and scalar conformal profiles, not arbitrary learned Jacobian maps.

The nontrivial obstruction is demonstrable from *individually valid local Gaussian records*. Three charts p0,p1,p2 overlap cyclically at three distinct vertices ab,bc,ca, each also has a private vertex to form a triangle. Local W fields are [2,1,1] on [ab,ca,private], [1,3,1] on [ab,bc,private], [1,1/5,1] on [bc,ca,private]. Each chart uses positive Gaussian precision for both masses. Two-mass reconstruction reproduces each W, yielding t01=2, t12=3, t20=1/5. Products on pair overlaps are well defined, but the closed scale holonomy is 6/5, which cannot be gauged away by any chart rescaling. The corresponding length-scale holonomy is sqrt(6/5). This discrete obstruction is analogous to nonintegrable Weyl scale transport, not physical evidence for a second clock effect. The original scale-transport and clock-integrability distinction in continuum spacetime is discussed by Ehlers and Schild, https://pure.mpg.de/rest/items/item_153660/component/file_153659/content .

For estimated t_pq, logarithms turn this into differences of chart log scales. The least-squares component in the range of the *oriented* overlap incidence matrix recovers a gauge-fixed scale field; its orthogonal cycle residual measures inconsistency. For additive log-transition error η, the minimum zero-mean log-scale error bound is ||η||₂/sqrt(λ₂(L_overlap)) using the ordinary graph Laplacian. This is distinct from the unsigned calibration incidence matrix and signless Laplacian of the prior local odd-cycle theorem. It does not bound microscopic shot-noise propagation through inverse covariance estimation. Both local and overlap graph spectra matter.

## 4. An independent clock/light-frame test

Take a static supplied conformal spacetime ds²=Ω²(−dt²+ḡ_ij dx^i dx^j). In common reference coordinates the null cone is unchanged by Ω, so light timing alone in the reference coordinate time cannot determine the ruler. Static proper time satisfies dτ=Ω dt. If a known mass defines a clock frequency, its phase accrues m dτ; using m as fixed reference is a physical input. Let C_p(i)>0 be local clock-rate readout with arbitrary constant chart calibration b_p. A common conformal frame for mass ruler and clock exists exactly when

    W_p(i)/C_p(i)²

is constant in each chart, in addition to the mass-ruler gluing criteria. This follows since W_p=a_p Ω² and C_p=b_p Ω, and conversely C_p=sqrt(W_p/k_p) when this ratio is constant. On a discrete static chart, known light cone plus one anchored common clock scale then specifies the conformal factor, not a gravitational action. Independently integrable mass and clock calibrations do not by themselves prove they use the same metric: a second globally positive clock profile Ω exp(0.1 sin x) also has trivial loop holonomy but violates this test. The numeric comparator verifies the positive common frame as well as this explicit negative alternative. Variable rest masses that countertransform with Ω remain a loophole: all phases could be held fixed by a local units change. We have not derived universal metric coupling, nor measured Lorentzian photon propagation.

## 5. Reconstructing a spatial scalar-curvature functional from the glued records

Use the native binary seven directions d in {0,1}³\{0}. On a periodic n³ grid with h=2π/n, define the supplied graph differential operator

    L_h f(x)=h^{-2} Σ_d [2 f(x)−f(x+hd)−f(x−hd)].

Its consistent inverse reference metric is S=Σ_d dd^T, with diagonal 4, off-diagonal 2, determinant 32; therefore L_h tends to −Δ_gbar where gbar=S^{-1}. The known reference volume is h³/sqrt(32). Apply this operator to the spatial conformal metric g=W gbar=Ω² gbar. In dimension 3, write v=W^{1/4}=sqrt(Ω). The standard conformal scalar-curvature identity, with flat constant gbar, is R_g=−8 v^{-5} Δ_gbar v (for the usual Riemannian sign convention). See e.g. Choquet-Bruhat et al. conformal constraints treatment https://arxiv.org/abs/gr-qc/0203044 .

This suggests a genuine discrete curvature diagnostic using *reconstructed* W:

    R_h(x)=8 v(x)^{-5} L_h v(x).

It has an exact integrated variational identity at every finite lattice size:

    Σ_x h³/sqrt(32) v(x)^6 R_h(x)
      = 8 h³/sqrt(32) v^T L_h v
      = 8 h³/sqrt(32) h^{-2} Σ_{x,d} [v(x+hd)−v(x)]² >= 0.

Equality holds iff v constant on a connected grid, by the edge-square identity. This is the spatial conformal sector, not the full signed Lorentzian Einstein-Hilbert operator. A nonconstant v therefore generates nonzero integrated curvature and is not removable by mere chart scale gauge. Under the remaining global W multiplier c, R_h scales c^{-1} and volume c^{3/2}, so

    Y_h = (Σ_x volume(x) R_h(x)) / (Σ_x volume(x))^{1/3}

is invariant under the missing absolute ruler calibration. This is the familiar normalized Yamabe functional specialized to a discrete supplied conformal stencil. It is a physical comparator for scale-invariant curvature content rather than an independent derivation of the curvature action. At smooth fixed v>0, Taylor expansion of the symmetric finite differences directly gives O(h²) local consistency. Under perturbations of reconstructed v, curvature estimation differentiates twice, so an arbitrary O(ε) pointwise ruler error can yield O(ε/h²) curvature errors; exact algebra does not eliminate finite-shot smoothing or precision requirements.

The replay uses n=8,16,24 (512,4,096,13,824 sites) and a smooth nonconstant u=log Ω=.17 cos x+.11 sin(2y)+.045 cos(x+z). Each vertex has a cube patch of eight vertices, with the induced Freudenthal triangle-containing graph. For each patch and each s=1,2, build the actual conditional precision principal submatrix of the global graph, calculate exact-model normalized Gaussian MI records by matrix inversion, apply local odd-cycle reconstruction with an unknown deliberately varying chart factor, then glue across overlapping four-face samples. There are 36,864 local conditional probe matrices over all three refinements. At large n, use the exact principal precision identity proved in section 2 rather than inverting a full n³ covariance. The earlier 27-node tests independently verify that identity from actual full covariance records. Thus the larger experiment is a computational model of local conditional statistics, not an experimental run or sampling trial.

The largest local ruler reconstruction error is 3.56e−12, largest overlap residual 7.34e−12, scale cycle residual 9.40e−12, glued W error 5.11e−12 (after one reference anchor solely for dimensionful numerical comparison). The independent common clock comparator residual is at most 4.83e−12, whereas the second incompatible clock profile has overlap-chart residuals .14142, .07654, .05176 at n=8,16,24. Its global calibration would still be integrable, so testing flatness of both connections is not sufficient for one shared frame.

The spatial scalar-curvature RMS errors against the analytic smooth reference are 1.0543025, .28032296, .12585091. Doubling resolution initially reduces error by factor 3.76, consistent with second-order convergence. Y_h=3.49153949, 3.90325517, 3.98501711 approaches continuous reference 4.05167609, with final difference .06665898. The independently summed positive edge action and integrated curvature agree to 1.14e−13 at worst. The analytic energy identity explains the agreement; this is not an inference from convergent plots.

## 6. Limits and next experiments

- Local covariance data must be interpreted conditionally rather than assuming local reduced mass kernels equal restrictions of a global linear mass law. This is an exact operational repair to Life v0.34.
- The graph topology supplies clear falsifiers: local odd-cycle gain calibration, overlap-scale holonomy, and independent mass vs clock profiles. These are tests of any proposed native implementation; none currently ensures that the physical exchange law passes.
- Only the conformal sector of spatial curvature relative to a supplied reference metric is tested; compatible chart labels, light cone, proper-time rate, mass conventions, differential operator and Gaussianity are supplied.
- Next steps: learn chart Jacobians and anisotropic metric from actual propagation and record clouds; include finite-shot covariance conditioning with boundary access and noise; derive a common calibration from native reciprocal photon/mass Hamiltonian; extend gluing beyond static conformal to causal time-dependent frames; investigate whether the exact discrete normalized curvature functional can be generated by exchange rather than supplied as an energy rule.

Replay: node frame.mjs. All deterministic assertions passed. Primary context includes the finite-frame caveat in Catena, Pietroni and Scarabello https://arxiv.org/abs/hep-th/0610292 and the standard conformally covariant scalar operator https://arxiv.org/abs/1112.4112 . No priority claim for conformal curvature formulas, Gaussian Schur complement, graph synchronization or Weyl integrability; the novel project-specific result is their combined implementation in native differential-mass record geometry with explicit false positives, repair and measured convergence.

