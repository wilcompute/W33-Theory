# Exact frame-conditioned boost equivalence, null-star rest frame and flat Wigner phase

This pass tests local Lorentz frame equivalence of the previously selected K5 signed-tree vacuum and its six bivector channels. Builds on `signature.py`, `nullglue.py`, `orientaction.py`. Established context: [Wigner's representation paper](https://webhomes.maths.ed.ac.uk/~jmf/Teaching/Projects/Poincare/Wigner.pdf), [finite-dimensional nonunitary Lorentz and infinite-dimensional unitary representations](https://doi.org/10.1093/acprof:oso/9780199662920.003.0019). We distinguish passive frame redundancy, operational transformations and physical spacetime holonomy. None are automatically equivalent.

## 1. The null tetrahedron selects a rest normal, even from projective rays

Let D be the reduced K5 incidence and choose any four-negative-spoke minimum, A=D diag(z) D^T, g=A^-1. Point the four spoke vectors k_i from the distinguished apex towards the base (globally reverse all vectors if desired). Exactly,

    g(k_i,k_j)=0 if i=j, -1/3 otherwise,
    n=(sum_i k_i)/2, g(n,n)=-1, g(n,k_i)=-1/2.

The unit n is not merely a coordinate label; it is the physical normal constructed from the chosen null-frame records. All 24 permutations of the four rays act by isometries preserving n; 12 even permutations are proper orthochronous. More strongly, retain only the unscaled positive projective rays. If representatives r_i=lambda_i k_i are chosen, put G_ij=-g(r_i,r_j). The unique positive renormalization factors restoring all mutual cross-Gram entries -1/3 satisfy

    a_0 = sqrt(G_12/(3 G_01 G_02)),
    a_j = 1/(3 a_0 G_0j).

This reconstructs n exactly, as tested across 50 independent projective rescalings and all 5 apex choices. A Lorentz transformation permuting rays up to scaling must have all scale factors one (mutual Gram products fix pair factors), so there is no continuous boost stabilizer of this physical finite direction set. A continuous boost can *carry the normal and rays to a new frame*, not preserve the recorded ray set. A rotation mixture does not erase this rest vector. There is also no invariant probability measure over classical future unit normals under all boosts: rapidity r=atanh(n_x/n_0) shifts by any boost parameter along x, so its marginal would be a translation-invariant finite probability on the real line, impossible. This does not forbid a gauge redundancy with unobservable normal labels or a continuum/infinite-register relativistic state; it rules out interpreting a finite physical null-ray record as an exactly invariant Lorentz vacuum simply by ignoring its amplitudes.

## 2. Exact boost redundancy of the determinant state

All four-edge occupation amplitudes of the K5 tree Slater state are reduced incidence minors. Under an invertible common row-frame change B they multiply by det B, so the normalized state is unchanged up to global phase. In particular 1,500 exact minors agree under twelve rational boosts. Binary signed record phase measurements also remain unchanged, since they depend on occupied edge labels. In a passive frame change, transform bivectors by wedge² B and curvature bilinear by its inverse congruence; every unnormalized plane curvature R(d_i,d_j,d_i,d_j), and therefore every corrected pair phase of orientaction.py, is identical. This is a genuine frame-coordinate redundancy of the encoded determinant observables. But it acts *trivially* on the finite normalized tree state, not as an active physical boost of its local excitations.

## 3. Fixed-fibre boost no-go and exact positive varying-fibre repair

In principal Lorentz coordinates let eta=diag(-1,1,1,1), H=exterior² eta. With orientation wedge bilinear W (symmetric complementary-pair signs), the Hodge matrix J=W H has J²=-I. For a proper boost B with rapidity log m (m>1), T=exterior² B obeys T^T H T=H and TJ=JT. Nevertheless its Euclidean singular values are exactly m,m,1,1,1/m,1/m. It is not a unitary matrix on the same finite positive-norm six-dimensional Hilbert register. A positive definite fixed invariant norm is impossible, since an eigenvector with eigenvalue m would have to preserve norm. More generally finite-dimensional unitary representations of the connected noncompact simple Lorentz group are trivial.

A heralded physical operation implementing this linear T up to normalization must have successful Kraus operator cT with |c|<=1/m. The maximum unnormalized filter uses K=T/m, the inverse uses T^-1/m. Even a flat boost followed by its exact inverse then has successful combined operator I/m², state-independent success m^-4. At m=2 this is 1/16; at m=30, 1/810000. An attempted deterministic channel implementing all normalized pure-state transforms fails trace-distance contraction: contracting and expanding eigenvectors v-,v+ are orthogonal, and input v- versus (v-+v+)/sqrt2 have distance² 1/2; after normalization the transformed distance² is m^4/(1+m^4), strictly larger. Thus a postselected boost/inverse history carries observable resource cost even though its formal holonomy is trivial. It cannot directly be interpreted as a pure frame-gauge redundancy. These obstructions concern fixed finite positive state spaces, not the usual relativistic field representations on larger Hilbert spaces.

There is a constructive exact escape if the normal varies as part of the state of the reference frame. For every unit future n, use the positive inner product on vector components

    h_n=eta+2(eta n)(eta n)^T.

In its rest frame h_n=I; exterior² h_n is positive on bivectors. With n'=Bn,

    B^T h_(n') B=h_n,

so T is an exact isometry BETWEEN these two Hilbert fibres. Take the canonical rotation-free boost L(n) from reference e0 to n and encode using C(n)=exterior² L(n)^-1. The physical positive-norm matrix between the encoded fibres is

    U(B,n)=C(Bn) T C(n)^-1.

It is exactly orthogonal and commutes with the rest-frame J; equivalently it is the two-form representation of the Wigner little-group rotation. It satisfies composition U(B2,B1 n)U(B1,n)=U(B2 B1,n). No heralding loss occurs. For a pure boost from rest it is identity in these adapted coordinates: all boost dependence is in the normal label. This is a finite, positive, unitary *fibre* transport, not a finite unitary noncompact group representation on a single fixed fibre. A complete physical encoding must retain or gauge away normal labels and explain how transitions and changes of h_n happen. The labels range over a continuum if all boosts are admitted.

## 4. Exact normal-history phase in flat Minkowski space is not spacetime curvature

Use rational rapidity controls B_x(log 2), B_y(log 3), start at rest, and return the final normal to rest by inverse canonical rotation-free boost L(n2)^-1. This is a closed path of normal directions, not a spatial loop of a Levi-Civita connection. The product is precisely

    R = L(n2)^-1 B_y(log 3) B_x(log 2)
      = diag(1, [[35/37,-12/37,0],[12/37,35/37,0],[0,0,1]]).

On a circular electric bivector state the phase is 35/37-12i/37, angle -0.3302973548. The exact three-step fibre transport reproduces exterior² R. Spacetime Riemann curvature of the background is zero. Twelve such noncollinear rational boost loops were verified exactly. The phase is the established Thomas-Wigner rotational response of normal history (noncommuting boosts), not an induced gravitational curvature energy.

By contrast a passive relabeling of a flat physical plaquette with four independently chosen local frames gives endpoint-ratio links B_j B_i^-1; the four-product telescopes to identity, also after the positive fibre encoding. For prescribed nonflat Lorentz links, independent local frame changes transform each link by endpoint conjugation, and its loop by conjugation at the starting frame; exact test trace on the bivector representation is 85/18 in both choices. The prescribed nonflat loop here is algebraic, not an identified gravitational spacetime. These tests isolate a necessary distinction: store/derive which loops are actual physical parallel transport and which loops are just changing clock/observer reference normals. A phase from the latter can be nonzero even on a flat physical metric.

## Scope, replay and next targets

Run python boost.py. 120 exact null-ray permutations, 50 projective rescalings, 1500 exact determinant-minor tests, 15 fixed/varying-fibre boost controls, 12 exact Wigner loops, and flat/nonflat link covariance controls. The remaining task is to derive local normal changes as gauge (rather than a measurable physical rest field), distinguish reference-history and physical Riemann holonomy dynamically, and obtain the first-class spacetime deformation constraints. The mathematical composition law for fibre transports and gauge covariance are not by themselves the Hamiltonian hypersurface-deformation algebra. No physical Lorentz-covariant continuum action, gravitational dynamics, photon cone, or coupling is claimed from this construction.
