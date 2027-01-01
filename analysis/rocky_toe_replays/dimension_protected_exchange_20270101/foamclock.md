# Flat null foam and the exchange clock: exact delay repair, global cone mismatch and a new refinement bound

Extends hingeclosure.py's regular equal-null d=4 reflection foam (the ideal regular tetrahedral tessellation {3,3,6}), and clockcal.py's minimal forward tetrahedral SIC spinor/spin-one walk with shared speed 1/3. Relevant established mathematics: Fominykh et al., https://arxiv.org/abs/1502.00383; scattering quantum walks https://arxiv.org/abs/quant-ph/0312062. The following are new calculations in the native signed-star model, not a derivation of cosmological singularity dynamics or ordinary spacetime from hyperbolic tessellation alone.

## 1. A global additive tick exists, but equal local tick normalization does not

In ray coordinates G=I_4-J_4 and the four integer reflections S_i fix each ray except i, replacing ray_i by sum_(j!=i) ray_j-ray_i. Every frame F formed by products of S is Lorentzian: F^T G F=G, and (S_i S_j)^3=I. Choose a global time normalization in the initial rest frame so each of the original rays travels one unit of spatial length in one unit of time; the original spacetime directions are (1,n_i), n_i=(±1,±1,±1)/sqrt(3) with positive product. Then the reflected ray coordinates yield global time h_i=sum_a F_ai and spatial displacement x_i=sum_a F_ai n_a. Every h_i is a positive integer and |x_i|=h_i (future null). At the adjacent reflected chamber, the incoming shared rays keep heights 1 and the reflected ray acquires h_i=2, x_i=-2n_i.

A global linear additive time functional assigning all four rays in the first chamber the same unit tick must therefore assign the new ray two ticks. Even allowing a separate scalar normalization per cell while requiring its four rays to have equal tick value cannot fix this: the shared rays lock the scalar between neighbors, yet the reflection doubles the remaining ray interval. This is an exact clock incompatibility even though the geometry has zero hinge deficit. It presupposes a global inertial additive time and equal-direction local count; more general nonlinear time labels have not been excluded.

In fact the positive integer global tick budget is unbounded. Along P=(S_0 S_1 S_2)^2, P=I+N with N³=0, 1^T N=(6,9,12,0), 1^T N²=(18,18,18,0). Thus after m repeats the exact global ray heights are

    (9m²-3m+1, 9m²+1, 9m²+3m+1, 1).

They diverge quadratically with m, so a fixed-depth delay budget for these particular null traversals cannot represent all frames in one chosen global additive clock. This does not require curvature or a topologically nontrivial global holonomy; it arises within an exactly flat unfolding with local frame changes. A more efficient counter can store the duration in fewer bits, but does not shorten the actual null travel time.

The full reflection ball through radius six demonstrates how angular propagation possibilities improve while clock cost increases:

| radius | distinct frames | distinct rays | largest h | inradius of convex hull of global unit directions x/h |
|---:|---:|---:|---:|---:|
| 0 | 1 | 4 | 1 | .333333 |
| 1 | 5 | 8 | 2 | .577350 |
| 2 | 17 | 20 | 3 | .816497 |
| 3 | 47 | 44 | 5 | .870388 |
| 4 | 119 | 104 | 9 | .927173 |
| 5 | 287 | 236 | 15 | .942809 |
| 6 | 677 | 548 | 26 | .962250 |

The integer frame/ray counts and norm identities are exact; inradii from numerical convex hulls. This census concerns directions available in the angular reflection ball, not a physical network that can choose any ray in one step from every point. In particular treating normalized x/h as new unit links requires subdivisions not present in the original finite simplices.

## 2. Honest unequal-duration delay lines preserve the exact shared spinor and spin-one clock

