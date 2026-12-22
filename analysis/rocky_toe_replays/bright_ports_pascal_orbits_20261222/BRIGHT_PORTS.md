# One local address releases a dispersive channel without moving the rest of the magnetic flat band

Start from the actual centered-overlap magnetic adjacency A in the preceding packet [8d5aa97](https://github.com/wilcompute/W33-Theory/blob/8d5aa97d86cfed978af06d08be3f251142662435/analysis/rocky_toe_replays/phase_trapping_complementary_incidence_20261222/EXTRAS.md). It satisfies D³=D for D=A/[√q(q+1)] on N=(q+1)(q²+1) rays. Its spectral projections are P0=I−D² and P±=(D²±D)/2. All site diagonal weights are p0=q/(q+1) and p±=1/[2(q+1)]. For comparison with established flat-band/Fano decompositions see [Flach et al.](https://arxiv.org/abs/1311.5689) and [Bodyfelt et al.](https://arxiv.org/abs/1407.8345). This result uses the actual project's finite magnetic graph rather than a generic flat-band lattice.

## 1. Exact one-port architecture

Choose one physical vertex v per cell, and couple only those addresses between neighboring cells. Let M be any supplied Hermitian finite-range external lattice operator, and set H=D⊗I+|v><v|⊗M. This is local in the tensor-product cell graph if the matched address and external adjacency are supplied. The cyclic subspace span(P−v,P0v,P+v) is exactly three-dimensional. Its orthogonal complement is inert under external propagation. The central zero band retains q(q²+1)−1 immobile orthogonal states per cell per external internal component, and the ± optical bands each retain (q²−1)/2 immobile states.

For an eigenmode of M of eigenvalue f, the only moving part is diag(−1,0,+1)+f uu†, with u=(√p−,√p0,√p+) real. By the matrix determinant lemma its secular polynomial is
E³−E−f(E²−p0)=0.
For |f|<1/2, the central eigenvalue e(f) is isolated from optical branches within this three-dimensional block (min separation ≥1−2|f|). It is odd and strictly increasing near zero; expansion
e(f)=p0 f−p0²(1−p0)f³+O(f⁵).
Its port spectral weight is
z(f)=de/df=(e²−p0)/(3e²−1−2fe).
Thus a localized address has large overlap with the released motion, z(0)=p0→1, even as the *unperturbed* internal walk becomes more trapped. This is an exact mode-selective escape from the prior trapping theorem. It does not create the external graph or its coupling. Since the original flat modes sit at zero, the zero-energy degeneracy is not protected from arbitrary perturbations that mix them with the addressed channel.

The full graph for q=3,5,7 is reconstructed from actual complex stabilizer states; direct dense eigenspectra for 21 matrix instances agree with the three-coordinate compression to <2.4e−15; address residue residual <1.6e−15. At q=3 exactly 29 central states stay immobile; q=7 exactly 349.

## 2. Address a full clique and retain symmetry of its stabilizer

Take all q+1 Lagrangians through a common isotropic line as addresses. Their induced phase adjacency J has J²=qI by the same Gauss-sum cancellation used for A² on adjacent vertices. Then the restrictions of the spectral projectors to this clique are p0 I, [I±J/√q]/[2(q+1)]. The port-intersecting ranks are respectively q+1, (q+1)/2, (q+1)/2. For a clique-vector in the ± eigenspace of J, only its corresponding optical sign is present; its effective block is now two-dimensional:
diag(0,s)+f uu†, u=(√p0,√(1−p0)), s=±1.
There are q+1 moving central channels (half per sign) plus optical partners and no transport in the other zero modes. The central branches are e_s(f)=p0 f−s p0(1−p0)f²+O(f³); equal leading speeds but opposite quadratic splitting. Direct full-matrix spectra checked at q=3,5,7. The extra address channels are physical control inputs, not automatically the two photon polarizations.

## 3. Local transverse-wave pole with finite spectral residue

As a concrete supplied external M choose finite-range complexified Maxwell curl operator,
M(k)=t [[0,C†],[C,0]], C=[d×], d_j=exp(ik_j)−1.
The two curl identities C d=0 and C† d*=0 hold exactly. Restrict to electric and magnetic sectors perpendicular to d and d* respectively; H above respects these constraints. M has two polarizations at each signed eigenvalue ±t|d| (two longitudinal zero modes removed). Within the three-coordinate bright block, e(±t|d|) are two exactly degenerate transverse branches with pole velocity t q/(q+1) in units of lattice spacing per time, and local port pole weight tending to q/(q+1) at zero momentum. The dark zero bands remain stationary and have exactly zero overlap with the port observable. For t=.12, |f|≤.416<1/2. 2,048 momentum tests (q=3,7,31,127, 8³ each) and refinement through 1024 establish the block identity and continuum slopes. The q=3 speed is .09, q=127 .1190625, with IR residues .75 and .9921875, respectively.

This is a concrete quadratic first-order propagation model with two transverse modes coexisting with the large stationary register. It is not yet a positive-energy quantized compact gauge model, physically real Maxwell field including constraints and couplings on a dynamical geometry, or a native derivation of the external M. For an arbitrary lattice operator, including a supplied Wilson–Dirac operator, the same functional-calculus reduction holds even in a finite real-space domain-wall sample: each M eigenvector is tensored with the internal eigenvector for f, and a zero eigenvalue stays zero. The construction therefore cannot create chirality absent from M. This is a precise distinction between importing an external operator and deriving one.

## 4. Symmetry and address access are real costs

Let z_v=P0 v/√p0 for every port label v. The exact tight-frame identity
(1/N) Σ |z_v><z_v|=P0/[q(q²+1)]
means a uniformly random, unknown port accesses any normalized flat-band state with mean probability 1/[q(q²+1)]. At q=3 this is 1/30; q=7 it is 1/350, despite a chosen bright port's residue near one. More generally k addressed vertices can move at most k zero-space directions, because P0 restricted to the address span has rank at most k. If a diagonal port-only coupling must be invariant under the full transitive geometric symmetry, every address coefficient must be equal: averaging a fixed unit total coupling budget gives I/N and slows every band rather than isolating chosen information. This is not a theorem for arbitrary non-diagonal symmetry-invariant couplings. An explicit arbitrarily weak degenerate dark-bright mixing comparator splits two zero levels at ±ε; it need not be geometrically local and is used only to demonstrate reliance on the exact invariant subspace. No quantum code distance or robust hardware memory is implied.

## 5. q=3 is a surprising unique local vacuum-selection boundary

Can the adjacency of two active ports be selected by filled negative-energy matter rather than prescribed? Compare H_vac=D+f Q_S, Q_S two physical port projectors, with the two ports either adjacent or opposite. For any q the restricted projectors commute: with adjacent pair, P0 weights are p0 and P± weights w±s/[2√q(q+1)] for s=±1,w=1/[2(q+1)]. With opposite pair, P0 weights p0−s/[q(q+1)], P± weights w+s/[2q(q+1)]. Thus each case reduces to two exactly solvable 3x3 rank-one blocks, all other filled negative levels agreeing.
Second-order virtual energy can be calculated directly:
E2=−Tr(P−Q P0Q)−1/2 Tr(P−Q P+Q).
The adjacent-minus-opposite filled-negative-band energy coefficient is
(q−3)/(4 q²(q+1)²).
For q>3 the opposite pair is selected at weak hopping, but q=3 is exactly degenerate at second order. Exact symbolic recursion through order six gives for q=3:
E_adj−E_opp = −f³/144 + 1579 f⁴/110592 + O(f⁵).
Thus signed positive f favors adjacency at third order, while a symmetric f↔−f band average cancels the cubic and selects opposition at fourth order. At q=5 and 7 the leading coefficients are 1/1800 and 1/3136. The finite-f numerical controls agree with the expansion. This is a concrete q=3 exceptional response in the *supplied* rank-two magnetic adjacency and local matter energy. It is not evidence that the universe must use q=3; it shows a mechanism capable of discriminating q dynamically, in contrast to pure cardinality matching.

Scripts: bright_port.py uses NumPy to reconstruct the actual matrices; propagation.py solves the exact compressed Bloch sectors; port_symmetry.py tests the frame identity; port_vacuum.py uses SymPy to calculate the coefficients and NumPy for finite-f controls. All executed. 
