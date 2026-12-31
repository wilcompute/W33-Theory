# True nonlinear radial geometry: induced-metric constraints, nonlocal kinetic inversion, and exact hidden-radius families

## Scope and motivation

The six-circle lift provides six canonical radius pairs and a local homogeneous metric chart, while the material embedding clock rebase retains those pairs and reproduces a physical chord metric in the static normal bracket. This pass tests what happens when the radii actually vary spatially. The result is a precise distinction: an exact canonical ADM coordinate pullback exists for the *pointwise* metric chart, but the metric of the actual varying-radius embedding is derivative dependent. Its induced-metric inverse is already nonlocal at linearized finite wavelength and singular on even periodic cycles. There is also an exact nonlinear family of distinct radial arrangements with identical native chord data. Thus the physical gravitational kinetic and constraints cannot be obtained by simply replacing six metric coordinates with six radius coordinates.

## 1. What an exact nonlinear ADM pointwise pullback would mean

Use six integer vectors a_j=e1,e2,e3,e1−e2,e1−e3,e2−e3 and positive radii R_j. The pointwise chart g_R=Σ_j R_j² a_j a_j^T is invertible on an open metric cone, with determinant of its six-coordinate Jacobian −64 Π_j R_j. The previous verification gave canonical momenta p_g=J_R^-T p_R and all canonical brackets. Hence, if one SUPPLIES continuum ADM on g_R, its full nonlinear constraints pull back exactly (as canonical coordinate changes preserve Poisson brackets):
 H_perp= [π^{ij}π_{ij}−π²/2]/√det(g_R)−√det(g_R) R(g_R)+H_m,
 D_i=−2 g_R,ij ∇_k π^{jk}+D_mi,
 in a conventional normalization with cosmological term omitted. π denotes symmetric contravariant momentum density (offdiagonal coordinate factors accounted for in the six-coordinate representation). This is an equivalence to a supplied continuum model, not a derivation of ADM.

Crucially a physical metric diffeomorphism cannot act on the radii merely as advected material scalars. Write B for the invertible map from six squared radii to metric coordinates, and strain S= g_R∂ξ+(∂ξ)^T g_R with indices interpreted as S_ij=g_ik∂_j ξ^k+g_jk∂_i ξ^k. Then exact required radial action is

 δξ R_j=ξ·∂R_j+(2R_j)^-1 [B^-1 S]_j.

At homogeneous R=.5 and pure coordinate shear ∂_1 ξ^2=1, the radial response is exactly (0,3/4,−1/4,−3/4,1/4,0). It is not zero and reproduces the metric strain exactly. This identifies a concrete transformation absent if the material embedding gauge keeps the radii merely as independent spectator scalars. It does not resolve the fixed-lattice Leibniz obstruction; the formula is continuum coordinate-equivalence.

## 2. The actual embedding metric is a derivative map

For X_j(x)=(R_j(x)cos(a_j·x),R_j(x)sin(a_j·x)), orthogonality of radial and angular tangent directions gives the exact continuum induced metric

 g_ind,kl=Σ_j R_j² a_jk a_jl+Σ_j ∂_k R_j ∂_l R_j.

Thus radial gradients cannot generally be omitted from the actual metric. Holding the phase chart fixed, δg_ind =Σ[2R_j δR_j a_j a_j^T+∂δR_j⊗∂R_j+∂R_j⊗∂δR_j]. On a closed periodic slice the canonical one-form obeys
 ∫ π^{kl} δg_ind,kl = ∫ Σ p_Rj δR_j
 with the **differential adjoint**
 p_Rj=2R_j a_jk π^{kl}a_jl−2∂_k(π^{kl}∂_l R_j).
Boundary terms would be added on open regions. This is an exact induced-metric momentum map at fixed phases, not an assumption of fixed extrinsic geometry. The Legendre map may be constrained or require solving a spatial differential equation for π; simply using the pointwise inverse J_R^-T is incorrect. Likewise intrinsic matter force for any functional whose metric variation is S^{kl}δg_kl obeys
 δE/δR_j=2R_j a_j^T S a_j−2∂_k(S^{kl}∂_l R_j).
This involves the same differential adjoint, a reciprocal stress identity.

