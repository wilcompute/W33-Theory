# Three-dimensional Dirac lapse commutator necessarily rotates the spin frame

This extends the one-dimensional comparator in Life 0.110 (lapse_bracket.py) and the parallel static phase kickback (13159). The repository's earlier scalar lapse and angle-seam tests do not see spin orientation; a scoped repository search for Kosmann returned no results. Primary background: [Fatibene and Francaviglia's geometric theory of spinor Lie derivatives](https://arxiv.org/abs/math/0504366), [Ortin's Lie-Lorentz derivative](https://arxiv.org/abs/hep-th/0206159), [discrete hypersurface deformation algebras](https://arxiv.org/abs/1304.5983). The spinorial rotation is standard geometry; the concrete lapse-algebra diagnostic and improved regulator comparison are this experiment.

Let H=α·p+mβ, H[N]={N,H}/2 on smooth spinor half-densities in flat 3-space. Set D_w={w,p}/2 (summed components), w=N∇M−M∇N. Expand both first-order operators. The second derivative cancels by the Clifford relations; terms linear in the mass cancel because {D_i(N),M}={D_i(M),N}; first-order derivatives reduce to −w·∇ in the commutator; the scalar zeroth-order term is −div(w)/2. An additional Clifford term survives exactly:

 i[H[N],H[M]]=D_w I −(i/4)[α·∇N,α·∇M]
             =D_w I +(1/2)Σ·(∇N×∇M)
             =D_w I +(1/4)Σ·curl(w).

The second equality uses [α_i,α_j]=2i ε_ijk Σ_k. Thus measuring just orbital momentum misses a spinorial frame turn. In one spatial dimension the extra term vanishes identically, explaining why the prior comparator did not reveal it. For N=cos x,M=cos y at x=y=π/2, the spin term is Σ_z/2. This is an order-sensitive orientation witness, not gravitational curvature by itself.

Fourier modes l,s,k give the exact spin term −Σ·(l×s)/2, orbital i(s−l)·[k+(l+s)/2] I. 150 random integer modes and masses verified to 1.13e−14. The actual discrete vertex for each lapse Fourier component l is [H(k)+H(k+l)]/2, so no derivative approximation is used when computing its two ordered products. In three spatial dimensions the supplied massless Hamiltonian with squared Wilson term W=(Σ_i(1−cos ak_i))²/a has only one zero, whereas unregulated central differences have eight corners. W is O(a³) on every fixed smooth Fourier set. At m=.7, n=384, bare/single Wilson/squared Wilson full bracket errors .000720876,.00947109,.000703748; omission of the spin term leaves error .0650481 even in the continuum. Thirty smooth waves checked. Squared Wilson is supplied and finite range; the result does not remove the chiral double-boundary problem.

An independent consistency check: for symmetric traceless affine strains P,Q, individual instantaneous polar rotations vanish, yet the group commutator exp(tP)exp(tQ)exp(−tP)exp(−tQ) has rotation I+t²[P,Q]+O(t³). For P=diag(1,−1,0), Q_xy=Q_yx=1, t=.0125 the rotation angle is −.000312565, spinorial half-angle −.000156283. A fixed-metric spinorial lift cannot be a full representation of arbitrary affine shifts if it discards symmetric metric motion: symmetric strains have no internal spin term but their bracket is a rotation. Metric/frame changes must enter the mixed constraints themselves. This is an explicit algebraic calibration for dynamical directional stress and orientation, not a construction of the full Einstein algebra.

Replay python spin_lapse.py.
