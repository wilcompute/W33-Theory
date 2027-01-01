# Finite-resolution metric response and the curl-Poisson shift obstruction

## Scientific question

The preceding tetrahedral mass/spatial selection packet (887353993be6d7bcad09a08ab69a056d475b6325) established a local finite electric/magnetic lapse-lapse bracket and exact Gauss preservation with the curl Poisson matrix. Its continuum Poynting shift has a stress defect in the fixed-metric normal/tangent bracket; reciprocal variation of the spatial metric cancels that defect. Can the same strategy select a genuinely local finite-resolution canonical metric evolution with correct first-class closure?

This investigation separates three different targets: (i) local reciprocal dynamics, (ii) exact canonical compensation, and (iii) physically local spatial constraint algebra. The first two can be constructed in different models, but the natural exact construction does not satisfy the third. It is not a general no-go for discrete GR.

The latest parallel repo history was reviewed for relevant developments: the predecessor Life 0.212 (88735399, rendered fa00457e), exchange rank b1f9172b (including frames, links, routing and records), exchange hierarchy 1b20a72b, and the earlier canonical Gowdy/refoliation packet a36e9dc9. The results below directly extend the 88735399 curl-bracket and do not rederive the supplied continuum ADM equations or the prior matrix-normal counterexamples.

## 1. New exact algebra: local curl-Poisson shifts generate the entire GL(r)

Let D be the oriented face-edge curl incidence of a connected periodic d-dimensional cubical lattice, L>=3, V=L^d. Restrict to the active (coexact) electric space W=im D^T and magnetic space im D. Fourier rank is r=(d−1)(V−1). The degenerately symplectic Maxwell variables (E,B) obey

    {E,B}=D^T, {E,E}={B,B}=0.

With independently sampled edge/face lapse values, the local energy normals H_e=E_e²/2 and H_f=B_f²/2 generate the local shift

    {H_e,H_f}=D_fe E_e B_f.

On the electric active space its Hamiltonian vector field, apart from the nonzero coefficient D_fe, is the rank-one map

    A_fe=v_f e_e^T,       v_f=D^T e_f.

The magnetic action is its negative dual in canonical variables. The following elementary identity is exact:

    [A_fe,A_hg]=D_he A_fg − D_fg A_he.

For any nonincident face f and edge g, choose a shortest alternating path f,...,e,h,g in the face/edge incidence graph. By induction A_fe is available for its shorter endpoint; A_hg is elementary. Since D_fg=0 for the nonincident target and D_he exists on the path, the commutator yields A_fg. Hence ALL face-edge pairs generate rank-one maps. The v_f span W and the restricted coordinate functionals e_e^T span W*, so these maps span End(W). The electric/magnetic shift closure is exactly gl(r), acting as A and −A^T on canonical electric/dual magnetic variables. A positive lapse restriction alone does not evade the result: differences of positive profiles span the same linear lapse space. Arbitrary independent samples at distinct edge/face centers are realizable by smooth interpolation but are not uniformly smooth in lattice refinement.

On six finite incidence complexes, path certificates verify every face-edge pair and sample exact matrix commutators:

    d,L    r    gl(r) dim    SPD(r) orbit dim
    2,3     8         64             36
    2,5    24        576            300
    3,3    52       2704           1378
    3,4   126      15876           8001
    3,5   248      61504          30876
    3,6   430     184900          92665

The largest case has 2,592 elementary shifts, but 419,904 total rank-one face/edge maps; 417,312 are supplied by nonincident endpoint paths, not elementary overlap. Explicit endpoint distances grow with the lattice length.

Under the **natural metric congruence compensation**, the positive electric Hodge matrix G on W must transform as

    δ_A G=−A^T G−G A.

The GL(r) orbit through any positive G is the full positive-definite symmetric cone (Cholesky congruence), of dimension r(r+1)/2. For L=6 in 3D, this means 92,665 independent metric directions, vs 1,296 local independent six-component spatial tensors. Thus a local metric family with only six independent components per cell cannot be invariant under this full natural shift action. The dimension argument also excludes fixed-range finite-stencil Hodge families for sufficiently large L if their parameter count is O(V).

This is a theorem about the fixed-complex matter shift algebra and the natural congruence lift; matter-dependent geometric terms can change the bracket away from fixed metric. It does not exclude dynamical embeddings, field-dependent shift actions, alternate lapse restrictions, or noncanonical geometry.

## 2. A correlated scalar lapse does not generally repair the local metric problem

Independent edge/face sampling is stronger than the usual physical one-scalar lapse discretization. We therefore tested the smaller family: N is a single vertex value; edge values are endpoint averages and face values corner averages. Common denominators are omitted in algebra calculations because they do not change spans. On the active electric image, exact modular elimination of the generated shift algebra gives on 2D cubes:

    L=3, r=8:  initial 18, closure 63 (full sl(8))
    L=4, r=15: initial 32, closure dimension >=179 (sl(15) has 224).

