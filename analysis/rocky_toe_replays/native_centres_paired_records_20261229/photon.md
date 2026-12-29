# Screened periodic flux dressing gives an exponentially small weak-coupling upper bound on the Wilson string slope

Follow-up to master f0c22107, incoming d6a4a69 (Pass 13131 reservation), Life v0.35, especially analysis/rocky_toe_replays/pascal_signed_flag_dynamics_20261229/photon.md and photon_winding.md. We use the actual compact continuous-time Hamiltonian and its previously proved stationary local magnetic tilt and crossing bounds, not a Gaussian assumption. The output is an upper bound on the static **long-time Wilson spectral slope**, exponentially small as the coupling weakens; it is not a proof of zero tension at a fixed nonzero coupling. The native flat/curl Wilson factorization is consistent with the new result. A positive lower bound on the square-aspect rectangle remains open.

## 1. A rare-event bound for the square flux

Set R=sqrt(K/U). On the periodic Freudenthal triangulation L³ choose the embedded cubic axial links and its three square faces per cell. Each square face is the sum of two native oriented triangular faces sharing the diagonal. Thus for the principal angles, |square flux|>=pi/2 implies at least one of its triangular fluxes has magnitude >=pi/4.

Generalize the previous single-face theorem to an arbitrary high threshold b in (0,pi). Write v=1-cos b and choose low threshold epsilon with 1-cos epsilon=v/3. The gap of the cosine observable between low/high bands is d0=2v/3. Use the prior stationary reversible forward/backward martingale crossing probability <=4 exp[-d0²/(96Uh)] for a time block of length h and the exact localized Ginibre tilt persistent probability <=exp[-(Kh/2)(v/3-sqrt(3)/R)]. Balance leading exponents at h=(d0/sqrt(48v/3))/sqrt(UK). A high flux at a chosen instant lies in either a crossing or persistent cell. Consequently
P(|principal B_triangle|>=b) <= min{1, [4+exp(sqrt(3v)/12)] exp[-v^(3/2) R/36]}.
For b=pi/2 this recovers the earlier result. For b=pi/4, union over the two constituent triangles proves the uniform square-flux probability bound
p(R) = min{1, 2[4+exp(sqrt(3v)/12)] exp[-v^(3/2)R/36]}, v=1-1/sqrt(2).
No independence of triangle fluxes, square fluxes, or time cells is used.

## 2. A globally periodic, gauge-equivariant test state

