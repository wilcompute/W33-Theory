# Common matter-induced gauge stiffness and inertia: a three-face frequency test and compact quantum obstruction

This extends the prior two-hexagon static induction and shared-link recoupling to a three-hexagon chain (14 sites,16 bonds), studying actual *dynamic* susceptibility of the filled staggered band. It identifies a critical distinction: a controlled classical small-frequency pole need not justify quantizing the same effective rotor for a single matter copy.

## Exact common response kernel

Let B be the oriented vertex-edge incidence and C the oriented edge-face cycle matrix. Here C^T C has rows (6,-1,-1),(-1,6,0),(-1,0,6), eigenvalues 6-sqrt(2),6,6+sqrt(2). Bipartite mass ±Delta (Delta=1 in numerical data), hopping h exp(i A_e). Fill the negative one-particle band. At flat field E_0, the magnetic Hessian K and diamagnetic D_dia can be computed from positive occupied-to-empty gaps d and current entries J_{e,uo}=<u|∂_e H|o>. For zero-flux real reference, the *complete symmetric real retarded spatial response* below the first gap is
 K(omega)=D_dia-2 sum_{uo} d Re(J J†)/(d²-omega²)
          =K(0)-omega² M(omega),
 M(omega)=2 sum Re(J J†)/[d(d²-omega²)].
The zero frequency mass is the established adiabatic reaction-force mass tensor, positive semidefinite. The imaginary-frequency M(i nu) similarly gives K(i nu)=K0+nu² M(i nu), with exact bounds (1+nu²/d_min²)^-1 M0 <= M(i nu) <= M0. At nonflat phases there can also be antisymmetric Berry response, computed separately as 2 Im sum JJ†/d².

Exact gauge Ward identity follows by differentiating H(A+B^T theta)=exp(i theta)H(A)exp(-i theta): B J=-i d rho for interband density matrix entries. K(0) B^T=0. Tested all 16 link channels and 14 densities at zero and random nonflat fields, max residual1.17e-15 in Ward and ~2.5e-15 static gradient. Finite-difference Hessian along random directions reproduces the spectral Hessian (absolute max5.38e-8, including cancellation in tiny stiffness). Flat Berry exactly zero; nonflat Berry generally nonzero, max .0002262 at h=.35, so scalar stiffness alone is not the complete nonflat dynamics.

## Dynamical elimination of longitudinal fields and common gauge coefficient

Choose orthonormal edge bases Z=ker B and G=im B^T. In temporal gauge the density/Gauss constraint eliminates the longitudinal electric component using the Schur complement, M_eff=Z^T M Z - Z^T M G (G^T M G)^-1 G^T M Z. Equivalently integrate the longitudinal scalar potential. In the actual three-dimensional cycle subspace solve zeros of K_T-omega² M_eff(omega) with K_T=Z^T K(0) Z. M(omega) is monotone positive below d_min, so the Schur minimum is monotone and each ordered eigenvalue decreases (strictly when M_eff>0). At weak h,
 M0=(h²/(4 Delta³)) I+O(h^4/Delta^5),
 K0=(3 h^6/(8 Delta^5)) C C^T+O(h^8/Delta^7),
 hence omega_j=(h²/Delta) sqrt((3/2) lambda_j(C^T C)) [1+O(h²/Delta²)].
The magnetic term follows from the shortest length6 closed walks around each face; electric coefficient follows from one virtual hopping to the empty sublattice across each edge with gap2Delta. All magnetic modes are field oscillations on this small graph, not yet spatially propagating photons.

At zero flux, H0 is scalar in matter representation indices and J_e factors with the selected Lie algebra generator. Thus both static magnetic and complete retarded electric matrices are multiplied by the same trace index for a common hopping/mass roster. For the prior supplied SM15 band the indices are 2,2,10/3 for color, weak, conventional hypercharge, so the common clock cones match exactly within this linearized finite model and the common ratios are known hypercharge normalization. All 12 independent gauge generator directions have the same three classical cycle roots, no independent bare electric coefficient needed at this response level. This is not a derivation of low-energy gauge coupling normalization or a nonlinear non-Abelian theory. The scalar response calculation is applied to group factors by an exact factorization identity, not by separate simultaneous 12-field numerical run.

