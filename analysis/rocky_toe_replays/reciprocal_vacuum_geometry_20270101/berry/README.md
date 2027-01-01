# A charged Cayley vacuum with flat order-seven holonomy and integral opposite Chern charges

## Scope and relation to earlier work

The directly preceding packet exchange_cayley_20270101/gauge supplied the actual charge-preserving two-fermion pair-transfer parent H_T on eight complex modes, with exact strong mode c0=sum_i c_i/sqrt(8), energy -24 vacuum, environmental fillings 3 and 4, Q=N0+Q_perp. The preceding Cayley construction recovered common G2 from two native torsion Cayley forms and distinguished it from mere group-order matching. The older septit optical marker construction obtained seventh-root phase by a supplied protected read/phase/unread primitive. The present calculation gives a different route to a seventh-root phase: continuous gapped orbital deformation of the actual pair-transfer vacuum. Targeted git-grep for SU(7)/G2, Lagrangian orbit, three fermions/seven modes and septit Berry found no previous native derivation of this orbit and its charge-four bundle (not an exhaustive historical novelty claim).

The identification of stable three-forms and G2 is established mathematics [Hitchin](https://arxiv.org/abs/math/0010054); see [Sárosi and Lévay](https://arxiv.org/abs/1312.2786) for Fano geometry of three-fermion entanglement, [Bedulli and Gori](https://arxiv.org/abs/math/0604169) for homogeneous Lagrangian orbits, [Simon](https://doi.org/10.1103/PhysRevLett.51.2167) for geometric holonomy and [Fukui, Hatsugai and Suzuki](https://arxiv.org/abs/cond-mat/0503172) for discretized Chern evaluation. The project-specific results below start from the actual prior Cayley parent, not a postulated standard G2 state.

## 1. The exact native three-form and dual four-form

Transform to the eight real orthonormal Hadamard orbital combinations, with mode zero exactly uniform. The seven transverse modes have a unique ground vector phi in wedge^3 C^7 and psi in wedge^4 C^7. The two signed integer coefficient vectors have squared norm 28, exactly -24 eigenvalue and agree under Hodge duality up to overall sign. In the Hadamard convention phi has 28 nonzero coefficients +/-1, not the usual seven-term sparse representative.

Compute B_ij=coefficient of volume in (i_i phi) wedge (i_j phi) wedge phi, before dividing out sqrt(28). The result is B=+/-48 I7 exactly. Thus the normalized form is a real definite stable three-form (orientation sign depends on phi). The normalized one-particle reduced density is exactly (3/7) I7. The four-form has density (4/7) I7. Integer nullspace of the map so(7) -> wedge^3 R7, X -> dGamma(X)phi has dimension 14. The 14 generators annihilate the native form and commute with the full physical H_T in **all nine physical number sectors**, 126 exact integer commutators. A real definite three-form has compact stabilizer G2, so these identities identify its native action.

The projective stabilizer of phi under SU(7) is G2 times the central Z7. Indeed for U taking the ray to itself, covariance of the cubic metric B implies U^T U is scalar; unitarity then makes U a scalar times a real orthogonal matrix. Absorb a sign to choose that real matrix in SO(7). Its determinant and transformation of B force it to fix phi (not send phi to -phi). Its scalar factor has seventh power 1. Exact-vector stabilizer in SU(7) is G2 (since 3 and 7 are coprime); four-form gives the same result since 4 and 7 are coprime.

## 2. Flat Lagrangian orbit; torsion holonomy without a local curvature

The projective orbit of the ground ray is M7=SU(7)/(G2 x Z7) of real dimension 48-14=34, inside CP^34 of real dimension 68. For a normalized moving frame gamma=Gamma(U)phi, its Berry connection is
  <gamma|d gamma> = Tr((3/7)I U^dagger dU) = 0.
This is identically zero on the SU(7) lift. The projective orbit therefore has zero pulled-back symplectic form and half ambient dimension: Lagrangian. This does not mean its metric is zero. Since SU(7) is simply connected and G2 connected, pi1(M7)=Z7, so a locally flat line bundle can have nontrivial discrete holonomy.

Take U(s)=exp(2pi i s diag(1,1,1,1,1,1,-6)/7) for 0<=s<=1. This is a closed projective loop with U(1)=zeta_7 I7, but the lifted ground vector picks up zeta_7^3. Its four-form partner picks up zeta_7^4. The geometric relative phase is exactly zeta_7. On the physical charge-four pair u=c0^dagger phi, v=psi (both have total charge 4) this is a non-Clifford relative phase, not forbidden by total charge superselection. On the strong-mode occupancy doublet with the same environmental filling the phase is common, so it is NOT a phase gate on that particular doublet. The construction evolves the two-body H_T by orbital conjugation, preserving its locality in particle degree, charge conservation, c0, spectrum and gap. It is a controlled path in parameter space, not an autonomously selected loop.

Exact rotating-frame dynamics for H(s)=Gamma(U(s)) H_T Gamma(U(s))^dagger on the 35-dimensional environmental sectors yields convergence to the geometric phase over times 1 to 128; at T128 both return infidelities below 3e-6, both individual phase distances about .002697. These finite-rate errors are not mathematically zero. The induced leading dynamical phase is common to the two charges because Hodge conjugation reverses the traceless generator. A supplied counterdiabatic one-body term i dot Gamma(U) Gamma(U)^dagger gives exact parallel transport up to the equal dynamic phase, but then that extra control is needed. Robustness of the torsion result is only against orbit-preserving gapped path homotopy, not arbitrary perturbations.

## 3. Exact geometric metric/response versus local Berry curvature

Take the Hilbert-Schmidt orthonormal su(7) basis, decomposed as real antisymmetric (21) and imaginary symmetric traceless (27). The 21 further split G2 (14) and its 7-dimensional complement. Both native environmental states have quantum metric eigenvalues
   0 (14), 6/7 (7), 2/7 (27).
Proof: G2 invariance makes the tangent Gram scalar on each of these real irreducible sectors; exact tensor contraction and the normalized Hilbert-Schmidt basis give the stated scalars (the supplied code explicitly checks all Gram entries and degeneracies). The Berry curvature vanishes on all 48x48 components. More than a geometric analogy, the Hamiltonian response obeys
   (H_T+24) dGamma(X_7)phi = 12 dGamma(X_7)phi,
   (H_T+24) dGamma(X_27)phi = 28 dGamma(X_27)phi,
and so for the dual state. These identities are validated for the actual tangent vectors. For a normalized one-body Hermitian source along these sectors the second-order static susceptibility is twice metric/gap: 1/7 and 1/49. This shows that nonzero energetic response is possible even with zero local Berry curvature, and an exact 7:1 ratio in this normalization. It is not physical hypercharge or gravitational stress.

## 4. Moving the strong mode changes the geometry: opposite nonzero curvature

Now allow U in SU(8) on all orbitals (no change of particle degree or total conserved U(1) charge). The genuine charge-four vacuum doublet u=c0^dagger phi, v=psi spans two eigenlines distinguished by the occupations of the strong mode. The complete projection of each of the 64 elementary one-body operators is exact:
   P c_i^dagger c_j P = 0 for i!=j;
   at i=j=0: diag(1,0);
   at i=j>0: diag(3/7,4/7).
Therefore the projected Wilczek-Zee connection in this moving frame is diagonal, even though the whole charge-four sector is degenerate:
   A = diag(4/7,-4/7) (U^dagger dU)_00 .
It is not flat when the line n=U e0 is moving. The off-diagonal matrix elements are identically zero, not an adiabatic approximation. Its curvature rank on the orbit is 14 (the real dimension of CP^7). The verifier checks all 1953 generator pairs with max residual 2.23e-16, and explicit SU(2) orbital latitude holonomies at four angles using discrete polar overlaps. It gives opposite phases -/+ (8pi/7) sin^2(theta) up to orientation convention.

A useful distinction: the fractional factors +/-4/7 cannot define globally valid line-bundle Chern numbers on CP^7 alone. The actual parameter space has the transverse G2 structure attached. The stabilizer of the full charge-four doublet is precisely U(1) x G2 embedded as diag(c^-7,c O), c in U(1), O in G2. To see necessity, any line in the two-dimensional subspace has diagonal one-particle density, with occupation one (zero) of a distinguished orbital attained uniquely at u (v). The two extreme states cannot be exchanged by unitary orbital action since their density eigenvalue spectra differ. Thus a stabilizer fixes both rays and the strong-mode line, and the seven-dimensional block is scalar times G2 by section 1. Conversely these rotations preserve the doublet (and H_T by the stabilizer integer check). The orbit is real dimension 63-15=48.

The fibration M7 -> M8=SU(8)/(U(1) x G2) -> CP^7 sends the frame to its strong-mode line. Its fundamental group vanishes, pi2(M8)=Z; the map to pi2(CP^7)=Z lands in 7Z. This follows either from the long exact sequence, or by the stabilizer clutching loop:
  U(alpha)=diag(e^-7i alpha,e^i alpha,...,e^i alpha).
On the strong-mode line it winds -7; on the two charge-four ground lines, winding -4 and +4. The determinant line is trivial. Consequently on a generating two-sphere of M8:
  (c1(strong),c1(u),c1(v)) = (-7,-4,+4)
in the overlap orientation convention. Integral flux, not fractional monopoles on CP^7. In particular a degree-one map of the carrier direction into CP^7 does NOT lift to this complete vacuum geometry on a two-sphere; the minimal nonzero lifted degree is seven.

## 5. Explicit Chern sphere in the original physical states

No reliance on homotopy numerology: construct a disk by multiplying seven determinant-one 2x2 blocks, each mixing mode zero with one transverse mode. Each block is [[r e^-i phi,-sqrt(1-r^2)],[sqrt(1-r^2),r e^i phi]], continuously constant at r=0 and diagonal at r=1. Their product fills the stabilizer clutching loop above. Both boundary circles collapse to points in the projective state space, yielding a sphere representing the primitive generator. Apply each block to the actual 70-dimensional charge-four states by CAR exterior action with all reordering signs.

On meshes 17x96 and 33x192, gauge-invariant plaquette overlaps independently give the three winding integers (-7,-4,+4) at both resolutions. The largest plaquette angle at fine mesh is .0179999 (well below pi), and minimum radial overlap .9915986. This is a topological response in a supplied orbital-parameter family, not an electromagnetic magnetic charge, not a space-time Berry monopole, and not a claim that a direction field or its winding is dynamically selected.

## Replay and remaining tests

Run orbit.py, stabilizer.py and bundle.py (NumPy/SciPy/SymPy). Each writes its own JSON. cayley_u1.py and cayley_winding.py are copied prior dependencies. Verify physical U1 charge, density, integer tensor/stabilizers, tangent sectors and actual gapped unitary dynamics. Orbital controls are supplied and can in principle be generated by one-body Hamiltonians; the native Hamiltonian rotates by pair-transfer conjugation. The next challenge is a spatially local reciprocal interaction between two such moving vacuum frames that selects their relative transport, not an imposed Berry path. The shared Chern bundle can motivate defects and holonomic gates at fixed total charge; actual spatial dynamics, disorder/noisy gate behavior, and continuum electromagnetic/gravitational identification are open.

## 6. Reciprocal frame selection: the vacuum prefers orthogonal carrier lines

A Berry parameter family does not by itself tell us which frames are favored. Give two cells their actual rotated charge-preserving parents, total physical charge six, three fermions per cell at zero hopping, and no uniform-mode occupation. Use full matched hopping across all eight physical orbitals. In the basis of respective local frames the link is their relative U8 matrix; there is no rank-one approximation. In the Gauss sector with backgrounds (3,3) and zero exterior flux, the electric link is exactly E=Q_L-3. Thus adding kappa E^2 keeps exact gauge reciprocity and imposes no field cutoff.

Let x=|n_L^dagger n_R|^2. The unique unperturbed ground product has two directions of virtual hops. An electron removed from a transverse occupied mode has exact shell gap 16. Adding it to the other empty uniform mode costs 0, and adding to that cell's transverse modes costs 12; these shell equations are verified in the entire local one-particle-addition/removal vectors. The squared weights summed over both hop directions are
   w16 = 2(3/7)(1-x),
   w28 = 2(12/49)(6+x).
This follows directly from Tr(P_L P_R)=6+x for the two seven-dimensional transverse projectors and the exact one-body density (3/7) P. A virtual hop changes E by +/-1, adding kappa to either shell. The second-order ground energy response is therefore
   E^(2)(x)/t² = -w16/(16+kappa) - w28/(28+kappa).
Its slope is strictly positive for kappa>=0; at kappa=0 it is 99/2744, at kappa=1 810/24157, at kappa=4 27/980. In this vacuum, *orthogonality*, not aligned transport, is selected by two-body reciprocal virtual exchange. An isolated charged uniform carrier has projected first-order matching overlap |<n_L,n_R>|, favoring alignment instead in a restricted coherent-carrier comparator. Do not identify that comparator with full finite-density phase selection.

We independently assembled all 8,008 states C(16,6) of the full local-parent/two-cell Gauss model and ran 60 exact finite-sector sparse ground calculations, x=0,1/4,1/2,3/4,1; kappa=0,1,4; t=.025,.05,.1,.2. All hop signs obey CAR and all nonzero hops change E by exactly one. The two predicted shell components and norm weights are checked for every frame. Every tested set has strictly increasing ground energy with x. The perturbative coefficient is exact across the full interval of relative unit-vector orientation and any transverse frame choices (the shells and densities are G2 isotropic); numerical full spectra used a single supplied relative plane rotation at each x.

This gives an actual energetic response of the native vacuum to relative carrier orientation, rather than an inferred Berry force. But it does not select three-dimensional space: any degree-three graph admits a proper four-coloring, and four orthogonal carrier lines in the eight-dimensional orbital space satisfy all pairwise second-order orthogonality minima. On an arbitrary supplied graph, higher-order loops, charge occupancy and dynamical geometry must be addressed jointly. No claim of spontaneous continuum geometry or gauge field has been made.

Replay additionally frame_contact.py, producing frame_contact.json.
