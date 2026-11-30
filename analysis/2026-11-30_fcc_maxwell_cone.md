# An FCC Maxwell action with an exact scalar-matched cone

The [stable scalar stencil family](2026-11-30_fcc_scalar_cone.md) has a controlled common light-cone limit, one temporal neighbor in each direction, and a closed stability bound over the Brillouin zone. Here both Maxwell polarizations share its dispersion at every momentum and every improvement order. The electromagnetic gauge symmetry and a spatially local action hold exactly. A direct test shows that the bare continuum stress reconstructed on simplices still fails the gravitational Ward identity at finite wavelength.

We use the primitive plaquette complex on the same FCC translation lattice, with four positively oriented primitive link components. The fields are electromagnetic one-cochains. The Regge gravity variables used in the source test still reside on squared simplex edge lengths. Using a cochain exterior derivative and a discrete Hodge operator for Maxwell is standard. The construction here fixes the electric and magnetic Hodge operators together to achieve the specified scalar dispersion. [Stern, Tong, Desbrun and Marsden, *Geometric Computational Electrodynamics with Variational Integrators and Discrete Differential Forms*](https://arxiv.org/abs/0707.4470)

## Local electric metric and magnetic metric

Let $S_N=s_N/u$ be the scalar spatial symbol from the preceding calculation, $u=1/64$, with variables $x_b=\sin^2(b\cdot p/2)$ for its six FCC bonds. Distribute each monomial in the symbol among the bonds by defining

$$
w_b(x)=\int_0^1 \partial_b S_N(t x)\,dt,
\qquad S_N(x)=\sum_b x_b w_b(x).
$$

The integral divides the coefficient of a derivative monomial by the degree of the original monomial. It is an exact polynomial of degree at most $N-1$ and gives $w_b(0)=1$.

Each $w_b$ is strictly positive on the full bond-variable cube. Indeed, if $T_r=[Q_N^r]_{\le N}$, all coefficients of $\partial_bT_r$ are nonnegative and $\partial_bT_{r+1}\le (r+1)Q_N\partial_b T_r/r$ there. This follows by differentiating the homogeneous truncation and dropping a cutoff from the final multiplication by $Q_N$. Consequently successive terms of $\partial_b S_N$ alternate and their magnitude ratio is bounded by $uQ_N/[2r(2r+1)]$. Already at $r=1$ this is bounded by $(3\pi^2/128)/6$. The first term is $\partial_b Q_N\ge1$. Thus the weights are uniformly bounded away from zero by $1-(3\pi^2/128)/6$.

Write $d_i=e^{ip_i}-1$ and assemble

$$
M_0(p)=\tfrac14\sum_b w_b\,b b^T .
$$

For singleton bonds $|b^Td|^2=4x_b$. For difference bonds $e_i-e_j$ one has $d_i-d_j=e^{ip_i}-e^{ip_j}$, so the same norm identity holds. Hence $d^\dagger M_0d=S_N$. This is a positive electric metric with leading term $I-J/4$.

On oriented link amplitudes the inversion of spatial coordinates includes the phase $U(p)=\operatorname{diag}(e^{-ip_i})$, as well as a common sign from reversing the links. Use the averaged metric

$$
M(p)=\tfrac12[M_0(p)+U(p)^\dagger M_0(-p)U(p)] .
$$

This restores the microscopic inversion of the oriented link action and retains positivity. Since $U(p)d(p)=-d(-p)$, it leaves $d^\dagger M d=S_N$ exactly. The phase factor adds only finite spatial shifts.

The magnetic metric is the exterior square $\wedge^2 M$. Its matrix in the ordered plaquette basis is built from the two-by-two minors of $M$. This is also a finite Laurent symbol and is positive. With $D_0=e^{i\theta}-1$, the electric cochain is $D_0A_s-dA_0$ and the magnetic cochain is $d\wedge A_s$. The action uses $\langle E,ME\rangle/u-\langle B,(\wedge^2M)B\rangle$ up to overall normalization. The electromagnetic shift $A\mapsto A+(D_0,d)\lambda$ leaves both cochains fixed by commuting differences. Time coupling stays nearest-neighbor.

## Exact equality of the two photon branches and the scalar

Writing $C(d)a=d\wedge a$, the polynomial exterior-square identity is

$$
C(d)^\dagger(\wedge^2M)C(d)=(d^\dagger Md)M-Md\,d^\dagger M .
$$

The code verifies it for general matrix entries and independent forward and adjoint derivatives. In temporal gauge, Gauss's law at nonzero temporal phase requires $d^\dagger M A_s=0$. For nonzero spatial momentum this leaves exactly two transverse states. On this screen the magnetic term is $S_N M$ and the kinetic term is $4\sin^2(\theta/2)M/u$. Both dispersion relations are precisely the scalar equation $4\sin^2(\theta/2)=s_N(p)$. The scalar analytic stability theorem applies to both branches everywhere in the Brillouin zone. The homogeneous zero character retains its own constant-mode sector.

The replay tests 342 nonzero spatial characters at each of four orders, including orders three and six. It obtains photon splitting and scalar–photon mismatch at floating-point roundoff. The exact order-three bond metric coefficients are in the certificate. The argument gives equality at all momenta independently of these grid checks. The result concerns the free scalar and Maxwell fields. The FCC graviton dispersion has its own finite-momentum splitting.

## What the gravitational Ward test still detects

To test a local stress prescription, reconstruct constant Maxwell curvature on each 4-simplex. Give each diagonal link the average of its primitive monotone path sums. A pure electromagnetic gauge shift telescopes to the endpoint difference on every path. The triangle circulation then supplies the constant curvature of the simplex Whitney interpolant. Couple the ordinary bilinear Maxwell stress of this interpolant to the simplex metric reconstruction used in the [conserved-source calculation](2026-11-30_fcc_conserved_exchange.md).

The result has exact electromagnetic gauge invariance. It is a bare stress prescription and has not been derived by varying a geometry-dependent version of the full improved Hodge action. For two on-shell photons from the improved free operator, the normalized gravitational Ward residual is $5.15\times10^{-5}$ at the largest tested scale $0.4$, and $7.74\times10^{-7}$ at $0.05$. Halving the scale reduces the defect by about four. Using $M_0$ without the inversion phases gives a larger defect that decreases by about two under each halving. The inversion average removes the observed first-order mismatch while preserving the exact cone.

There is also an exact necessary condition for a local photon–gravity Ward vertex. In temporal gauge, at a regular physical shell point, let $W$ be the two-dimensional screen $d^\dagger MW=0$. The photon symbol has the form $K_\gamma=K_N M-Md\,d^\dagger M$. On projecting a momentum derivative to the screen, the last term and its first derivatives vanish. Therefore

$$
W^\dagger(\partial_iK_\gamma)W=(\partial_iK_N)\,W^\dagger M W .
$$

In the linear gravitational Ward identity the derivative at zero total photon momentum must be symmetric in its displacement indices. On shell the two free photon kinetic matrices vanish on their physical states. This leaves a derivative of the scalar shell factor paired with the constant-displacement matrix element, just as in the scalar calculation. For transformations acting on gauge-equivalence classes, each physical polarization matrix element of the raised translation generator must be parallel to $\partial K_N$ on that shell. Polarization mixing can change the matrix coefficient but supplies no second covector to evade this condition. The [analytic exact-cone obstruction](2026-11-30_fcc_scalar_cone.md) therefore also applies to a regular, nonzero ordinarily null photon charge with this matched periodic symbol. This constraint guides a simultaneous Ward construction. It is not a proof that an improved local stress vertex exists.

Run the [replay](toe_20261130_fcc_maxwell_cone.py) to verify the identities and reproduce the [certificate](../data/toe_20261130_fcc_maxwell_cone.json).
