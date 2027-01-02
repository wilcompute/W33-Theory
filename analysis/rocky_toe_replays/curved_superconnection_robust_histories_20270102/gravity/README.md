# Shape-matched frame transport and exact staggered Regge tensor factorization

This pass continues the previous common-area/coframe obstruction in `reciprocal_vacuum_twisted_frames_20270102/gravity`. Instead of forcing every face vector to agree in one ambient frame (which permits only vertex shifts plus a scalar twist at flat geometry), give each tetrahedron its own orthonormal frame and require shared face **Gram metrics**, with relative rotation determined by two tangent edge records. The resulting ordinary Regge lengths admit physical nonvertex tensor directions. The new result is an exact local optical-variable factorization of the actual Freudenthal spatial curvature Hessian, and a finite-range inverse-DeWitt kinetic completion preserving the *actual* vertex-lumped reduced scalar constraint. This remains a linearized gravity comparator: a spatial Regge action, holonomic optical restriction and kinetic choice are supplied, not derived from an autonomous exchange Hamiltonian.

Precedents: [Haggard et al., spin connection of twisted geometry](https://arxiv.org/abs/1211.2166) (Regge limit of transported coframes); [Höhn, linearized Regge/Pachner gravitons](https://arxiv.org/abs/1411.5672); [Bahr–Dittrich, broken curved Regge gauge symmetry](https://arxiv.org/abs/0905.1670). Repo `dynamical_comparison_20261230/gravity.md` already established native metric linearized Regge Hessian rank four, three exact vertex displacements, scalar quotient with two acoustic modes plus one optical mode, *leading* continuum Fierz–Pauli agreement for the naive midpoint metric lift and a cell-onsite kinetic no-go. `rocky_jan1h` established exact staggered TT control by supplied kinetic/curvature, with no optical coordinate. Here the new **finite-momentum exact** map between those two different architectures, and the explicit native finite-range kinetic repair, are the results; not the original Regge Hessian or continuum tensor count.

## 1. Transported face shape rather than common oriented area

For tangent edge columns A,B (3×2, rank two), minimize the positive squared mismatch

    V(R)=||B−R A||_F²,  R∈SO(3).

Rank-two Procrustes gives

    min V = tr(G_A)+tr(G_B)−2 tr sqrt(G_A^(1/2) G_B G_A^(1/2)),
    G_A=AᵀA, G_B=BᵀB.

This squared Bures distance between the face Gram matrices vanishes iff shape matches. The zero then uniquely determines the rotation mapping both independent tangent vectors; no normal twist is left free. It respects separate SO(3) frame changes and makes explicit how a local exchange mismatch could select the edge-consistent rotation rather than merely align normals. At equality, the local edge matching makes the resulting connection precisely ordinary piecewise-flat Levi-Civita transport (established construction). The surviving intrinsic geometry is the single squared length per global edge, because sharing the three face Gram entries means sharing all face edge lengths and each edge star is connected. This is not the previous shared global area-vector ansatz.

There is an explicit nonlinear distinction between normal-only shortest rotation and that full match. Take two local SPD metrics with identical induced tangent metric I₂:

    g_a=[[I₂, λa], [λaᵀ,1]],  g_b=[[I₂, λb], [λbᵀ,1]]

for 2-vectors a,b and |λa|,|λb|<1. Choose symmetric polar coframes F=sqrt(g). The two tangent columns are orthonormal; extending by their normal gives rotations O_a,O_b. Since each tangent 2×2 block is symmetric positive, O_a is the shortest rotation taking e₃ to n_a (and similarly for b). The actual tangent-match transport O_b O_aᵀ differs from the direct shortest normal rotation by a twist around n_b equal (with the stated orientation, minus) to the exact spherical triangle solid angle

    τ = −2 atan2(det[e₃,n_a,n_b], 1+e₃·n_a+n_a·n_b+n_b·e₃).
    |τ| = λ² |det(a,b)|/8 + O(λ⁴).

The normal-only cost is 4(1−cos τ), i.e. fourth order, so a first-order transport audit misses this nonlinear defect. 80 full Procrustes/Bures controls (max cost discrepancy 2.1e−14) and 12 actual symmetric sheared face pairs check these identities. This clarifies which rotation information must be retained when abandoning globally common area coordinates.

## 2. Exact native optical constraint and local metric lift

Use a periodically repeated unit cube triangulated by all six ordered positive coordinate steps (Freudenthal), with seven edge types d∈{0,1}³\{0}, squared length perturbation h_d(x). Use centered Fourier phases for a field at the edge midpoint (write a_i=k_i/2, w_i=exp(i a_i)). For each {i,j,k}={1,2,3} define the *local* cube residual

    b_opt(x) = h_123(x)
       − 1/2 Σ_{i<j}[h_ij(x)+h_ij(x+e_k)]
       + 1/2 Σ_i[h_i(x+e_j)+h_i(x+e_k)].

Its centered Fourier coefficients C are C_123=1, C_ij=−cos a_k, C_i=cos(a_j−a_k). The identity

    sin(a_i+a_j+a_k)
      =cos a_k sin(a_i+a_j)+cos a_j sin(a_i+a_k)
        −cos(a_j−a_k) sin a_i

gives CG=0 exactly for all k, where the linearized lower-index vertex shift G_d=4i sin(d·k/2)d acts on covariant displacements. Thus b_opt is gauge invariant and eliminating it preserves all vertex shifts. This is not merely setting the body diagonal equal to a constant-metric value at one endpoint.

Let q_ii be diagonal metric perturbations at lattice sites, q_ij at face midpoints, and v_i shift records on axial links, with ordinary staggered gradient s_i=2sin(k_i/2). The following triangular finite-range lift gives the actual squared edge records:

    h_i=w_i q_ii
    h_ij=w_i w_j(q_ii+q_jj)+2 q_ij
    h_123=−C_1..6·h_1..6+b_opt.

The seven-to-seven map is invertible at every momentum; in raw coordinates h_i(x)=q_ii(x+e_i), h_ij(x)=q_ii(x+e_i+e_j)+q_jj(x+e_i+e_j)+2q_ij(x) (with their respective staggered coordinates). It maps the usual staggered gauge δq_ii=2i s_i v_i, δq_ij=i(s_i v_j+s_j v_i) exactly to the actual lower vertex displacement after the corresponding link-center phase. All identities are polynomial in the centered w_i or raw z_i=w_i²; no nonlocal half-shift is implemented.

## 3. Exact factorization of the actual Regge Hessian

We calculate the spatial half-Einstein Regge action S_R=Σ_e ℓ_e ε_e at flat metric g. In one tetra with vertices v_0,..,v_3, B is the 3×3 length Gram matrix, Q=T B^-1 Tᵀ for T=[−1 −1 −1;I]. For hinge e with opposite vertex indices i,j and squared length X_e,

    dθ_e = [dQ_ij − Q_ij(dQ_ii/Q_ii+dQ_jj/Q_jj)/2]
            / sqrt(Q_ii Q_jj−Q_ij²).
    H^tet_ef=− (1/(2 ℓ_e)) dθ_e/dX_f.

Schläfli removes direct angle derivatives from the first variation. For the reference tetra, denominator =ℓ_e/√det g. Hence the **normalized Hessian** Hbar=√det g H is rational for rational g. Assemble the six tetra via their actual edge midpoint phases (not finite differences). The exact Laurent test factors the entire normalized matrix under the map in §2:

    L† Hbar L = FP(s) ⊕ (−1/2),

where FP(s) is the Euclidean Fierz–Pauli spatial Hessian with s=2sin(k/2):

    qᵀ FP q = 1/4 [−|s|² tr(q²)+|s|² (tr q)²
                     +2 |q s|²−2 tr(q) sᵀq s].

In 3D this normalized form is metric independent (double curl structure). Exact rational **all-momentum Laurent certificates for four specified metrics**: g=I, native g=I−J/4, diagonal anisotropic diag(2,3,5), generic rational sheared g=[[2,.2,.1],[.2,1,.3],[.1,.3,1.4]]. The 91 nonzero input coefficient entries reduce to 76 nonzero factorized entries, no residual coefficients in any case. We do not claim a proof for an arbitrary symbolic SPD g. For these metrics the optical mode is an exact separate algebraic body residual, not a correction to the long-wave dispersion. It has curvature-action Hessian −1/(2√det g), constant at every k. Thus in spatial curvature alone b_opt=0 is exactly the stationary body edge, provided no separate optical kinetic/source term is supplied.

## 4. Actual scalar density, lapse caveat

The usual vertex-lumped curvature row is C_R=c†H with centered c_d=2(dᵀ g d)cos(d·k/2); this is the actual Schläfli linearized edge curvature allocated at the two endpoints for S_R (normalization unchanged). In the six-variable constrained subspace b_opt=0, the transformed row is exactly

    C_R L_6 = 2 b(k)ᵀ FP(s) / sqrt(det g),
    b_ii(k)=g_ii,  b_ij(k)=g_ij cos((k_i+k_j)/2).

Here bᵀ denotes contraction in six metric-coordinate slots. Derivation: transform the first six components of c by the inverse triangular lift and subtract the pure staggered gauge generated by v_i=−g_ii exp(−ik_i/2)/2. The remaining metric vector is 2b. The exact Laurent certificates independently verify this identity (57 scalar coefficient entries native). For sheared g full C_R also has a nonzero optical component (8 coefficients in the native case). Therefore **merely varying b_opt as auxiliary in the full lapse-coupled action would induce a lapse² term**, not an exact local scalar multiplier. We impose the local optical constraint as a holonomic assumption, or use a locally improved lapse density eliminating the auxiliary source; the latter can be achieved by replacing the body entry c_123 by −C[:6]c[:6], leaving the other six endpoint weights unchanged. Its raw vertex weights on the cube are tr g+sum_{i<j}g_ij at 000/111, g_jk at corner e_i and its complement. They sum to the original uniform weight. Native g gives 1.5 at the two diagonal endpoints, −.25 at the six other corners. Thus **positive local lapse interpolation is not maintained by this particular correction** for arbitrary positive lapses. This is a genuine remaining microscopic condition, not a claim that the optical restriction follows from the full coupled lapse dynamics.

## 5. Finite-range inverse kinetic repair and exact two-mode spectrum

The previous onsite edge momentum no-go motivates a **real finite-range intercell kinetic**. With p canonical conjugate to q, let π be its symmetric matrix (diagonals p_ii, offdiagonals p_ij/2). Define

    N p = [ b π b − (1/2)b tr(bπ) ] / sqrt(det g).

This is a supplied inverse-DeWitt map, but the tensor b(k) is fixed by the actual reduced Regge scalar row above, rather than guessed. For native b, diagonal .75 and offdiagonals bounded by .25 imply by strict diagonal dominance all eigenvalues ≥.25 for every k. The map is a finite Laurent polynomial in staggered phases; exact parity check in raw coordinates gives 96 nonzero coefficients and maximum Manhattan displacement 3. It is not the cell-onsite matrix of the earlier no-go.

The actual reduced scalar row S = C_R L_6 and the polynomial N obey

    (N S†)_{ij}=− det(b)/(2 det(g)) s_i s_j,

a pure longitudinal staggered gauge direction, checked symbolically without division for the normalized kinetic (multiply N and S by √det g). This follows since the same double curl written with metric b gives S∝det(b)[q_b tr_b(q)−(b^-1 s)ᵀ q (b^-1 s)]/2 where q_b=sᵀb^-1 s. Hence S N p=0 whenever spatial momentum G†p=0. The linear scalar and shift brackets vanish; -H preserves the spatial momentum constraints by HG=0. Thus this finite-range linear Hamiltonian exactly preserves both independent supplied constraint generators on the constrained (optical-free) edge space.

At every nonzero momentum, vertex gauge has rank three, scalar row is nonzero and gauge independent; the two remaining physical configurations have b-transverse b-traceless gauge representatives. The two momenta can likewise be chosen transverse and traceless in the dual metric. Both physical kinetic and potential forms are positive. Their **exact doubly degenerate squared frequency** with the above normalization is

    ω²= det(b)/(4 det g) sᵀb^-1 s.

The result follows from Hbar metric independence and the Fierz–Pauli TT form; since b SPD and s≠0 throughout the punctured Brillouin torus, no extra curvature doubler survives, including Nyquist. The factor four is one overall kinetic normalization (not derived). After that factor, the common long-wave light/matter cone is g^-1 as b→g. For orthogonal g, b=g at all k, giving exact finite-momentum cone match; for native shear there is a finite-k deviation that vanishes quadratically upon refinement. 939 finite nonzero momenta each for Euclidean, native, and rational sheared metrics: maximum scalar-bracket numerical residual 6.8e−15, maximum paired frequency residual 4.0e−15, full TT Hamiltonian update residual <3.6e−15. Long-wave samples give common continuum cone in five independent directions; **finite-wavelength graviton vs Maxwell splitting remains at native g**, not claim of exact shared lattice cone. Actual metric volume and gravitational/Maxwell relative normalization remain separate inputs.

The naive alternative of integrating a tetrahedron-local DeWitt norm and then adding conventional shifts is not equivalent. Independent Euclidean controls using the actual local dihedral Hessian from normal variations, and the same fixed optical relation, show that at some momenta the scalar preservation defect reaches 1.0. In the stationary shift Schur test 63 tested modes have a null shift direction with nonzero kinetic cross term (cannot eliminate it); among the compatible remainder 72 have a negative reduced kinetic eigenvalue, worst −3.40546. These are failures of that particular raw kinetic choice, not a nonlinear-gravity no-go. They demonstrate why an exact geometric spatial Hessian alone does not select a viable time generator.

## Replay

Run `python regge_symbol.py` (exact rational Laurent coefficients, SymPy), `python tensor_dynamics.py` (exact polynomial kinetic + all-mode and long-wave controls), `python optical_constraint.py` (independent direct Euclidean dihedral variation and naive kinetic obstruction), `python transport_shape.py` (Procrustes and nonlinear twist, SciPy). Each writes adjacent JSON. No external data or earlier script import except `tensor_dynamics.py` importing the local `regge_symbol.py`. The finite-range linear kinetic construction repairs a concrete geometric obstruction, but does not derive autonomous gravitational couplings, nonlinear constraint algebra, optical holonomy restriction from a quantum microscopic law, or a measured massless gravitational excitation.
