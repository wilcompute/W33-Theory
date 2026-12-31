# Endpoint-coupled native gravity: exact stable linear kinetic completion

## Scope and result

This is a constructive extension of the previous Freudenthal Regge spatial Hessian and its cell-onsite kinetic no-go (master 04c370a, dynamical_comparison_20261230/gravity.py). The previous seven squared-length directions are the nonzero binary e in lexicographic order; g=I−J/4 and √det(g)=1/2. The new construction requires only coupling momenta on edges with a COMMON VERTEX. It is a finite-range, continuous-time quadratic Hamiltonian, with exact linear constraint preservation and strictly positive physical Hamiltonian at every nonzero momentum. The normalized acoustic dispersion is that of two gravitational polarizations on the SAME metric as the existing native electromagnetic comparator. One extra nonmetric optical mode remains. No nonlinear hypersurface-deformation law, quantum record generator, gravitational coupling, energy-condition theorem, or physical TOE is derived.

## Exact Laurent construction

Write z=(exp(ik1),exp(ik2),exp(ik3)), z^e=product(z_j^e_j). The previous verifier supplies the 7×7 spatial curvature Hessian H(k), vertex displacement matrix G_i=2 e_i^T g (z^e_i−1), scalar vector c_i=l_i²(1+z^e_i) and r=Hc. Here l_i²=e_i^T g e_i. The constraints are G†p=0 and r†q=0, with gauge identifications p→p+λr and q→q+Gξ. The last pass established HG=0, G rank 3 for k≠0 and c†r>0. A Hermitian kinetic matrix M must satisfy Mr∈im(G) so that r†M p=0 whenever G†p=0.

For S=diag(1+z^(−e_i)) and D=diag(1−z^(−e_i)), use M=S† A S+D† B D with real symmetric A,B. Each entry couples only the four offsets 0,e_i,−e_j,e_i−e_j, corresponding to two edges sharing an endpoint, and is invariant under reversing the vertex positions around the edge midpoints. This ansatz gives 56 independent real coefficients (two for each unordered pair). Let v=Mr. For each multi-edge e, require

 v_e ∏_a(z_a−1) − (z^e−1) Σ_a e_a v_axis(a) ∏_(b≠a)(z_b−1)=0.

Collect every Laurent coefficient exactly. For generic z this is equivalent to v belonging to im G because g is invertible; continuity and constant rank of G for k≠0 extend the result to axes with some z_a=1. The resulting rational 262-by-56 system has rank 37, nullity 19. The M(0) image has exactly rank 1. A broader midpoint-coordinate radius-one stencil has 844 equations, 245 coefficients, nullity 59 and M(0) image rank 2. Thus an endpoint-shared star already resolves the earlier cell-onsite obstruction, and is sufficiently local.

Choose one solution with nonzero M(0) and minimize Euclidean coefficient norm over the affine fiber preserving that M(0); normalize by 7/12 as derived below. The result is fully rational with explicit A,B and all coefficients in kinetic.json. It obeys the exact Laurent equations and M=S†AS+D†BD verified symbolically.

## Global positivity, no positive-spectrum sampling assumption

The scalar constraint is first class, since G†r=0. Choose the gauge representative p→p+λr such that c†p=0; this is possible and unique on each scalar gauge orbit as c†r>0 at every nonzero k. In that representative, (l²)^T S p=0, while displacement constraint gives E^T D p=0, where E has seven rows e_i. Exact Sylvester minors in rational nullspace bases are

- A restricted to (l²)^⊥: 1, 32/27, 7/9, 29/36, 5/6, 4/9;
- B restricted to ker E^T: 4/3, 5/3, 2, 4/3.

All are positive. Since S and D have no simultaneous kernel, p† M p>0 for every nonzero such representative. The restricted energy is gauge invariant: Mr∈im G, G†p=G†r=0. Thus exact positivity holds on the physical momentum quotient for ALL k≠0; no interval or sampling assumption. This complements the previous exact positive constrained spatial potential −H.