Numerical test on a periodic varying-six-radius profile confirms the canonical one-form equality .19892851582096233 versus .19892851582096244, discrepancy <1.2e−16. For a real scalar with prescribed field φ(x), E=∫√g_ind g_ind^{kl}∂_kφ∂_lφ/2, exact supplied scalar metric stress S=√g[(g^-1)(∂φ·g^-1∂φ)/4−(g^-1∂φ)(g^-1∂φ)^T/2]. The full radial response .22761617366949302 agrees with independent finite difference .22761617357314187 (error <1e−9), whereas dropping the derivative term gives .27804570440768167 (error .05042953). These are conditional continuum stress computations via a spectral discretization and do not solve the dynamical scalar-gravity brackets.

## 3. Explicit nonlinear intrinsic curvature difference

Take only R2=R(x1), all other radii .5, and a2=e2. The actual g differs from g_R by R'^2 e1 e1^T. Set δ=R²−1/4 and transverse block h0=[[3/4,−1/4],[-1/4,3/4]]. Remove the constant offdiagonal x-to-transverse metric block by a coordinate shift using h^-1. A constant transverse linear change of basis diagonalizes its rank-one varying part. The normalized effective warped radius is f=√(1+3δ/2), and the proper longitudinal metric coefficient is

 A=1/2+δ/[4(1+3δ/2)]+R'^2.

The resulting metric is locally A dx²+f² du²+dv² after constant scales, so exact Ricci scalar

 ℛ=−2 f''/(f A)+f' A'/(f A²).

For the pointwise g_R omit R'^2. At R=.5+ε cos x, x=π/4, the curvature difference (true minus pointwise) starts at order ε³ with exact coefficient −3√2. This follows by expansion f'/f,f''/f=−3ε/(4√2)+O(ε²), A0=1/2, ΔA=ε²/2 and ΔA'=ε². Two independent calculations (closed warped formula and Christoffel/Ricci tensor assembly) agree to <1e−10. At ε=.1 actual ℛ=.19504322938 versus local ℛ=.19897551509. For ε=.1,.05,.025,.0125 the difference/ε³ is −3.93229,−4.09874,−4.17377,−4.20901, approaching −4.24264. Therefore the canonical pointwise ADM comparator does not use the same nonlinear spatial curvature as the true varying-circle embedding, even at a smooth long-wavelength profile.

## 4. Exact discrete radial degeneracy and nonlocal Jacobian inverse

Fix all but R1 at calibrated native radius r=h/[4 sin(h/2)], take material phases θ_j=a_j·x, and vary R1 only along the x1 periodic cycle of N vertices. Every native chord with e1=1 receives the same R1 contribution
 q_n=[R_n²+R_(n+1)²−2 cos(h)R_n R_(n+1)]/h².
 The other binary edges receive none from this circle. This formula is exact at finite h.

At homogeneous radius r, the endpoint-averaged metric contribution qbar_n=(q_n+q_(n−1))/2 has Jacobian
 J=α Q, α=r(1−cos h)/h², Q=2I+T+T^-1,
 with T the cycle forward shift. At h=2π/N, α→1/4. On even N, alternating mode (-1)^n is exactly zero, rank N−1. On odd N the inverse is dense with explicit kernel
 (Q^-1)_(n,n+d)=(-1)^d(N−2d)/4, d=0,...,N−1.
Proof: Q=(I+T)(I+T^-1) and (I+T)^-1=(1/2)Σ_(d=0)^(N−1)(-T)^d for odd N; convolution gives formula. This is exact integer/rational algebra, no numerical inverse fitting. All N² entries nonzero. Largest inverse norm is 1/[α(2−2 cos(π/N))]~4N²/π² in the native calibration. Odd N=63 has all 3969 inverse entries nonzero and norm=1609.57548. For a positive unit metric kinetic in this one-coordinate sector, pulling back through p_R=J^T p_q gives M_R=J^-1 J^-T of maximal eigenvalue 2.59073324e6 at N=63, scaling as 16N⁴/π⁴. This is a simple positive kinetic comparator for induced coordinate inversion, not the full signed gravitational ADM spectrum or a physical graviton mass. Outgoing chords alone also have an alternating kernel on even cycles; their homogeneous inverse on odd cycles uses (I+T)^-1 and is dense.

In an extended independent metric/radius phase space the natural auxiliary reduction C1=q−F(R), C2=p_R(aux)=0 has constraint matrix [[0,−J],[J^T,0]]. If invertible, it imposes a second-class relation with dense Dirac inverse; even-cycle rank deficiency two in this sector makes this particular auxiliary reduction singular. The actual relation is not a local canonical radius-only chart for intrinsic chords. This does not exclude retaining independent chord variables and imposing a different constraint principle, or choosing intrinsic physical radii with a different metric law.

