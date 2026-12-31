# Exchange count, geometric records and spatial volume

Run **python verify.py** here with NumPy and SciPy. It runs eight checks and writes [results.json](results.json). Baseline [91bbce758](../lapse_consistency_20261231/README.md), parallel [e11c9ab5e](../torus_code_and_local_clocks_20261231/README.md), and [Pass 13164](../../toe_pass13164_grains.py).

**Claim.** For forward three-dimensional bistellar growth, one tick is exactly one additional independent equilibrium stress in an auxiliary generic framework. There is also an explicit independent binary loop record for every tick. The conversion to spatial volume depends on curvature and metric. This is a candidate microscopic definition of exchange, not a derivation from the reduced swap channel (Life L1316) or a measurement of physical time.

## The clock can be read from a single slice

Let U,E,T count vertices, edges and tetrahedra of a closed triangulated three-manifold. Its triangles number 2T, so E=U+T. Start from a known seed. Allow stellar insertion A (1 to 4) and replacement of a shared face by a missing diagonal B (2 to 3).

| move | change U | change E | change T | change E-3U | change E-4U |
|---|---:|---:|---:|---:|---:|
| A | 1 | 4 | 3 | 1 | 0 |
| B | 0 | 1 | 1 | 1 | 1 |

Thus N = change(E-3U) = change(T-2U) counts both kinds equally. It is additive over disconnected components and independent of scheduling. Inverse moves subtract one. A move and its inverse prove that the total unsigned activity cannot be recovered from the slice. The growing sector and a known origin are assumptions. This is a count of capacity, even when all registers are empty.

### Why the coefficient three has content

Realize the graph with auxiliary generic coordinates in ordinary three-space. Crossing edges are allowed. The rigidity matrix maps vertex velocities to half the squared-length derivatives. A tetrahedron fixes a rigid motion, and adjacent nondegenerate tetrahedra agree on three noncollinear points. Propagation through the dual graph gives rank 3U-6 on a connected closed mesh. The left kernel therefore has dimension E-3U+6. Every move adds exactly one dimension. These coordinates certify a graph property and need not isometrically realize the equilateral torus.

Both moves complete a K5. Its affine dependence w satisfies sum w=0 and sum w_i x_i=0. The edge weights w_i w_j balance at each vertex. They have a fresh nonzero edge, so the successive stresses are independent by triangularity. Previous stresses extend by zeros. [stress.py](stress.py) builds integer witnesses using the moment curve, independently checks the ranks 90 to 122, and exhibits nonorthogonal stress vectors. Reversing three commuting moves gives the same span but changes a Gram-Schmidt basis. Locality of the raw stresses does not imply orthogonal quantum modes.

Remove a local scale as well by adjoining columns (s_i+s_j)|x_i-x_j|². The resulting matrix is column-equivalent to rigidity in dimension four at (x,|x|²). Indeed |x_i-x_j|²=2x_i dot (x_i-x_j) - (|x_i|²-|x_j|²). [conformal.py](conformal.py) gives a maximal rank certificate modulo 1000003 on the seed, with 10 rigid motions giving the upper bound over the reals. An A insertion adds four independent rows for generic lifted coordinates (five noncospherical points), B adds no rank once rigid. The remaining dimension E-4U+10 therefore counts only B increments. This separates scale and shape at the level of dimensions. Propagating gravitons require further dynamics.

Dimension check. In dimension two a diagonal flip changes no edge count. In dimension four a 3 to 3 move leaves the graph unchanged. In higher dimensions a move replacing three facets by d-1 facets also leaves the graph unchanged for d>=4. Three dimensions allow all elementary forward moves to register on this edge-based clock. This does not select the dimension of Nature.

### Encoding real records