A constructive repair of unequal durations (not of the geometry itself) is possible. For each homogeneous local frame, put a separate coherent cyclic delay line of h_i stages on outgoing direction i. On stage-zero amplitudes apply the original SIC spinor coin C2 or spin-one triplet coin C3 from clockcal.py; intermediate stages are transported without coin scattering. Each actual global tick advances one stage and moves spatially by x_i/h_i, a geometrically unit-speed null displacement. The traveling degree is a reversible stage register; the total spinor coin dimension is sum h_i, spin-one dimension twice that. For the first reflected neighbor, the longer path can be realized by two literal unit steps along -n_i, already among the radius-one directions. For deeper rational directions this uses supplied subdivisions of the reflected rays and, for a homogeneous Bloch comparator, translation-invariant copies of their delay lines. These are not yet derived from the foam adjacency or a single global unitary gluing across all chambers.

With s_i=exp(-ik dot x_i), an eigenstate's stage-zero amplitudes satisfy the exact recurrence

    lambda^(h_i) psi_i=s_i (C psi)_i.

The intermediate amplitudes are recovered by the deterministic shifts. This is the standard scattering/edge delay mechanism with actual integer duration, not a fractional frame-time fit. Eliminating stages or applying the polynomial determinant lemma directly gives the characteristic polynomials

    chi_2=prod_i(lambda^h_i+s_i) (a²-b dot b),
    chi_3=prod_i(lambda^h_i+s_i)^2 a(a²-b dot b),
    chi_0=prod_i(lambda^h_i+s_i) a,

where a=1-(1/2) sum_i s_i/(lambda^h_i+s_i) and b=-(1/2) sum_i s_i n_i/(lambda^h_i+s_i); n_i in these last formulas are the original tetrahedral local labels in the chosen frame. The spin-one determinant is a(a²-b dot b) by spin-one generator algebra; chi_0 is the matched scalar delay walk. Thus for **arbitrary positive integer directional durations**, including at apparent poles by polynomial identity,

    chi_3(lambda)=chi_2(lambda) chi_0(lambda).

The same-exchange spectral relation survives honest unequal-duration scheduling exactly, with no independently adjusted matter/light clock. It does not remove the scalar bands or prove local Gauss constraints. Our construction has commuting fixed Bloch phases and supplied reciprocal carrier delays; it does not contradict the noncommuting gauge obstruction in gaugeclock.py.

Actual unitary simulations on four frames with delay patterns (1,1,1,1), (2,1,1,1), (2,3,1,1), (2,3,5,1), dimensions 4/8, 5/10, 7/14, 11/22, show maximum unitarity residual 1.73e-15, entire polynomial factor residual 1.49e-11. The latter compares growing characteristic coefficients numerically; the proof is exact.

## 3. Shared clocks are not yet a global cone invariant

At small k and omega, the spinor delay dispersion is the generalized eigenvalue equation

    [omega sum_i h_i E_i - sum_i (k dot x_i) E_i] psi=0,

with E_i=(I+n_i dot sigma)/4, the exact SIC effects. It is just the Lorentz-transformed **local effective cone of speed 1/3** rather than a universal cone invariant under the geometric null metric. Each chamber's rest axis is t_C=F_C (1,1,1,1)/sqrt(12) in ray coordinates. Adjacent axes have exact Lorentz inner product -5/4, sinh(rapidity)=3/4, and relative speed 3/5. This is larger than the effective excitation speed 1/3.

For the first reflected frame, its natural rest axis moves with velocity -(3/5)n_0 relative to the initial. The two physical effective velocities along the original ray n_0 are given by ordinary Lorentz transformation of ±1/3,

    (-3/5+1/3)/(1-1/5)=-1/3,
    (-3/5-1/3)/(1+1/5)=-7/9.

Both point backward in the original spatial frame. Thus a positive local frequency sector cannot be identified with a common inertial positive-frequency choice for all geometric boosts. This is a medium-cone Doppler effect; it is not backward-in-global-time propagation, since all physical delay stages still move toward future null time. The actual Bloch delay simulations obtain both limiting eigenvalues exactly to numerical precision for this adjacent axis and converge quadratically in generic directions on deeper frames.