The L=3 upper bound is exact: all original shifts have zero trace, as seen from trace of D^T P^T, a sum of antisymmetrized endpoint-corner weight products over incidences. For each plaquette f the four endpoint-average edge values sum to 4N_f, so each plaquette contribution is identically zero. The 63 modular independent directions saturate the characteristic-zero traceless upper bound. The L=4 rank is a lower bound over Q, not an upper bound.

More significantly, in the actual 3D 3x3x3 mesh, the stress variations −A^T G_0−G_0 A (where G_0 is the induced Euclidean Hodge inner product on W) from the original correlated lapse-lapse shifts already span ≥159 dimensions. Just four further nested shift brackets raise the lower bound to **163**. Both independent primes 1009 and 1013 give these counts. This exceeds **all 162** independent local metric tensor components in 27 cells.

Proof of the characteristic-zero bound: a column basis U of D^T is certified by nonzero modular minors; its coordinates are rational over Q and reduce to the same finite-field calculation. The actual physical metric on these coordinates is G_0=U^T U. Every computed stress vector is an exact rational matrix; modular independence certifies rational independence. Consequently no smooth 162-dimensional local metric family can contain their tangent span under natural congruence at G_0. This deliberately stops after the first decisive rank excess rather than claiming the entire correlated 3D Lie algebra has been enumerated.

## 3. A canonical *nonlocal* solution exists; what it costs

Use active canonical variables x,p, {x_i,p_j}=δ_ij. Supply a full SPD Hodge matrix G and canonical conjugate symmetric Π, with trace pairing. A precise canonical metric compensator for electric A and dual magnetic −A^T is

    D_A=p^T A x−Tr Π(A^T G+G A).

It induces

    δx=A x,  δp=−A^T p,
    δG=−A^T G−G A, δΠ=AΠ+ΠA^T.

The cotangent-lift action is an exact Lie representation (up to the normal generator/action sign convention); the supplied Hamiltonian

    H=[x^T G x + p^T G^-1 p]/2
      + Tr(ΠGΠG)/2 − [Tr(ΠG)]²/3

is invariant under it. The stress variation cancels exactly, not just to continuum accuracy. The code verifies the concrete canonical equations of motion and preservation of D_A on its zero shell, with 80 independent integer samples. This model uses an inverse-linked pair of Hodge tensors and is an isotropic *canonical* comparator: its flat spectrum is NOT the original cubic curl spectrum.

The exact weak constraint surface of this inverse-linked model is severe. Gauge-fix G=I using GL(r); then D_A=0 requires

    x p^T=2Π.

Since Π is symmetric, p||x. The remaining O(r) gauge action rotates x,p to a single axis. On x≠0 the reduced symplectic pair is radial, R=|x| and P=(p·x)/R. Hence exactly one surviving canonical pair independent of the number of cells. At the origin the reduction is singular. This supplies an explicit example of recovering metric covariance while accidentally gauging away almost all matter information.

### Preserving the real flat curl dispersion with two full Hodge tensors

A different supplied canonical model retains separate positive matrices G,K and symmetric conjugates Π,Ξ. It has

    H=[x^T Gx+p^T Kp]/2 + T(G,Π)+T(K,Ξ),

where T is the invariant kinetic combination above. G transforms by inverse congruence and K by direct congruence. The generator acquires +Tr Ξ(AK+KA^T). Both metric stress terms exactly cancel.

This model does reproduce the original finite cubic free spectrum: if D=U Σ V^T is the active singular value decomposition, set E=Vx and B=UΣp. Then at G=I,K=Σ², the curl Poisson equations become exactly the canonical x,p equations and the matter energy is unchanged. Actual L3 and L4 native curls agree to residual <1e−13.

The weak GL moment shell also exists beyond the inverse-linked collapse. Gauge-fix G=I and diagonalize K with residual O(r). For distinct K eigenvalues k_i, arbitrary x,p can obey the constraint by setting

    Ξ_ij=−(x_i p_j−p_i x_j)/[2(k_i−k_j)]  (i ≠ j),
    Π=(x p^T+2KΞ)/2.

The latter is symmetric; the diagonal entries Ξ_ii remain free. On this regular stratum the action is free up to a finite residual stabilizer, so after r² first-class constraints the remaining number of canonical pairs is r+2[r(r+1)/2]−r²=2r. The two_hodge.py verifier checks actual moment shell and dynamical preservation to 4.4e−12. These pairs are collective spectrum/relative-mode coordinates: the model has intrinsic O(V²) Hodge storage and full GL active-space gauge transformations. This is not a local physical spatial metric or a finite GR normal-normal closure. It provides a concrete benchmark for a nonlocal exact compensation, not an assertion that the photon spectrum remains invariant under its interacting constraints.

