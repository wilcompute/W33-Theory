# Compact static Regge gravity: a second-order scale obstruction

**Status:** exact finite-dimensional variational identity and perturbative necessary condition, with independent numerical replay on periodic triangulations. This extends, rather than repeats, the linear length-clock result in Pass 13147 (cd7c9645e50dfe5f476d8c7e41a2dc4230aca8db).

## 1. Exact scale Ward identity

Let \(l_e\) denote edge lengths in a closed, Euclidean-simplex triangulation, \(\epsilon_e\) its deficit angles, \(K_i=\frac12\sum_{e\ni i}l_e\epsilon_e\), and \(S=\sum_i K_i=\sum_e l_e\epsilon_e\). Let \(c=8\pi G>0\). Consider precisely the supplied static action
\[
\mathcal A(l,N)=\sum_i N_i[K_i(l)-c M_i(l)].
\]
Here \(M_i\) is proper matter energy assigned to vertex \(i\), assumed independent of lapse, but allowed to depend on lengths. Set \(\partial_s M_i=\frac{d}{ds}M_i(e^s l)|_{s=0}\). If matter has internal variables, the derivative is taken on an on-shell matter state (Hellmann–Feynman for a differentiable eigenenergy).

Uniform length scaling leaves every deficit angle unchanged. Therefore exactly \(K_i(e^s l)=e^s K_i(l)\). Scale stationarity and lapse stationarity imply
\[
\sum_i N_i K_i=c\sum_i N_i\partial_s M_i,
\qquad K_i=c M_i,
\qquad
\boxed{\sum_i N_i(M_i-\partial_s M_i)=0.}
\]
This Ward identity holds for any closed triangulation, not just cubic or A15. For a positive lapse and nonnegative metric-independent masses, every term is nonnegative and no nonzero mass solution exists. The same holds when \(M_i-\partial_sM_i\ge0\) pointwise, with strict positivity somewhere. It is the scale variation analog of an integrated static Einstein lapse constraint, not a derivation of the dynamical Einstein equations. It requires free uniform scale, no external boundary, no extrinsic curvature or extra potential, and the stated matter action.

## 2. Stronger second-order obstruction even for signed compensated sources

Expand around any flat background with all deficits zero, and unit lapse:
\[
l(t)=l_0+t x+t^2y+O(t^3),\qquad
N(t)=\mathbf1+t u+t^2v+O(t^3),\qquad
M(t)=t m+t^2 m_2+O(t^3).
\]
The coefficients \(y,v,m_2\) are arbitrary. Let \(B_{ie}=l_{0e}/2\) if \(i\in e\) and zero otherwise, and \(Q_{ef}=\partial\epsilon_e/\partial l_f|_{l_0}\). By the Euclidean Schläfli identity \(dS=\sum_e\epsilon_e\,dl_e\), so \(Q\) is symmetric; \(S(l_0)=0,\ dS(l_0)=0\). Linearized lapse and length equations (for vanishing first-order stress) are the Pass 13147 equations
\[
BQx=cm,\qquad Qx+QB^T u=0.
\]
The second equation allows arbitrary \(x=-B^Tu+z\), \(Qz=0\), including infinitesimal flat vertex reembeddings and the overall scale direction. Consequently
\[
x^TQx=(-u^TB+z^T)Qx=-c u^Tm.
\]
Lapse stationarity integrated over the vertices at orders one and two yields
\[
\sum_i m_i=0,\qquad \sum_i (m_2)_i=-\tfrac12u^Tm.
\]
No second-order length correction contributes to this coefficient because \(dS(l_0)=0\). On the other hand, the exact scale Ward identity for metric-independent masses gives
\[
\sum_i (m_2)_i=-u^Tm.
\]
For \(u^Tm\ne0\), the two necessary conditions differ by a factor of two. The stress-free model cannot support a smooth nontrivial static near-flat solution with free global scale even when arbitrary signed sources and arbitrary second-order uniform or nonuniform mass corrections are allowed.