Use C_square for the cubic square boundary/curl matrix extended by zero columns on non-axial links. For a straight axial string gamma of length ell<=L/2, gamma is an integer link vector with source-sink divergence rho. Let P be the orthogonal projection in the cubic axial subspace onto im(C_square^T) and choose the real screened plaquette coefficient vector
b_mu=(C_square C_square^T+mu² I)^(-1) C_square gamma, mu>0.
Define the continuous periodic sawtooth s(B)=B for principal |B|<=pi/2 and s(B)=sign(B)(pi-|B|) outside that interval. Its derivative is +1 in the low band, -1 outside; it is continuous across +/-pi, absolutely continuous on the circle, and H¹. The dressing is
f_mu(theta)=exp[i gamma.theta - i sum_p b_mu,p s((C_square theta)_p)].
This is a genuinely periodic function on the full compact link torus, with unit modulus. Under a vertex gauge shift gamma gives exactly the desired charged character, and the periodic flux term is invariant. It introduces no modified Hamiltonian or fractional electric charge. The ground-transform identity on the finite link torus is exact:
epsilon(f_mu) = <Omega f_mu,(H-E_g)Omega f_mu> = (U/2) E_{Omega²} ||gamma-C_square^T[b_mu * s'(B)]||².
The norm denominator is one. This holds in H¹ by smooth approximation or the Sobolev chain rule.

Split the gradient into orthogonal cubic flat part l_c= (I-P)gamma and cubic curl part r_mu+2 C_square^T(b_mu * I_bad), with r_mu=P gamma-C_square^T b_mu. In Fourier, C_square^T C_square has eigenvalue lambda=4 sum_i sin²(q_i/2) on the two transverse coordinates and zero in the longitudinal coordinate. In particular ||C_square||²<=12. The elementary vector inequality ||u+v||²<=2||u||²+2||v||² and the uniform one-square probability bound (no factorization) give
E_gamma-E_g <= epsilon(f_mu) <= (U/2)[||l_c||²+2||r_mu||²+96 p(R)||b_mu||²].
Here E_gamma is the lowest energy in the electric coset gamma+im_Z(C_native^T). Multiplication by the sawtooth dressing involves only integer Fourier combinations of square characters, which are sums of native triangle characters, so the variational state is indeed in that coset. This avoids silently changing the harmonic sector.

## 3. Uniform Fourier control

Let q_i=2pi k_i/L, signed Fourier indices |k_i|<=L/2, t_i=4 sin²(q_i/2), lambda=t1+t2+t3. For gamma along the first axis its one-dimensional factor S_ell(q1)=sum_{j=0}^{ell-1} e^(i j q1), and sum_{k1}|S_ell|²=L ell. Set the transverse factor 1-t1/lambda for nonzero momentum and zero for the harmonic mode. Then
||r_mu||² = L^-3 sum_q |S_ell|² (1-t1/lambda) (mu²/(lambda+mu²))²,
||b_mu||² = L^-3 sum_q |S_ell|² (1-t1/lambda) lambda/(lambda+mu²)².
Drop the transverse factor and keep lambda>=t2+t3. The r sum per length is bounded by A_L(mu)=L^-2 sum_{k2,k3} mu^4/(mu²+t2+t3)², and b sum per length by B_L(mu)=L^-2 sum_{k2,k3}1/(mu²+t2+t3). Bound the two-dimensional signed max-norm shell at m by at most 8m points, t2+t3>=16 m²/L². With a=mu L/4, use for m>=1
sum_m m a^4/(a²+m²)² <= integral_0^infty (x+1)a^4/(a²+x²)² dx = a²/2+pi a/4,
sum_(m<=L/2) m/(a²+m²) <= integral_0^(L/2) (x+1)/(a²+x²) dx <= (1/2)log[1+4/mu²]+pi/(2a).
Hence finite-volume analytic bounds
||r_mu||²/ell <= mu²/4 + pi mu/(2L)+1/L²,
||b_mu||²/ell <= (1/4)log(1+4/mu²)+pi/(mu L)+1/(mu²L²).
The cubic longitudinal norm is finite: the flat projection consists of the ordinary cubic unit dipole Coulomb field plus the harmonic constant axial mode. As in the earlier native Fourier bound, retaining t_i>=16 k_i²/L² and counting max-shells of size <=24m²+2 gives
||l_c||² <=3+pi²/(12L)+ell²/L³.
The cubic-only dressing is a conservative subcomplex trial, not the native optimal Coulomb projection.

Take ell,L to infinity with ell<=L/2 and fixed mu (thus fixed coupling first). Then
limsup (E_gamma-E_g)/(U ell) <= mu²/4 +12 p(R) log(1+4/mu²).
Choose mu²=p(R)>0 and also keep the trivial bare line upper bound 1/2:
**limsup (E_gamma-E_g)/(U ell) <= min{1/2, p(R)[1/4+12 log(1+4/p(R))]}.**
As R->infinity this is O(R exp[-cR]), c=(1-1/sqrt(2))^(3/2)/36. At R=3000,5000,10000 the upper bounds are 0.002749443754, 7.0676206382e-7, 3.9655947474e-16. These giant couplings reflect deliberately conservative proven defect tails, not an estimate of the physical transition. The bound does not establish zero slope at fixed R.

## 4. This really bounds the long-time Wilson rate

The full compact rotor vacuum in the electric Fourier lattice has support only on Gamma0=im_Z C_native^T: every torus flat translation preserving C_native theta mod 2pi leaves the unique positive angle-space ground invariant; its Fourier annihilator is exactly this integer lattice by the Smith normal form. For K>0 the finite-volume operator restricted to any coset Gamma=gamma+Gamma0 has in integer Fourier basis diagonal U||n||²/2 plus constant and off-diagonal negative hopping -K/2 for each triangle boundary shift. Its graph is connected by definition of Gamma. The confining diagonal and finite coordination give compact resolvent on each finite-volume coset. Semigroup positivity improving there implies strictly positive vacuum coefficients in Gamma0 and strictly positive coset-ground coefficients in Gamma. Therefore W_gamma Omega has strictly positive overlap with the Gamma ground, and the spectral representation of the actual Wilson rectangle gives
lim_(T->infinity) [-log Z_gamma(T)/T] = E_gamma-E_g.
This gives an exponentially small upper bound on the **sequential-limit Wilson string slope**, not only an unrelated trial state energy. It is independent of whether the Fourier ground overlaps shrink with separation. A perimeter bound at T proportional to ell additionally needs uniform control of those overlaps or another direct finite-time estimate; taking time first cannot supply that.

The existing phase-only topological lower bound (Dec29n, ternary_collision_record_genome_20261229/photon.md) still applies. Any H¹ unit-modulus compact equivariant trial has an integer winding carrying the source-sink divergence, and the previous uniform coordinate-conditional ground-density contrast gives an energy lower bound linear in distance for such restricted trials at every finite K. Thus our new screened phase-only upper bound can be exponentially small but cannot by itself yield zero string slope, even if actual compact matter is deconfined. Removing the phase-only obstruction requires nontrivial amplitudes, coherent path superpositions, or an alternative quantum spectral proof. This is consistent with the flat/curl separation and the earlier local-winding sensitivity bound.

## 5. Executed numeric certificate

20 Fourier calculations on L=8,16,32,64,96 with ell=L/4 and four mu values validate both analytic estimates and the orthogonal projection. At L96, mu=.05, actual residual/ell=4.8416077e-5, actual dressing norm²/ell=.55411567, analytic bounds .00155163 and 2.54249718. Cubic flat norm²=.49924127. The exact projection decomposition and shell bounds are analytic; the numerics are controls, not proofs.

Independent compact finite test: a square with two triangles and a shared diagonal has integer cycle basis C0=(1,1,0,0,-1), C1=(0,0,1,1,1). Use source-sink gamma=(1,1,0,0,0) and U=1. The rotor Hamiltonian in integer cycles is diagonal ||n C+gamma||²/2 and nearest-neighbor -K/2 hops. At cutoffs |n_i|<=10,14 and K=.3,1,3,10,30,100, diagonalized the actual neutral and charged blocks and used 256² angular quadrature to compute square and triangular high flux probabilities. At K=30 the exact-cutoff charge gap is .250000000439, phase-only square sawtooth trial .504773255398 versus bare line 1, and the bare Wilson overlap with charged ground squared .912987951277. At K=.3 the same dressing overcompensates (energy 1.432768 >bare1), expected outside weak coupling. At K=100 the higher cutoff gap approaches .250000000001 and square bad probability 3.46148e-5. These are finite numerical approximations, not enclosures or thermodynamic scaling. The square trial is purposely suboptimal because it leaves one triangular independent curl direction.

Replay OPENBLAS_NUM_THREADS=1 python photon.py, frozen photon.json. All assertions executed successfully. Sources: standard compact Euclidean Villain nonconfinement [Guth 1980](https://doi.org/10.1103/PhysRevD.21.2291), [Garban–Sepúlveda spin-wave estimates](https://arxiv.org/abs/2107.04021), [Chevyrev–Garban Villain monotonicity](https://doi.org/10.1007/s10955-025-03420-1), and newly published 3D Wilson confinement result (Euclidean spacetime dimension 3, not this 3+1 Hamiltonian) [arXiv:2611.38488](https://arxiv.org/abs/2611.38488), illustrating why dilute defects and/or Villain comparison cannot replace an actual Wilson proof here. No claim of fixed-coupling compact Coulomb, photon pole, or TOE completion.