## Exact continuum kinetic normalization and propagation

At k=0 let L lift the six symmetric metric coefficients h to e^T h e. The nonmetric vector u=(1,1,−1,1,−1,−1,1) is orthogonal to L, with H(0)=−2uu^T. Use canonical coordinates x=(h,η) with q=[L,u]x, p_x=[L,u]^T p. The kinetic block is therefore [L,u]^{-1} M(0) [L,u]^{-T}. Eliminate the stiff optical velocity (p_η determined by zero η̇), giving the metric Schur complement. Exact rational calculation yields, before normalization, 12/7 times 4 B_g^{-1}, with

 (B_g)_ij=Tr(g^{-1}h_i g^{-1}h_j)−Tr(g^{-1}h_i)Tr(g^{-1}h_j),

where h_i are the normal symmetric-matrix coordinate basis. Since √det(g)=1/2, the matrix 4 B_g^{-1} is precisely the continuum unit-cone ADM inverse kinetic matrix for the already fixed Regge potential convention. Scale all M by 7/12; no separate direction or polarization fitting. In transverse-traceless coordinates, the previous Hessian has curvature quadratic coefficient −(√det(g)/2) k^T g^{-1}k times the metric bilinear. The kinetic coefficient is its reciprocal, after the optical Schur complement, so both acoustic ω²=k^T g^{-1}k+O(|k|^4). Inversion-even midpoint symbols make first corrections quadratic in the squared speed. The extra mode has exact limiting gap²=2u^T M(0)u=64/3. It is not eliminated across the whole Brillouin zone and is a regulator excitation, not a demonstrated physical particle.

All 1,727 nonzero momenta on independent 12³ mesh give positive constrained kinetic and potential matrices, minimum reduced kinetic eigenvalue 4/3 (at the corner), maximum constraint residual 1.72e−14. Four directions, four scales ε=.1,.05,.025,.0125: at ε=.0125 the two squared-speed ratios differ from unity by <2.2e−5. The optical squared gaps lie within .00019 of 64/3. The exact certificates, not these checks, establish all-momentum positivity and linear closure. Homogeneous k=0 modes are not subject to the same four constraints and the optical/metric count is for the punctured zone only.

## Limits and parallel work

A linear Regge comparator with spatially coupled continuous-time canonical evolution has been constructed, not derived from an autonomous information update. The 7/12 factor calibrates a time unit relative to the supplied spatial law; no microscopic clock or matter source uniquely fixes it. The homogeneous DeWitt tensor structure is forced up to one scale within this endpoint/inversion-symmetric ansatz; wider stencils permit other options. The physical Hamiltonian is positive on the constrained quotient, not the raw unconstrained configuration. The scalar constraint is linear; nonlinear lapse brackets, universal matter coupling, and physical gravitons remain unproved. In particular, the prior free-body/shared-light simulations in Pass13155 (master e9f6437) concern weak gravity and orbit dynamics; they neither supply this kinetic symbol nor establish nonlinear closure. The native full-edge lifts in d9f6bf8 explore other geometric constructions, not these canonical momentum constraints.

Related primary work: Dittrich and Höhn, *From covariant to canonical formulations of discrete gravity*, https://arxiv.org/abs/0912.1817; Höhn, *Canonical linearized Regge calculus: Counting lattice gravitons with Pachner moves*, https://arxiv.org/abs/1411.5672. The present calculation is specific to the seven-edge spatial Freudenthal symbols and the constrained quadratic Hamiltonian, not a novelty claim about canonical Regge calculus itself.

## Reproduction

Run OPENBLAS_NUM_THREADS=1 python kinetic.py, requiring NumPy and SymPy. It reassembles the original local curvature Hessian internally, constructs and solves both rational Laurent systems, calculates the exact Schur complement and Sylvester certificates, and tests the frozen reference mesh and acoustic dispersion. Compare output to kinetic.json. All assertions pass.
