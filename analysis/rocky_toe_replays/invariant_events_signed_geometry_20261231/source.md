# Covariant spacetime triangles: exact canonical gluing, a positive-quadrature causal stability obstruction, and a stable signed-rule comparator

The preceding pass proved that conventional bounded local energy-density improvements cannot symmetrize a class of equal-time relativistic material pressure chains. It constructed a contrasting Lorentz-invariant spacetime-triangle action at the level of cell variation. Here we take the simplest fixed-metric scalar specialization seriously as an actual discrete evolution: glue the cells, derive its canonical one-step map and exact quadratic invariant, and establish when Lorentz-cell covariance, positive mass quadrature, null-sliced locality and stable propagation can coexist. We uncover a new incompatibility and a restricted constructive signed-quadrature escape. Full variable metric/material spacetime constraints remain open.

Established context: [Marsden, Patrick, Shkoller, Multisymplectic Geometry, Variational Integrators, and Nonlinear PDEs](https://arxiv.org/abs/math/9807080) derives discrete variational symplectic/Noether structure; [Stern and Grinspun](https://arxiv.org/abs/0808.2239) discusses variational integrator stability including Störmer–Verlet; [Comech et al.](https://arxiv.org/abs/1008.3032) treats stable conservative implicit nonlinear Klein–Gordon finite differences. Traditional discrete wave schemes have their own stability and locality tradeoffs; the project-specific result below is a sharp barycentric quadrature moment obstruction within the actual proposed affine-triangle action, not a general no-go for all causal lattice Klein–Gordon models. Repo search for spacetime+quadrature+Nyquist+triangle recovered unrelated older theorem terms, not this gluing construction.

## 1. From covariant triangle cells to a canonical map

Use flat 1+1 Minkowski metric eta=diag(−1,+1), fixed rectangle spacetime mesh with temporal separation h and spatial separation a, period L in space, each rectangle divided along the same diagonal from (t,x) to (t+h,x+a). The scalar is affine per triangle, with shared nodal values. On an oriented triangle with absolute coordinate area A and barycentric functions N_i, the action is

    S_T=−A/2 [eta^{mu,nu} phi_mu phi_nu + m² E_Q(phi²)],

where E_Q is a barycentric quadrature that integrates constants and affine functions, i.e. E_Q λ_i=1/3, and phi=Σ λ_i q_i. In particular its quadratic moment matrix C_ij=E_Q(λ_i λ_j) has each row sum 1/3. Write c_s,c_t,c_d for off-diagonal moments associated with the spatial edge, temporal edge and diagonal edge, respectively. The two triangle orientations use corresponding moments on these edge types. Each S_T is exactly invariant when the vertices undergo the same Lorentz transformation and translation with their nodal values fixed, because the area, gradients and barycentric quadrature are invariant in the relevant tensor sense. The mesh itself is supplied; its discrete evolution is not invariant under arbitrary changes of slicing/topology.

The mass-lumped part and edge corrections separate exactly:

    E_Q(phi²) = Σ q_i²/3 − Σ_(i<j) c_ij (q_i−q_j)².

The ordinary four-node rectangle kinetic is the sum of the two affine gradients. With c_d=0 the glued action over one slab from spatial field q to q' is exactly

    L_d(q,q') =
       (M/(2h)) ||q'−q||² −(h/4)(q^T K q+q'^T K q'),

    M=a(1+m² h² c_t),
    K=a m² I + (1−m² a² c_s) L_cycle/a,

where L_cycle=2I−T−T^(-1), T the spatial shift. The matrix M here is a scalar nodal mass factor; the separate geometry material of earlier passes is set aside. We directly assemble the Hessian of every original triangle and verify this slab identity, rather than insert it as a desired update.

The discrete Legendre boundary momenta are p=−partial_q L_d, p'=partial_q' L_d. Variations of an internal shared slice give equality of incoming and outgoing p, so exact gluing yields the canonical map

    p_half=p−h Kq/2,
    q'=q+(h/M)p_half,
    p'=p_half−h Kq'/2.

It is the known Störmer–Verlet mechanism, obtained here from the actual spacetime triangle action. It is symplectic for any K. Its exact preserved quadratic form is

    H_inv = p^T p/(2M)
            +q^T[K−h² K²/(4M)]q/2.

This follows by multiplying the 2×2 canonical mode map (or the full block matrix); it is a local quadratic invariant, with spatial range two through K². Strict positive definiteness requires every mode with frequency squared ω²=K(k)/M to satisfy 0< h² ω² <4. At a zero-frequency global mode the quadratic invariant is degenerate. At the upper endpoint the invariant is semidefinite and the map generally has a Jordan block; strict oscillator stability is not guaranteed by equality.

The exact quasiphase is

    cos(theta(k))=1−h² ω²(k)/2,

    ω²(k) = [m²+4(1−m²a²c_s) sin²(ka/2)/a²]/[1+m²h²c_t].

Thus positive-energy canonical evolution exists on an appropriate time mesh. However the explicit position recurrence is nearest-neighbor in each time step, so its numerical domain of dependence extends one spatial lattice step a per temporal h. If one demands that this stencil be inside the physical Minkowski null cone (not merely bounded by a lattice Lieb–Robinson cone), then h>=a for nonzero nearest-neighbor coupling. Ordinary massive mass-lumped triangles instead require h<a for stability. We investigate the exact h=a null slicing rather than mistaking CFL stability for physical causality.

## 2. A positivity/causal stability obstruction on null-aligned rectangles

At h=a, define mu=ma>0. For diagonal-free quadrature c_d=0 on an even periodic ring (or the full momentum torus), evaluate the mode ka=pi. Positivity/stability of this mode demands

    mu²+4(1−mu² c_s) <= 4(1+mu² c_t),
    equivalently c_s+c_t >=1/4.

Now any **positive** normalized barycentric mass quadrature exact on affine functions has E λ_B=1/3 at the right-angle vertex B shared by spatial and temporal edges. Exactly

    c_s+c_t = E[λ_B(1−λ_B)] <=2/9,

by concavity (or nonnegative variance). This is strictly below 1/4! Hence no such mass quadrature can make the null-CFL massive diagonal-free affine triangle action stable. For m>0 and the positive denominator case,

    cos(theta_pi) <=−1−mu²/[18(1+mu² c_t)] < −1.

The mode grows by a real alternating multiplier of magnitude exp(arcosh(−cos(theta_pi))) >1 each tick. The optimal achievable sum 2/9 is realized by sampling the two incident edges at λ_B=1/3, with the other nonzero barycentric coordinate 2/3 and equal weights. It still fails. For that optimal diagonal-free rule and mu=.1 the growing multiplier is 1.033874 per tick; at mu=1 it reaches 1.370156. This is a rigorous moment bound, not a guess from one quadrature. 606 quadrature/mass controls verify the inequality, including exact optimal moment saturation.

### Allowing diagonal mass quadrature does not even repair this instability at small mu

When c_d>0, the same exact triangle assembly has cross-slice Hessian

    B_d = −(a/h + m² a h c_t) I − m² a h c_d T.

This is the mixed derivative ∂_q ∂_q' L_d, up to spatial orientation of T. In the canonical boundary relation p=−A_d q−B_d q', obtaining q' from arbitrary local canonical data requires B_d inverse. For positive m and c_d>0 this is not a finite Laurent polynomial on the infinite translation lattice: the only invertible Laurent polynomials with Laurent-polynomial inverse are monomials. On a finite ring L, with b0= a/h+m² a h c_t and b1=m² a h c_d, its inverse has the explicit directed geometric kernel

    (b0 I+b1 T)^(-1)
       = [Σ_(j=0)^(L−1)(−b1/b0)^j T^j] / [b0(1−(−b1/b0)^L)],

when the denominator is nonzero. For the fine-scale positive mass regimes tested b1/b0<1. All distances have nonzero tails, however small. This is a locality failure for the actual canonical transfer, not merely an abstract inverse in a field equation that could cancel on selected configurations.

More strongly at null h=a and ka=pi the diagonal moment cannot repair stability even if one accepts the nonlocal inverse. The same-slice Hessian eigenvalue A and negative cross-slice eigenvalue −B are

    A=-1+mu²(c_t+c_d+2c_s−1/2),
    −B=1+mu²(c_t−c_d).

For positive quadrature c_d=Eλ_A λ_C <=1/6 (use λ_A λ_C <=(λ_A+λ_C)²/4 <=(λ_A+λ_C)/4). Hence −B>0 for mu²<6. At the Nyquist momentum the recurrence has cos(theta_pi)=A/(−B), and therefore

    cos(theta_pi) <=−1−mu²/[18(1+mu²(c_t−c_d))] <−1

using the same c_s+c_t<=2/9 inequality; c_d cancels in the required threshold. This extends the instability obstruction to all positive affine-exact quadrature rules, including interior nodes, for sufficiently fine null slicing and nonzero fixed m. Odd finite rings without Nyquist can hide it until the ring gets sufficiently large. The conclusion is scoped to the uniform rectangle triangulation, affine scalar and indicated symmetric/repeated quadrature moments; it is not an impossibility result for arbitrary causal mesh geometry, enrichment of basis, staggered extra variables, space-time lattice action terms or other integrators.

The verifier checks 408 full-triangle quadrature controls (including centroid and exact quadratic quadrature) by direct slab Hessian assembly at Nyquist and 18 nonlocal kernel tests. The exact inverse in the latter is compared with the actual assembled canonical mixed derivative, not a guessed cross stencil.

## 3. Signed barycentric rule: an explicit stable causal field comparator

One way around the positive quadrature bound while preserving global cell Lorentz covariance is to give up positivity of the **mass quadrature**, keeping the total preserved Hamiltonian positive. On the null rectangle, the unique spacelike edge of each triangle is selected by its invariant interval sign (the diagonal is null and the temporal edge timelike). Replace its mass lump by the signed rule obtained by moving weight two onto the midpoint and subtracting weight one from each of the spacelike edge's two vertices:

    weights = [−2/3,−2/3,1/3] at vertices (spacelike-edge endpoints first),
              +2 at spacelike midpoint.

The weights sum to one and integrate affine functions exactly, but are not a positive measure: a squared affine field can have negative quadrature. This yields c_s=1/2, c_t=c_d=0. At h=a, 0<mu²<2, the actual canonical slab has M=a, K positive, and

    cos(theta(k))=(1−mu²/2) cos(ka).

Both oscillator conditions 0<h²ω²<4 are strict for all momenta. Thus the exact invariant H_inv remains positive, despite the signed mass approximation. The actual field recurrence is

    q_(n+1,j)+q_(n−1,j)
       =(1−mu²/2)[q_(n,j+1)+q_(n,j−1)].

It propagates field histories strictly within one space step per null temporal step. At fixed physical k,m and a→0 the frequency tends to sqrt(k²+m²) because cos(theta)=1−(m²+k²)a²/2+O(a^4). Its group velocity is bounded by one since |C sin(ka)|/sqrt(1−C² cos²(ka))<=1 for C=1−mu²/2 in (0,1). At each nonzero mass finer null step, both zone-center and zone-edge quasiphases avoid 0 and pi, and there is a positive oscillator invariant. This is a supplied modified free discrete action, not a derivation of a unique continuum particle or interacting massive spectrum.

The field's equal-time canonical Poisson bracket gives an additional precise causal test: {q_(n,j),q_(0,i)} is minus the q_n derivative with respect to p_(0,i), and the local recurrence plus local first q/p coupling gives exact zero for spacelike-separated points. By symplectic evolution, the same holds for any two field-history times. The nine tested signed-rule evolutions have zero spacelike field-bracket residual. The centered canonical momentum variable itself is not strictly a field point in this sense: its q→p block contains a separation-two term in one time step from the second kick and the K² invariant. Thus **strict field-history and field–field causal support** is established, not one-cell causal support for every equal-time canonical coordinate block. This distinction matters in any quantum local-algebra interpretation.

Because the selected edge's spacelike character and barycentric midpoint weights are unchanged under common boosts of the triangle, the signed action retains the global finite Lorentz-cell identity. The verifier checks 120 finite boosts of actual triangle Hessians, with maximum assembly residual 1.70e−14. A mesh transformation is different from a physical Lorentz symmetry acting within one fixed equal-time evolution Hilbert space, and no full refoliation/gauge constraint algebra follows. Nor does a positive quadratic invariant for this free field establish stability of a nonlinear signed potential or material density action. 

## 4. Relation to reciprocal material and gravity

The preceding spacetime-cell force construction supplies symmetric covariant stress variation for material+scalar on each affine triangle. The controlled fixed-spacetime calculation here shows that exact covariant cell variation alone does not ensure **simultaneously** positive quadrature, canonical locality, stable null evolution and positivity of energy after chosen gluing. One must test the gluing, not only the cell symmetry.

For the simple scalar specialization, positive mass quadrature and null stable slicing are mathematically incompatible in this rectangle family; diagonal quadrature also destroys strict canonical locality. The signed comparator is a concrete stable, action-derived null **field** evolution with a positive conserved invariant and global cell covariance, at the price of a nonpositive individual quadrature and a model choice. A complete interacting material/metric solution would need a causal variational discretization with appropriate degrees of freedom, retain exact constraints when embedding vertices move, control positivity beyond the free quadratic model, and derive its metric dynamics from the primitive exchange. Neither the signed mass choice nor the spacetime metric is selected by the information system here.

## 5. Replay

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python source.py. Results include:
* 36 actual triangle Hessian/slab assembly and canonical gluing controls (assembly ≤4.45e−16, symplectic residual ≤3.31e−15, invariant matrix ≤4.89e−14, glued stationarity ≤7.11e−15).
* 17 strictly positive invariant controls, 100 canonical steps each, maximum relative invariant error 7.27e−15.
* 606 positive diagonal-free quadrature/mass tests, 408 full positive mass quadrature Nyquist no-go controls.
* 18 geometric nonlocal-inverse kernel controls.
* 9 signed-rule causal field evolutions and spacelike field-bracket tests, 120 finite Lorentz boost comparisons.

These are exact-form checks of the analytic bounds and direct assembled model, not an interacting quantum field, actual gravitational evolution, or full repo CI. The main new result is the sharp positive-quadrature null-stability obstruction, together with a restricted constructive stable gluing comparator that illustrates precisely which assumptions must be changed.
