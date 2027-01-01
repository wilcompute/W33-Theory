# Rank-one normal clocks, compensated transport and the curl-Poisson escape

## Scope and relation to existing work

The preceding jan1p coexact-clock packet proved that independent rank-one positive edge clocks have extensive normal-commutator curvature, although equal coherent clocks give the desired transverse dispersion. This packet asks if the order defect can genuinely be represented by a bounded-local shift, rather than renamed curvature. Related repository work already tested pure-gauge flattening and Lie closure (e.g. `analysis/rocky_toe_replays/mediated_exchange_causal_memory_20261229/gravity.md`, `analysis/rocky_toe_replays/equal_cost_links_20270101/gravity/gravity.md`, `analysis/toe_20261213_shift_lie_closure.py`, `analysis/2026-12-06_fcc_lapse_shift_closure.md`). The new exact statements here concern the specific coexact rank-one columns of the cubical curl, their generated weak constraint surface, the Hurwitz compensation orbit, the minimal Clifford extension, and the local energy bracket using the curl Poisson structure. None establishes a full finite gravity constraint algebra.

## 1. Closure of the rank-one clock comparators overgauges their active sector

Let D be the oriented face-edge incidence, v_e its e-th column, K_e=v_e v_e^T and J_uv=u v^T-v u^T. On the actual periodic cubic cell complex of side L>=3, the column norm square is 4; columns meeting at a face have inner product ±1. The nonorthogonality graph is connected: edges of a fixed direction can move in either perpendicular direction by sharing a plaquette, and perpendicular edges can meet, supplying translations of the remaining coordinate. The active rank is r=2(L^3−1), by Fourier decomposition: D(k) is wedge with the discrete wavevector, of rank two at every nonzero momentum and zero at the origin.

Two exact matrix identities give the theorem:

    [K_e,K_f]=(v_e·v_f) J_ef
    [J_uv,J_vw]=||v||² J_uw − (v·w)J_uv − (u·v)J_vw.

Along a path of nonorthogonal columns, solve the second identity inductively for the endpoint wedge. Since the columns span the active space, their wedges span its full alternating square. Thus the shift Lie closure is precisely so(r). Including iK_e generates u(r): repeated conjugation by SO(r) rotates a rank-one projector through every real unit direction, whose linear span is the real symmetric matrices. The normal-derived commutators and repeated brackets with normals generate su(r) (its imaginary symmetric traceless and real skew generators).

In particular, a fixed bounded-local spatial shift family of O(L³) independent linear generators cannot contain this closure, whose dimension grows as O(L⁶). The explicit path of x-edges at y=0,1,...,L/2 generates a wedge with matrix entry +1 connecting the xz faces at y=0 and y=L/2. It is not merely a rank count. At L=6, r=430 and there are 92,235 independent skew and 184,899 independent traceless generators.

Weak closure has a stronger cost. For canonical complex amplitudes z on the active space, the quadratic moment maps F_H=z†Hz obey the matrix commutator Poisson algebra (up to conventional signs). With independent scalar clock momenta p_e, constraints p_e+F_{K_e}=0 generate the whole traceless moment algebra as secondary constraints. All those moments vanish iff zz†=||z||²I/r. For a pure vector and r>1 this forces z=0. In Hilbert-Schmidt orthonormal traceless generators sum |F_H|²=||z||⁴(1−1/r). This does NOT rule out mixed matter, dynamical frames or field-dependent, nonlinear constraints that change the bracket; it falsifies this specific fixed-metric independent-clock completion.

The exact modular-rank checks, overlap graph and remote wedge witnesses are in closure.py/json; six meshes checked, including 2D controls.

## 2. Exact order compensation exists, but is not fixed-local

A Hurwitz exchange sends (g,h) to (h,h⁻¹gh), exactly preserving the ordered product gh. The adjacent maps satisfy the braid and far-commutation laws. It is an explicit path-order compensation, contingent on retaining and updating the operator frame. For g_e=exp(−iθ P_e), P_e=v_ev_e^T/4, the transported direction is g_f⁻¹u_e, u_e=v_e/2. In the x-edge chain used above, adjacent overlaps have absolute 1/4 and all remote overlaps vanish. Moving the first clock through m successive neighbors has an exact remote amplitude in the xz face at y=m:

    (1/2)(exp(iθ)−1)^m product_{j=1}^m <u_j,u_{j−1}>.

