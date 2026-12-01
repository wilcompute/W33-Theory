# A local FCC edge action with one free cone for spins zero, one and two

The [scalar](2026-11-30_fcc_scalar_cone.md) and [Maxwell](2026-11-30_fcc_maxwell_cone.md) actions share an exact stable dispersion over the FCC Brillouin zone. The earlier [curvature-kinetic Regge slab](2026-11-30_fcc_regge_curvature_kinetic.md) has the same infrared Fierz–Pauli action, with two branches that split at finite momentum. Here a local change of coordinates on the original 15 edge fields permits a new quadratic action. It has the same edge displacement symmetry and the same two infrared tensor polarizations, with the scalar and Maxwell cone at every momentum. This is a supplied quadratic replacement. Its nonlinear metric action and its relation to a spacetime transfer measure remain open.

The basic link between flat Regge displacement modes and metric perturbations has established lattice weak-field antecedents. The construction below uses a polynomial edge map and a shared momentum-dependent spatial metric. [Hamber and Williams, *Gauge Invariance in Simplicial Gravity*](https://arxiv.org/abs/hep-th/9607153)

## Exact metric and shape coordinates on the FCC edges

Let $z_i=e^{ip_i}$, $b_i=z_i-1$, and $v=g\xi$ the covariant displacement parameter. For each subset edge $e$, the gauge shift of its squared length is $2(z^e-1)e^Tv$. Use the singleton and two-coordinate edges to define

$$
h_{ii}=\ell_i,\qquad
h_{ij}=\tfrac12(\ell_{ij}-z_j\ell_i-z_i\ell_j),\quad i\ne j.
$$

These transform exactly via $\delta h_{ij}=b_i v_j+b_j v_i$. The other five edge types supply gauge-invariant shape variables. For the spatial body diagonal use the existing FCC compatibility row. For the remaining edges subtract a combination of the metric rows whose displacement variation is the variation of that edge. This is a finite Laurent construction. Expanding $z^e-1$ in the $b_i$, any term with a repeated tensor index uses a singleton row. A term with distinct indices uses the identity

$$
2 b_i b_j {\bf e}_k=b_i (b_j{\bf e}_k+b_k{\bf e}_j)
+b_j(b_i{\bf e}_k+b_k{\bf e}_i)-b_k(b_i{\bf e}_j+b_j{\bf e}_i).
$$

The script checks the complete gauge intertwining as a polynomial identity. After ordering the edge columns with the metric entries first, the 15-by-15 map is triangular with determinant $1/64$. Its inverse is also finite Laurent and has no momentum singularity, including at Nyquist. Putting an algebraic square on each shape coordinate gives no shape pole. In unsourced propagation the body compatibility coordinate vanishes. One can also impose that coordinate with a multiplier, which changes the treatment of its direct source response and preserves the tensor poles.

## The common wave operator in centered coordinates

Center the variables by $h^c_{ij}=e^{-i(p_i+p_j)/2}h_{ij}$ and $v^c_i=e^{-ip_i/2}v_i$. Their gauge shift is exactly the continuum tensor form with the centered real covector $k_i=2\sin(p_i/2)$, with an overall factor $i$. Let $M$ be the inversion-symmetric electric Hodge matrix of the Maxwell action, and use

$$
M^c_{ij}(p)=e^{-i(p_i-p_j)/2}M_{ij}(p),\qquad
\gamma^{-1}=\operatorname{diag}(-1/u,M^c),\qquad u=1/64.
$$

The inversion phases in $M$ make $M^c$ real symmetric positive definite for real spatial momenta. In particular $k_s^T M^c k_s=d^\dagger M d=S_N$, where $d_i=e^{ip_i}-1$ is the spatial Maxwell derivative and $S_N=s_N/u$ is the scalar spatial symbol.

Use the Fierz–Pauli bilinear at each momentum, with $\gamma^{-1}$ in its contractions, the covector $k$, and the same action sign as the previous FCC weak-field calculation. Add the five algebraic shape squares after transforming back to the edge variables. Its gauge identity holds pointwise because the Fierz–Pauli quadratic form kills the symmetric product of $k$ with any vector, and all five shapes are invariant. The pole surface is

$$
k^2=-\frac{4\sin^2(p_0/2)}{u}+S_N(p_s)=0 .
$$

The half phases in the intermediate basis do not enlarge the underlying lattice. A $2\pi$ shift of any $p_i$ changes the signs of the centered covector and metric components carrying that index; every scalar contraction retains its sign. The edge action is a Laurent polynomial in the half phases, and this parity restricts it to integer powers. Time coupling is nearest-neighbor. In centered metric variables the spatial–spatial block has at most $k_0^2$, the shift–spatial block has at most $k_0$, the shift–shift and lapse–spatial blocks are static, and the lapse square and lapse–shift blocks vanish. Restoring the centering phases and $h_{0i}=(\ell_{0i}-z_i\ell_0-z_0\ell_i)/2$ keeps temporal powers in $\{-1,0,1\}$. Each shape row has only powers zero and one in $z_0$, so its algebraic square has the same range. A discrete temporal Fourier check includes a homogeneous spatial character and a Nyquist character.

## Exactly two positive-residue tensor waves

For fixed nonzero spatial momentum, an orthonormal spatial frame for $M^c$ can align the spatial covector along one axis. In temporal gauge at nonzero temporal covector $\omega=k_0/\sqrt u$, write the spatial tensor in plus, cross, two vector, and two scalar components. The two tensor entries of the reduced matrix are $-k^2/2$ and $-2k^2$ with the trace and off-diagonal conventions used by the replay. The vector entries are $2\omega^2$, and the scalar block has determinant $-\omega^4$. Thus only the two tensor entries vanish on the nonzero-frequency shell. At zero temporal covector and nonzero spatial covector the symbol is off shell. The full Fierz–Pauli rank in that case follows by using a spatial gauge pivot, and the temporal gauge singularity carries no physical pole.

The positive-frequency tensor residue has the sign of the derivative of $-k^2$, namely $2\sin(p_0)/u>0$ on the scalar branch. The scalar analytic bound gives two distinct temporal roots on the unit circle for every nonzero spatial character. Therefore the same free stability bound applies to the tensor modes, and their cone agrees with both photon polarizations and the scalar at every improvement order. This is a common lattice dispersion and does not imply exact continuum Lorentz symmetry at finite spacing.

The replay checks the projected rank, displaced-edge gauge nullspace, positive slopes, primitive phase periodicity, and the exact scalar shell at 127 spatial controls each for orders one and three. It also uses the actual local stress integration of the [conserved-source test](2026-11-30_fcc_conserved_exchange.md). Two continuum-conserved transverse stresses have positive residues at three tested lattice momenta, including a Nyquist point. The independent dynamical Maxwell and scalar stress Ward questions at nonlinear order remain relevant.

Run the [Python replay](toe_20261130_fcc_shared_graviton_cone.py) to regenerate the [certificate](../data/toe_20261130_fcc_shared_graviton_cone.json).
