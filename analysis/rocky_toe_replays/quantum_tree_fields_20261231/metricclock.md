# Forest phase space: exact global Hamiltonian rigidity and a native collective clock

Building on the previous forest completion (tree histories with 3 reference modes and six edge modes), write D for the 3x6 real tetrahedral edge matrix, DD^T=16I, and form the 3-fermion Slater graph with reference block I and edge block W=diag(w)D^T, w_e=sqrt(z_e) exp(i theta_e). Its normalized states have 12 real coordinates. The prior QGT supplies a nondegenerate Berry symplectic form in the interior. Here we ask if a single time-independent Hamiltonian can evolve those coordinates exactly without an externally updated metric. The answer is sharply constrained, even if the Hamiltonian is allowed arbitrary many-body terms.

## 1. A global no-go for all continuous coherent forest dynamics, not merely quadratic hopping

In the fixed-three sector group occupations by the subset S of occupied edge modes. Each S contributes a single constant (normalized) vector |S> over reference occupations, mutually orthogonal by the edge labels. Cauchy-Binet supplies its squared coefficient b_S=det(D_S^T D_S), with b_empty=1. Exactly 38 subsets have nonzero determinant (empty, six singleton, 15 pairs, 16 trees). The unnormalized state has the toric form

    v(w) = sum_(S independent) sqrt(b_S) w^S |S>.

Here w^S=prod_(e in S)w_e. Its complex span is the full 38-dimensional space, since distinct monomials are linearly independent. This is related to torus embeddings and matroid polytopes of Gelfand, Goresky, MacPherson, Serganova, https://doi.org/10.1016/0001-8708(87)90059-4; the fixed quantum Hamiltonian test below additionally imposes the actual coherent-state inner product.

Suppose a fixed Hermitian H generates a continuous orbit lying in the same projective forest manifold for *every* initial interior w. Then H maps the span into itself, and projective tangency at each w requires H v(w) to belong to the complex span of v and its six derivatives. Dividing the components by v_S, this means their dependence on subset S must be affine in the six membership indicators. Conjugation by the six-torus of diagonal edge phases preserves this linear tangency condition, so split H into components labelled by delta=S-T, the differences of subset indicators. For a given nonzero delta the ratios for the H_delta term are a_S w^(-delta), with a_S=H_{S,S-delta} sqrt(b_{S-delta}/b_S) if S-delta exists and zero otherwise. Thus a_S must have the form f(S), an affine function of the indicators. Its adjoint gives another affine function g(S-delta) after complex conjugation. Hermiticity relates their coefficients by

    b_S f(S) = b_(S-delta) g(S-delta).

The f and g coefficient lists have seven complex unknowns each. For absent predecessors f vanishes; for absent successors g vanishes. For existing pairs append the integer equation above. Each unordered nonzero weight pair gives a separate finite 14-column integer rank problem. We construct all 518 nonzero differences (259 opposite pairs) and certify rank 14 for **every** block over both F257 and F509. These exact modular ranks imply rank 14 over Q and C; every H_delta vanishes. For zero weight, the tangency requirement on diagonal entries H_SS is just H_SS=c+sum_e h_e n_e(S), because no distinct S share an occupation weight.

Therefore the entire continuous group of unitary transformations preserving the forest coherent family globally, within its span, has Lie algebra

    R I + sum_(e=1..6) R n_e.

Projectively it consists only of six phase directions. Every z_e is constant. Arbitrary action on the orthogonal complement cannot rescue the result, since global invariance of the family already implies invariance of its span and Hermiticity then forbids coupling to the complement. This excludes not just bare reference-edge quadratic exchanges but *all* fixed many-body Hermitian parent dynamics that would exactly move the twelve-coordinate cell while preserving this coherent ansatz for every initial interior state. It does not exclude special invariant orbits, enlarged manifolds with quantum fluctuations, externally scheduled H, nonlinear variational approximations, or discrete automorphisms. In particular the symplectic manifold supports general classical Hamiltonian flows that are not exact physical unitary flows within this ansatz.