For θ=π its magnitude is 2^(−m−1), nonzero at arbitrarily large m. For every fixed nontrivial θ the support is therefore unbounded, despite exponentially attenuated amplitude. For two neighboring π clocks, the two reflection product restricted to their real 2-plane has eigenvalue sum −7/4; if it were a finite-order rotation this rational trace would be an algebraic integer, hence an integer. Contradiction. The associated projector orbit is infinite (finite projective orbit would imply a power is ±I on the plane). Consequently, repeatedly conjugated clocks cannot remain a finite list of primitive matrices. The exact deterministic programmable-gate theorem additionally excludes a fixed, finite-dimensional independent program state register implementing all this orbit's distinct gates exactly with a single programmable processor. It does not exclude a distributed retained word, approximate implementation or calibrated continuously variable gates.

braid_transport.py/json verifies braid and product identities numerically and the remote amplitudes exactly at π through separation eight.

## 3. Clifford linearization repairs the principal normal bracket, but costs longitudinal variables and frame transport

The 6 component edge/face Hermitian Hodge-Dirac symbol D6(k), built from wedge and contraction with k, has square |k|² on the four transverse directions and two longitudinal zeros for nonzero k. If a Hermitian extension preserving this compression has square |k|²I, its coupling block BB†=|k|²I−D6² has rank two. At least two extra components are necessary. The full exterior calculus (0,1,2,3)-forms has 8 components and supplies exactly these. Clifford matrices Γ_i=i(c_i†−c_i) satisfy the anticommutation identities, with stagger-centered lattice symbol D(k)=sum_i Γ_i 2sin(k_i a/2)/a. This supplies longitudinal scalar variables, not two new observed photon polarizations.

For real lapse N in the continuum, define H_N={N,D}/2, D=−iΓ·∂, and Q_N=iH_N. Direct differentiation (including the half-density term) gives

    [Q_N,Q_M]= b·∂ + (div b)/2 + [Γ·∇N,Γ·∇M]/4,
    b=N∇M−M∇N.

The Clifford anticommutation removes the second derivative term exactly. On Fourier lapse modes q,r and carrier k, [H_q,H_r] has output k+q+r with coefficient

    ((r−q)·(k+(q+r)/2)) I + [Γ·q,Γ·r]/4.

All 200 integer Fourier triples match exactly (Gaussian-integer arithmetic after multiplying by four). Staggered finite symbol tests give maximum residual 17.124, 4.709, 1.206, .30325, .075927 on five halving steps from a=1/4 to 1/64 with fixed bounded modes. This is continuum second-order control, not exact finite closure.

The 6-component local symmetrized lapse alone leaks out of the transverse subspace for k=(1,0,0), q=(0,1,0), operator norm 1/(2 sqrt(2)): the projector P(k)=D6²/|k|² depends on momentum. A projected lapse repair is nonlocal. Conversely, even 8 components do not repair the fixed spatial-frame tangent bracket. The spin correction can be written (1/8)sum[Γ_i,Γ_j] ∂_i b_j. Two linear symmetric traceless shear vector fields have zero such correction separately but their Lie bracket is a rotation. Taking shear matrices diag(1,−1,0) and B_xy=B_yx=1 gives missing spin-rotation operator norm exactly one. A frame that transforms under the commutator, or an explicit additional rotation generator, is needed. This is the familiar natural-lift issue, now directly tested in the exchange comparator.

dirac_shift.py/json reproduces these identities, errors and obstructions.

## 4. A more physical Gauss-preserving repair: curl Poisson rather than canonical amplitude bracket

Keep only edge-electric E and face-magnetic B variables. Define the **metric-free** degenerate Poisson matrix J=[[0,D^T],[-D,0]], where D is fixed incidence. Smear the local field energy by edge/face weights N:

    H_N=(E^T diag(N_e) E+B^T diag(N_f) B)/2.