A stronger scalar-lapse obstruction is algebraic. If a subluminal isotropic null tensor with speed v_C is assigned in each cell's rest frame, its conformal class can be represented by G plus a nonzero rank-one term proportional to t_C-flat tensor t_C-flat (with coefficient depending on v_C). If two such tensors for distinct rest axes were conformally equal, evaluate on the common two-dimensional Euclidean space perpendicular to both axes: their conformal factor must equal one. The rank-one terms would then agree, forcing equal axes up to sign, unless both coefficients vanish (v=1, the geometric null cone). Hence independent scalar lapse changes in adjacent chambers, while maintaining local isotropy in each, cannot repair their cone mismatch. The tetrahedral future ray cones themselves also have disjoint interiors across a shared facet, since they are distinct ideal tetrahedral chambers; a nonzero full-dimensional common propagation cone cannot fit both if only the corresponding four directions are available at every event. A global walk may instead access a union of directions from incident chambers, or carry a preferred medium frame whose required local velocities become anisotropic. We have not constructed either globally.

## 4. Adding angular directions can *split* the shared maximal speed

The previous tetrahedral positivity bound extends to any number of prescribed unit directions, even a densely refined angular set. Let the projected velocity operators on spin-j be v J_a, with Hermitian angular momentum matrices and convention J_a maximum eigenvalue j (for j=1/2 we use sigma=2J_a instead and quote speed in the usual Weyl normalization). Let E_i be any positive effects summing to identity, with velocity matrices V_a=sum_i n_ia E_i. Then

    sum_a tr(J_a V_a) = v j(j+1)(2j+1)
                       = sum_i tr[(n_i dot J) E_i]
                      <= j (2j+1).

Here n_i dot J<=j I and tr E_i>=0. Hence v<=1/(j+1), i.e. projected maximum physical group speed vj<=j/(j+1). With Pauli normalization the spinor bound remains 1/3 for ANY number of unit one-tick directions, even an infinitely fine angular limit if the corresponding positive operator integral exists. The spin-1 upper bound is 1/2, not the tetrahedral 1/3. Saturating the trace inequality forces all E_i supported on the top helicity eigenline along its respective n_i. Rank and geometric design then constrain attainability. This argument does not require distinct ordered step differences; it requires the shift/coin architecture with positive directional effects, not every conceivable coherent walk with cancellations between different trajectories.

Already the radius-one reflected direction union n_i and -n_i (the cube vertices, a spherical 3-design) attains the spin-one 1/2 bound. For spinor take E_i=(I+n_i dot sigma)/8; their sum is identity and first moment sigma/3. For spin one let P_i=[(n_i dot J)^2+n_i dot J]/2, the top spin-one rank-one projector. Set E_i=3P_i/8. The cube's antipodal symmetry kills odd moments, and average n_i n_i^T=I/3. Consequently sum E_i=I and sum_i n_ia E_i=J_a/2 exactly. Both can be dilated to actual 8-mode local reflection walks using one forward direction per tick and rank-one effects. Both use the minimum physical dimension within this all-eight-direction separate-shift architecture; yet their largest attainable speeds differ. Thus finer direction refinement and a minimal-carrier/max-speed principle do not automatically preserve common matter/light velocity beyond the original tetrahedral ansatz. The new normalized directions are unit subdivided links; the original reflected rays had differing physical durations, as addressed separately above.

The code actually diagonalizes the cube walks on 20 random directions at each of four decreasing k norms, and recovers 1/3 versus 1/2, with maximum slope errors at |k|=.01 of 1.23e-6 and 6.28e-7 respectively. It supplies no interaction that dynamically selects a slower spin-one sector or makes the speeds couple/renormalize to a common value.

## 5. Replay and physical boundaries

Run OPENBLAS_NUM_THREADS=1 python foamclock.py (NumPy, SciPy). Exact integer null/reflection/frame identities, complete frame ball through radius six, analytic parabolic clock growth checked to m=1000, full asynchronous spectral polynomials and generalized velocities, actual cube effect compressions and Bloch walks. All assertions pass. We do not claim a globally scheduled quantum walk across the hyperbolic ideal-cell interfaces, physical causal cone restored, emergent spacetime dimension generally, gravity field equations, or experimentally established TOE. The useful positive result is that relative same-exchange spectral matching is compatible with genuinely unequal integer null travel times; the negative results delimit what that matching does not guarantee globally and under angular refinement.
