# Mixed-constraint gate on a moving simplicial line

This is a kinematic canonical discretization on 1D simplices with dynamical chart vertices and independent proper lengths. It tests the **mixed** bracket and smearing-space closure; it is not a discretization of the full ADM constraint algebra, does not solve a normal–normal bracket, and does not derive gravity. For context about symmetry versus discretization in actual Regge gravity see [Bahr and Dittrich](https://arxiv.org/abs/0909.5688).

Let the ordered coordinate vertices be x_i, h_i=x_(i+1)−x_i>0, X_i(s)=x_i+s h_i on a cell, and P_i their canonical momenta. Assign each simplex an independent proper length L_i (with conjugate momentum if a geometric kinetic term is supplied). The matter data are comoving with the mesh. For a fixed smooth coordinate shift v and lapse N, use

    D[v] = Σ_i P_i v(x_i),
    H[N] = Σ_i L_i ∫_0^1 N(X_i(s)) ε_i(s) ds.

Here ε_i can depend on the material matter variables, proper lengths and their conjugates but not on the coordinate vertices; the replay uses ε_i=1+((1−s)q_i+s q_(i+1))². Hold independent proper lengths and material variables fixed when differentiating coordinate vertices. The canonical bracket immediately gives

    {D[v],D[w]} = D[w v' − v w'],
    {H[N],D[v]} = H[v_h N'],

where v_h is the continuous P1 nodal interpolant of v on the *current* mesh. Changing coordinate vertices under D avoids a prescribed shift on a fixed grid; H also exerts reciprocal coordinate momentum response dP_i/dt=−∂H/∂x_i. Coordinate lengths h_i are not physical lengths. There is no physical ADM evolution of X_i implied by this construction.

Compared to H[vN'], the mixed defect is bounded by (max h_i²/8) ||v''||∞ ||N'||∞ Σ_i L_i∫|ε_i|, by the interpolation error bound. If one replaces L_i by h_i, the exact additional mixed term is Σ_i(v(x_(i+1))−v(x_i))∫N ε_i ds. It tends to ∫Nv'ε dx for a smooth sequence: refining cannot repair the density mistake. On nonuniform grids of 8 to 256 cells, the smooth-smearing mixed defect drops from .0184927360 to .00001723390 (last two ratio 4.00083); the omitted-density anomaly tends toward 1.6735 on the same profiles. Analytic derivatives match centered finite differences to under 3e−10 in these tests.

## Why an exact mixed identity is not closure in the same discrete lapse space

Take [0,1] split into two equal cells and freeze both N and v to the tent with vertex values (0,1,0) on this configuration. Fix smearing profiles in the coordinate chart as the mesh varies. N continuous piecewise linear is Lipschitz; the bracket differentiates under the integrals almost everywhere despite the lone corner. Then v_h N' is linear on each cell but its middle traces are +2,−2. No continuous P1 lapse can equal it on both cells. This cannot be hidden in scalar integration if the closure identity must hold for all matter profiles at each geometry and the bracket smearing is matter-independent: at fixed geometry, vary q_0,q_1,q_2 in ε=1+q_h² and compare the coefficients of q_0² and q_0 q_1 to isolate the left cell. Their two test weights are (1−s)² and s(1−s); the corresponding linear moments are independent. Compare q_2² and q_1 q_2 on the right for the reflected weights. Thus the same discrepancy must vanish pointwise on each open cell, with no need to vary the geometry or assume independent arbitrary data at quadrature points. This nonclosure does not apply to a smearing picked anew to match one scalar expectation at a single prescribed state.

There is an exact norm witness. At fixed fitted middle value c, the errors at the two cell middles are 2−c and −2−c. On an interval of length h, a linear error with one fixed endpoint e has least possible squared L2 norm h e²/4 (at the other endpoint −e/2). Sum for h=1/2 and minimize over c, giving squared error 1, attained by fitted nodal values (1,0,−1).

## Why DG is a partial fix, not a full closure proof

Discontinuous P1 contains the piecewise-linear output of the above single mixed bracket. But letting arbitrary frozen Eulerian DG lapses become new canonical Hamiltonians introduces a differentiability problem as cells move across a lapse jump. On vertices (−1,ξ,1), take constant unit matter energy in each cell, fixed proper lengths A and B, A≠B, and lapse the fixed step 1_(x>0). Then H=B+A ξ/(1+ξ) for ξ>0 and H=B/(1−ξ) for ξ<0. The one-sided mesh derivatives at ξ=0 are A and B; there is no canonical Poisson bracket at the configuration where the jump lies on the moving face. A face variable, a comoving-smearing prescription with its variation included, or a smoothed regulator can change that conclusion. Thus a larger DG target space admits one output but does not itself furnish a differentiable first-class algebra.