There is a stronger exact **nonlinear** degeneracy. For even N choose alternating radius R_n=R0+(-1)^n d. Every affected outgoing chord has the same value
 q_alt = [2R0²(1−c)+2d²(1+c)]/h², c=cos h.
It is EXACTLY the same as homogeneous radius R_eff with R_eff²=R0²+d²(1+c)/(1−c). Both positive radii can be kept in an open neighborhood of the native calibration by choosing d sufficiently small. In particular hold R_eff=r and vary d, changing R0²=r²−d² cot²(h/2). All SEVEN native chord lengths at every vertex are identical to the flat homogeneous native data. The tangent dR0/dd + (-1)^n is an exact differential null direction of this chord map along the constant-chord family. The distinct radial configurations nevertheless have different nonneighbor chords (e.g. 2e1 steps, proportional to varying R_n² sin²h). Thus hidden extrinsic geometry genuinely differs. On N=4,8,16 all native chord comparisons against homogeneous are equal within 4.5e−16, nonneighbor squared chord differences .148303,.120776,.077540. This is an exact fixed-chord one-parameter family, unlike a numerical nearly flat direction.

## 5. Consequences for local curvature and physical constraints

The three-dimensional integrated Regge curvature of the supplied Freudenthal model is R_Regge=2Σ_e ℓ_e δ_e. Schläfli identity gives variation dR_Regge=Σ_e δ_e dq_e/ℓ_e for squared lengths q=ℓ² (consistent units/rescaling as needed). Composing with actual radial chord coordinates gives J_chord^T times the edge curvature gradient and likewise intrinsic scalar/magnetic/electric stress. This is the exact local spatial radial curvature force for the supplied action. However, all chord-only intrinsic actions, curvature, and intrinsic matter responses are CONSTANT along the alternating shape family above; Regge curvature remains identically native-flat in both embeddings. A pure intrinsic radial action cannot assign a restoring potential to that hidden radial direction. An extrinsic penalty, an additional physical/gauge constraint, independent metric momentum variables, or more-than-native chord comparisons could distinguish/remove it; none is implied automatically by the native chord metric.

The pointwise six-radius pullback is exact for its supplied metric chart and full continuum ADM constraints if one supplies the required non-scalar radial diffeomorphism action. For actual circle geometry at varying radii, however, momentum pullback is differential, stress changes, curvature differs at nonlinear order, and native chord inversion is sometimes singular. This sharpens the previous material-clock repair: it gives consistent first-class coordinate algebra and independent geometry channels, but **not** the true physical gravity constraint system. The correct next route should keep independent intrinsic comparison lengths or covariant metric variables and formulate an explicit mixed symplectic constraint relating them to radial data, while classifying hidden extrinsic directions and deriving stress universally. If the theory insists on eliminating them, the demonstrated inverse range and exact nonlinear degeneracy must be confronted. No fundamentally local radius-only Einstein dynamics has been established.

## Verification, literature and parallel work

Primary related work: Paston/Franke, Canonical formulation of the embedded theory of gravity equivalent to Einstein's General Relativity, https://arxiv.org/abs/0711.0576, derives continuum embedding with additional constraints; Bahr and Dittrich, (Broken) Gauge symmetries and constraints in Regge calculus, https://arxiv.org/abs/0905.1670, treats Regge constraints/Schläfli. Our explicit cycle inverse, nonlinear hidden-radius family, and derivative stress/cubic curvature certificates are specific to the supplied six-circle regulator.

Parallel master 02adb49 incorporates fibre_exchange (b1bfa6a) reporting local access to 92 hidden directions on the 600-cell, conservative individual-edge response restrictions and orbit controls, and the prior material-radial packet at 0cc6e2. The new alternating circle family provides an independent exact nonlinear exemplar of hidden radial data at fixed native chord geometry; this is complementary to their local rank/reachability studies and does not classify the dynamics of hidden directions. No completed new Claude Pass13157 was visible at that head.

Replay OPENBLAS_NUM_THREADS=1 python gravity.py, using NumPy/SymPy. Exact symbolic nonlinear degeneracy, inverse matrices, auxiliary constraint ranks, pointwise strain transformation, cubic curvature coefficient, independent Christoffel evaluations, density adjoint and scalar stress, real-space chord tests. All assertions pass. Complete nonlinear gravity and realistic reciprocal quantum matter remain open.