[records.py](records.py) places a binary variable on every edge. Toggle the ten edges of the completed K5 to record a one. Each vertex has even parity, and every move has a fresh pivot. Decoding in reverse order is exact given the growth log. A coherent implementation moves the input qubit into a fresh zero pivot and uses it to control X on the other nine edges. This is an isometry on the prepared subspace, reversible with ancillas. The B moves of one block have distinct controls absent from the other masks, so their gates commute even with shared targets. The 3,698 masks are independent. All 4,096 initial twelve-bit words are distinct. Their minimum Hamming weight excluding zero is four, also the full-history minimum since every word is an even-size even-degree simple graph. A phase error on a physical edge can act within the code, so this is not a distance-four quantum code. The input state and empty edges are resources. Independent record capacity alone creates no entropy.

## A local rule generating arbitrarily long growth

[growth.py](growth.py) builds the Csaszar torus from translates of 013 and 015 mod seven. The face-dual graph is the Szilassi graph. Triangulate the product with a three-edge circle by the ordered staircase in each prism. The closed three-torus starts with (U,E,T)=(21,147,126). [winding.py](winding.py) transports integer lattice displacements across each move. The two base periods are (7,0),(-2,1) and the third is vertical length three. All 11,648 final triangles close and the normalized period matrix stays the identity. Old edges persist. The dual graphs describe the same surface. Dualization by itself creates no volume.

Mark a tetrahedron ABCD whose four face neighbors have distinct opposite vertices. Insert X. Keep XBCD. Flip two or three old faces containing A, each with the tetrahedron across it. Each new diagonal joins X to a distinct old opposite. The old neighbor tetrahedra and participating children are distinct. The retained child has opposite vertices drawn from the old four plus at most one copy of A, hence again four distinct neighbors. This proves indefinite eligibility, with no lookahead. All 504 initial choices of cell and omitted vertex give identical final cells under forward and reversed three-flip order. The block is a partial update order. It does not establish the full hypersurface deformation algebra.

Use a common fixed edge length. Write theta=acos(1/3)/pi and D=sum_edges(2-degree*theta), the integrated angular deficit in units of pi without edge length. Then

    D = 2U + (2-6 theta) T
    c = 3-6 theta = 0.6490406878163562
    N = c change(T) - change(D).

Every A adds p=3c-1, every B removes q=1-c from D. Carry only a residual r, initially zero, with the marked cell. Insert once and pay down the residual by B moves while r>=q. Since 2<p/q<3 the rule always uses two or three B moves and returns r to [0,q). No tick number enters eligibility. The curvature balance objective, active cell, ordering of eligible faces and orientation of growth are supplied. Exact balance indefinitely needs an ideal real residual or growing arithmetic precision. The simulation uses doubles. Arbitrary marked-cell scheduling is not shown to be isotropic.

After b complete blocks B count=floor(bp/q). The volume per exchange in tetrahedron units approaches 1/c=1.54073545584. At block endpoints the deviation from N/c is less than q/c=0.540736 tetrahedra. More generally this limit follows iff change(D)=o(N). A-only growth gives three and has extensive curvature drift. Total signed deficit can hide large fluctuations.

| 1,000 blocks | ticks | final T | graph diameter | maximum edge order | RMS deficit / pi |
|---|---:|---:|---:|---:|---:|
| Keep same base | 3698 | 5824 | 2 | 1006 | 9.599 |
| Omit oldest vertex | 3698 | 5824 | 56 | 9 | 0.516 |
| Sample low-load stars | 3698 | 5824 | 56 | 9 | 0.518 |

Diameter here uses unit graph edges. A macroscopic three-dimensional distance law has not been established. Sampling uses a global list and serves only as a control.

## Let the metric move

