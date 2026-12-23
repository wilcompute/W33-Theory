# Finite mixed-monopole fugacity without hard mixed curvature: exact theta comparison

## Scope and sources
This extends [finite_mixed_coulomb_20261222](https://github.com/wilcompute/W33-Theory/blob/master/analysis/rocky_toe_replays/finite_mixed_coulomb_20261222/FINITE_MIXED_COULOMB.md), which proved finite mixed-stiffness deconfinement with an exact prohibition of mixed monopole currents and then bounded defect density for the unrestricted finite mixed penalty. The latter bounds could not establish a perimeter law in infinite volume.

The new model relaxes the prohibition **at every positive finite penalty** but retains a strictly weaker supplied synchronization condition: the external monopole currents on different fibre sheets are equal, and their integral harmonic flux differences vanish. The mixed monopole currents may be nonzero. This is not a proof for independently fluctuating external monopoles. [Guth's Villain theorem](https://doi.org/10.1103/PhysRevD.21.2291) is the imported single-sheet nonconfinement result. [Sulejmanpasic and Gattringer, NPB 943 114616](https://doi.org/10.1016/j.nuclphysb.2019.114616) describe modified Villain models with constrained monopoles; the particular projected lattice theta comparison below was derived for this fibre geometry. Repo report read directly.

## 1. Finite-penalty model and local meaning of synchronization
Retain internally flat gauge and closed mixed integer lifts, as in the previous finite-penalty model. After gauge fixing mixed lift b=0, use real external link variables a_y, integer external plaquette cochains n_y, connected internal graph Y with N vertices and Laplacian L, and positive beta,kappa,eta:

    S = beta/2 ||d a-2pi n||² + kappa/2 <a,L a> + eta/2 <n,L n>.

The first d is the external link-to-plaquette coboundary, L acts on fibre labels. The remaining common integer link shifts are the usual compact diagonal gauge identification.

Impose n_y−n_{y0} in d C^1(X;Z) for every y, and choose reference sheet y0 to equal the sheet queried by Wilson loop. This means equal external d_2 n_y on every sheet and equal integral period classes for their closed differences. On a contractible box, closure alone suffices by integral cohomology; on a periodic torus additionally synchronize periods of the closed differences. This condition does not require external monopoles themselves to vanish, because the common integer n_{y0} is unrestricted. It does not impose d_Y n=0. Indeed put a unit external integer link cochain c on a single nonreference sheet y and n_y−n_{y0}=d c: in the cubic 4D bulk six adjacent plaquettes change, producing nonzero mixed monopole current d_Y n, at finite penalty 3 eta degree_Y(y). The relative external monopole difference d_2 d c=0 is identically zero.

In ungauged notation these currents are d_Y n−d_X b; synchronization is d_X(d_Y n−d_X b)=0 with compatible periods, i.e. relative mixed currents are externally closed. Relative mixed currents therefore have nonzero fugacity, though independent external monopole currents remain prohibited.

## 2. Exact decomposition including relative integer sheets
Let n=n_{y0} and m_y=n_y−n, so m_{y0}=0 and m_y exact integer cochains. Set P=I−11^T/N (fibre projector), z=P m, and v_y=e_y−1/N. The map m→z is bijective onto a full lattice Lambda of the relative subspace tensored with externally exact real plaquette cochains. Because m_{y0}=0, mean m=−z_{y0}. The exactness of all m_y implies mean m=d cbar with a real link primitive.

Write a_y=A+r_y, sum r_y=0. Shift compact diagonal integration variable A'=A−2pi cbar. The Villain action of A' is precisely N beta/2 ||d A'−2pi n||², with common integer lifts still summed. The shift is allowed: integration is Haar over the compact diagonal gauge variables, and the integer sum restores periodicity. Unlike the unconstrained finite penalty where mean m is an arbitrary fractional plaquette shift, here exactness removes it without changing the diagonal dynamics. The Wilson loop acquires phase exp(i 2pi <J,cbar>), where J is its oriented link current.

Let D=d* d and M=beta D+kappa L on relative links. It is strictly positive there. The relative Gaussian integral has conditional mean r_mean=2pi beta M^-1 d* z and covariance M^-1. Its effective integer sheet weight is exp(−<z,Q z>/2), with

    Q = eta L + (2pi)² [ beta I − beta² d M^-1 d* ] >= eta L.

The bracket is positive semidefinite by completing the original relative action or eigenvalues. On externally exact modes with eigenvalue D=s>0, it is beta kappa lambda/(beta s+kappa lambda), where lambda>0 is a fibre Laplacian eigenvalue.

For a contractible loop J lies in im d*, so J* cbar=(d D^+ J)* mean m. The complete expectation therefore factors exactly:

    W_y(C) = W_Villain,Nbeta(C) exp(−V/2) chi_Lambda(alpha)
    V = <v_y⊗J, M^-1(v_y⊗J)>
    alpha = 2pi[-v_y⊗d D^+ J + beta d M^-1(v_y⊗J)]
    chi_Lambda(alpha) = sum_z exp(−z*Qz/2) exp(i alpha*z) / sum_z exp(−z*Qz/2).

Here z is summed over Lambda (all exact integer relative plaquette differences). The factorization is nonperturbative in all three finite couplings.

## 3. Poisson theta inequality and cancellation
For any full lattice Lambda in a real subspace and a positive definite metric Q on that subspace, Poisson summation gives

    chi_Lambda(t)
      = exp(−t*Q^-1t/2) E_dual exp(K*Q^-1 t)
      >= exp(−t*Q^-1t/2).

K is sampled from the centered discrete Gaussian on 2pi times the dual lattice, with metric Q^-1. The lower bound follows from the exact sign symmetry (or Jensen). Thus the characteristic function is positive for all real t; this is stronger than a bound on density or variance. The upper bound 1 follows from triangle inequality.

Modewise the two terms of alpha cancel partially: their multiplier on d D^+ J in fibre eigenmode lambda and external eigenvalue s is −kappa lambda/(beta s+kappa lambda), bounded in modulus by 1. Consequently Q>=eta L gives

    alpha* Q^-1 alpha <= (2pi)² G_y <J,D^+ J>/eta,
    G_y=(L^+)_{yy}.

The Gaussian factor obeys V<=G_y ||J||²/kappa. Both estimates apply after restricting Q to the real span of Lambda; alpha belongs to this same externally exact relative space, and L preserves it. There is no unbounded inverse of the zero fibre mode. For a simple rectangle C, ||J||²=|C|.

On the infinite 4D cubic base the nonnegative scalar lattice Green function has sum along a straight coordinate line G_3(0), the 3D Green diagonal, by Fourier transformation (or random walk summation). D^+ on conserved contractible currents equals scalar Green acting componentwise, because d*d+gradient gradient* is the scalar lattice Laplacian. Opposite-oriented parallel sides of a rectangle contribute nonpositively to <J,D^+J>, so dropping them and bounding each straight side by its full line sum gives

    <J,D^+J> <= |C| G_3(0).
    G_3(0) <= sqrt(3) pi/8.

The last inequality is elementary: sin(|k|/2)>=|k|/pi for |k|<=pi gives three-dimensional lattice symbol >=4|k|²/pi²; integrating 1/|k|² over the enclosing sphere radius sqrt(3)pi yields the stated upper bound. This is conservative (the numerical Green diagonal is about .2527). For periodic boxes take infinite-volume limit for fixed rectangle before growing rectangle; the Fourier Green quadratic form converges since J is contractible and the infrared singularity is integrable.

Combining yields the exact perimeter bound

    W_y(C) >= W_Villain,Nbeta(C)
              exp[-|C| G_y (1/(2kappa) + 2pi² G_3(0)/eta)].

Thus the imported Guth single-sheet nonconfinement threshold N beta>1/.168 carries to the mixed finite-penalty model **at every positive finite eta and kappa** under external-monopole synchronization. No explicit polymer expansion or dilute approximation is needed. The result bounds static potential / rectangle area law; it does not establish an interacting real-time sharp transverse pole.

## 4. Native numerical implications and controlled check
For actual N=27,360, beta>0.0002175578 suffices, with no finite-size growth in eta. Prior sparse solves on the actual augmented E8 fibre give G for point=.0082850310, flag=.3479000226, triangle center=.3790456047. At kappa=1, eta=60 the total relative contribution to minus-log Wilson per unit perimeter is bounded (using analytic G_3 upper) by .00599645, .25179909, .27434128 respectively. These numbers use previous floating Green estimates, not interval-certified; theorem holds with exact G, or the analytic bound G_y<=(1−1/N)/lambda_* from the earlier rigorous gap.

The included standalone JS replay uses the open single-square base and P3 internal path with endpoint G=5/9, exact externally exact sheet lattice m=(0,a,b), and two orthogonal fibre eigenmodes 1,3. For 45 parameter combinations, direct and Poisson theta sums agree to 2.665e−15 and satisfy the analytic lower bound; finite support truncation ±150 is a numerical control, not the proof. For beta=.01,kappa=.2,eta=.3, nonzero relative defect probability is .91787016, so the model genuinely allows fluctuating integer defects, not only rare perturbative ones. The exact theorem rests on positivity and Poisson summation, and does not rely on this illustrative fixture.

## 5. New remaining obstruction
The key to this proof is the diagonal shift mean m being externally exact: when external monopoles differ, its fractional plaquette shift cannot be absorbed by real link translation. Diagonal compact monopoles and relative defect gas then no longer decouple. The ordinary Wilson loop couples to fractional Dirac sheets; the theta positivity argument cannot simply factor out the enhanced compact Villain expectation. The next problem is to control a finite fugacity of *nonclosed* relative mixed currents (external-monopole mismatch), rather than all mixed defects. The synchronization condition is a supplied conservation law, not derived from a microscopic exchange. Internally flat gauge and closed mixed lifts also remain assumptions. No N-fold nonconfinement theorem for unrestricted independent Villain or Wilson models is claimed.
