# A differential-mass Gaussian record ruler and the odd-cycle calibration theorem

## What this advances

Life v0.33 (14b83e96) supplies canonical scalar-tensor frame transformations, and correctly finds that constraint closure does not select the nonminimal coupling. The precision/Fourier obstruction also says pair-overlap data on real (even complex) record states cannot identify an absolute metric chart. A new operational way to break some of this nonidentifiability is to make a controlled change to a *known probe rest mass*, leaving its derivative action and detector gain uncalibrated. In the supplied Gaussian comparator, even dimensionless two-record statistics suffice. The combinatorics of the underlying graph determine whether calibration is unique. This is not a derivation of the probe masses, physical metric, Einstein action, or conformal coupling.

## 1. Exact conditional reconstruction

Let G be a connected graph; use a real centered Gaussian probability record with density proportional to exp(-x^T Q_s x/2), with s=m^2 and

    Q_s = K + s W,  W = diag(w_i)>0.

K is common to all probe masses; Q_s is positive definite. K has nonzero edge couplings, no off-diagonal couplings outside G. K's diagonal is arbitrary and can contain curvature or other background terms. This is a classical Gaussian distribution or the position-measurement distribution of the pure quantum record whose real wavefunction is its square root, not a claim about arbitrary quantum von Neumann mutual information. Define Σ_s=Q_s^{-1}, σ_{s,i}=sqrt(Σ_{s,ii}), R_s=diag(σ_s)^{-1} Σ_s diag(σ_s)^{-1}. Positive independent detector gains leave R_s invariant. Thus

    P_s=R_s^{-1}=diag(σ_s) Q_s diag(σ_s).

If K is attractive (off-diagonal nonpositive), the connected positive definite matrix Q_s has strictly positive inverse entries, by the convergent nonnegative inverse series after shifting by a sufficiently large multiple of identity. Hence the *classical pair mutual information* I_ij=-log(1-R_ij^2)/2 alone recovers R_ij=+sqrt(1-exp(-2 I_ij)), including all distinct vertex pairs. Positivity selects a sign otherwise lost by entropy. This is not reconstruction from pure-state overlaps or quantum reduced entropies.

Suppose only the nonzero off-diagonal entries K_ij are calibrated in a shared reference clock/field convention. Each measured edge gives a positive product

    a_{s,ij}=P_{s,ij}/K_ij=σ_{s,i} σ_{s,j}.

Taking logarithms turns the edge equations into B log σ=log a, where B is the unsigned edge-by-vertex incidence matrix. Its nullspace obeys x_i=-x_j along every edge. On a connected graph it is zero iff an odd cycle exists; on a connected bipartite graph it is the one-dimensional alternating sign vector. Hence all diagonal gains σ_s are uniquely identifiable iff the graph is nonbipartite, and can be recovered by convex linear algebra. For a triangle ijk the completely local formula is σ_i^2=a_ij a_ik/a_jk. Propagate along edges to the rest of the graph. Then

    w_i = [ P_{s2,ii}/σ_{s2,i}^2 − P_{s1,ii}/σ_{s1,i}^2 ] / (s2−s1).

This exactly subtracts *all common diagonal contributions*, including unknown nonminimal curvature couplings, and does not require any absolute position amplitude or detector-specific gain measurement. With K_ij only known up to common scale, w has corresponding common scale ambiguity; absolute units still not determined.

For uncalibrated K, the data still determine something: ratios P_{s2,ij}/P_{s1,ij}=u_i u_j with u_i=σ_{s2,i}/σ_{s1,i}, so on a connected nonbipartite graph u is unique. Set P'_2=diag(u)^{-1} P_2 diag(u)^{-1}. Then (P'_2−P_1)/(s2−s1)=diag(σ_1) W diag(σ_1), and the exact gauge-invariant edge diagnostic w_i w_j/K_ij^2 is recovered. The common arbitrary positive rescaling of each field at each vertex survives; only calibration of K promotes this relative diagnostic to W itself. Off-diagonal alignment also provides a falsifier: if no consistent u exists, the two probes do not share the assumed common kinetic off-diagonals up to gains.

## 2. Geometry determines calibration stability and failure

For additive log-edge errors η, least squares yields ||δ log σ||_2≤||η||_2/sqrt(λ_min(B^T B)); B^T B is the signless graph Laplacian. This is a deterministic bound on log-precision-edge perturbations, not a bound on MI shot noise, inverse-covariance conditioning or the final differencing error, which depends additionally on both covariances and |s2−s1|. A graph approaching bipartiteness can be very poorly conditioned. K_n has minimum n−2: tetrahedron K4 gives 2, Császár primal K7 gives 5, while the Heawood/Szilassi skeleton gives zero and cannot use this calibration. The 27-node periodic Freudenthal graph tested has minimum 10, and the 7-cycle minimum 2−2 cos(π/7)≈0.198062. The complete adjacency and dual adjacency sides are operationally distinct here, not merely an equality of counts. The model assumes matter probe edges follow the relevant skeleton.

