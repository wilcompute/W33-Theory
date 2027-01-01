# A finite-coupling acoustic spectral band in a modified compact Maxwell model with integer polarization

This pass separates a mathematically controlled compact gauge construction from the unsolved ordinary compact photon-plus-chiral-matter problem. The result is a volume-uniform, fixed-coupling transverse spectral-weight theorem for an interacting **modified Villain** model. It uses a supplied magnetic Bianchi constraint and a neutral integer polarization sector, not an unconstrained compact theory, freely propagating charged matter, or a claimed derivation of all microscopic laws. The preceding slow-exchange SU2 relay and center parity results addressed finite gauge-matter Hamiltonians and do not already imply this photon result.

## 1. The local model, and exactly what has been added

On a 4D Euclidean hypercubic lattice, take compact link angles A, integer two-form branch records n, and lifted plaquette field F=dA+2pi n. Unlike ordinary compact Villain, impose the local magnetic constraint dn=0 and select zero cohomological flux (n integer-exact). A local branch exchange n→n+d k, for an integer link record k, preserves this constraint; storing n as the coboundary of an link integer record guarantees it. These are supplied magnetic conservation/eligibility choices, not consequences of the earlier unrestricted rotor. On a torus remove the spatial zero-harmonic link mode to keep the finite-volume Gaussian integral normalizable; nonzero-momentum transverse fields are unaffected. Summing integer-exact n and integrating compact A is equivalently integration over the real lifted exact field F; gauge/harmonic volumes are canceled. The model keeps a compact presentation with integer lift, but the resulting trivial-flux dynamics is noncompact in the lifted field. It is therefore not proof of deconfinement in ordinary compact U(1), where monopoles cannot be globally excised at finite coupling.

Introduce independent integer **polarization** records P_p on every temporal or spatial plaquette. For beta,mu>0 and integer Q write the joint weight
    exp(-beta||F||²/2 - mu||P||²/2 + i Q <F,P>).
This is a reciprocal local field–record coupling. The induced electric current J=δP is integer-conserved and is the boundary of a polarization surface, i.e. closed neutral loops. P variables are summed, not prescribed sources. The model does not contain asymptotically independent freely moving charged particles or chiral CAR degrees of freedom. Q is a fixed supplied nonzero coupling, not computed from vacuum data.

Summing P gives the strictly positive nonlinear plaquette weight
    w(x)=exp(-beta x²/2) Θ_mu(Q x),
    Θ_mu(z)=sum_(p∈Z) exp(-mu p²/2 + i p z)
           =sqrt(2pi/mu) sum_(m∈Z) exp(-(z-2pi m)²/(2mu)).
This is not a quadratic expansion, and all statements below allow any finite beta,mu>0 and Q. The compact branch symmetry is exact for integer Q, and F itself is gauge invariant; the magnetic spectrum below uses the **lifted** records F_ij, not the branch-erased sin F_ij. The earlier no-wrapped-sector obstruction for ordinary compact rotors remains valid and is not bypassed by claiming nothing happens to monopoles.

## 2. Exact integration and discrete-Gaussian inequality

Let Π=d(d†d)^+d† be the orthogonal projector in the real plaquette space onto the allowed exact fields (with gauge and harmonics fixed as above). Finite-dimensional integration over F is ordinary Gaussian integration on im Π. It gives an exact positive polarization measure
    P(P) ∝ exp(-Pᵀ M P/2),       M=mu I + Q² Π/beta.
No dilute expansion or positivity assumption about complex conditional weights is used: P's marginal after integrating F is positive. By symmetry its mean vanishes.

For any positive precision M on Z^n, complete the square and use Poisson summation on the theta function:
    E exp(tᵀP) = exp(tᵀ M^-1 t/2) Θ_M(M^-1 t) / Θ_M(0),
    Θ_M(v)=sum_p exp(-(p-v)ᵀM(p-v)/2).
Its Fourier series has positive coefficients, hence Θ_M(v)≤Θ_M(0). This proves the sub-Gaussian MGF inequality and the matrix covariance bound Cov(P)≤M^-1. It holds irrespective of lattice size, topology of the allowed linear field space or integer cutoff limit.

Differentiate the exact characteristic function of F:
    E exp(i<f,F>) = exp(-||Π f||²/(2beta)) E_P exp(-Q <Π f,P>/beta).
The second factor is ≥1 by evenness and convexity. The upper bound from the theta maximum yields the two-sided inequality
    exp(-||Π f||²/(2beta)) ≤ E exp(i<f,F>) ≤
    exp(-||Π f||²/[2(beta+Q²/mu)]).
In particular the exact covariance and its bounds are
    Cov(F)=Π/beta - (Q²/beta²) Π Cov(P) Π,
    c1 Π ≤ Cov(F) ≤ c2 Π,
    c1=1/(beta+Q²/mu)>0, c2=1/beta.
This is a nonperturbative result for an interacting non-Gaussian gauge measure; the polarization covariance is not replaced by its continuous Gaussian value. Both constants are fixed and strictly positive at fixed finite Q,beta,mu.

