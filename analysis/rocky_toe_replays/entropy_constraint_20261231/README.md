# Does the exchange entropy gravitate?

Run **python verify.py** with Python, NumPy, SciPy and SymPy from this folder. The seven modules import the [preceding clock and lattice](../record_gluing_20261231/README.md) and [exchange mesh](../exchange_volume_20261231/README.md). [Machine-readable output](results.json). Baseline 0a8874932, parallel [b77f44129](../toroidal_records_and_exchange_20261231/README.md).

**Answer within the model.** The count fixes a concave function of the signed equilateral deficit. A direct nonlinear spatial-curvature potential fails a smooth on-shell refoliation test. If the usual spatial generator, a local scalar bracket coefficient and a restricted metric phase space are supplied, compatibility forces a function of the entire vacuum Einstein constraint. Its regular flat branch has the GR vacuum orbits. There is no derivation here of physical spacetime, a preferred measure, Newton's constant, or a full theory of gravity from the exchange alone.

## 1. Count at fixed spatial cell number

An excursion returning to the one-blocked-slot sector has six possible short histories and four long histories. Each includes two A insertions. A short history costs six ticks and ten extra tetrahedra, a long one eight ticks and twelve extra tetrahedra. For m excursions with b long and r=b/m, the multiplicity is exactly choose(m,b) 6^(m-b) 4^b. Paths retain their labels. This is not a count of inequivalent geometries.

Use natural logarithms, T added tetrahedra, N ticks, c=3-6 acos(1/3)/pi. Ignoring the fixed initialization, define

    d = change(D)/T = c - (6+2r)/(10+2r)
    H = r log(4/r)+(1-r) log(6/(1-r))
    s(d) = H/(10+2r)
    s' = [2H+(10+2r) log(3r/(2(1-r)))]/8
    s'' = -(10+2r)^3/[64r(1-r)].

D is the total angular deficit in units of pi for equilateral tetrahedra. [entropy.py](entropy.py) differentiates symbolically and checks fixed-T multiplicities.

| Ensemble or condition | r | d | s nats per tetrahedron |
|---|---:|---:|---:|
| Fixed ticks, maximum information | 0.250000 | 0.029993 | 0.214546 |
| Fixed T, maximum information | 0.302411 | 0.026228 | 0.215188 |
| Vanishing mean deficit growth | 0.698666 | 0 | 0.186049 |

At T=120000 the exact-weight distribution evaluated by log factorials gives mean d=0.026227829 and T Var(d)=0.011320481. The limiting susceptibility -1/s'' at the volume maximum is 0.011320540. Here T is the number of added cells, not the number of independent samples.

At zero drift s'=2.305849083, s''=-109.8783623. This yields a term linear in integrated scalar curvature **if** one takes equilateral cells of side a, uses the Regge convention integral R dV = 2 pi a D and makes the local-equilibrium identification d = a² R/(12 sqrt(2) pi). This is exact for the average of an equilateral closed mesh up to seed subtraction. Its use on individual smooth patches is a new hypothesis. A single global count only fixes the average and supplies no local curvature gradients. The parallel [flat metric construction](../toroidal_records_and_exchange_20261231/gravity.md) gives arbitrary growth without intrinsic curvature. The parallel [signed rank-one updates](../toroidal_records_and_exchange_20261231/toroid.md) count additional local stress directions even at zero deficit. Those facts preclude identifying the clock with a physical curvature measurement without a metric law.

### A normalization trap

A dimensionless cost mu per tick changes s to s - mu(c-d), shifting s' by mu. At mu=log(2)/2 this potential is nonpositive by the prefix-code relative entropy inequality and touches zero quadratically at r=1/4. There is no linear Einstein term at that preferred saddle. Flatness requires a distinct selection principle. With no fugacity, the function s is positive everywhere. Subtracting s(0) is a choice of volume counterterm. Reading one spatial entropy layer as action every proper interval tau in units with hbar=1 would give G_eff=a tau/(8 s'(0)) by coefficient matching. Both scales and the conversion of entropy to action are supplied. No numerical G follows.

Normalize f(x)=[s(x)-s(0)]/s'(0). Its zeros are 0 and 0.04778518663. At the latter f'=-1.826056735. They are separated by f'=0 at x=0.0262275791. Both zeros are inside the combinatorial domain. The second need not lie within a reliable weak-curvature expansion.

An alternative *four-dimensional metric* ansatz f(b R4)/b with b=a²/(12 sqrt(2) pi) has expansion R4 - 0.446895 a² R4² + ... . Its linear trace equation around flat space gives m²=1/(3 b f''(0))=-0.372944/a². The negative mass squared flags a tachyon in that ansatz, near the cutoff. This does not describe the spatial Hamiltonian considered next.

