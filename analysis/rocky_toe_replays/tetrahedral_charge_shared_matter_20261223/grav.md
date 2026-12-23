# Moving geometry: why aligned transport cannot repair bent-frame constraints, and exact interacting spatial diffeomorphisms on continuous material carriers

## Scope and sources

Continuation of master 6d91256 (read relational momentum/gravity diff) and previous canonical primitive curvature work. Latest parallel 0eb2cfd concerns the E7 zero-fibre Higgs pairs and partner hierarchy; not independently replayed. Primary mathematical context: [Bahr–Dittrich, discrete hypersurface deformation algebras](https://arxiv.org/abs/1304.5983), [Bahr–Dittrich, perfect actions](https://arxiv.org/abs/0907.4323), [Moving Frames: Difference and Differential-Difference Lagrangians](https://sigma-journal.com/2024/006/), [Varadarajan, parametrized field theory](https://arxiv.org/abs/gr-qc/0607068). This is an independent obstruction/escape in supplied 1+1 embedding geometry and actual interacting Pauli matter, not a claim of a new continuum theory of gravity.

## 1. An exact-looking covariant repair and its hidden failure

Use a periodic piecewise linear spacelike embedding X_i=(T_i,Y_i), forward difference e_i=(X_{i+1}−X_i)/a, η=diag(−1,1). Set e_i=ell_i t_i, t_i=(sinh θ_i,cosh θ_i), n_i=(cosh θ_i,sinh θ_i), ell_i>0. The preceding pass derived normal projection of the canonical discrete shift-shift bracket:

    η(n_i,[D(S),D(W)]_i)
      = Σ_j D_ij (S_i W_j−W_i S_j) η(n_i,e_j).

Here η(n_i,e_j)=−ell_j sinh(θ_j−θ_i). This expresses the error exactly in geometric relative rapidity, not a numerical differentiation artifact. A mere change of local Lorentz frames leaves it invariant.

A tempting repair is to use a Lorentz transporter Λ_ij=B(θ_i−θ_j) that aligns the entire neighboring adapted frame. Then Λ_ij t_j=t_i, Λ_ij n_j=n_i. Define D_align V_i=(Λ_i,i+1 V_{i+1}−V_i)/a. The apparent DD normal bracket is now identically zero. All relative boosts telescope, so the spatial holonomy around the closed parameter circle is identity. Nevertheless this does NOT repair the physical canonical embedding.

The actual embedding relation e=D X requires for every displacement V=δX,

    δe=D V.

Replacing it by δe=D_align V while leaving the same vertex displacement produces a compatibility violation

    δe−D δX = Σ_j D_ij(Λ_ij−I)V_j.

For tangential displacements V_i=S_i e_i, the aligned derivative has no normal component and forces δθ_i=0. The genuine embedding derivative instead gives

    δθ_i = S_{i+1} ell_{i+1}/(a ell_i) sinh(θ_{i+1}−θ_i)
          → S θ'(x).

Thus alignment removes real convective evolution of curved geometry, not merely a finite error. In ambient flat Minkowski space the actual physical connection transports ambient vectors as themselves; the frame-alignment connection is not that connection. Introducing compensating frame variables can restore embedding compatibility but restores the actual convective term and its discrete finite DD residue. A Lorentz gauge transformation preserving physical X cannot alter that result.

This also shows why flat loop holonomy alone is insufficient to certify geometry/matter consistency: all alignment holonomies are trivial even while the kinematic compatibility error remains order one.

## 2. Numerical replay of the failed repair

Use X(x)=(.25 sin x+.07 cos2x,x), smooth shifts S=.6 cos2x+.2 sin x and W=.3 sin3x−.1 cos x. For 16,32,64,128,256,512 nodes independently compute ordinary and aligned DD normal displacement, embedding compatibility, frame angle response, loop boosts and the exact rapidity formula.

| nodes | original DD normal | aligned DD normal | alignment compatibility norm | true δθ maximum |
|---:|---:|---:|---:|---:|
|16|.05204154|2.8e−17|.41016260|.41436185|
|32|.03556188|5.6e−17|.42049439|.42161708|
|64|.01973494|5.6e−17|.42312068|.42340607|
|128|.01025242|5.6e−17|.42377999|.42385163|
|256|.00520798|5.6e−17|.42394499|.42396292|
|512|.00262254|5.6e−17|.42398625|.42399073|

At 512 aligned angle response is <4.82e−15 while physically it must approach S θ'. Exact hyperbolic identity residual ≤5.4e−17; frame alignment residual ≤3.34e−16; total loop boost rapidity residual <3.7e−16. The apparent repair is quantitatively worse as a physical constraint: the old algebra residue vanishes under refinement, but the new embedding inconsistency does not.

## 3. Geometric no-go on actual polygonal hypersurfaces

The preceding issue is not limited to linear stencils. On a generic embedded piecewise-linear curve, the kink set is intrinsic to its image: points where incoming and outgoing lines differ. Any continuous one-parameter reparametrization preserving the actual image must map kink points to kink points. Since a finite set of distinct physical kink locations has no nontrivial continuous permutation, each kink location stays fixed under any connected pure reparametrization.

Therefore one cannot interpret an arbitrary continuous tangential displacement of a genuinely bent polygon vertex as an image-preserving spatial gauge transformation. Adding movable collinear sample points within straight segments does not remove the obstruction at the kink endpoints. One can relabel knots, use a changing mesh with a continuous underlying curve, or use a deformed discrete hypersurface algebra. But one cannot repair a fixed kink motion by changing only parallel transport.

This no-go assumes generic polygonal image and continuous image-preserving spatial gauges; it does not exclude finite discrete permutations, topological changes, perfect actions, or smooth interpolation with additional physical data. A matter-only connection cannot change the projection of the constraint brackets onto X, so it cannot repair this geometric defect on its own.

## 4. Constructive escape: exact spatial diffeomorphisms of continuous material labels

Separate physical polygon/shape coordinates from continuous material knot parameters s_i. A true reparam can change s_i while leaving the corresponding physical kink X_i fixed. A diffeomorphism of the circle acts by s_i→f(s_i), preserving cyclic order. It need not obtain the derivative of a smearing from fixed nodal values; it has access to the smearing as a genuine smooth function of the continuous coordinates.

Use actual local interacting quantum matter from the preceding pass: U(s)=product_even exp(−i s_i h_i) product_odd exp(−i s_j h_j) and covariant label momenta C_i=P_i+A_i with P_i=−i∂_{s_i}, A_i=i(∂_i U)U†. Define Hermitian spatial constraint including half-density ordering,

    D[S] = −(1/2) Σ_i {S(s_i), C_i}.

Since C_i=U P_i U† and coordinate multiplication commutes with U(s), D[S] is a unitary conjugate of the half-density Lie derivative. For smooth periodic real functions S,W,

    [D[S],D[W]]=i D[S W'−W S'].

This is exact with a finite COUNT of sites and complete smooth smearings, despite noncommuting matter bonds. Each C_i remains local (at most four neighboring matter sites in the two-color chain). The natural common dense domain is smooth periodic functions with matter vectors; no claim of finite-dimensionality of the label Hilbert space. The s variables and their unbounded conjugate momenta are supplied continuous carriers. There is no contradiction with finite point-algebra derivation no-go.

This solves the tangential reparametrization subproblem in an enlarged relational Hilbert space, not the normal-normal problem: ordinary physical vertex-normal motions still need a shape-changing constraint whose commutator yields this genuine label generator. Normal motions of a generic polygon do not automatically do so. There is no induced Einstein Hamiltonian or native finite-state scheduler yet.

## 5. Exact gauge-direction holonomy must be flat modulo constraints

For arbitrary covariant label momenta C_i, write F_ij=[C_i,C_j]. The smeared DD bracket contains extra term Σ_i,j S(s_i)W(s_j)F_ij. At distinct labels one may choose smooth periodic S,W to interpolate arbitrary nodal values. Therefore exact closure for all smooth smears requires F_ij=0 (or F_ij proportional to constraints acting trivially on the physical sector). This is independent of whether noncommuting matter interactions occur in the connection.

Thus genuine gauge-direction curvature cannot implement a nontrivial logical holonomy on physical states along a contractible pure reparametrization loop. Nontrivial Berry/logical transport must live in physical shape/other transverse directions, in global noncontractible topology of the label space, or in genuinely different boundary/charge sectors. An externally chosen nonflat connection in the same local label directions violates the exact spatial algebra.

Replay actual noncommuting bonds A=X1 X2, B=Z2 Z3, represented by two anticommuting effective Pauli directions. U(s)=exp(−is1 A) exp(−is2 B). Finite label flows for S=1 and W=sin s are exact: f_h(s)=s+h, g_h(s)=2 arctan(e^h tan(s/2)) with continuous branch. The four-flow commutator displacement/h² tends to cos(s) as expected. At h=.00625 initial s=(.4,1.3), computed (.916712,.261358) versus (.921061,.267499), error .007525. The covariant matter transfer along any label segment is U(s_end)U(s_start)†, hence products telescope. All six finite-loop matter endpoint errors <4.46e−16; exact reverse-path closure errors <6.92e−16. By comparison, the uncorrected bare gate commutator at h=.2 has SU(2) quaternion distance .078939 from identity, and bare projected curvature norm at s=(.4,1.3) is 2|sin(.9)|=1.566654. The Maurer–Cartan cancellation for U(s) has exact coefficient residual zero over 1001 tests. This is nontrivial interacting control, but the pure-coordinate flat connection has no intrinsic logical holonomy.

## 6. Finite quantum information obstruction, already with three modes

The full Witt algebra [L_m,L_n]=(m−n)L_{m+n} has no nontrivial finite-dimensional matrix representation: ad(L0) has finite spectrum, so [L0,Ln]=−n Ln forces Ln=0 for all sufficiently large |n|; [Ln,L−n]=2n L0 then forces L0=0, hence all modes vanish. A projective Virasoro central term c(n³−n)I/12 also vanishes by tracing [Ln,L−n] for different n.

For actual unitary quantum geometry a stronger, quantitative obstruction uses just the Möbius modes n=−1,0,+1. Take finite-dimensional L0=L0†, L−1=L1† and desired [L0,L1]=−L1, [L1,L1†]=2L0. Cyclic trace yields

    tr L0[L1,L1†] = tr [L0,L1]L1† = −||L1||_F²,
    2 tr L0² = 2||L0||_F².

Hence both L0 and L1 must vanish. No nontrivial finite-dimensional unitary representation even of the continuous Möbius subalgebra exists.

For residuals R=[L0,L1]+L1 and S=[L1,L1†]−2L0 the same identity gives

    ||L1||_F²+2||L0||_F² ≤ ||R||_F ||L1||_F + ||S||_F ||L0||_F,
    sqrt(||R||_F²+||S||_F²/2) ≥ sqrt(||L1||_F²+2||L0||_F²).

No globally small-relative Frobenius error is possible for nontrivial finite-dimensional unitary Möbius generators with these normalizations. This is not a low-energy projected no-go. To see the distinction explicitly, truncate the exact half-density Fourier action L_n|k>=−(k+n/2)|k+n> to |k|≤K. Then R=0, and S vanishes at all interior modes; the two boundary errors are ±(K+1/2)². The measured weighted relative global residual is 1.25 at K=2, 1.59099 at K=4, 2.125 at K=8, 4.0625 at K=32, and 8.03125 at K=128. The global error grows even while low-mode identities are exact. Finite qutrit/QECC representations can therefore target low-energy/emergent geometric symmetry or finite subgroups, but not exact all-state continuous spatial diffeomorphisms. A finite count of continuous carriers supplies an honest escape at the cost of infinite local Hilbert dimension.

## Replay and next steps

Run node grav.js (self-contained). All calculations replayed using actual Node CommonJS export, exit0. No full CI/hardware or complete gravity claim. Next strongest independent approaches: construct separate shape and pure-label curvature connections; use smooth underlying geometry and adaptive embeddings instead of physical moving polygon kinks; investigate exact finite permutation/diffeomorphism subgroups with low-energy continuous limit; engineer shape-driven H-H closure that yields genuine label D and separately solve geometric Hamiltonian constraints; extend projected low-energy symmetry bounds to native qutrit code subspaces and test required carrier resources.
