# Exact nonlinear gravitational clock recovery is local in shell order

The earlier Regge star detects directional stress but does not give a Lorentzian lapse. For a separate genuine gravitational comparator, solve the exact Israel junction equations for any number of static concentric timelike thin shells. This produces an unusually sharp nonlinear realization of the source/clock/recovery idea: the gravitational interaction kernel is dense and reciprocal, yet its inverse is exactly nearest-neighbor in radial shell order, even at finite field strength. No linearized syndrome formula, curvature target or fitted timing rule is needed. Einstein gravity, spherical symmetry, thin-shell supports and Israel matching are supplied, not derived from the exchange law.

Use G>0, c_light=1, radii 0<R1<...<Rn and positive local proper shell energies m_i (surface energy density times area). Let M0=0 (or a fixed central mass) and M_i the exterior Schwarzschild mass parameter after shell i. Define a_i=√(1−2GM_(i−1)/R_i), b_i=√(1−2GM_i/R_i). Restrict to the ordinary positive-orientation static branch a_i>b_i>0, where no shell is on or inside its exterior horizon. The angular junction condition gives b_i=a_i−Gm_i/R_i, hence exactly

 M_i=M_(i−1)+m_i a_i−Gm_i²/(2R_i).

Static configurations require tangential pressure; the energy constraint alone is only instantaneously stationary data. See [thin shell junction and pressure](https://arxiv.org/abs/gr-qc/9601037) and [general thin shell dynamics](https://arxiv.org/abs/gr-qc/9409045). We use the full static supported branch below, not pressureless shells.

## Redshift from the differential of total physical energy

The shell's local clock rate relative to the exterior time normalized at infinity, N_i=dτ_i/dt∞, follows by continuity of the induced metric across each shell: N_i=b_i∏_(j>i)(b_j/a_j). Remarkably this is *exactly* ∂M_n/∂m_i at fixed radii and all other proper shell energies, since the derivatives of the actual recurrence with respect to m_i and M_(i−1) are respectively b_i and b_i/a_i. Thus an infinitesimal energy or clock-gap contribution at shell i is weighted at infinity by its physical metric lapse, including nonlinear binding at every enclosing shell. This is a differential energy equivalence, not an assertion that changing one shell's species or stress leaves all other physical variables unchanged. Differentiating along supported static families requires the support pressure to adjust as indicated below.

Let K_i=−∇²_(m1...mi) M_i and u_i=∇M_i. The exact recursive response law is

 K_i = [[t K_prev + q u_prev u_prevᵀ, l u_prev], [l u_prevᵀ,d]],
 t=b_i/a_i, q=m_i G²/(R_i² a_i³), l=G/(R_i a_i), d=G/R_i.
 u_i=(t u_prev,b_i).

In particular K_i e_i=(G/(R_i b_i)) u_i. The total clock response dN/dm=−K_n is symmetric, dense (all entries positive for K with positive shells), and reciprocal. Total binding functional B=Σm_i−M_n has Hessian K_n, an actual nonlinear analogue of the positive syndrome-cost curvature. It is not the Einstein Hamiltonian minimized with respect to all gravitational variables.

## Proof of positive response metric and nearest-neighbor inverse

At i=1, K_1=G/R1>0. For subsequent i, the Schur complement of d in the displayed block is
 t[K_prev−(G/(R_i a_i²))u_prev u_prevᵀ].
 By induction, u_prevᵀK_prev^-1u_prev = (R_(i−1)/G)b_(i−1)², using its last-column identity above. Therefore the rank-one downdate is strictly positive definite since
 (G/(R_i a_i²)) u_prevᵀ K_prev^-1u_prev = (R_(i−1)−2G M_(i−1))/(R_i−2G M_(i−1))<1.
 Thus K_n is positive definite for all allowed nested shells. Furthermore Sherman–Morrison modifies only the last diagonal entry of K_prev^-1 inside the new inverse (besides overall scaling t^-1), because K_prev^-1 u_prev is proportional to its last basis vector. The newly appended off-diagonal inverse block is proportional to that same basis vector. By induction K_n^-1 is exactly tridiagonal, although K_n itself is fully dense. This gives an exact local infinitesimal correction rule δm=−K_n^-1δN and a positive binding-response metric without a tuned subtraction. This does not establish mechanical stability of radii, since m and R are distinct variables and material equations of state enter radial perturbations.

## Exact finite recovery beyond the Hessian

The local inverse is not just a linear approximation. For adjacent shells take r_i=(N_i/N_(i+1))²=b_i²/a_(i+1)². Solve the two Schwarzschild factors for the enclosed mass:
 M_i=(1−r_i)/[2G(1/R_i−r_i/R_(i+1))] (i<n),
 M_n=R_n(1−N_n²)/(2G).
 Then recover each shell energy
 m_i=(R_i/G)[√(1−2GM_(i−1)/R_i)−√(1−2GM_i/R_i)].
 At known ordered radii and central mass, each local energy is recovered from at most three adjacent lapse records, including endpoint conditions. Only lapse records corresponding to a valid positive subhorizon configuration are allowed. Arbitrarily prescribed N values can violate this domain. The inverse stays local under finite changes within the domain; no finite iterative assumption is needed. It still uses spherical shell order, not a general 3D angular/angular-momentum detector.

## Actual radial support force and the pressure constraint

At fixed m_i and prior enclosed mass, ∂M_i/∂R_i=Gm_i M_(i−1)/(R_i² a_i)+Gm_i²/(2R_i²)>0. The physical tangential pressure from the independent static Israel extrinsic-curvature equation is
 p_i=[(1−GM_i/R_i)/b_i−(1−GM_(i−1)/R_i)/a_i]/(8πG R_i).
 Direct simplification shows ∂_R M_i=8π R_i b_i p_i. Along an isolated adiabatic material shell dm_i/dR_i=−p_i d(4πR_i²)/dR_i=−8πR_i p_i, so the pressure-balanced radial derivative of M_n vanishes, with the product t of all outer shells multiplying both contributions identically. Without this matter-support response the derivative is nonzero; minimizing energy in radius alone does not generate a static shell. This derives the exact support-force balance from nonlinear source/recovery and the actual junction geometry. It does not derive an equation of state or radial stability; only its static pressure value is required.

## Verified controls
For G=1, m=(.3,.4,.6), R=(1.4,2.7,5), computed ADM mass 1.083922765, binding .216077235 and lapse vector (.565531206,.644417520,.752616034). The fully dense positive K has min eig .07641036 and inverse corner entry ≈7.9e−16; the supplied code includes both matrices. Four additional random stacks with 2,5,10,30 shells verify exact junction clock derivatives by independent complex-step Hessians, pressure balance, and inverse structure. At n30 the minimum eigenvalue .000259927, off-tridiagonal inverse max 2.88e−11 (roundoff amplified); nonlinear mass recovery from exact lapses error ≤2.49e−13, and a finite single-lapse perturbation affects only nearest-neighbor reconstructed masses to comparable numerical precision. These checks do not prove a gravity theory from error correction, but establish a concrete finite-strength physical target: dense forward influence with local inverse correction, energy-gradient clocks, and enforced support stresses. It extends earlier weak binding/Komar and Regge source work in a complementary supplied Lorentzian geometry.

Replay OPENBLAS_NUM_THREADS=1 python gravity.py. Code/json use G=1 and central mass zero; analytic identities stated more generally. No native W33 dynamics, general angular stress, spin-two waves or full ADM closure derived.