## 2. A smooth failure and a conditional uniqueness theorem

Use dimensionless canonical units and a closed spatial manifold. Let p=pi/sqrt(g) be the symmetric momentum tensor, Q=p_ij p^ij - (tr p)^2/2, R the spatial scalar curvature in the same units, and H[N]=integral N sqrt(g) h(g,p,R). Take the standard spatial momentum generator. No derivatives of momentum, extra fields or other curvature tensors enter the vacuum ansatz. Use the symmetric tensor derivative T_ij=partial h/partial p^ij, U^ij=T^ij-g^ij tr(T), B=h_R.

Only the Hessian-of-lapse terms in the variation of R survive antisymmetrization. Before integration by parts these are

    sqrt(g) U^ij [M nabla_i nabla_j(N B) - N nabla_i nabla_j(M B)].

One integration gives the coefficient of sqrt(g)(N partial_j M-M partial_j N)

    B nabla_i U^ij - U^ij partial_i B = B² nabla_i(U^ij/B).

### Counterexample to h=Q-f(R)

Here the coefficient is -2f' div p + 2 p grad f'. It can remain nonzero even when both constraints vanish. On a periodic x circle of length 2 pi and transverse coordinate area one set

    g=diag(1,exp(2u),exp(2u)), u=0.002 cos x,
    R=4u-6(0.002²-u²), p^i_j=diag(a,b,b),
    y=a², y_u=-3y-2f(R(u)), y(-0.002)=0.04,
    b=a/4 - f(R)/(2a).

