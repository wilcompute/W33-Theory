# Addendum: exact separation of Wilson phase and local winding sensitivity

The prior persistent/crossing estimates suppress high-curvature cells; this addendum identifies a more precise remaining Wilson target. For the finite full link torus, the positive ground Omega of H=(U/2)E²+K V(C theta) is invariant under every continuous flat translation theta->theta+y with Cy=0, by uniqueness and positivity. Its lifted stationary diffusion obeys
d theta=sqrt(U)dW+U grad log Omega(theta) dt.
The drift lies in (ker C)^perp, and depends only on the projection onto that space. Flat Brownian increments therefore are independent of the projected curl dynamics, even if the initial flat and curl coordinates are correlated (W is independent of initial theta). Use continuous real lifts for increments, retaining all integer winding. For an integer open path gamma, the ground spectral Wilson rectangle is Z(T)=E[exp(i gamma.(theta(T)-theta(0)))], up to complex conjugation which gives the same real positive spectral function. Orthogonal projection exactly factors it:
Z(T)=exp[-UT ||P_kerC gamma||²/2] Z_curl(T),
Z_curl(T)=E exp[i (P_curl gamma).(theta(T)-theta(0))].
Z_curl is real positive because the full spectral expectation is positive and the flat Gaussian factor is positive. This result does not assert a local Hamiltonian logarithm of the projected process or a noncompact approximation.

On the periodic native triangulated torus ker C decomposes orthogonally into vertex gradients and three harmonic directions. For the path gamma from source to sink with divergence rho, let l=D^T (DD^T)^+rho and h_gamma=P_harm gamma. Then P_kerC gamma=l+h_gamma. The bare phase action therefore already has a bounded electrostatic flat contribution plus a small harmonic correction. In the native step set d all seven nonzero binary vectors, homogeneous harmonic edge fields are a.d, a in R³. Their metric per cell is S=sum_d d d^T=2I+2J, S^-1=I/2-J/8. A straight path of length ell along a coordinate axis carries harmonic projection h_gamma,e=(ell/L³) d.S^-1 e_axis, so ||h_gamma||²=3 ell²/(8L³).

For any integer local full winding n in link space, the curl phase due to a lifted increment 2pi n is
2pi (P_curl gamma).n = -2pi (l+h_gamma).n mod 2pi,
because gamma is integer. In particular, the sum over individual unit-link winding phase distances squared is
sum_e dist(2pi (P_curl gamma)_e, 2pi Z)^2 <= 4pi² (||l||²+||h_gamma||²).
This sensitivity is bounded independently of a growing straight path ell<=L/2. In three dimensions the Coulomb norm has the direct finite Fourier bound
||l||²=(1/L³)sum_(q!=0) 2(1-cos q.ell)/[2 sum_d(1-cos q.d)] <= 3+pi²/(12L)
by retaining coordinate-axis steps, denominator >=16|k|²/L² for signed Fourier index k, and counting max-norm shells (at most 24m²+2 each). The harmonic term vanishes as O(1/L) for ell proportional to L. Thus each local *full* winding is seen only through a fractional Coulomb/harmonic projection, not through the long integer string. This is an exact algebraic explanation for why a Wilson perimeter proof might follow from a controlled joint winding cluster expansion, rather than repeated charges along the path.

Native Fourier replay L=8,16,32,48,64, ell=L/4 gives ||l||²=.162805,.174604,.180567,.182561,.183559 and exact harmonic norms .00292969,.00146484,.000732422,.000488281,.000366211. The total modulo-integer winding sensitivity divided by (2pi)² exactly matches the sum to numerical precision, whereas bare path norm grows 2,4,8,12,16. The flat Brownian factors at T=ell,U=1 are .847271,.703183,.484230,.333439,.229603, exhibiting a perimeter-compatible exponent. The uncontrolled Z_curl factor could still cause additional (including area-law) decay. One cannot infer a lower bound from the square-summed single-winding sensitivities absent control of correlations and the principal smooth-field phase. The earlier normalized bad-flux cluster bound supplies one ingredient, not the winding characteristic function. Replay dec29q_photon_winding.py and corresponding JSON.