The bipartite obstruction can change the actual inferred mass profile even with exactly the same calibrated K_ij. On Heawood, let K_ii=5, K_ij=-1 on edges and zero otherwise, W=2 I, and use s1=1, s2=2. Q_1 has diagonal 7 and Q_2 diagonal 9. Keep Q'_1=Q_1; define Q'_2=DQ_2D with D=t on one partition and 1/t on the other, t=21/20. All off-diagonals are unchanged. Both normalized covariance records and classical pair MI arrays are identical. Yet W'=(Q'_2−Q'_1)/(2−1) has strictly positive diagonal 1169/400 on one side, 513/441 on the other; K'=Q'_1−W' has diagonals greater than degree 3 so remains SPD. This is an exact nontrivial operational ambiguity, not a numerical failure. A gain anchor on each probe at one vertex removes the one-dimensional bipartite ambiguity.

## 3. Connection to conformal and shift-symmetric scalars

In a supplied four-dimensional Euclidean conformal geometry g=Ω² ḡ, write χ=Ω φ. The standard conformal Laplacian covariance gives the quadratic action in χ with reference massless conformal operator L̄ and diagonal potential

    √det(ḡ) [ m² Ω² + (ξ−1/6) Ω² R_g ].

This follows from the standard transformation of the conformally coupled quadratic action (with suitable boundary conditions). Thus a strictly mass-independent normalized record with ξ=1/6, m=0 cannot see Ω in this chart. Known constant probe masses break that degeneracy by the term m² Ω². Two masses of the *same coupling* isolate Ω² (times known reference volume), even if ξ is not known; the ruler is still conditional on the fixed mass convention, common action, Euclidean record model and reference chart. If the masses are allowed to transform across frames as m_i→m_i/Ω, the physical scale remains relational and no such absolute frame selection follows. Literature: Dicke local-unit transformations made explicit by Catena, Pietroni and Scarabello, https://arxiv.org/abs/hep-th/0610292 ; conformal Laplacian and universal ξc in dimension D reviewed with explicit transformation in https://arxiv.org/abs/1112.4112 . These are prior conformal formulae, not claimed novel. The exact graph-calibration and probe-differencing result is the project contribution.

There is a simple finite graph representation of the distinction between shift-symmetric and conformal massless responses. Let L be a supplied weighted graph Laplacian, edge conductance c_ij>0. Take positive Ω at each vertex and a field φ with shift-symmetric energy

    (1/2) Σ_{edges ij} c_ij Ω_i Ω_j (φ_i−φ_j)^2.

In χ_i=Ω_i φ_i, the precision is exactly

    Q_min = L − diag((L Ω)_i / Ω_i),
    Q_min Ω=0.

The off-diagonal entries are L_ij, while the difference in diagonal is forced by the shift zero mode, since rows annihilate Ω. Define the discrete flat-reference comparator r_i=6(LΩ)_i/Ω_i. In the smooth Euclidean flat-reference convention L approximates −Δ and r=Ω² R_g; this is a discrete comparator, not a proof that arbitrary native graph r converges to physical Ricci scalar. The unique diagonal correction taking Q_min to L is r_i/6. This realizes the exact distinction between a shift-symmetric kernel and a conformal kernel, even before taking a continuum limit. Define

    Q_{ξ,s}=L+diag[(ξ−1/6) r+s Ω²].

For 0≤ξ≤1/6, s>0, this is the convex interpolation of the two positive semidefinite kernels plus a positive mass term. It is strictly positive definite, avoiding the massless zero-mode normalization problem. Recover Ω from two masses at an unknown but common ξ, compute r from the measured Ω and supplied L, and compare a second probe at known conformal ξc=1/6 with the same mass. The calibrated difference is (ξ−ξc)r. Therefore ξ is separately measurable by projection onto nonzero r; it is not determined by knowing Ω or by constraint closure. This is a conditional inverse construction, not a microscopic selection of a universal ξ, and the known conformal probe is a supplied reference. A flat profile r=0 has no resolving power for ξ.

## 4. Replay

Run node frame.mjs. 144 normalized covariance/MI cases (24 each on K4, K7, the 14-node Heawood graph, a 27-node periodic Freudenthal graph, odd and even cycles) verify the analytic formulas; 96 nonbipartite cases reconstruct W with worst residual 6.06e−14, and recover the edge invariants without K calibration with worst residual 2.31e−13. All perturbed log gain errors satisfy the graph bound. Bipartite graph normalization remains invariant to at most 5.56e−16 in 48 trials and the exact witness above. A further 144 tests of the graph conformal comparator (four nonbipartite graphs, 12 profiles, three couplings 0, 0.1 and 1/6) recover Ω, r and ξ with errors 4.67e−14, 5.68e−12, 1.23e−14 respectively. Kernel residual at most 5.11e−15. These are deterministic numerical controls for the exact algebraic identities, not simulated physical noise or a realistic field experiment.

## What remains

This sharpens Life's overlap-inversion obstruction: additional calibrated dynamical probe mass and kinetic off-diagonal data are enough in the finite Gaussian experiment; no need for absolute sample amplitudes. But the native exchange must still produce those calibration resources, the same spacetime coupling for all species, known physical rest scales, a valid Lorentzian record theory, and Einstein dynamics. Further questions: can shared edge exchange energies calibrate K without external clocks? Can a native 3D reciprocal matter/photon system provide both mass-differenced probes? Can we use the odd-cycle criterion to construct minimal native ruler calibrators and quantify the finite-shot statistical cost?