The integrating factor exp(3u) gives a smooth positive y (the change in the weighted integral is under 0.001 on this interval). Then Q=f(R) and a'+2u'(a-b)=0 identically. Choose lapse functions 1 and L=f'(R) evaluated at this fixture and held fixed in the bracket. The result is exactly

    integral 2 exp(2u) a (L')² dx > 0.

This is an on-shell obstruction, not a finite-spacing residual. [closure.py](closure.py) directly evaluates the Hessian variation and the integrated formula on 128, 256 and 512 sites. The bracket stays 0.20535819905, with starting Hamiltonian error below 1e-14 and momentum error below 1e-9.

### What fixes it?

Require the bracket to equal the standard spatial generator with scalar structure factor beta(g,p,R) for arbitrary jets off shell, with no extra normal-generator terms. Work locally where B is nonzero. Then P=U/B must satisfy

    nabla_i P^ij = -2 beta/B² nabla_i p^ij.

Independent derivatives of R force P_R=0. In normal coordinates choose the first derivative of the symmetric tensor p in one direction at a time. The six by six derivative of P in the symmetric entries is a scalar multiple of identity. Equality of mixed partials forces this multiple to be independent of p. Tensor covariance leaves only a constant metric offset, excluded by momentum reversal symmetry. Calibrate the positive kinetic coefficient by the time unit. Therefore P=-2p. Inverting the trace map in three dimensions gives h_p=-h_R dQ/dp. Integration along constant R-Q gives h=F(R-Q). Matching the static potential fixes

    h = -f(R-Q),     beta = f'(R-Q)².

The derivative argument is analytic. The script also checks the mixed-partial rank, the on-shell completed bracket on Q=R and the off-shell bracket against beta times the momentum constraint. The on-shell bracket is below 2e-15 in the reference run. The off-shell comparison is nonzero and agrees to better than 1e-12. The two test metrics agree, but the momenta are solved separately for their respective Hamiltonians.

On any connected regular branch R-Q=x0, Hamiltonian vector fields on shell differ from those of Q-R+x0 only by the constant f'(x0). Thus the flat branch is GR in canonical units, and the other has a cosmological term 2 Lambda=x0 and reversed lapse orientation. Neither proves a physical de Sitter vacuum. At the critical point B=0 the division argument fails. The displayed function continues smoothly but general uniqueness through that point would need an extra regularity argument. If beta=1 is required off shell in the original lapse normalization, the nonlinear completion does not meet that stronger condition.

This extends the repository's [ultralocal kinetic test](../../../papers/life/sections/08zzzg_volume_mass.tex) to a nonlinear scalar-curvature argument. The method and family of modified constraints have precedents in [Cuttell and Sakellariadou](https://arxiv.org/abs/1812.07530), [Mukohyama and Noui](https://arxiv.org/abs/1905.02000) and [Carballo-Rubio et al.](https://arxiv.org/abs/1802.02537). We claim no new general gravity uniqueness theorem.

### Matter is still underdetermined

With X=pi_phi²/(2g), Y=|grad phi|²/2, a shared constraint h=U(Q-R+m(X,Y)) requires m_X m_Y=1 to match the scalar and gravitational spatial generators. Both X+Y and B0(sqrt((1+2X/B0)(1+2Y/B0))-1), B0>0, pass symbolically. An additive independent scalar outside the nonlinear function generally fails to share the structure coefficient. A common clock does not uniquely fix even the scalar matter dynamics.

## 3. The tensor filter from local compatibility

The earlier [82-coefficient solution](../record_gluing_20261231/lattice.py) is not a unique stencil. Instead take all 279 Freudenthal edges within four sites per axis, and the 256 columns of three vertex displacements and one local scale per vertex. In the seven-direction lattice convention G=I-J/4, [patch_stress.py](patch_stress.py) constructs the left kernel Z (orthonormal columns). It has dimension 33. A rank of at least 246 follows by modular elimination, and the ten conformal motions bound it above by 246 via the paraboloid lift. Here rank 246 refers to the displacement/scale matrix.

At zero momentum restrict those 33 tests to the seven translation classes. The restriction has rank one. Affine displacements annihilate all six metric combinations. The surviving vector is proportional to (-1)^(edge weight+1). Project onto the full kernel and choose minimum norm subject to these totals. This avoids picking arbitrary free variables. The earlier exact no-common-zero certificate applies to the family since it contains that earlier solution. It does not automatically apply to this single minimum-norm representative.

**A five-point resolution.** Put the edge stress into a symmetric matrix O with negative weights off diagonal and zero row sums. It annihilates homogeneous affine coordinates. Choose four anchors 0,e1,e2,e3. Each remaining site defines a dependence on these anchors, normalized to coefficient one at the origin (possible since the coordinate sum is at least two). Collect the sixty columns as T. Each is supported on at most five sites, and so is each difference, since the origin cancels. By eliminating the anchors, O=T P T^t for a symmetric P. Expand this as

    sum_i (sum_j P_ij) T_i T_i^t
      - sum_(i<j) P_ij (T_i-T_j)(T_i-T_j)^t.

This is a signed sum of elementary affine stresses on at most five points. The reconstruction error for the minimum-norm solution is below 1e-10. Some supports are degenerate. Auxiliary edges cancel only in the combined matrix. The bare Freudenthal graph has no K5 (cliques are chains in a unit cube). Thus this is an algebraic realization with virtual links, not a schedule of legal convex Pachner operations or a positive sum of independent energies. The purely binary Pauli labels are insufficient to determine real affine weights.

### Why the positive local cost is too soft for Einstein gravity

For a local test at wavevector k use edge midpoint phases, so equilibrium and scale read sum w_e e sin(k.e/2)=0 and sum w_e (e^t G e) cos(k.e/2)=0. Eliminate the redundant component by combining each row with a reference row whose overlap with the alternating vector at k=0 is nonzero. Explicitly replace w by (a.w_ref)w-(a.w)w_ref for alternating vector a. This is local near k=0 and cancels the seventh component identically. Its remaining six components are equivalent to a symmetric second moment M=sum w_e e e^t. At its first nonzero Taylor order n the equations require

    M_n(k) k=0,    trace(G M_n(k))=0.

[cotton.py](cotton.py) solves the homogeneous polynomial systems over the rationals. Dimensions at degrees 0,1,2,3 are **0,0,0,5**. [jets.py](jets.py) reconstructs the local kernel modulo 1000003 and computes all mixed midpoint derivatives through order three, including the product rule for the elimination above. The cubic rank is at least five over the rationals because the pivot minor survives reduction. Thus the local test space attains the entire allowed cubic space. This is the order of the linearized Cotton-York operator in three dimensions. The continuum identification is also seen by contracting linearized Cotton with the five constant traceless tensors. Its two TT polarizations at fixed nonzero k are interchanged up to factors by the curl. Rotational covariance and irreducibility then give a five-dimensional family of independent polynomial rows.

In the three tested directions, halving small k divides the two small singular values by approximately eight. The redundant singular value tends to 5.161. Squaring the tests gives sixth-order stiffness on the two soft components after allowing the stiff direction to relax. A conventional unit kinetic term would give frequency of order k³ here. No positive sum of these squared compatible local tests alone produces the desired k² TT stiffness. The independent entropy-linear scalar curvature term could supply the lower derivative order if its metric interpretation and normalization are justified. This calculation does not derive that interpretation. Related background: [Hu, Lin and Shi on conformal complexes](https://arxiv.org/abs/2311.16077) and [Horava on z=3 gravity](https://arxiv.org/abs/0901.3775). No claim of an ultraviolet completion.

## 4. Reproducing growth sites

[front.py](front.py) starts with one marked tetrahedron in the same 21-vertex Csaszar product. It uses the preceding eligibility rule, choosing the oldest eligible slot. For one parent, perform 25 insertions and their required flips. Search the resulting newborn cells in lexicographic order for two marked tetrahedra with disjoint eight-vertex stars, all vertices born during that parent update. Use the first such pair. This finite search succeeds for all eleven initial blocked subsets. Twenty-five is a sufficient run length, not a proven minimum or an emergent parameter.

A parent's subsequent active vertices lie in its initial eight plus its own newborn vertices. Every changed tetrahedron uses only those sites. Relative slot ages, colors up to permutation and which opposites are blocked determine each update. All newborn stars selected by the search are internal to that history, so the same finite check inducts for either daughter. Disjoint daughter updates can run independently. Full mesh tests check every face incidence, new edge color and star disjointness through seven generations. The result is 128 active sites, 3196 vertices, 16124 tetrahedra and 9648 signed ticks. The original seed is only patch-labeled, since its K7 prevents a global five-coloring.

There is a serious geometric limit. Each parent has a bag of at most 8+25 vertices, and each daughter overlaps its ancestry only inside that bag. The construction therefore still has bounded treewidth (at most 32 including the seed bag). It fixes single-site reproduction but not emergence of extended cubic connectivity. A successful successor needs interactions between lineages. Graph eccentricity from the original vertex is 19 in the last sample.

## 5. Conditional exchange time with an E6 register

[clock.py](clock.py) uses the ten roots produced in [the last replay](../record_gluing_20261231/lift.py). Among the E7 roots, select a common nonzero projection perpendicular to the E6 plane. This yields 27 weights distinguished by ten integral pairings. Each of the ten Weyl reflections permutes them. Two distinct reflections commute precisely when their K5 edges meet.

Start at a return state with slot 0 blocked. Relabel each subsequent return state locally to this convention, retaining the frame and path for inversion. The four long returns go via the empty blocked set and end at j. Assign them edge j4. The six short returns block a second slot i in {1,2,3} and remove either 0 or i. Assign them 0i or its opposite in the tetrahedron, respectively. This intertwines permutations of the three free slots. The assignments could be interchanged. Choosing a physical reflection gate at completion, and its frame convention, is an added interaction law. The combinatorics alone does not force it.

For cost c_a=6 or 8 use amplitudes sqrt(2^(-c_a/2)). Split coherently at a return, record a path label and a residual integer c_a-1, decrement the residual once per elementary tick and reflect at completion. This uses a coherent advance choice rather than deriving microscopic gates inside an excursion. The next marked state always satisfies

    N=sum of reserved costs - residual.

Layer maps V_N are isometries since different parent histories have disjoint children and the branch probabilities sum to one. For any finite cutoff L impose the static positive propagation constraint

    sum over N<L of || Psi_(N+1) - V_N Psi_N ||² = 0.

Given initial data the normalized solution is the equal-amplitude direct sum of the recursively determined conditional states divided by sqrt(L+1). Conditioning on the integer above needs no continuous external time parameter. It describes a directed history with memory, a starting boundary and a cutoff, not a thermodynamic arrow. The adjoints recover the prior layer on the prepared image. No independent ideal external time register is required, but the path and residual must remain readable.

At 20 ticks the conditional state has 2944 branches. Tracing the history gives register purity 0.114481. The full conditional state is pure. At completed returns the classical population channel has a simple stationary eigenvalue 1 and second eigenvalue 0.854809. These are population results, not a proof that all quantum coherences decay. Distinct disjoint fronts need their own registers or commuting actions. The model has not identified this clock with proper time or furnished a refoliation-independent map between local clocks.

## Further context

Earlier comparisons include [balanced stress](../../TOE_20261213_BALANCED_METRIC_INDUCED_CURVATURE.md), [the conformal Regge Hessian](../constrained_geometry_20261230/gravity.md), [kinetic constraints](../constraint_records_20261231/kinetic.md), [E6 reflections](../../2026-11-17_E6_reflection_proton_scan.md) and [clock obstruction](../lapse_consistency_20261231/README.md). Relevant independent literature includes [Jacobson on entanglement equilibrium](https://arxiv.org/abs/1505.04753), [Dittrich and Steinhaus on discrete measures](https://arxiv.org/abs/1110.6866) and [relational time](https://arxiv.org/abs/1705.04130). Counting paths here differs from vacuum entanglement entropy. No hardware, observation or full repo CI is implied.