On the ordinary positive spatial Hessian branch, \(BQ B^T\succeq0\) with precisely the uniform zero mode, \(m=-(BQ B^T)u/c\) and \(u^Tm<0\) for every nonzero mean-zero source. Previous work established this Hessian exactly for the cubic Freudenthal floor. Here the algebra holds whenever the pairing is nonzero, not requiring positivity or exact circumcentric weights on general floors. The argument does not exclude singular branches lacking the expansion, curved/time-dependent backgrounds, volume-fixed variations, dynamical matter stress, or noncompact boundaries.

## 3. Radiation-shaped compensation is forced by the global identities

Write \(C=-u^Tm/2>0\). If the matter energy has only second-order strain response in this expansion, \(\partial_s M=t^2 w+O(t^3)\), the same two equations now require
\[
\sum_i(m_2)_i=C,\qquad \sum_i w_i=-C.
\]
Thus a homogeneous compensator supplying the full second-order total energy, with sole scale dependence \(E\propto L^\eta\), must have \(\eta=-1\). Under homogeneous isotropic scaling \(V\propto L^3\) this is the radiation equation of state \(p=\rho/3\). Positive radiation energy is algebraically capable of supplying this global derivative, unlike a length-independent compensator or a sole volume-proportional cosmological energy. More generally a mixture must have integrated logarithmic strain derivative equal to minus its second-order proper energy.

This is a substantive new link between geometrical response, pressure and scale closure. It is not a proof that radiation automatically stabilizes the floor, or that this radiation is a physical photon. Local length equations, local matter equilibrium, lapse positivity, time-dependent stress and full constraint preservation still require independent checks. One cannot insert a compensator with a desired pressure and claim to have derived local stress from the exchange law.

## 4. Reproducible test

Run `python gravity.py`. The code reconstructs four periodic Freudenthal tori (cubic, anisotropic and sheared metric examples), calculates deficit derivatives via complex step, independently checks Schläfli Hessian symmetry and null reembedding directions, then tests exact nonlinear deficits on four amplitudes per mesh. Use units \(8\pi G=1\).

A random second-order length increment and lapse increment are supplied to demonstrate their inability to affect the quadratic obstruction. Reconstruct a source from the complete nonlinear vertex curvatures at each trial, freeze it, and evaluate the exact global length-scale residual. The normalized limits are \(\sum K/(Ct^2)\to1\) and \(N^TK/(Ct^2)\to-1\). The test also adds a homogeneous proper-energy component of amount \(Ct^2\) scaling as \(L^{-1}\); the modified scale residual divided by \(Ct^2\) tends to zero, while the full local equations are deliberately not claimed solved. All assertions are in the executable. The theorem itself is analytical and does not depend on floating-point evidence.

## References and boundaries

- T. Regge, *General relativity without coordinates*, Nuovo Cimento 19 (1961), 558–571, [doi:10.1007/BF02733251](https://doi.org/10.1007/BF02733251).
- D. Glickenstein, *Discrete conformal variations and scalar curvature on piecewise flat two and three dimensional manifolds*, [arXiv:0906.1560](https://arxiv.org/abs/0906.1560). The Schläfli variational identity and conformal curvature machinery are standard; the explicit factor-of-two inconsistency above is a deduction for the supplied Pass 13147 discrete lapse action.
- Y. Choquet-Bruhat, *Introduction to General Relativity, Black Holes, and Cosmology*, chapter IV, problem IV.11.9, [the Einstein equations](https://academic.oup.com/book/56195/chapter/443486967), for the familiar integrated continuum static-lapse obstruction on compact slices. The present result is an exact scale identity for the particular finite action and its second-order signed-source extension, not a claim that the general continuum result is new.

**What would break the obstruction:** a stress-bearing dynamical source with correct integrated response, an independent volume constraint with physical multiplier, extrinsic-curvature evolution, or a boundary contribution. Each has new observable content. The next decisive step is an autonomous exchange Hamiltonian whose on-shell energy derivative supplies the needed stress, rather than merely identifying energy levels with mass.