For any conserved contractible external integer electric current J=δf, the Wilson phase is e^{i q_ext<A,J>} with integer q_ext, and ||Π f||²=<J,(d†d)^+J>. Thus the same exponential bounds with q_ext² factor hold for the exact Wilson expectation. The lower bound excludes linear area confinement of such loops (free Gaussian current energy grows with perimeter/Coulomb form rather than area); the upper bound prevents vanishing smooth-current response at fixed coupling. Static source-pair self energies cannot be subtracted by simply taking differences of upper/lower bounds, so this is not an exact determination of a force or a unique renormalized charge. In a smooth-current scaling where Maxwell's quadratic form stays finite and nonzero, the characteristic response remains finite and nontrivial. This is stronger than merely a normalized photon residue with vanishing renormalized charge in the previous divergent-log vacuum model.

The structure J=δP matters: in contrast, if we sum unrestricted conserved integer link currents with Gaussian weight exp(-mu||J||²/2), their precision after integrating A is mu I+Q² G/beta (G inverse transverse Laplacian), and the same inequality only bounds the vector-potential covariance below by (beta Δ+Q²/mu)^-1, which allows an infrared mass. Neutral polarization loops give derivative coupling, not an automatic proof for arbitrary propagating charged matter.

## 3. A genuine acoustic spectral band, not just a Fourier susceptibility

There is an exact positive transfer matrix for this lifted field model. The temporal plaquette kernel w(x) has positive Fourier transform proportional to
    sum_p exp(-mu p²/2) exp(-(k-Qp)²/(2beta)).
After spatial Coulomb gauge fixing, integrate temporal gauge potentials over longitudinal gradients; the transfer kernel on transverse spatial links has Fourier transform the positive original product transform restricted to the transverse subspace. The zero-harmonic mode is omitted. Multiplication by the square root of the positive spatial plaquette potential on each side preserves positivity. On any finite spatial lattice, the quadratic spatial curl confines this real transverse coordinate (no zero harmonic), so the transfer is compact with a strictly positive integral kernel and unique Perron ground state. These are statements about the defined Euclidean transfer/associated Hilbert space, not a proof that the real-time logarithm of this finite-tick transfer is a local microscopic Hamiltonian.

In the zero-temperature limit along the time direction the magnetic correlator of a mode has nonnegative spectral measure ν_s(dE):
    C_s(t)=∫ exp(-E |t|) ν_s(dE),
    C_s(omega)=∫ K_E(omega) ν_s(dE),
    K_E(omega)=sinh E/(cosh E - cos omega).
Take a spatial momentum along x, and either transverse magnetic component F_xy or F_xz; s=2sin(k/2), o=2sin(omega/2). The exact-field projector at nonzero momentum gives Π_BB=s²/(s²+o²). Therefore the covariance sandwich supplies, for every Euclidean frequency,
    c1 s²/(s²+o²) ≤ C_s(omega) ≤ c2 s²/(s²+o²).
Fourier moments converge from finite periodic time since there is a finite-volume positive transfer spectrum and a confined spatial field. The theorem is independent of the spatial volume.

A static susceptibility alone could be carried by very soft modes of vanishing strength or a finite-energy contact contribution. To avoid this, set d_E=2sinh(E/2),
    α²=c1/(8 c2),  M²=16 c2/c1,
and choose sufficiently small s with M s≤2. Consider two temporal frequencies with o=s and o=M s. The ratio K_E(omega)/K_E(0)=d_E²/(d_E²+o²). Low energies d_E<αs contribute at o=s at most α² C_s(0)≤c1/8. Energies d_E>Ms contribute to C_s(0) at most 2 C_s(o=Ms)≤2c2/(1+M²)≤c1/8, hence at o=s also at most c1/8. But C_s(o=s)≥c1/2. Thus the intermediate band αs≤d_E≤Ms contributes at least c1/4 to C_s(o=s). On this band,
    K_E(o=s)=2 d_E sqrt(1+d_E²/4)/(d_E²+s²)≤sqrt(2)/s.
Also K_E(0)≥2/(M s). We conclude
    c1 s/(4 sqrt(2)) ≤ ν_s([2 asinh(αs/2),2 asinh(Ms/2)]) ≤ c2 M s/2.
The band shrinks linearly with spatial momentum, and it carries gauge-invariant magnetic weight of order s, bounded from below at fixed coupling. This proves an actual acoustic low-energy **spectral band**, not an isolated quasiparticle pole, exact light speed, or full Lorentz invariant continuum. Both transverse magnetic polarizations obey this, as do linear combinations. At beta=1.2, mu=1.5, Q=1, c1=.535714, c2=.833333, α=.28347, M=4.98888. For L=1024, k=2pi/L, the band has energies [.001739,.030610], weight lower .00058108.

The exact magnetic Bianchi/zero-flux law is indispensable for this proof. In ordinary compact Villain a decomposition still yields a projected Gaussian exact-field component, but monopole coexact fields can change the physical covariance. The positive projector component by itself does not imply any physical massless excitation (a white noise covariance I=Π+(I−Π) illustrates the flaw). Established Fröhlich–Spencer and Driver results give a distinct weak-coupling route in ordinary 4D compact theory, but do not automatically identify our previous microscopic Hamiltonian with an isotropic positive Villain transfer, especially under time-anisotropic scaling. The present explicit theorem uses the modified model transparently rather than claiming those results for an unrelated Hamiltonian.

