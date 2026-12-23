# Primitive spin-two filter from canonical metric and local prepotentials; nonlinear source gate

## Scope and provenance

This extends the primitive integer helicity filter in master dbc7fb66b (read full gravity-related diff) and its matched free cone predecessor. Latest parallel fc00ca71b concerns family counting and geometric parity; preserved, not independently replayed. Primary literature: [Henneaux–Teitelboim, linearized gravity duality](https://arxiv.org/abs/gr-qc/0408101); [Bunster, Henneaux, Hörtner, gravitational electric-magnetic duality and prepotentials](https://arxiv.org/abs/1207.1840); [Dittrich–Höhn, discrete constraints and their nonlinear obstruction](https://arxiv.org/abs/0912.1817). The continuum prepotential construction is established; the primitive integer connection, null-momentum census and native collision/source discriminator are the new results here.

## 1. Local curvature factorization, no inverse Laplacian

Use centered staggered momentum p_i=2 sin(k_i/2), r=p·p, R=p× the real skew-symmetric cross-product matrix. On symmetric tensors define L2 X=RX-XR, L=L2/2, and A X=RXR. All products below are matrix maps on the six-dimensional symmetric representation. With its Frobenius pairing A is self-adjoint, L skew-adjoint. The canonical variables h,pi have constraints

    C=tr(Ah)=(pp^T-r I):h=0,
    M=pi p=0.

They generate the spatial gauge transformations h→h+p v^T+v p^T and scalar momentum shifts pi→pi+lambda(pp^T-rI). Both are exactly annihilated by their compatible curvature maps. Define E=Ah, B=L pi. E is divergence free identically, tr E=C; B is traceless identically and Bp=RM/2. Thus on the constraints these give two TT curvatures, not six independent unconstrained components.

The preceding pass's primitive integer filter on symmetric tensors has closed identity

    K2 = L2 (L2²+r I)/3 = - A L2.

This cancels the apparent forbidden denominator 3 as an integer polynomial, even at ternary characteristic. Proof: along an axis, A kills helicity ±1; L2 kills helicity zero; on TT, A=r I and L2²=-4r I. Both sides therefore agree on each axial helicity, hence by rotation on all real p and as a polynomial over integers. Direct matrix verification also provided. The canonical curvature pairing equals A L^T= -A L=K2/2 in the real algebraic convention; when using actual Fourier derivative i p, magnetic Weyl field is i L pi, and the paired p,-p bracket acquires the conventional +/- i sign. No physical sign is fixed by the real matrix alone.

A canonical local Hamiltonian is H=1/2[ pi:pi-(tr pi)²/2 + h:Ah ], with four first-class linear constraints C,M. On TT, H=1/2[pi²+r h²], E=r h, physical magnetic B=i L pi and coherent dot E=(iL)B, dot B=-(iL)E. Thus the primitive third-order bracket is realized by a metric with an exactly linear two-helicity dispersion; there is no need to supply an inverse Laplacian in metric variables. It reappears if eliminating them to express H in curvature variables. The common metric refinement of the preceding pass is obtained by replacing p with q=sqrt(G)p and applying the same canonical tensor redefinition; the direct p version here is the integer polynomial one, not a claim that sqrt(G) is polynomial.

## 2. Two local prepotentials, including a new finite-field gate

For nonzero real p, set

    pi=-R P R, h=L2 Phi modulo h gauge.

Here P,Phi are symmetric six-component prepotentials, supplied auxiliary variables. The first solves M identically; the second solves C identically. Each prepotential has three diffeomorphism shifts p v^T+v p^T and one Weyl shift I (for P the latter induces a scalar momentum gauge shift). E and B have well-defined expressions independent of these shifts. The canonical one-form pi:dot h = P:(-A L2) dot Phi = P:K2 dot Phi, with a conventional overall sign/phase in the staggered complex Fourier representation. This is a purely local degree-three symplectic cross-kinetic operator. Using scaled h=L2 Phi rather than L Phi avoids a denominator two. The same H above becomes polynomial quartic in spatial derivatives of the prepotentials; the rank-four symplectic structure means two canonical pairs remain at each nonzero real p. It is not a derivation of the constraints from a native exchange scheduler.

Exact modular census over nonzero p in F3,F5,F7,F11: 1822 tests, ranks A=3,M=3,C=1,gauge=3, span(im L2,gauge h)=5, rank K2=2. 200 nonzero isotropic p all have K2²=0 while nonisotropic p have rank K2²=2. F3 has 8 null and 18 nonnull. These are exact integer identities followed by modular elimination, not a physical ternary dispersion. At null p the two-rank primitive map survives but is nilpotent; therefore spectral intuition derived from circular real polarizations cannot be imported literally. Also p=0 remains a separate homogeneous/global sector.

## 3. Sources are the missing physical structure

At linear order a metric source must modify C=κρ and M=κj (sign/normalization conventional), and source evolution must obey the compatible continuity identities. The pure prepotential ansatz solves C=M=0 identically and thus cannot represent a nonzero local source without a particular sourced solution. In real Fourier variables ||pp^T-rI||_F=sqrt(2)r, so ||h||_F≥κ|ρ|/(sqrt(2)r); similarly ||pi||_F≥κ||j||/|p|. No bounded finite-range source-to-potential map can satisfy these constraints uniformly down to p→0. A local coupled Hamiltonian can retain the metric variables and solve their constraints dynamically; the nonlocal static solution does not imply acausal propagation. On periodic flat spatial background the zero mode of linear C vanishes identically, requiring zero integrated perturbation source or a changed homogeneous background. This is the usual distinction between linear perturbation and self-gravitating background, not a general impossibility of positive matter.

## 4. Canonical lapse brackets demand more than an identical free cone

For a one-particle Vlasov/canonical comparator in flat coordinates take H[N]=N(x) E(k). The Poisson bracket of two lapses gives, up to convention,

    {N E, M E}= E ∂_k E · (M ∂_x N − N ∂_x M).

A standard hypersurface-deformation algebra with momentum generator k and inverse metric g^{-1} independent of particle momentum requires

    (1/2) ∂_k (E²) = g^{-1} k.
    Hence E²=k^T g^{-1} k + m².

This is an exact local necessity and sufficiency for the matter H-H bracket in this canonical principal-symbol class; a relativistic mass shell emerges from demanding standard canonical lapse closure, not just group-velocity matching. It cannot hold exactly on an open crystal-momentum region if E² is analytic and periodic, since analytic continuation would force a nonperiodic quadratic. On a finite periodic lattice, a direct natural quantum comparator H[N]={N,E}/2 gives exact matrix element [H[N],E]_{k+q,k}=-(E(k+q)²−E(k)²)N_q/2. With the midpoint canonical momentum source the required difference would be 2q·(k+q/2); the same obstruction appears. More general lapse vertices with the same constant-lapse energy still obey the principal-symbol necessity at leading lapse gradient if smooth. This does not exclude noncanonical, nonlocal, deformed or graph-changing constraints, and is not a nonlinear gravity no-go without those assumptions.

## 5. Native rational-shell reciprocal collisions falsify a tempting repair

One might replace conserved momentum k by P_eff=(1/2)∂_k E², making H-H close by definition. Test the actual common Wilson-lattice free dispersion

    E²=Σ sin² k_i + [Σ(1-cos k_i)]²/3,
    P_eff,i = sin k_i cos k_i +(Σ(1-cos k_j)) sin k_i/3
            = k_i − 2 k_i³/3 + k_i |k|²/6 + O(|k|⁵).

The R9 integer sphere has 102 directions and 3435 distinct unordered binary momentum-respecting collisions. Scale k=a p/9. The linear and isotropic cubic terms cancel at every collision. 1440 have nonzero anisotropic cubic defect. Restrict to 1659 collisions whose input and output unordered signed-permutation orbit classes match, guaranteeing identical pair energies for ALL a and any invariant dispersion. Even here 624 violate P_eff at cubic order. A strongest such witness is

    (-9,0,0)+(3,-6,-6) <-> (-6,-6,3)+(0,0,-9).

Both exact native momentum and both individual Wilson energies are unchanged, but (incoming minus outgoing) ΔP_eff=(4/9,0,-4/9) a³+O(a⁵). At a=0.5, scaled defect is (.422840858,0,-.422840858); at a=.03125 it is (.444358049, -1e-13, -.444358049). This is an exact asymptotic Ward discrepancy, not simply a discrepancy from changing energies. The native collision law can only conserve this candidate extra momentum by excluding the violating channels or altering the composition/geometry. A continuous additive group homomorphism from a compact crystal momentum torus into ordinary vector momentum is necessarily zero; an unwrapped/additional momentum carrier or emergent continuum limit is required for ordinary exact vector additivity globally.

## Replay and limitations

Run node grav.js (self-contained, no package beyond Node). It verifies the exact polynomial/rank statements at 1822 momentum points and the separate native collision census, then prints the JSON certificate. The entry point was directly executed against the same JS runtime function body. The prepotential construction is free linearized gravity with prescribed local constraints and canonical metric normalization; the nonlinear source condition rules out a particular supplied canonical finite-lattice extension, not emergent Einstein gravity. No claim of a universal gravitational constant, complete nonlinear constraint closure or physical source dynamics.

Next highest-value targets: local momentum-carrying graph embeddings or adaptive spatial coordinates (allowing noncompact canonical momenta); derive source vertices with full Ward closure when graph geometry moves; characterize collision kernels preserving a deformed momentum composition; build a low-momentum approximate constraint algebra with controlled refinement residuals; test whether reciprocal tensor self-energy from a Lorentz-like vacuum differs from the finite radiation bath's diffusive obstruction.

Independent executor replay: Node.js loaded the self-contained CommonJS export and invoked it using node -e, exit 0, matching all frozen values. No filesystem writes or full repository CI attempted.