Exact dynamic roots: h=.04 [0.00418197,0.00478662,0.00531961], matter threshold2.0002745; h=.15 [0.05634770,0.06500473,0.07203260]; h=.35 [0.26027081,0.30848304,0.33871904], threshold2.0209084. Full frequency dependence included rather than just diagonalizing a static derivative expansion. Five h values tested.

## Quantum compactness changes the conclusion

Quantize a *candidate* compact low-frequency Abelian effective rotor on the three cycle angles phi=C^T A, period2pi for a unit-charge band. The reduced inertia inverse is M_phi^-1=C^T Z M_eff(0)^-1 Z^T C. For N identical gapped matter copies, inertia is N M_phi; leading magnetic potential is -N J sum cos(phi_i), J=3 h^6/(8 Delta^5). The harmonic classical frequencies do not depend on N: both response tensors scale with N. But compact quantum excitation energies are completely different.

The effective free rotor kinetic spectrum is n^T M_phi^-1 n/(2N), n integer 3-vector; smallest nonzero energy g0 >= lambda_min(M_phi^-1)/(2N). The perturbing potential norm <=3 N J. Exact lower bound on full rotor gap by minmax,
 gap >= g0 - 6 N J.
Ground energy <=0 by trial uniform rotor (potential mean zero). Projecting Schrödinger equation onto nonzero Fourier modes gives sqrt(1-|<uniform|0>|²) <= 3 N J/g0. This proves the weak-h ground is almost flat *in angle*, not localized near the classical Wilson minimum, for fixed N. Both conclusions are rigorous in the supplied leading compact rotor model, not conclusions about the spectrum of the exact microscopic matter theory. The same parametric bounds hold with the full exact static potential instead since its mean-subtracted norm is O(N h^6/Delta^5) on this finite graph.

As h/Delta ->0, g0 scales Delta³/(N h²), whereas magnetic energy scale is N h^6/Delta^5. A localized weak-field quantum mode requires N(h/Delta)^4 large (up to finite geometry constants); a controlled classical response below the matter gap alone is insufficient. The induced rotor kinetic gap diverges above the matter threshold for fixed N and sufficiently weak h, exactly where the derivative expansion used to produce its kinetic operator becomes invalid. Thus the naive matter-only compact quantum photon construction cannot claim the small harmonic pole as a self-consistent microscopic excitation at fixed N. Extra bare inertia, many copies, macroscopic collective scaling, or a nonperturbative dynamical parent would be required.

Numerical compact rotor control using exact zero-frequency inertia but leading Wilson potential:
 - h=.08, N=1: lowest harmonic root .01656, but compact rotor gap 1913 (rigorous lower bound1462), matter threshold2.001; mean cos(phi) ~5.13e-11.
 - h=.08, N=10,000: gap .19131 and mean cos .00513 (delocalized); at N=100,000 gap .01984 and cos .42758, moving toward harmonic regime.
 - h=.15, N=10,000: gap .06241064, cos .53698, converged under Fourier cutoff4->7 (gap discrepancy 1.2e-11). Harmonic full response .05634770. At higher copy counts/localization finite cutoffs need enlargement; data explicitly retain cutoff labels and high-N estimates are not certified.
 - h=.25, N=1: compact gap230.968 (lower175.596), much larger than threshold2.011. At N=10,000 cutoff7 gives compact gap .174139, cos .943828, but cutoff4 gap .189882; convergence not asserted. Higher-order magnetic corrections are appreciable at this h and the effective rotor uses leading potential only.

## Context and limits

Repo searches identified Dec30 constrained_geometry/induced_response (dimer and planar comparator exact Ward; independent normalization ambiguity) and Dec23 tetrahedral_charge_shared_matter/compact (earlier joint electric/magnetic response and bare electric obstruction). This investigation specifically extends the shared two-hexagon geometry to a multicycle full link response with exact subgap poles, no supplied bare electric coefficient at response level, and explicit compact quantum rotor localization/adiabatic self-consistency test. Established induced mass tensor: https://arxiv.org/abs/1309.6354; heavy matter induced gauge interactions https://arxiv.org/abs/hep-lat/9211016. No new physical constants, actual SM dynamics, chiral regulator, full gauge Hilbert-space quantization from bare matter, or interacting 3+1 continuum claim. Reproduce OPENBLAS_NUM_THREADS=1 python gauge.py > gauge.json (NumPy/SciPy).