## 4. Actual local reciprocal metric-matter evolution is possible, without exact refoliation

For contrast construct one explicit local Hamiltonian using three diagonal log-metric components per cell, q=(q1,q2,q3), g=diag(exp(2q_i)), and local canonical pi. Its positive matter density is

    H_E=1/2 sum_cells,i exp(2q_i−Σq) E_i²,
    H_B=1/2 sum_cells,i exp(2q_i−Σq) Bdual_i².

The face-dual magnetic indexing uses its omitted axis. Metric kinetic energy is a supplied constant quadratic form T(pi)=1/2(sum pi_i²−(sum pi_i)²/2), with the DeWitt-signature trace direction, and potential V=κ/2 sum_neighbors |q_x−q_y|². These are illustrative choices rather than the Einstein curvature Hamiltonian.

All four sub-Hamiltonians have exact local finite-time flows: T translates q, V kicks pi from nearest-neighbor gradients, E fixes E and q while shifting B by −t D W_E E and kicking pi by the exact metric energy derivative, and B supplies the dual flow. A palindromic composition is an exact Poisson integrator of second order. Each substep preserves both divergence constraints identically because d2 D=D d0=0. In particular, the geometry now responds to the same field energy that governs matter propagation, not a prescribed strain history.

At 27 and 125 cells, duration .5 and four halved timesteps, the largest Gauss residual was 2.53e−15. At 125 cells the maximum nontrivial log-metric change was .15404; maximum relative total energy error decreased 6.50e−5, 1.63e−5, 4.09e−6, 1.02e−6 as the timestep halved. In exact continuous-time dynamics energy is conserved by the time-independent Hamiltonian; fixed-step split energy is not claimed exact.

But local autonomous evolution is not refoliation invariance. For this model the exact nested bracket {H_1,{H_N,H_M}} is generically nonzero at flat q=0, pi=0, for anchored scalar cell lapses N,M. At this point dH_1/dpi=0. Further the local matter–metric kinetic cross term in the inner bracket cancels because both terms have the same cell lapse; the nearest-neighbor potential gradient vanishes at q=0. Thus its pi derivative vanishes there. The actual nested bracket is the exact integer field-only expression z^T J W z, z=(E,B),

    W=diag(N) J diag(M)−diag(M) J diag(N).

All 20 positive-lapse controls with exactly divergence-free integer E,B gave nonzero values; maximum magnitude 611 in the supplied unit convention. A continuum HDA with the usual metric shift and H[1] would give zero here (the metric-dependent shift's extra variation also vanishes at pi=0). This disproves that strong identity for this local comparator. These are not weak constraints tested on a full gravitational H=0 shell.

More generally, if all supplied metric normals are time-even in geometric momenta, their metric Poisson contribution to the lapse-lapse bracket vanishes when those momenta are zero, so they cannot remove the instantaneous matter bracket there. Subsequent metric-dependent actions can still alter nested closure; we have not ruled them out.

## Interpretation and new route

The decisive distinction is between exact covariance of the matter energy and exact local spatial refoliation symmetry. The curl bracket rather than canonical amplitude bracket is valuable for Gauss preservation, but its independently smeared matter shifts still generate excessive algebra. Canonical compensators can absorb stress, yet they may overgauge the physical system or demand nonlocal geometry. The most promising repair to investigate next is a moving-cell embedding or constrained variational transport law in which lapse profiles and incidence itself transform together, rather than promoting every finite matter shift to a gauge generator on a fixed complex. Such a model must explicitly preserve local physical propagating modes. Other serious alternatives include nonholonomic finite-shift laws and perfect/refined discrete gravitational actions.

## Primary references

- Barham, Sonnendrücker, Morrison et al., split exterior Maxwell Hamiltonian discretizations, metric-free Poisson bracket and exact Gauss constraints: https://arxiv.org/abs/2108.07385
- Bonzom and Dittrich, exact discrete deformation algebra in restricted gravity sectors: https://arxiv.org/abs/1304.5983
- Bahr and Dittrich, broken gauge symmetries and pseudo-constraints in curved Regge calculus: https://doi.org/10.1088/0264-9381/26/22/225011
- Pavlov et al., variational finite-dimensional fluid transport with nonholonomic constraints: https://arxiv.org/abs/0912.3989
- Gawlik and Gay-Balmaz, finite element discrete diffeomorphism group/subspace constraints: https://arxiv.org/abs/1910.05648

The established geometric/canonical mechanics and discrete exterior calculus are inputs; the new contribution is the explicit native curl Lie-envelope theorem, correlated-lapse exact rank obstruction, and the contrasting local and full-Hodge dynamical certificates.

## Replay

Python 3, NumPy and SciPy. Run from this directory:

    python verify.py

It invokes all four verification scripts and rewrites the adjacent frozen JSON files. No physical hardware, interacting quantum gravity or observed gravitational constants are claimed.
