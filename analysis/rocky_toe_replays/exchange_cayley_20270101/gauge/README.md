# Charging the native Cayley channel: physical chart U(1), pair transfers and exact quantum links

## Scope / prior comparison
The last `reciprocal_cover_20270101/outside` packet used the two signed index-seven torsion quadruple systems to construct a correlated eight-Majorana cell with H_C=H_A+H_B, a gap16 and exact strong uniform mode. Its matched intercell bilinears were ungauged, and its Majorana field is not an ordinary complex U(1)-charged particle. The separate `gauge` packet provided heavy charged determinants and a modified Villain acoustic-band theorem, not a coupling to this light native channel. Repository searches (Cayley with gauge/charge/Majorana, strong zero mode, charge twirl, uniform Majorana) found those existing exact operators and the prior chiral-mirror/compact-photon comparisons; this work retains them as boundary cases rather than claiming a new general gauge principle. The source of the two signed forms is the previous exact `cayley_winding.py`, copied unmodified as a standalone dependency.

Eight-Majorana non-Gaussian interaction precedent: [Fidkowski–Kitaev](https://arxiv.org/abs/0904.2197). Compact rotor Hamiltonians and Gauss-law flux strings are established [Kogut–Susskind](https://doi.org/10.1103/PhysRevD.11.395); see also [Smith et al. Z2 matter gauge confinement](https://arxiv.org/abs/2102.08375) for related but different gauge group and dynamical matter. The new project-specific result is an explicit physically charge-conserving native Cayley parent, full chart-matched reciprocal gauge coupling, and quantified virtual electric response. No claim that U(1) gauge symmetry or spacetime dimension is derived from anonymous updates.

## 1. Repair the physical U(1) charge obstruction using actual pair transfers

Take two copies a,b of the Cayley cell at each spatial site, with the standard global CAR:
  c_i=(gamma_ai+i gamma_bi)/2, i=0..7,
  Q=sum_i c_i^dagger c_i.
This is the physical chart number (integer 0..8), not a collective postulated gauge generator. The naive Hamiltonian H=H_C(a)+H_C(b) has nonzero [H,Q]: exact squared Frobenius norm 57344. Simply declaring two Majoranas to be charged therefore fails.

Project onto charge-conserving terms,
  H_T = (1/2pi) int_0^{2pi} exp(i theta Q) H exp(-i theta Q) d theta.
Each signed quartet S has four distinct chart indices, and the two-copy coefficient is identical. Under the common SO2 rotation of (gamma_ai,gamma_bi), the same-copy contributions acquire coefficient 3/4 and each of six two-plus-two mixed contributions coefficient 1/4. The 28 native signed quartet coefficients are retained. This is exact, not a discretized angle average. Thus four times H_T is a Gaussian-integer matrix and the verifier explicitly checks equality with the charge-block projection.

More physically, substitute gamma_ai=c_i+c_i^dagger and gamma_bi=-i(c_i-c_i^dagger). The charge-conserving component of the sum retains exactly the six terms with two creation and two annihilation factors for each S, coefficient 2 times its signed quartet coefficient (with CAR sign when reordered). Because all four chart indices are distinct, there are no contractions, number-independent terms, or bilinears. There are 168 physical two-particle transfers, or 84 Hermitian-conjugate pairs. An independent bit-occupation expansion verifies equality to H_T exactly. Hence a **number-conserving two-fermion pair interaction** suffices: a quartic Majorana term does not require a four-particle physical interaction. The coefficients and charge twirl are specified controls, not derived by a generic two-particle elastic Hamiltonian.

Set Z_a=sum_i gamma_ai/sqrt(8), Z_b=sum_i gamma_bi/sqrt(8), c_0=(Z_a+i Z_b)/2=sum_i c_i/sqrt(8). Both uniform real strong zero modes commute with the original doubled parent and transform as an SO2 vector. Their commutation therefore survives the twirl. Direct exact matrix checks confirm [H_T,c_0]=[H_T,c_0^dagger]=0, {c_0,c_0^dagger}=1 and [Q,c_0]=-c_0. This is a genuine physical charged operator. Write Q=N_0+Q_perp, N_0=c_0^dagger c_0; the seven orthogonal fermion modes form an interacting environment.

The 256D local matrix has exact minimal polynomial roots and multiplicities:
  -24:4, -12:28, -8:28, 0:32, 4:164.
All spectral projectors are constructed as rational polynomials of H_T and occupation multiplicities computed directly by traces with 16 N_0, whose matrix is Gaussian integer. Total gap12 (instead of the ungauged single-cell gap16). At energy -24, the physical (Q,N_0) sectors are (3,0),(4,0),(4,1),(5,1), each dimension one. They are the two environment charge states Q_perp=3,4, each with an **entire uniform charge doublet**. A supplied small transverse chemical-potential term proportional to Q_perp selects the env3 or env4 doublet without changing the strong c_0 relation. Alternatively select a fixed conserved total environment-number sector, as below. No assertion of spontaneous filling selection or physical charge normalization.

## 2. Actual compact U(1) link and exact gauge-covariant charged dynamics

Let every oriented link u->v have Hilbert l2(Z), integer E and unitary U|E>=|E+1>, [E,U]=U. Use
  H = sum_u H_T,u - t sum_(u->v),i (c_ui^dagger U_uv c_vi + hc)
      + kappa sum_links E_l^2 - m sum_plaquettes(W_P+W_P^dagger).
The Wilson plaquette product W_P is oriented. Gauss generators are divergence E -(Q_u-b_u), with fixed integer background b_u. Every elementary hopping and loop update commutes with every Gauss generator. This is full physical charge Q_u, not merely a dressed effective charge. All eight microscopic chart channels couple with the same link.

The exact uniform operator equation (for the stated hopping sign) is
  i[H,c_u0] = i t sum_(u->v) U_uv c_v0 + i t sum_(v->u) U_vu^dagger c_v0.
It follows from local strong commutation and equal matched hopping. Under Gauss transformations this is covariant, not a gauge-invariant isolated single-particle observable. In contrast,
  dE_uv/dt = i t sum_i (c_ui^dagger U_uv c_vi - hc)
             + oriented magnetic Wilson currents.
Thus the gauge field responds to all eight channels, not only the uniform one. The total uniform number and transverse number separately conserve, but local uniform motion changes flux. Decomposing the matched hopping into uniform and transverse pieces does not restore an independent free particle because they share the dynamical field and electric energy. No claim of massless charged asymptotic states follows; the isolated oscillator and particle gauge problems are distinguished.

## 3. Fully interacting two-cell calculation and controlled environment elimination

Two eight-complex-mode cells, total physical charge seven, integer backgrounds b_L=3, b_R=4 (a static compensating external charge at right relative to the common env3 vacuum). Set outer boundary electric fields zero. Gauss law on one oriented link fixes E=Q_L-3=4-Q_R exactly. Equivalently use backgrounds 3,3 and outgoing right flux one. There are C(16,7)=11440 physical Fock states; every charge sector fixes its exact integer link value. Hence **no field cutoff** is needed. Every of 48048 nonzero directed chart hopping matrix elements changes E by precisely ±1, preserving Gauss. All signs are global Jordan–Wigner CAR signs. Sparse integer matrices verify exact Hermiticity and [H_loc,N0_total]=[H_hop,N0_total]=[H_E,N0_total]=0. The full eigensolver selects sector N0_total=1 with a commuting projector and adds an artificial penalty only on other sectors; every tested eigenvector has projected-sector residual below 4e-13. This is equivalent to working within the given conserved sector, not altering its physics.

The two ground-product representatives select environment charge 3 at both cells and one uniform occupation on L or R. In the fixed N_perp,total=6 sector they exhaust unperturbed ground modes. Every orthogonal onsite state has shifted energy >=12, directly from the local tabulated energy and environment charge combinations; positive electric term preserves the lower bound. With onsite vacuum energy shifted by +48, projecting H into this two-state span gives [[kappa,-t],[-t,0]] up to basis phase. But transverse full matching is retained in the **actual** 11440D calculation.

For P the two-state projector, R=1-P, and V the matched hopping matrix with unit coefficient, exact results (finite numerical inner-product controls of algebraic identities) are
  P V P has squared identity;
  (R V P)^dagger (R V P) = (24/7) P,
  H_loc R V P = 28 R V P,
with H_loc shifted to zero on P. Every direction of the transverse hop yields squared norm 12/7 and field change of one unit. The weight follows from the G2-invariant env3 density matrix on the seven irreducible transverse modes, equal to (3/7) I: transfer squared norm Tr(D(1-D))=12/7. The two uniform-occupation labels give orthogonal leakage vectors because transverse hopping preserves each local uniform occupation. The code verifies these coefficients and the excitation-shell equation against the actual full chart Hamiltonian.

For t<1.5, define delta=12-8t>0. Since each of the eight fermion bond operators has norm <=1, the full ground E_g in this sector obeys (R H R-E_g)>=delta R: trial uniform-at-right has E=0, so E_g<=0. Schur complement gives
  E_P - (24/7) t^2/delta <= E_g <= E_P,
  ||R ground||^2 <= ((24/7)t^2)/(delta^2+(24/7)t^2).
This is a finite-volume controlled low-sector comparison, not a claim of an exact invariant ground projection. The actual finite numerical controls (16 parameter combinations) satisfy the bounds. Even at t=1, overlap is at least .9955 in these sampled models; at t=.2,kappa=1, E_g=-.04324808, projected E=-.03851648, overlap=.99983667. The electric field mean varies from .5 at zero electric coefficient to .0357623 at kappa=1,t=.2 (and .00438626 at kappa=3), showing genuine electrical backreaction. These values are not measured charges.

Virtual electric susceptibility: consider the t->0 energy denominators for transverse hops out of left (E=1) or right (E=0) low state, subtracting its unperturbed energy. The exact excited shell +28 implies second-order transverse self energies in the computational basis,
  delta_L/t^2 = -(12/7)[1/(28-kappa)+1/(28+3kappa)],
  delta_R/t^2 = -(24/7)/(28+kappa).
These are the diagonal second-order block-diagonalized corrections (uniform first-order hopping retained; they exclude its diagonalization). Off-diagonal second-order paths cannot change uniform location and return both environments, so vanish. For 0<=kappa<28,
  (delta_L-delta_R)/t^2 = -(12/7)*8 kappa^2/[(28+kappa)((28+kappa)^2-4 kappa^2)].
At zero kappa the correction is common -6/49 per t^2; at nonzero coefficient it renormalizes the energetic electric step, quantifying why a common strong operator need not have a free physical spectrum. These are perturbative coefficients in the stated local finite model, not a derived continuum dielectric constant. For a left state degenerate with some other excited levels the block-diagonalization requires avoiding those resonances; the tested small kappa values <=3 lie well below the local gap12 and denominators are safely separated.

## 4. Exact cyclic gauge winding and all-time path confinement in a rank-one channel control

A different exact invariant subclass supplies only the rank-one balanced matching matrix n n^T per link with n=(1,...,1)/sqrt8, i.e. only c_u0^dagger U c_v0 propagates, while retaining both interacting local Cayley environments in a fixed env3 eigenstate. This is a physical U(1) coupling (charge generator remains Q), but not eight matched hops; in this comparator environment charges are immobile. Consider single uniform charge x on path or cycle, with one static compensating background charge at site0 in addition to env3. This is an exact sector, not a low-energy extrapolation of full matching.

On an open path, solving Gauss with zero exterior flux gives precisely x links carrying unit flux, all other fields zero. Electric potential is kappa*x. With matter hopping norm <=2t and initial charge at x=0, the conserved energy expectation is zero. Hence for all times
  kappa <distance> = -<H_hop> <=2t,
and the same bound for any finite path ground state (trial upper energy zero). At fixed positive electric stiffness this confinement bound is length-uniform; free unbounded transport of the protected operator is not recovered simply by charging it. 16 finite-path controls through 256 sites verify energy, normalization and distances at t_phys=0,1,2,4,8,16. Screening by freely moving transverse charges is not present in this exact subclass; the two-cell full matching calculation above shows the distinction.

On a supplied cycle of length L use oriented edges j->j+1 and integer harmonic field k=E_(L-1). The exact solution of Gauss law is E_j=k-1_{j<x}. The charge hopping x forward decreases its traversed link field by one; upon wrapping L-1->0 the label k decreases. A magnetic Wilson-loop term W (the cycle regarded as a single face, not intrinsic 1D Maxwell magnetic energy) raises all electric fields simultaneously, shifting k->k+1. The bijection
  y=x-Lk in Z
unfolds the joint **charge and winding register** to a single integer line. Matter hops become y->y±1; loop flux updates become y->y±L. Its electric potential is
  V(y)=kappa [x(k-1)^2+(L-x)k^2], x=y mod L, k=(x-y)/L.
This is an exact operator equivalence on l2(Z); both changes coexist and have reciprocal electric dynamics. It does not decompose into free matter and magnetic bands because V(y) is not constant. The verifier builds original integer-field Gauss transitions and independently constructs the unfolded sparse matrix with two hopping lengths, checks equality entry by entry. All 24 tested loop spectra and time evolutions (L=4,6,8, magnetic coupling 0,.5,1, two cutoffs) preserve normalization and energy. At L8,kappa=1, magnetic and matter hopping both 1, ground E=-1.37734820, gap1.35515207, ground harmonic winding variance .23648127, maximum measured dynamic winding squared .51996668 during the supplied time interval. This is a finite flux/matter model, not an acoustic photon.

Truncate |k|<=K only for numerical replay. Outside this band V>=kappa L K², hopping norm <=B=2(t+m). Full trial energy <=0; for delta=kappa L K²-B>0 the Schur complement bounds the truncated ground-energy error <= B²/delta and outside probability <= B²/(delta²+B²). Hence the approximation has a rigorous vanishing cutoff bound. The measured cut8/16 energy differences are <1e-7 across controls, independently stronger than the conservative bound in these finite tests.

## Replay and limits
Run `python cayley_u1.py`, `python quantum_link.py`, `python loop_transport.py` from this directory (NumPy, SciPy, SymPy dependency). Each writes its frozen JSON. `cayley_winding.py` is the prior solver dependency, not an additional independent replay. The first module uses Gaussian-integer matrix algebra, exact polynomial and charge-state traces; the second verifies exact integer CAR/Gauss/number identities and finite sparse spectra; the third exact integer Gauss transitions and numerical spectra/time evolution plus analytic cutoff and all-time bounds.

The signed pair-transfer strengths, graph, charge twirl, compact link Hamiltonian, reference fillings, compensating background and rank-one controls are supplied. No proof of derived U(1) gauge dynamics, light-like Coulomb photons with these mobile matter excitations, ordinary 3D monopole response in this new model, chiral isolation, Standard Model charges/masses, continuum limit, or experimental TOE follows. A quantitative next step is extending the full matched model to a spatial array and bounding spectator screening and transverse current susceptibility rather than equating the isolated strong-operator equation to free relativistic propagation.

Portability verification: a symmetry-even Krylov start can miss odd cycle excitations. The final fixture uses complete dense diagonalization of these modest finite cycle sectors, so the excitation gap includes both reflection sectors. Exact Gauss checks, unfolded operator equivalence, propagation and energy-conservation conclusions are unchanged.