## 4. Finite record resources

Truncating each integer P to |P|≤R yields a trigonometric polynomial with positive Fourier coefficients, so the temporal transfer Fourier transform is still a positive sum of shifted Gaussians. For sufficiently large R the plaquette factor is uniformly positive. The absolute omitted theta weight is at most
    T_R=2 exp(-mu (R+1)²/2) / [1-exp(-mu (2R+3)/2)].
Poisson gives theta_min≥sqrt(2pi/mu) exp(-pi²/(2mu)). Hence ε_R=T_R/theta_min bounds the pointwise relative plaquette-factor error. For N_p spacetime plaquettes, the normalized density ratio is between ((1−ε)/(1+ε))^N_p and its inverse. To guarantee a prescribed relative finite-volume error, it suffices to increase R=O(sqrt(log N_p)); all nonnegative observables, including squared Fourier components, inherit multiplicative error. This is a controlled joint spacetime-size/cutoff bound, not a claimed fixed-cutoff infinite-time theorem.

The lifted field itself is sub-Gaussian: its real-field MGF is exp(||Π u||²/(2beta)) times the characteristic function of discrete Gaussian P, whose absolute value ≤1. Hence Pr(|F_p|>R_F)≤2 exp(-beta R_F²/2), and a union bound gives O(sqrt(log N_p)) required field range to capture all plaquette values with fixed failure probability. Hard truncation of temporal F need not preserve transfer positivity, so this is a probability/resource bound, not a Hamiltonian construction.

## 5. Executable checks

villain.py enumerates the centered discrete Gaussian P on a 2D 2×2 periodic cell and a 3D open cube, six parameter cases (up to six plaquette records). Explicit omitted mass and second-moment tail bounds certify finite cutoff error. For beta1.2, mu1.5, Q1 the lower covariance constant .535714 and exact cube numerical eigenvalue .5366907 agree with the theorem; every characteristic test obeys the two-sided bound. The same script verifies explicit spectral-band constants for L32..1024.

montecarlo.py samples the **actual four-dimensional** projected integer polarization measure at L=2,3,4 with fixed beta1.2, mu1.5, Q1 using exact integer ±1 Metropolis proposals (no tail cutoff), a fixed seed, five block means and direct projector checks. Estimated magnetic C(k,omega=0) [.56250,.53951,.54044] and C(k,omega=k) [.25946,.25699,.25256] agree with the exact [.535714,.833333] and [.267857,.416667] bounds within block errors. These are short finite-volume MC controls, not evidence required for the proof or independent high-precision thermodynamic estimates.

transfer.py is an independent positive-transfer **single transverse-mode nonlinear comparator**, not a projection of the full interacting lattice that preserves all intermode mixing. It discretizes the real coordinate x, temporal kernel w(x-y) and spatial stiffness w(s x). For L32→256, beta1.2, mu1.5, Q1, the dominant energy/s .99963→1.00183 and band weight/s .26692→.26834; grid refinement at L128 from .16 to .12 agrees. Numerically the spectral weight is highly concentrated in one mode in this comparator; the general theorem claims only a band. A second Q2 comparator is included, as are direct positive-kernel and covariance checks.

cutoff.py computes rigorous finite-spacetime density-ratio bounds and branch range tails for four mu choices through L1024.

## Replay and literature
- OPENBLAS_NUM_THREADS=1 python villain.py
- OPENBLAS_NUM_THREADS=1 python transfer.py
- OPENBLAS_NUM_THREADS=1 python montecarlo.py
- python cutoff.py

All four truthfully report what is computed and write corresponding JSON. The MC output is seed-defined and statistical; numerical block uncertainty is explicit. The other proofs are independent of sampling. Prior mathematical context: [Sulejmanpasic–Gattringer modified Villain with controlled monopoles](https://arxiv.org/abs/1901.02637), [Anosova–Gattringer–Iqbal–Sulejmanpasic self-dual electric/magnetic matter](https://arxiv.org/abs/2203.14774), [Driver continuum compact U(1) on current sector](https://mathweb.ucsd.edu/~bdriver/DRIVER/Papers/Drivers_Papers/A1-U%281%29_4-Lattice.pdf), [Garban–Sepulveda quantitative defect bounds](https://arxiv.org/abs/2107.04021). The Poisson inequality and transfer positivity are established methods. The specific contribution is the exact covariance/characteristic squeeze for coupled integer polarization, its positive acoustic **band** deduction with explicit nonzero weight at fixed coupling, and finite-record scaling. Remaining decisive work: derive the magnetic constraint from the exchange law, prove a nonzero local bounded-reference photon observable after lift erasure, include actual freely propagating anomaly-free charged matter with a controlled derivative polarization bound, and connect the supplied Euclidean transfer to a local reversible microscopic real-time update.
