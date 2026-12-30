# Variable edge lengths repair the static monopole response, but only with a genuine lapse constraint

## Intake and scope

Pass 13146 (c4e17b6b256add8747b20d87ce900996c40ff71d) showed that its equal-edge Einstein term is only the count (2\pi P-6\theta F), and a local lump leaves no lasting curvature outside its region. I reviewed that report, its actual bending estimator toe_pass13146_bend.py, Pass 13145's local compass construction, and the previous Rocky packet reciprocal_frames_20261229/defect.md. The latter found derivative neutral sources and defect Casimir forces behaving as r^-3 and r^-7 rather than Newton r^-1. Relevant prior repository searches: “Freudenthal conformal” returns quasiconformal clock cone and several curvature analogues, but the specific exact conformal Regge Hessian -> nearest-axis Poisson operator and small-positive-curvature obstruction below were not identified. This is a fixed flat Freudenthal triangulation comparator, not the random text-grown graph or a derivation of the primitive exchange law.

Primary background: Glickenstein, “Discrete conformal variations and scalar curvature on piecewise flat two and three dimensional manifolds” (https://arxiv.org/abs/0906.1560); Christiansen, “On the linearization of Regge calculus” (https://doi.org/10.1007/s00211-011-0394-z); Hamber and Williams, “Gauge invariance in simplicial gravity” (https://arxiv.org/abs/hep-th/9607153). General discrete conformal differentiation and linearized Regge calculus are established. Our contribution is the explicit rational Freudenthal stencil, sourced lapse test, nearby static closed-vacuum obstruction, and full-energy source audit.

## 1. Exact conformal Regge Hessian on the Freudenthal torus

Triangulate each unit cube into six simplices by the six axis permutations, with vertex chains (0,e_i,e_i+e_j,e_i+e_j+e_k). Let lattice spacing (a>0), and use genuine edge lengths
$
l_{ij}(u)=l_{ij}^{(0)}e^{(u_i+u_j)/2},\quad S(u)=\sum_{ij} l_{ij}(u)\epsilon_{ij}(u).
$
Each epsilon is 2 pi minus the sum of the incident physical tetrahedron interior dihedral angles. Here S is half the integrated scalar curvature in the standard Regge convention. The Euclidean Schlaefli identity gives the exact vertex gradient
$
K_v=\partial_v S={1\over2}\sum_{e\ni v}l_e\epsilon_e,\quad \sum_v K_v=S.
$
The latter is also the uniform length scaling identity. At the flat reference all deficits vanish exactly, hence S(0)=K(0)=0.

Calculate in a single unit tetrahedron with vertices (0,0,0),(1,0,0),(1,1,0),(1,1,1). For its six squared distances s_ij, let G_ab=(s_0a+s_0b-s_ab)/2, with a,b=1,2,3, and let C=M G^-1 M^T, where M consists of row (-1,-1,-1) followed by I_3. The cosine of the interior dihedral angle of edge ij is -C_kl/sqrt(C_kk C_ll), where k,l are complementary vertices. Differentiate using
$
\partial_v s_{ij}=(\delta_{vi}+\delta_{vj})s_{ij},\quad
\partial_v C=-MG^{-1}(\partial_vG)G^{-1}M^T.
$
At flat geometry (l_e\partial_v\theta_e) is rational (edge rows 01,02,03,12,13,23):
$
J=\begin{pmatrix}
0&-1/2&1/2&0\\
-1/2&1&-1/2&0\\
0&0&0&0\\
1/2&-1/2&-1/2&1/2\\
0&-1/2&1&-1/2\\
0&1/2&-1/2&0
\end{pmatrix}.
$
For the endpoint incidence B, the deficit contribution to the Hessian is exactly -B^T J/2, hence
$
H_{\rm tetra}=\frac14\begin{pmatrix}
1&-1&0&0\\-1&3&-2&0\\0&-2&3&-1\\0&0&-1&1
\end{pmatrix}.
$
It is a weighted **path**, not the complete tetrahedral graph: the weights of successive chain edges are 1/4,1/2,1/4; face and body diagonals cancel. On summing all translated tetrahedra and six permutations, each of the three axial edge directions gets coefficient 2, exactly. Restoring spacing,
$
\nabla_u^2 S(0)=2aL_{\rm cubic},\quad
S(u)=a u^TL_{\rm cubic}u+O(u^3),\quad K(u)=2aL_{\rm cubic}u+O(u^2).
$
The positive graph Laplacian is L=6I-Σ_axis(T_+ + T_-). This is an exact finite-lattice rational stencil identity, not an asymptotic fit. For long waves with physical q=k/a, 2K/a^3 -> 4(-∇²)u. Twelve independent nonlinear curvature checks on torus side lengths 3,4,5,7 recover the Hessian and scaling. At amplitude 0.001 the maximum relative gradient discrepancy is 2.89e-4 and quadratic action discrepancy 3.12e-5; Schlaefli directional finite difference residual is at most 2.90e-9. Thus varying lengths really changes the Regge energy, unlike counting equal-edge defects.

## 2. The conditional static gravitational monopole

Introduce the lapse N_v=1+n_v, and choose edge lapse by endpoint averaging. Then the static gravitational action in the supplied ADM normalization is ((8\pi G)^{-1}\sum_v N_vK_v). For static matter source density rho and spatial stress trace sigma, the rest-subtracted matter action at linear order is (-n^T\rho+u^T\sigma), from the conventional coupling (\frac12 T^{\mu\nu}\delta g_{\mu\nu}), with δg00=-2n, δgij=2u δij. We work on zero-mean perturbations, projecting source zero modes out (neutralizing background, or use open decaying boundary data). The quadratic static action is
$
\mathcal L_{\mathrm{stat}}={a\over8\pi G}(u^TLu+2n^TLu)-n^T\rho+u^T\sigma.
$
Varying lapse and length independently gives
$
aLu=4\pi G\rho,\qquad
aL(u+n)=-4\pi G\sigma,
\qquad
n=-\frac{4\pi G}{a}L^+(\rho+\sigma).
$
In particular for negligible stress trace the lapse n=-u and eigenstate energy sees attractive n, not a repulsive acoustic pin. On shell the static energy (minus the static Lagrangian) for sigma=0 is -2πG/a rho^T L^+rho; pair cross term is exactly -4πG/a rho_1^T L^+rho_2. A radius r (grid units) on the infinite cubic lattice has G(r)~1/(4πr), so physical separation ar gives Newton -G M_1 M_2/(ar). The sign comes from jointly varying lapse and conformal length, not from a stable passive spring susceptibility.

The point-source Green on periodic tori of side 48,96,128 verifies L G=e0-1/V to roundoff and total scalar flux through each radius-r box equals 1-(2r+1)^3/V. At n=128,r=16 the scaled force coefficient 4πr²[G(r-1)-G(r+1)]/2 is 0.998384986; finite-volume neutralizing background is included. The exact lattice result is the sourced Poisson response; continuum coefficient assumes long distance with volume taken large first. This does **not** derive the lapse from microscopic clocks, its normalization, the value of G, a nonlinear metric constraint algebra, or propagating spin two; the actual Regge length Hessian is derived whilst the GR-type variational law and matter coupling are supplied.

## 3. Positive-source obstruction on a closed flat torus

There is an exact local obstruction, not just the linear zero-mode issue. Fix a finite connected periodic triangulation in the foregoing class, and write u=c 1+w with Σw=0. Uniform scaling gives K(u)=e^c K(w), hence curvature signs reduce to w. Since the connected Laplacian has a strictly positive gap on mean-zero w, Taylor expansion and smoothness of nondegenerate tetrahedra yield constants c1,c2>0 in a sufficiently small neighborhood, such that ||K(w)||_2≥c1||w||_2 and |S(w)|≤c2||w||_2². If every K_v(w)≥0 then
$
c_1||w||_2\le ||K(w)||_2\le\sum_v K_v(w)=S(w)\le c_2||w||_2^2.
$
This is impossible for sufficiently small nonzero w. The only nearby conformal flat torus with everywhere nonnegative vertex Regge scalar curvature is a uniformly rescaled flat one. Thus no perturbatively small positive rest-mass static closed flat universe in this restricted class can satisfy the local lapse constraint at every site. It needs compensating background, boundary, nonconformal or time-dependent geometry. This is a finite fixed-triangulation/local-in-field theorem; neighborhood radius may shrink with volume and no global nonlinear torus rigidity beyond the stated conformal neighborhood is claimed.

## 4. Complete energy coupling and an exact conservation test

To distinguish a positive mass source from an arbitrary structural distortion, define a genuine local quantum energy decomposition (H=\sum_x h_x) and the supplied lapse coupling (H(N)=\sum_x N_xh_x). For stationary matter eigenstate (a differentiable branch) the Hellmann-Feynman response is (\rho_x=\langle h_x\rangle). Hence total active scalar source is exactly E, not particle count, and the uniform-lapse derivative is E. Local reassignment of h by compact discrete divergence changes dipoles/higher moments, never the monopole. This is a simple exact energy accounting theorem, conditional on the lapse coupling of **all** energy terms. In the presence of a reference sea or trap subtract its reference energy as well: coupling only a particle number or only one part of a Hamiltonian fails this test.

Run a 27-coordinate quantum hopping trap with local rest term 5 per occupied site, positive kinetic coefficient 0.3 times graph Laplacian, and variable central binding potential. Split bond energy equally across incident sites. The four tested one-particle ground energies are 4.65402857,4.59517131,4.41280653,3.85778218 (binding strengths 0.2,0.8,1.4,2.2). Direct weighted-lapse eigenvalue derivatives agree with the local source density to 9.51e-9. On the n=96 torus the ratio of sourced far force to unit point-source force at r=20 is respectively 4.77967,4.68473,4.44315,3.86091; the finite-size and multipole correction is visible, reducing as the trap localizes. Each total density agrees with E to 6e-15 despite identical particle number. Exact operator continuity for (J_{xy}=i[h_x,h_y]) gives (d h_x/dt+\sum_y J_{xy}=0), tested on all 27x27 matrix components with maximum residual 4.45e-16. This verifies an actual local quantum energy current rather than identifying charge with geometric defect count. The source remains a stationary probe, and trap stresses would need accounting for in a dynamical isolated model.

For a static compactly supported symmetric spatial stress satisfying actual discrete divergence-free momentum balance with centered differences D_i, the exact lattice virial identity is (sum_x T_{jj}(x)=-sum_x x_j\sum_i D_iT_{ij}(x)=0). This follows from summation by parts (support away from periodic wrap). Thus the extra trace sigma in the lapse equation has no monopole for an isolated conserved static source. Directly tested on nonzero symmetric divergence-free stress (T_{ij}=\delta_{ij}(-\sum_kD_k^2)f+D_iD_jf) with compact support, divergence residual 4.44e-16 and total trace 3.56e-15. For moving matter or externally held stressed objects this argument does not give a zero trace without including the holding apparatus and momentum flow. A spatially covariant local matter exchange law and shift coupling remain missing; native energy current is not by itself the stress-momentum tensor.


## 5. A nonlinear static backreaction coefficient is fixed, not freely chosen

Let P project onto mean-zero lattice fields. On the finite flat conformal torus, the derivative of PK(w) restricted to mean-zero w is invertible (2aL). The inverse function theorem now gives an exact unique nearby solution to the **projected nonlinear** equation PK(w)=8πG rho for any sufficiently small prescribed mean-zero rho (in a fixed finite lattice), with w=(4πG/a)L^+rho+O(||rho||²). But the unprojected lapse constraint needs a uniform source correction K_mean/(8πG) too. Its TOTAL mass/energy is forced:
$
\frac{S(w)}{8\pi G}=\frac{2\pi G}{a}\rho^T L^+\rho+O(\|\rho\|^3).
$
This is exactly opposite the leading negative static gravitational self-energy from Section 2. It is positive to leading order for any nonzero sufficiently small mean-zero rho. This identity does not constitute a physical compensation mechanism or a derivation of the cosmological background: it is an exact second-order consequence of the nonlinear conformal constraint and prescribed zero-mean source profile. It shows how the scalar constraint fixes the value of the would-be background correction rather than allowing us to choose it freely.

Eight finite nonlinear fixed-point solutions of the exact dihedral constraint PK=rho, in units a=8πG=1, on side 3 and 4 tori with compensated point pairs, amplitudes .3,.1,.03,.01, all give projected residual <6.63e-14. At amplitude .01 the nonlinear uniform-source totals divided by their quadratic binding magnitudes are 0.99999986955 (side 3) and 0.99999983746 (side 4). At .3, ratios remain 0.999885785 and 0.999861977. Symmetric point pairs happen to cancel the cubic correction; the general proof claims only O(rho³). The fixed-point solution is computationally certified at these particular finite cases, while the near-origin existence and uniqueness follow analytically from the inverse function theorem.

## Replay and boundaries

gravity.py is a standalone deterministic NumPy/SymPy replay. It verifies exact dihedral derivatives and assembly, 12 full nonlinear random conformal geometry configurations, 14 finite-volume point source and flux comparisons, 4 exact quantum energy source and continuity cases with 12 extended force comparisons, a compact stress test, and eight nonlinear backreaction constraint solutions. All assertions passed on the attached cloud; no full repository CI/hardware. The geometry calculation repairs the equal-edge counting problem on this regular flat triangulation, but does not prove the actual text-grown / A15 graph admits these length and lapse degrees or that their dynamics derive from the exchange law. It isolates a concrete target: a microscopic variable-length local geometry must yield this constraint without inserting it, and moving-source momentum/stress consistency must close together with tensor propagation.
