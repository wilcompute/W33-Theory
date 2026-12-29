# Evidence and failure modes

Base commit e0353d0bd. The most recent parallel work available at the start was the [13120 report](../../PASS13120_ROUND.md) and the empty 13121 reservation. The previous [two-colour experiment](../trapped_exchange_20261228/README.md) and [loop obstruction](../exchange_return_gravity_20261228/LOOPS.md) motivate measuring a signed response. Changing to a signed coframe action does not fix the earlier positive heat-trace model. Earlier [causal spectral tests](../../2026-11-19_causal_spectral_eight_homerun_gates.md) also caution that a causal order alone leaves geometric inputs undetermined.

## Cross-checks

Each script has a same-name JSON output except clock.py, a helper used by nonlinear.py. Numbers below are simulation errors or algebraic ranks, with no interpretation as measurement uncertainties.

| Script | Check | Outcome |
|---|---|---|
| bonds.py | Exact unitary vs analytic entropy, then reference inversion for 31 signed amplitudes | Peak absolute errors 1.25e-16 and 1.45e-9 |
| witness.py | Read three torsion invariants through polarization on 24 plane derivatives | Peak absolute error 1.05e-9 in selected combination |
| select_form.py | Exact infinitesimal rotation or boost constraints on the 16-component symbol | Rank two in coefficient space. Gravitational symbol kernel 10 away from the cone and 12 at sampled null momenta |
| feedback.py | Vary the harmonic clock as well as the metric | Lost source test below |
| nonlinear.py | Positive and reflected metric, noncommuting local rotations or boosts, ten metric variations with clock already chosen | Relative errors 1.81e-4 and 1.79e-4 at 96² |
| ports.py | Differentiate the coframe action directly in ten independent exchange directions | Relative error 7.32e-5 at 96² |
| four.py | Four-coordinate local variation on nine independent stencil centers, ten directions each | Relative error 7.08e-6 at spacing 0.005 |
| source.py | Scalar matter derivative against the stress tensor, 64 cells times 32 ports | Max absolute error 2.31e-14 |
| newton.py | Static two-potential Hessian from the port action, wave vector (1,2,−1) | Potential ratio within 1e-6 of one for all grid sizes, coupling depends on normalization |
| history.py | Two finite static history states with current-selected traversal | Ground-state residual below 1e-12 |
| albert.py | Projected curvature, metric and cubic preservation | See below |

## What the numerical comparisons do

The torsion path takes first derivatives of a coframe and uses complex-step differentiation of the resulting action. The reference path computes Christoffel symbols, Ricci curvature and the Einstein tensor from the metric and contracts with the induced metric perturbation. Both paths share the port map and derivative stencil. Independent algebraic expressions avoid using one curvature code as its own reference. The finite-difference action has residual frame dependence. In the Euclidean 96² example a local rotation changes the integrated first invariant by 0.295 but the selected combination by only 7.67e-7.

| 2D periodic grid in four dimensions | Relative variation error from ports | 4D local spacing | Relative local error |
|---:|---:|---:|---:|
|12²|0.004619|0.08|0.001803|
|24²|0.001171|0.04|0.0004525|
|48²|0.0002928|0.02|0.0001132|
|96²|0.00007318|0.01|0.00002832|
| | |0.005|0.000007079|

The first two columns use periodic fields depending on two coordinates with all tensor components available. The last two use fields varying along all four coordinates. Only the central site and its eight immediate neighbours see a central change in the first-derivative action. Their contributions use the complete radius-two stencil. Outer derivative entries are unused. This is a local field equation check, without a global four-dimensional evolution. The port tests use the known differential of the ideal calibrated inversion. The four-dimensional check starts directly from the amplitudes. None of the variation tests differentiates noisy entropy estimates.

## A source that the harmonic clock misses

Let θ be a closed covector minimizing the positive record cost in a prescribed winding class, so $∂_μ(K^{μν}θ_ν)=0$. The auxiliary clock implementation uses a forward gradient and its discrete adjoint. If J is set equal to Kθ, then $Wθ=-Kθ$ and the clock is harmonic for W too. The problem appears when θ is eliminated **before** variation.

Linearize around K=identity and θ=t, the first basis covector. For momentum k and $B=δK$ one obtains $δθ=-k(k^TBt)/(k^Tk)$ with Euclidean denominator. Differentiating W gives a linear map P from B to the densitized inverse metric variation. On the Lorentzian null cone, the harmonic condition implies $k^TδW t=0$ because $k^TWk=0$ there. Thus the source dual to that contraction is invisible. It annihilates infinitesimal coordinate changes, as verified exactly. It is in the full Einstein symbol image for the examples, and outside the image attainable by that symbol acting on the restricted metric variations.

For momenta (1,1,0,0) and (5,3,4,0), P has rank 9 and the pulled-back quadratic form has rank 3 compared with 4 for the full form. The two physical vacuum polarizations are still present. Windows also checked (3,2,2,1) and (13,3,4,12). The independent-current port construction avoids this loss by permitting all ten variations at fixed current. Neither test rules out harmonic gauge as a coordinate choice after varying the full theory.

## A finite clock, with limitations

On a cut ring of eight sites, each link has two exchange channels and the same signed net current. Its sign selects the next neighbour. The two amplitudes set a gate generator, and the propagation constraint sums squared differences between successive state vectors after the gate. Reversing the current reverses the traversal. The static state contains all eight conditional states, indexed by completed steps. Local impurity can decrease. It is unsuitable as a monotone time by itself. The cut, initial state, clock register, gate rule and update units are supplied. This finite example neither selects a unique state of the universe nor supplies a general scheduler for branching networks.

## A repair for the exceptional cubic

The earlier three-plane had irreducible curvature but the pulled-back cubic failed to be parallel. Keep the ambient invariant $N=\det A+\det B+\det C-\mathrm{tr}(ABC)$ and use the isometric complex six-plane

$$F(M)=(M,2M,0)/√5,\qquad M^T=M.$$

Now $N(F(M))=9\det(M)/5^{3/2}$. Move in the compact trinification subgroup by acting on the left of A with U and on the right of C with its adjoint. For $X=U^†dU$ the projected connection acts on M as $(XM+MX^T)/10$. This is the infinitesimal congruence action of a traceless matrix. It preserves the determinant even at singular M by polynomial continuation. Its curvature therefore preserves the cubic as well.

The four tangents use three real rotations and one imaginary traceless diagonal. The normalized horizontal metric eigenvalues are all 7/60 numerically. Curvature has complex commutant dimension one, a nonzero commutator norm 0.10246 and the maximum sampled cubic derivative is 4.02e-15. This changes the representation dimension from three to six. B supplies a fixed component, C vanishes and only a subgroup acts. There is no demonstration yet that these modes realize the matter sector of the port action or that their positive metric equals the reflected spacetime metric.
