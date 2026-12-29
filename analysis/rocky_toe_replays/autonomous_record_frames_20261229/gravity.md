# Four/five/six hierarchy for gravity records and a six-chart Pascal locking mechanism

Baseline ce5573c4, including Pass13133 (3+1 records excess tested against noise; frame anisotropy), Pass13134 (continuum copy-order waves versus spatial cutoff, diary locality, family geometry). These parallel results do not fix reciprocal tensor responses or first-class constraints. Previous [record-normal rank theorem](https://github.com/wilcompute/W33-Theory/blob/eceb1691994a9d49cf6250bc62d9152729e9c1a4/analysis/rocky_toe_replays/relational_exchange_foundations_20261229/gravity.md) proves four fixed pointwise normal controls reach both TT polarizations in every direction. Here the next tests concern *residue*, *independent momentum* and *constraint closure* rather than just reachability or wave speed. Targeted GitHub searches "tracefree constraint bracket", "TT isotropic kinetic", "Pauli Fierz unique quadratic", "tracefree second-class" found prior signed kinetic and linearized Fierz-Pauli comparators, but no all-direction residue minimax or six-chart overlap lock. Not an exhaustive repo audit. Standard canonical ingredients: [Dirac constraint analysis of linearized gravity](https://arxiv.org/abs/hep-th/0703268), [canonical Pauli-Fierz action and asymptotic structure](https://doi.org/10.1088/1361-6382/abbe6e), [Dirac's discrete hypersurface deformation algebras](https://arxiv.org/abs/1304.5983). The rank/residue bounds and locking mechanism are project-specific.

## 1. Isotropic wave *poles* do not imply isotropic residues

Write V=Sym_0(3,R) (dimension five) in the Euclidean Frobenius metric. At a point of the smooth record chart, let K:R^r→V map normal amplitudes to tracefree metric response (absorb the earlier factor −2). For independent canonical normal amplitudes f,p, take free local Hamiltonian H(k)=(p·p+c²|k|² f·f)/2 and output h_TT=P_TT(k)K f. Coupling a source linearly to this physical metric output gives the retarded susceptibility

  chi_TT(omega,k) = P_TT(k) K K^T P_TT(k) / [c²|k|²-(omega+i0)²].

Thus every normal may have the same sound speed and both TT poles may sit on one cone, yet source residues are anisotropic. A fixed positive quadratic weighting A in the normal covariance merely replaces Q=KK^T by Q=K A K^T. This comparator is not deriving the canonical normal modes from record dynamics; it quantifies which response they must realize. The same rank constraint applies to the leading UV-complete finite-range symbol when the local residue weight is analytic at k=0, bounded and tends to a finite nonzero normalization: its constant part is a fixed Q. Direction-dependent nonanalytic projections or unbounded weights, extra modes and homogenization are loopholes.

**Exact isotropy theorem.** Suppose every TT plane has the same response normalization a>0: P_TT(k) Q P_TT(k)=a P_TT(k) for all unit k. Then Q=a I_5. Any nonzero singular traceless symmetric tensor is TT for some k. The quadratic polynomial T^T(Q-aI)T vanishes on every such tensor. An explicit finite unisolvence certificate establishes that this forces every coefficient zero: use singular integer T=uv^T+vu^T with nonzero integer u,v perpendicular; coordinates x=(T11,T22,T12,T13,T23). The verifier searches u,v∈[-2,2]^3 and obtains fifteen monomial evaluation rows of x_i x_j (i≤j), independent modulo 101. Their exact Bareiss determinant is −354658470655426560, so no quadratic coefficient can survive. In particular **at least five local independent normal channels** are necessary for isotropic normalization in this fixed chart. Five orthonormal tracefree normals suffice. Four can reach all TT spaces but not with equal residue. This is a residue statement, not a proof of Einstein dynamics.

## 2. A quantitative minimax no-go: every reweighting of rank four has a factor-four spread

For any positive semidefinite rank-four Q on V with kernel spanned by a nonzero traceless symmetric B, diagonalize B by a spatial orthogonal transformation. In its two-dimensional diagonal tracefree plane the restricted Q is rank one: nonzero because kernel Q is only span B. Write Q|plane=λ |C><C| for unit C in that plane. The unit singular diagonal tracefree tensors

  T_12=(E11−E22)/sqrt(2), T_13=(E11−E33)/sqrt(2), T_23=(E22−E33)/sqrt(2)

form three unoriented lines 60 degrees apart. Each is genuinely TT for one coordinate axis. Pick the nearest line to C, with angle θ∈[0,π/6]. One value among T^T Q T is λ cos² θ, another λ cos²(π/3+θ). Hence global max/min residue over all directions and polarizations is at least

  cos² θ / cos²(π/3+θ) ≥ 4,

with infinity if a residue vanishes. The inequality uses cos(π/3+θ)≤cos θ/2. This proof includes arbitrary positive reweighting, not only orthonormal chart couplings. The previous optimum Q=I−|B><B| with B=diag(1,1,−2)/sqrt(6) saturates the lower bound globally: min 1/4 max1, from the previous TT compression identity, attained on coordinate axes. Thus the previous optimum is also minimax for this larger class of arbitrary rank-four residue forms. A mere common wave cone could hide at least a fourfold response residue spread. Numerical controls: 2,000 arbitrary random PSD reweightings of diagonal missing directions (minimum observed ratio 4.00027667); 20,000 TT direction samples in saturating frame (min .25000000009, exact axis .25). If one only asks equal dispersion and permits different source residues, there is no contradiction; full physical gravity requires independent universal source tests.

## 3. Pascal six-chart escape: relative alignment produces a common isotropic record

The actual six axes of the d=3 signed Pascal/Császár frame are available from earlier work (maximal real equiangular lines). Let n_i be the normalized six representatives (0,±1,φ), (±1,φ,0), (φ,0,±1), φ=(1+sqrt5)/2. Each optimal missing tensor

  B_i=sqrt(3/2)(n_i n_i^T−I/3)

is uniaxial, unit, and B_i:B_j=−1/5 for i≠j. These six missing tensors are therefore a regular simplex in V, so

  Σ_i |B_i><B_i| = (6/5) I_V,
  (1/6)Σ_i P_i=(4/5) I_V,     P_i=I−|B_i><B_i|.

A uniform collection of six individually rank-four charts isotropizes their average TT residue EXACTLY. The number six is minimal among optimally uniaxial missing charts with positive weights: fewer than five cannot span the five-dimensional missing-tensor average. Five tight weighted vectors in five dimensions must be orthogonal (the square matrix of weighted columns has equal singular values). This would require five lines n_i with squared overlap 1/3. Their real Gram is I+S/sqrt3 with integer Seidel S (zero diagonal, offdiag ±1), rank≤3. Hence S has eigenvalue −sqrt3 at least twice; its integer characteristic polynomial also has +sqrt3 with same multiplicity. Trace zero forces the fifth eigenvalue zero, giving tr S²=12, but entrywise tr S²=20. Contradiction. This minimum is restricted to uniaxial optimizers; arbitrary nonoptimal missing tensors could form a different tight basis.

Simply averaging independent chart responses leaves additional light modes. There is a local relative locking mechanism to remove that obstacle without naming a target h. Let f_i∈W_i=B_i^⊥, four canonical amplitudes each (24 in total). At a cell penalize only disagreement visible in shared directions,

  E_lock(F)=Σ_{i<j} ||P_{W_i∩W_j}(f_i−f_j)||².

The zero sector is precisely f_i=P_i h for a COMMON tracefree tensor h. Proof: use simplex isometry V≅1^⊥ in R^6, B_i=(6e_i−1)/sqrt30. Then each row f_i of F has zero row sum and F_ii=0. If every pair agrees on W_i∩W_j then f_i−f_j lies in span(B_i,B_j). Write f_i−f_1=a_i B_i+b_i B_1; for i,j>1 the three simplex vectors B_1,B_i,B_j are independent. Pairwise consistency forces b_i=b_j=b. Then f_i=P_i(f_1+bB_1), as desired. No chosen label or target tensor was used.

The full positive lock spectrum is exactly calculable. For general F with row sums and diagonal zero,

  E_lock = 5||F||_F² − ||column sums(F)||² − (1/4)Σ_{i<j}(F_ij−F_ji)².

Indeed for a pair i,j subtract mean from their difference on the four common coordinates (mean=(F_ji−F_ij)/4). For each column k the unrestricted sum of pair difference squares among five rows i≠k is 5 Σ_i F_ik²−(Σ_i F_ik)². Thus the 24-dimensional space splits orthogonally: compatible images f_i=P_i h, dim5, eigen0; symmetric row/column-zero offdiagonal matrices dim9, eigen5; antisymmetric row/column-zero matrices dim10, eigen9/2. The latter spaces are orthogonal to compatible images since column sums vanish, and to each other by opposite transpose parity. There are no more modes. Exact modular generalized eigenvalue nullities (5,10,9) verify the 24-dimensional quadratic lock matrices at eigenvalues 0,9/2,5; 1000 arbitrary row-coordinate tests compare direct pair penalty to formula. Actual six axes simplex Gram residual 2.8e−16, tightness residual 6.7e−16, 4000 direction aggregate TT residual <1.4e−15. This is an explicit relative geometry mechanism with one common tetrahedrally relevant six-axis frame, not merely a count match.

With independent canonical f_i,p_i and supplied local free derivative terms, append αE_lock/2 to the potential. The dark relative modes obtain exact mass-squared shifts 9α/2 and 5α while the common 5D tracefree sector stays gapless. Let M F=sqrt(5/24)Σ_i f_i. Then M M^T=I_V, M kills all 19 relative directions and is an isometry on the compatible sector. Output H_rec=M F has a canonically normalized independent conjugate P_rec=M p (canonical brackets). Hence linear source response of H_rec is exactly isotropic, with no dark poles when the source couples only to this common observable. Relative modes remain actual gapped modes, not erased; local locks and derivative terms supplied. This does not derive tensor gauge constraints or remove the three extra tracefree light degrees. It supplies a precise local-cell route to the five canonical coordinates required by residue normalization.

## 4. Six metric pairs: repairing the scalar/longitudinal bracket

In the ordinary linearized canonical constraint comparator at nonzero Fourier momentum k, full metric coordinate h and conjugate p are symmetric, six each, with constraints (real symbol convention, overall i and conventional constants omitted)

  C = (k k^T−|k|² I):h,          D = p k.

These are the standard linearized Hamiltonian and spatial momentum constraints (cf cited canonical literature). Their mixed bracket is zero because (k k^T−|k|² I)k=0. Both rank one scalar and rank three vector constraints are independent at any k≠0. Four independent first-class constraints in a 12D phase space leave four physical phase dimensions, i.e. precisely two canonical tensor pairs. This is not the embedding-only momentum lift (which constrained all its local momenta to vanish); the metric momenta here are independent.

If instead one removes trace and directly uses the five common traceless amplitudes and momenta above, the canonical Poisson tensor projects onto V. Then C's projected gradient is kk^T−|k|²I/3; hence

  {C,D} = (2/3)|k|² k.

This is a nonzero constant longitudinal bracket, not a first-class combination. The four-constraint matrix has rank two, leaving two first-class transverse shift generators and two second-class constraints; dimension 10−2×2−2=4 still yields two canonical pairs. Thus a TT-only mode count can hide an actual failure of lapse/shift refoliation. The trace-free model is a partially gauge-fixed comparator, not a replacement for all four first-class constraints.

In fact **every single omitted symmetric direction** B, even one with trace, produces failure somewhere: canonical metric subspace B^⊥ projects mixed bracket to

  {C,D}_B = −(C_grad:B) Bk / ||B||².

Were this zero for all k, on the open set Bk≠0 the polynomial k^T B k−tr(B)|k|² would vanish, hence vanish identically, forcing B=tr(B)I and consequently B=0. Contradiction. Verifier checks all 728 nonzero integer omissions B with six coefficients in {-1,0,1}, all 124 k∈[-2,2]^3\\{0}: 90,272 exact bracket identities and a nonclosure witness for every B. For all 124 k, the full bracket vanishes and tracefree bracket has claimed value. More generally four independent first-class constraints with two surviving canonical pairs require six configuration coordinates by dimension count; extra gauge records, constrained redundancy, noncanonical realizations and different nonlocal gauge fixing are possible loopholes. We do not claim six physical wave polarizations.

The extra scalar canonical coordinate now has a constructive role: complete H_rec by independent trace h0 I/sqrt3 with p0 conjugate. Under local ultralocal isotropic momentum kinetic energy 1/2[a tr(p²)+b (tr p)²], scalar constraint preservation on D=0 demands b=−a/2 (different coefficient produces dC/dt=−(a+2b)|k|² tr p). Therefore the trace mode of the kinetic form has necessarily negative eigenvalue −a/2, while five traceless eigenvalues are a>0. This is a constraint-preservation condition, not a spectral instability of the two gauge-reduced physical modes. 18,720 exact integer tests distinguish this coefficient from five alternatives.

For clarity, the standard linearized two-spatial-derivative isotropic potential is also independently fixed up to a coefficient by requiring strong linear shift invariance, not assumed from chart isotropy. Set

 V=1/2[A |k|² tr(h²)+B |hk|²+C (k^T h k)tr h+D |k|²(tr h)²].

Variation δh=kξ^T+ξk^T gives
 (2A+B)|k|² ξ·hk+(B+C)(k·ξ)(k^T h k)+(C+2D)|k|²(k·ξ)tr h.

All h,ξ require B=−2A,C=2A,D=−A. This is the established Fierz-Pauli quadratic form, not a novel gravity law. Verified 83,824 integer variation controls; perturbing B by one violates 64,912. With supplied C,D and trace completion, linearized reduction gives TT oscillator poles omega²=aA|k|², positive physical Hamiltonian for a,A>0. The gravitational scale and universal nonlinear matter coupling remain independent. We have supplied the canonical gauge constraints and the local quadratic class; nonlinear closure, Lorentzian signature, spin-two self-interaction and G are NOT derived here.

## Summary and reproducibility

This gives a new hierarchy: 4 fixed normals reach both TT waves but have unavoidable factor-four response spread; 5 independent canonical tracefree modes needed for exact isotropic residues; 6 canonical metric coordinates needed in this full first-class linearized scalar/vector realization. The native six-axis Pascal frame gives an explicit escape through relative overlap locking, isotropic canonical collective response and quantitatively massive relative sectors. Next: derive the local locking terms and trace completion from the same paired creator, and get nonlinear first-class constraints plus reciprocal matter, rather than inferring gravity from the poles.

Replay node gravity.mjs (dependency free). Exact body executed via V8; frozen JSON includes certificate vectors and all counts. No physical hardware, repo-wide CI, full nonlinear gravity or TOE claimed.
