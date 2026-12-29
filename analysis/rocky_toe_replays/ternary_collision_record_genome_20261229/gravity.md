# Physical pole Schur complement for a skew continued Regge regulator
Baseline 4488d8d2314f0f5750e6b3d952559d34c28d89c4 (Pass13127, Life v0.25). Previous m packet lifted accidental hyperbody diagonal null by skewing Gram, but merely projected continuum TT kernels. Here integrate out five independent nonmetric edge coordinates and locate two degenerate full reduced inverse-response poles. Supplied length-Regge action and rational normalized continuation remain assumptions. Primary context: Höhn https://arxiv.org/abs/1411.5672; Hamber/Williams TT Regge calculation https://aeneas.ps.uci.edu/ttmodes_prd.pdf; different area-Regge nonmetric integration https://arxiv.org/abs/2105.10808. Our Schur certificate pertains to this particular length-Regge skew regulator, not their area theory.

## 1. Metric plus nonmetric coordinates and controlled elimination

Choose flat Lorentzian Gram
Q=[[2,0,0,0],[0,2,1,0],[0,1,2,0],[0,0,0,-5]].
This is a skew transverse spatial block with positive eigenvalues 1,3, x0 spacelike and x3 timelike. Work with normalized rational analytic continuation H/sqrt(detQ), per preceding packet, using actual 24 simplex Hessians per unit cell. The phase convention and volume factor of the physical Lorentzian action are not globally proven here.

For momentum k=(x,0,0,ω_coord) with x nonzero, choose h_0μ=0 gauge. This is valid because the continuum Fourier variation δh_μν=i(k_μξ_ν+k_νξ_μ) permits arbitrary setting of h_0μ when x≠0. Edge variation for constant Fourier tensor h lifted as exact straight-edge line integral d^T h d exp(ik·d/2) sinc(k·d/2); this lift maps symmetrized gradients to the exact lattice vertex shift. For small momenta all sinc factors on the axis and pair edges are nonzero, so those ten edges invertibly encode all ten metric components. Add five independent auxiliary unit vectors on triple and body-diagonal edges (masks 7,11,13,14,15 in binary direction index). They complete the 15-dimensional edge space. After fixing four gauge coordinates, basis is six metric amplitudes h11,h22,h33,h12,h13,h23 plus five auxiliary edge departures. This is not a projection onto presumed TT modes.

For symbol H in this exact basis, write blocks A (six metric), B (mixed), C (five auxiliary). Solve auxiliary equations y=−C^-1 B† h and form S=A−B C^-1 B†. All calculations use complex Hermitian matrices represented by doubled real matrices, so each eigenvalue occurs twice in replay. If C invertible, rank defect of S exactly equals additional rank defect of full gauge-fixed H. At k=0 auxiliary C eigenvalues −.05 twice, −.0242815828, +.0179272695, +.1063543133 (normalized units). Thus C nonsingular numerically with finite gap ≈.0179; it is indefinite, so aux stationary elimination is not a positive energy Gaussian path integral. In sampled small momentum region C stays invertible, min abs eigenvalue around .0179. Analyticity then gives a local open region of invertibility near zero; no global lower bound on the entire Brillouin zone is claimed.

## 2. Full reduced poles rather than projected stiffness

For each x=.3,.2,.1,.05,.025, vary r=ω_coord/x through the expected continuum cone sqrt(5/2)=1.58113883. Two eigenvalues of S cross zero from positive to negative. Four other normalized eigenvalues stay separated at order x² near cone (three negative, one positive). Both eigenvalues cross at the same r within numerical tolerances. Bisection gives:

x=.3 r=1.59025441169;
x=.2 r=1.58513473491;
x=.1 r=1.58212970640;
x=.05 r=1.58138604915;
x=.025 r=1.58120060369.

The two roots at each x agree to better than 4e-12; eigenvalue residuals <1e-15. At x=.1, r at continuum cone, normalized eigenvalues approximately −.04985,−.02875,−.01662,+.00005202,+.00005202,+.02875. Thus numerical full rank defect two, not merely a single projected quadratic form changing sign.

A precise dispersion candidate is
sin²(ω_coord/2)=(5/2) sin²(x/2).
All roots match its prediction to <1.2e-11. Independent exact modular test: over F101, all nontrivial pairs z,w≠0 satisfying 2(2−w−w^-1)=5(2−z−z^-1) enumerated (98 pairs). Compute entire rational Regge symbol directly in F101, no eigenvalue tolerance, and all have rank9 (15 minus 4 gauge minus 2 pole nulls). This is an exact finite-field witness for the candidate, not a proof of rational Laurent divisibility over characteristic zero. The numerical real roots are not interval-certified. Only this axial sector and small momenta examined; no proof of absence of additional poles at large momentum or in other directions.

## 3. Positive response residues in two transverse channels

Differentiate each actual reduced eigenvalue through its root, with physical frequency Ω=ω_coord/sqrt5. Both slopes dλ/dΩ² are negative, tending to −1/12: at x=.3 slope −.0802073, x=.1 −.0829861, x=.025 −.0833116. In the inverse convention 1/(Ω0²−Ω²), spectral weights −1/slope positive, 12.4677→12.0031. These are normalized real-coordinate kernel residues (overall action normalization supplied; physical Lorentzian sign chosen consistently with positive time kinetic term). They are not a quantized spectral positivity theorem.

Evaluate actual inverse S, not only eigenvalue slopes, with source covectors J1=(1,−1,0,0,0,0) reading h11−h22, J2=(0,0,0,1,0,0) reading h12, and J3=(0,0,1,0,0,0) reading temporal diagonal h33 after gauge fixing (real parts). Multiply inverse response by Ω0²−Ω² at r just 1e-5 below root. Residue in J1,J2 tends to positive independent diagonal weights 24 and 8, respectively; at x=.025 found 24.00623 and 8.00209, mixed magnitude <4e-6. J3 diagonal weight ~8e-9 at the chosen offset, consistent with no pole in it (one near-root test only). The two transverse residue weights are positive and finite, while temporal response has negligible residue. Since all metric/aux coordinates form full basis after gauge fixing, the dual source covectors can be lifted to exact gauge-annihilating edge loads with zero auxiliary component; no physical matter Lagrangian producing these source modes is supplied. This is a linear response benchmark, not a complete nonlinear matter Ward identity.

## 4. Boundaries and next gate

This result improves previous packet from signed projected TT stiffness to actual poles after elimination of independent nonmetric curvature coordinates, with two positive residues in a specified axial sector. It uses an analytic normalized Lorentzian continuation, supplied simplicial action, and standard canonical gauge structure at flat background. Nonlinear cubic and higher Ward identities, covariant constraints away from flat background, causality of the full regulator, global spectral stability, and microscopic derivation from records not established. Exact modular shell test motivates proving the candidate dispersion by rational polynomial identities over characteristic zero and then studying generic directions. The nonmetric indefinite block must be handled with a justified Lorentzian prescription, not assumed stable. Latest parallel Pass13127 concerns record balance and particle mass; this packet is independent and supplies a propagator target for that work rather than claiming its record laws derive curvature.

Standalone Node replay builds local rational Regge Hessian, performs complex Schur complement, brackets roots, evaluates slopes and probe residues, and exact modular full-edge rank tests on discrete shell. All assertions passed.

