# All three embedding brackets on a curved projective element

This is a finite-dimensional **kinematical embedding** construction, not a canonical matter or gravitational constraint derivation. It makes a positive distinction between selecting a finite invariant space of deformation labels and applying a derivative stencil to arbitrary independent vertex lapses. Continuum comparison: [Teitelboim's hypersurface deformations](https://doi.org/10.1016/0003-4916(73)90096-1).

## Exact projective construction

In 1+1 Minkowski space with metric ds²=−dY⁺dY⁻, use a parametrized spacelike arc on the parameter interval −1≤x≤1. Let Y⁺ and Y⁻ be **independent real Möbius functions** of x, without poles in this interval, with d₊=Y⁺′>0 and d₋=Y⁻′<0. This is an open part of a six-dimensional configuration manifold. Its metric q=−d₊d₋ is positive. It is generally bent, since the ratio d₊/d₋ varies with x. Each component is reconstructible from three distinct vertex samples, so use those six nodal sample values (and their canonical momenta) as coordinates. More vertices can be sampled, but are not independent physical coordinates in this control.

For a quadratic polynomial f(x), define the configuration vector field E₊[f] by δY⁺=f d₊ and δY⁻=0; define E₋[f] similarly. These fields are tangent to the Möbius family: f(x)∂ₓ is the infinitesimal right composition by a real projective map. Explicitly, for f=f₀+f₁ x+f₂ x², its matrix generator is [[f₁/2,f₀],[-f₂,-f₁/2]]. Near a configuration where a chosen chart is regular, sufficiently small deformations preserve spacelikeness and absence of poles. No global interval endpoint boundary condition is imposed, and smearing modes need not vanish at the endpoints because this is a canonical finite-parameter test rather than an integration-by-parts field action.

Use the same letters for their cotangent-lift Hamiltonians (P·V for a configuration vector field V). For fixed labels f and g, {E±[f],E±[g]}=E±[f g′−g f′]; cross signs commute. To see the Poisson sign explicitly, {P·V,P·W}=P·(δ_W V−δ_V W), and δ_g(fY′)=f(gY′)′. The x³ leading terms in f g′−g f′ cancel, so the bracket stays quadratic, giving two copies of sl(2,R).

Define D[v]=E₊[v]+E₋[v] and H[u]=E₊[u]−E₋[u]. These implement shift v and physical normal lapse N=√q u: the vector (d₊,−d₋)/√q is the unit future-pointing normal. With [f,g]=f g′−g f′, the exact three brackets are
    {D[v],D[w]}=D[[v,w]],
    {H[u],H[z]}=D[[u,z]],
    {D[v],H[u]}=H[[v,u]].
The Hamiltonian smearing held fixed here is the **densitized** lapse u. Indeed (N M′−M N′)/q=u z′−z u′; the mixed bracket gives the associated weight-dependent action on u, not the continuum formula for a field-independent scalar N. This difference is essential. The construction is an exact finite truncation of the deformation kinematics on a restricted curved family, with no independent normal displacements at every vertex, no reciprocal matter Hamiltonian, no dynamical ADM solution, and no claim that a piecewise-linear mesh is projective. The noncommutative bracket survives away from straight embeddings without inserting an explicit curvature term.

## No-go for the earlier fixed-stencil prescription with arbitrary site labels

Conversely, consider independent nodes Y_j in 1+1 with d_j=Σ_k L_jk Y_k spacelike, fixed real linear stencil L, and n_j the local unit future normal. Let the generator fields be δ_D[v]Y_j=v_j d_j, δ_H[N]Y_j=N_j n_j for arbitrary nodal labels. If j≠k and L_jk≠0, choose v=e_j,w=e_k. The D–D Poisson-bracket generator at j is L_jk d_k; it has a nonzero normal component if d_k is nonparallel to d_j. Similarly for v=e_j,N=e_k, {H[N],D[v]} at j is −L_jk n_k, acquiring a tangential component for a nonparallel pair. The other terms vanish at j by the chosen support. Thus pure shift–shift and scalar mixed grading for all site labels requires all coupled tangents to be parallel, precluding bent meshes with connected stencils. This no-go is only for the specified local generator fields and fixed linear stencil; it does not exclude moving labels, dependent projective samples, nonlocal spectators, or modified finite structure functions.

The exact replay reconstructs curved rational embeddings from three vertices, propagates projective generator fields, and checks all three Poisson brackets and a bent-stencil counterexample using rational arithmetic.
