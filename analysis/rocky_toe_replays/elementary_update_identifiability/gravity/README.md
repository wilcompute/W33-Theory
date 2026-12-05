# Beyond projective focusing: what rays recover and miss

This builds on the [native state-update report, §C](https://github.com/wilcompute/W33-Theory/blob/ad609b7/analysis/TOE_20261204_NATIVE_STATE_UPDATE_LAWS.md), which supplied a symplectic projective focusing map for an isotropic bundle. Run **python replay.py** with NumPy and SymPy; calculations use integer/rational arithmetic. This supplies a four-dimensional Lorentz coframe, not derives it from W33.

## 1. Exactly nine null directions recover 19 curvature numbers

With metric diag(-1,1,1,1), the optical data are the three entries of the symmetric screen tensor $B_{AB}=R(u_A,k,u_B,k)$, in a known transverse basis with calibrated affine parameter. This is stronger than the trace alone or normalized projective monodromy. For background see [Sachs's optical treatment and commentary](https://doi.org/10.1007/s10714-013-1589-7) and [Perlick's lensing review](https://doi.org/10.12942/lrr-2004-9).

The constant-sectional-curvature tensor $G_{abcd}=g_{ac}g_{bd}-g_{ad}g_{bc}$ is invisible to every null screen: it gives $g(k,k)g(u_A,u_B)-g(u_A,k)g(u_B,k)=0$. Conversely, the six signed axes plus the three rational unit directions proportional to $(3,4,0),(3,0,4),(0,3,4)$ achieve rank **19** in the 20-dimensional algebraic Riemann space. Cumulative ranks are **3,6,9,12,15,16,17,18,19**. A single timelike sectional reading $R_{0101}$ is nonzero on $G$, providing rank 20. No affine scale or screen basis is recovered by this calculation.

Nine is minimal: on the 9-dimensional pure trace-free Ricci subspace $R=\tfrac12(g\mathbin{\owedge}S)$, any individual null screen is proportional to its screen metric times $S(k,k)$, just one scalar. Fewer than nine therefore leave extra ambiguity even if their three screen entries are available. This is a bound at one event, not on rays across a correlated spacetime.

## 2. Exact discrete Bianchi recovers scalar variation, not its zero mode

Supply a weak coframed metric perturbation on a periodic 4D stencil and replace commuting partials by commuting forward differences $D_a$. The usual double-derivative linearized curvature has exact algebraic and differential Bianchi identities. Contracting gives

$$
 D^a(4\,\mathrm{Ric}_{ab}-g_{ab}R)=D_bR.
$$

This computes $D_bR$ from the trace-free Ricci tensor recovered optically, then integrates the lattice gradient. Common kernels of all $D_b$ on a connected rectangular periodic lattice are only constants. The missing profile is thus fixed **up to one constant**, not one value per site. Equivalently an invisible shift $L(x)G$ satisfies contracted Bianchi only when $D_bL=0$.

The replay generates an integer metric perturbation on $3^4=81$ sites, checks all 82,944 indexed differential Bianchi equalities, hides the timelike reading everywhere, reconstructs $D_b R$ using only null screens and Bianchi, and restores all 20 local curvature components after imposing one scalar-mode anchor. Periodic Hessians enforce a zero mean, so that boundary/model assumption supplies the anchor. It does not measure $\Lambda$. The linear test does not establish a nonlinear discretization, constraint propagation under a physical clock, or an Einstein equation.

## 3. Torsion can be invisible even to complete ray trajectories

Keep the same constant Minkowski coframe but choose a metric-compatible connection with $\omega_i v=\mathbf e_i\times v$ on the spatial subspace and $\omega_0=0$, leaving time inert. Thus $T(\mathbf e_i,\mathbf e_j)=2\mathbf e_i\times\mathbf e_j$, a totally antisymmetric torsion; $[\omega_i,\omega_j]$ is nonzero. Yet $\Gamma^a_{bc}k^bk^c=0$ for every $k$, so **all** affinely parameterized autoparallels are the same straight lines as in the $\omega=0$ model. Their separations relative to the fixed coframe match too. This compares geometric ray trajectories and widths, not polarization/spin transport or the torsionful deviation equation written in transported frames. The simple Levi-Civita screen-curvature equation is not directly applicable to the torsionful connection. See [Hehl's metric/connection discussion](https://arxiv.org/abs/gr-qc/9602013) and [Hehl and Obukhov's Cartan circuit](https://arxiv.org/abs/0711.1535).

For rational discrete transport let $A_i v=\mathbf e_i\times v$. On a link of size $h$ supply $(\mathrm{Cayley}(h A_i), h\mathbf e_i)$, an affine rotation and translation; time can be appended trivially. The square commutator in directions 1,2 has rotation $I+h^2 A_3+O(h^3)$ and translation $2h^2\mathbf e_3+O(h^3)$. The latter measures a Cartan development closure defect, not scalar optical focusing. The replay gives the exact nonidentity rational square at $h=1/2$.

On a nonuniform cube the six transported oriented plaquettes are $P_iP_{i+1}^{-1}$, where consecutive routes are the six swaps around the permutation hexagon of the three coordinate steps. Their product is exactly one by telescoping. Multiplying six untransported local plaquettes fails in the example. This is an exact group Bianchi check, not a dynamical equation. The corresponding smooth identities are $D_\omega R=0$ and $D_\omega T=R\wedge e$. Both the torsionful and flat torsion-free controls satisfy their structural identities; identities alone cannot choose between them.

## Physical test

Infer independent frame or polarization transport from the same microscopic tick and test it jointly with calibrated null screens, a timelike sectional probe, and Ward checks on two distinguishable interacting matter probes. Any proposed coframe-and-connection action must show whether torsion is actually suppressed and whether its propagating Hessian tends to a physical spin-2 sector. The cube identity is a prerequisite, not a field equation.