[embedding.py](embedding.py) fixes unit boundary lengths and solves the symmetric interior Regge equation m deficit = Lambda dV/dl with the boundary term understood. This follows by Schlaefli cancellation for the length-deficit action minus Lambda V. A has four equal radial edges, B one axial edge. The new total volumes are sqrt((l²-1/3)/3) and l sqrt(3-l²)/4. At zero source l=sqrt(3/8),sqrt(8/3) give flat subdivisions preserving physical volume exactly. At Lambda=0.01 the local changes are +0.00022076 and -0.00080690. The opposite signs persist for small positive source because the deficit derivatives have opposite signs and the linear response is V'²/(m deficit'). This is a three-dimensional local boundary calculation, not time evolution of a four-dimensional Einstein solution. It falsifies unconditional volume creation. It does not fix the prior lapse obstruction.

## Rates and quantum checks

At fixed tetrahedron volume v and spatial volume V=vT, postulate a homogeneous expanding background dV/dtau=3HV. Then the finite-window count identity gives the coarse relation

    (dN/dtau)/V = 3c H/v - (dD/dtau)/V.

For the bounded carry the endpoint error relative to the first term is bounded by q/(c change(T)). The maximum observed in disjoint 100-block intervals is 0.0824 percent. H tracking is conditional on proper-time expansion and identifying an acceleration scale with this rate density via a dimensional conversion. If v varies, subtract c (dv/dtau)/v² as well. Constant event density per spacetime volume instead produces a constant rate per spatial volume. These hypotheses differ.

[rate.py](rate.py) reuses the [four sky bins](../../toe_pass13164_sky.py). Suppose D/T=d(1+z)^2 for a fixed-shape curvature dilution control, V proportional to (1+z)^-3. Then dN/dT=c-d(1+z)^2/3. The two-parameter fit A H [1+b(1+z)^2] gives b=-0.03874, d=0.07542. Leave-one-out summed squared standardized errors are 3.17 for this model, 6.31 for sqrt(H), 9.56 for H. But the fit requires dT/dN>5/3 above z=0.397, outside even the most insertion-heavy sustained two/three-flip blocks. Above z=2.54 it exceeds three, impossible for any forward mixture. The curved fit cannot validate the proposed scheduler. Four partly digitized bins with independent errors assumed are exploratory. No cosmological parameter is predicted.

[quantum.py](quantum.py) uses the actual nonlinear conformal solver at fixed G=0.05 for two coherent translation choices per register. Every branch has the same total mass. Integrate K/(12 pi G) from V=1 to 2 and exponentiate the branch phases. The mixed phase converges to -0.00042963033 and concurrence to 0.00021481516. A square root of total mass alone is constant in this control. The result tests spatial response for fixed branches, with no quantized source motion. The periodic Fourier box and the growing simplicial torus are distinct models.

For a nonzero mode along z, the three transverse conditions and trace leave two independent amplitudes. Supply the standard oscillator form (P²/V+V^(1/3) X²)/2 in dimensionless units. Time-order the parallel calibrated square root f(E)=4(sqrt(4+E)-2) for the pair or independently. From product vacuum the shared map yields reduced linear entropy 0.0000052081 at cutoff ten and 256 steps. The additive map remains separable to rounding. Both preserve norm. These polarizations were supplied through the continuum constraints. No microscopic spin-two derivation or causal quantum gravity claim follows.

## External context

- [Dittrich and Hoehn, Canonical simplicial gravity](https://arxiv.org/abs/1108.1974) on varying phase spaces and constraints.
- [Bahr and Dittrich, Improved and Perfect Actions](https://arxiv.org/abs/0907.4323) on discretized gravity and gauge symmetry.
- [Three-dimensional triangulation phases](https://arxiv.org/abs/hep-lat/9512016) on geometric diagnostics beyond volume.
- [Lam and Pinkall](https://arxiv.org/abs/1702.04019) on conformal and isometric deformation correspondences.
- [Unimodular boundary time](https://arxiv.org/abs/2610.03479) uses enclosed four-volume, distinct from the spatial count here.
- [Alcock](https://arxiv.org/abs/2609.38796) for the redshift data provenance and caveats.

No priority claim. The principal open test is to derive the sign, curvature feedback and metric scale jointly from an exchange interaction.