## 2. Exact collective isotropic orbit, with observable clock energy shells

A useful escape is to select a smaller invariant manifold rather than assume the entire family is dynamically closed. Supply the native incidence-derived reference-edge quadratic Hamiltonian in nine modes

    h = [[0,D],[D^T,0]].

This is the restriction of the physical four-vertex/six-edge transducer (uniform vertex orbital dark), with one common rate set to 1. It couples three reference axes to three orthonormal bright edge modes D^T/4; dark edge modes are uncoupled. For the isotropic submanifold w_e=w, the state is precisely three copies of the same two-level spinor (1,4w)/sqrt(1+16|w|²) in corresponding reference/bright pairs, with the three fermions antisymmetrized. Its exact dynamics is ordinary two-level Rabi evolution under 4 X in each pair. It therefore remains in the forest ansatz except at the graph-chart pole (fully occupied bright edge space). Starting from filled references and empty edges,

    w(t)=-i tan(4t)/4, z(t)=tan²(4t)/16,
    N(t)=E[number of edge fermions]=3 sin²(4t),
    z=N/[16(3-N)].

N is directly measurable, with binomial(3,N/3) distribution. The total number three is conserved, not the edge activity N. The common phase theta and activity N are canonically paired by the Berry form -dN wedge dtheta from the earlier forest analysis. The physical Hamiltonian expectation on this exact sphere is

    E=8 sqrt(N(3-N)) cos(theta).

Hence the conserved energy determines autonomous turning points

    (dN/dt)^2=64 N(3-N)-E²,
    N_min,max=3/2 ± sqrt(9/4-(E/8)^2).

Only the zero-energy orbit reaches both empty and fully transferred endpoints. Nonzero energy prevents reaching either, and the graph scale z remains finite and nonzero. Since this orbit is periodic, N cannot define an indefinitely monotonic proper time. Phase and direction are essential to distinguish forward and backward passages; the zero-energy orbit's two directions are time reverses. With common physical coupling J the frequency is 4J, so the dimensionless phase is calibrated by Jt; again, a time scale is not derived merely from counting. For the earlier spatial metric convention g=A^-1, the isotropic geometry is g=cot²(4t)I on the selected zero-energy branch. The scale factor decreases from infinity to zero in finite supplied time and re-expands on the next branch. This is a finite reversible comparator, not an Einstein solution or a derived cosmological equation of state. No Lorentzian sign or universal lapse follows from its positive state metric or canonical form.

The general graph-coordinate motion for this same h is i dot W=D^T-W D W (Riccati equation from the two blocks of the one-body Schrödinger equation; standard Grassmannian-coherent-state/TDHF context https://doi.org/10.1143/PTP.76.1047). For generic independent column weights w_e, the nonlinear term rotates the e-th row away from its fixed tetrahedral direction. We explicitly compute its component normal to the graph-coordinate forest tangents, and find nonzero first-order deviations in all sixteen tested anisotropic cases. At t=.01 the normal displacement agrees with the first-order prediction within the tested 12% bound. Thus the exact isotropic orbit is not evidence for general autonomous six-variable metric dynamics. The missing degrees are actual quantum directions outside the restricted forest manifold.

## 3. Verification and limits

Run OPENBLAS_NUM_THREADS=1 python metricclock.py. All forest squared coefficients constructed using integer Gram determinants (Leibniz formula); 259 blocks checked with exact modular elimination over each of two primes. Fifteen reference-start Rabi times, sixteen generic anisotropic departure tests and twelve full isotropic energy shell trajectories (129 sample times each) verify the exact collective dynamics. Maximum numerical chart residual is reported in the JSON. No continuum constraints, autonomous schedule, experimentally validated TOE, derived Newton constant or gravitational causal signature are claimed. The mathematical rigidity result strongly motivates retaining explicit additional quantum fluctuation coordinates instead of requiring a closed twelve-coordinate coherent cell under a fixed microscopic H.