The finite Hamiltonian flow preserves d0^T E=0 and d2 B=0 exactly for every lapse, by D d0=0, d2 D=0. Its bracket of two normals is the local bilinear

    {H_N,H_M}=E^T [diag(N_e) D^T diag(M_f)−diag(M_e) D^T diag(N_f)] B.

The bracket is nonzero only for incident edge-face pairs. It is exactly a local antisymmetrized lapse edge difference times an electric-magnetic pair. On 3,4,6,8 periodic cubes, each with ten independent integer lapse pairs, we verified this expression, exact Poisson bracket closure as quadratic Hamiltonians, and both divergence constraints under the bracket flow. At L=8 there are 6,144 incidence entries and at most 5,963 nonzero bracket entries in the tested sample. No transverse projector, extra longitudinal scalar, or fixed-metric rank-one clock conjugation is needed.

In the continuum, identifying the face field with its magnetic dual and adopting curl J convention above, integration by parts gives

    {H_N,H_M}=P_b=− integral b·(E×B),  b=N∇M−M∇N.

This is the ordinary matter Poynting shift, rather than the O(r²) collection of arbitrary active-space rotations. Its action on divergence-free E,B vector densities is the Lie derivative: δE=−curl(b×E), i.e. b·∇E−E·∇b+E div b, and similarly for B. However, if the metric is frozen, its bracket with the normal is NOT just lapse transport:

    {H_N,P_b}=−H_{b·∇N}
       + integral N[(div b)(E²+B²)/2 − (E_iE_j+B_iB_j)∂_j b_i].

The extra term is spatial stress and is nonzero already for a tracefree shear diag(1,−1,0) and E=(1,0,0). It is the missing metric variation: writing the energy with the dynamical metric as H_N=∫N g_ij(E^iE^j+B^iB^j)/(2 sqrt(det g)), the Lie derivative δg_ij=∂_i b_j+∂_j b_i at the flat background supplies precisely the opposite of the extra term. This identifies a direct requirement on the sought reciprocal geometry. It does not derive an ADM action, the normal-normal bracket of metric variables, or a finite closed algebra of geometric shifts. The incidence bracket and local Hamiltonian metric are supplied, not generated autonomously by exchange counts; a finite-dimensional quantum realization is not yet supplied either.

maxwell_shift.py/json verifies the exact discrete identities. This establishes a concrete alternative architecture: attach the metric to the Hamiltonian, and incidence to the symplectic structure, rather than attaching each local clock to a positive rank-one spectral generator. The appropriate flux algebra can yield the normal commutator as a candidate shift and preserve the Gauss constraints simultaneously.

## Primary literature used for context

- Petrat and Tumulka, multi-time consistency: https://arxiv.org/abs/1308.1065
- Mühle and Ripoll, Hurwitz action: https://arxiv.org/abs/1710.02063
- Nielsen and Chuang, exact programmable quantum gate arrays: https://arxiv.org/abs/quant-ph/9703032
- Godina and Matteucci, Kosmann/reductive Lie derivatives: https://arxiv.org/abs/math/0504366
- Kraus et al., GEMPIC, discrete Hamiltonian structure and Gauss constraints: https://doi.org/10.1017/S002237781700040X
- Barham et al., mimetic Maxwell split exterior calculus: https://arxiv.org/abs/2108.07385
- Kuchař and Stone, canonical parametrized Maxwell and hypersurface displacement: https://doi.org/10.1088/0264-9381/4/2/013

These sources establish context, not the claimed original discovery of Hurwitz actions, Hodge-Dirac theory, Maxwell curl-Poisson brackets or general hypersurface deformation algebra. The project contribution is the explicit connection and contrasting finite certificates on the previous rank-one clock comparator.

## Replay

Run Python 3 with NumPy and SciPy, from this directory:
```
python closure.py
python braid_transport.py
python dirac_shift.py
python maxwell_shift.py
```
Each rewrites its adjacent frozen JSON; all four passed on this executor.
