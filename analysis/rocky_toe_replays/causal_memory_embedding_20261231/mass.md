# Fermion-compatible neutral scale, exact cancellation threshold and winding-protected qutrit

Baseline cfe6f95: Life v0.86 includes the prior neutral crossed-quartic gap and temporal channel controls; parallel Pass13156 (Life v0.87, TOE v0.64) advances weak moving-matter response and partnership heirs; Pass13157 is reserved. This packet extends the neutral scale question separately. It first corrects a normalization in the previous fermionic comparator, establishes an exact partial-cancellation threshold, then constructs a fully square-positive winding repair with an explicit chiral zero-mode census. The coordinates are internal quantum-mechanical configuration variables, not yet physical 3D space or Standard Model matter.

## 1. Normalization correction and exact partial-cancellation threshold

The bosonic Hamiltonian in the previous packet was
    H_b=(p_x²+p_y²)/2+g²x²y², g>0.
To obtain precisely this bosonic potential from a squared two-component supercharge, its coefficient must be sqrt(2)g, not g:
    Q_±=σ1 p_x+σ2 p_y ± sqrt(2)gxy σ3,
    Q_±²/2=H_b ± (g/sqrt(2))(xσ1−yσ2).
The alternative convention without sqrt(2) gives bosonic potential g²x²y²/2. The previous cancellation proof and R^-2 variational coefficients were unchanged provided one uses the matching transverse oscillator frequency. The corrected frequency in this convention is sqrt(2)g x. This is an explicit correction to that appendix, not a change to its bosonic gap bound or falsifier.

Define the supplied dimensionless interpolation
    H_λ=H_b+λ(g/sqrt(2))(xσ1−yσ2).
The exact threshold is:
- |λ|<1: positive, compact resolvent. Indeed H_λ=(1−|λ|)H_b + |λ|Q_sign(λ)²/2 >= (1−|λ|)H_b. The bosonic comparator has compact resolvent and ground energy >0, hence all spectral values are positive and discrete.
- |λ|=1: nonnegative, zero belongs to essential spectrum. For x∈[R,2R] use normalized f_R=sqrt(2/R) sin(π(x−R)/R), transverse Gaussian ground state of oscillator frequency sqrt(2)g x and spin with σ1 eigenvalue −sign(λ). Its expectation cancels all local transverse zero-point energy. The remaining kinetic term is π²/(2R²)+integral |f_R|²/(16x²)dx, bounded by C/R², C=π²/2+1/16. Disjoint intervals give arbitrarily large low-energy subspaces.
- |λ|>1: unbounded below. The same trial has additional energy −(|λ|−1)(g/sqrt(2))<x> = −(3/2)(|λ|−1)gR/sqrt(2), overwhelming C/R² as R grows.

At the critical point the conclusion can be strengthened to the essential spectrum being all of [0,infinity). Replace the sine bump by a smooth normalized fixed-shape bump f_R(x)=R^(-1/2) f(x/R) supported in (R,2R), and multiply by exp(ikx) for fixed k. The transverse oscillator still cancels exactly. Applying H_crit−k²/2 now leaves terms containing longitudinal derivatives of the bump and transverse Gaussian profile (norm O(R^-1) or O(R^-2)) and the off-diagonal spin term proportional to y (norm O(R^-1/2)). Thus the residual norm tends to zero. The disjoint supports ensure a normalized weakly-null Weyl sequence for every k²/2>=0. Nonnegativity excludes any negative spectrum, proving the full essential interval. This does not exclude discrete eigenvalues embedded inside it.

All claims concern the positive form closure for subcritical/critical case, and a quadratic-form lower-bound failure for supercritical. No lattice extrapolation is needed for the threshold. The same valley argument is related to the established matrix-model cancellation of de Wit, Lüscher and Nicolai, https://doi.org/10.1016/0550-3213(89)90214-9.

An important extra symmetry: Ux=P_x σ2 and Uy=P_y σ1 (P coordinate reflection) both commute with H_λ, square to one, and anticommute. Every eigenvalue is therefore at least doubly degenerate when discrete; the partial cancellation supplies a protected spin doublet within this symmetry class, not a unique vacuum.

## 2. Geometric hierarchy near the exact threshold

For ε=1−|λ|>0 the trial bound becomes
    E0(H_λ) <= C/R²+(3gε/(2sqrt(2)))R.
Minimizing over R>0 gives E0<=3.3604489546 g^(2/3) ε^(2/3). Every fixed j-th eigenvalue also tends to zero at least this fast up to a j-dependent constant: use j+1 disjoint intervals [3^i R,2*3^i R], with R∝(gε)^(-1/3); the local form matrix between these trials vanishes. Consequently every fixed excitation gap above the bottom pair tends to zero as |λ| increases to 1. The lower bound (1−|λ|)E0(H_b) is weaker; we do NOT prove matching ε^(2/3) asymptotics. Thus partial cancellation generates a tunable hierarchy of neutral scales while retaining discreteness on the subcritical side, but the parameter is supplied and approaching criticality makes the hierarchy fragile. It does not yet select physical particle masses.

Exact finite-cutoff calculations diagonalize separately the two Ux eigen-sectors, which Uy exchanges. For g=1, N=26 oscillator states per coordinate, lowest pair energies for λ=0,.5,.8,.95,1,1.1 are .698137,.526523,.282237,.106506,.028278,−.198815. At λ=.95 the first distinct finite-cutoff gap is .134404; at λ=1 the finite-cutoff .083368 is merely artificial confinement. Increasing N=16 to 26 decreases the critical and supercritical energies markedly, as the exact threshold predicts. The finite Galerkin values approximate but do not enclose the true levels.

Near-threshold vanishing is an explicit route to small finite cell energies, not yet a continuum limit. In the prior physical lattice rescaling H_phys=H_unit/b, fixed noncritical dimensionless λ gives cutoff-size gaps. Choosing ε~b^(3/2) makes the *upper bound* O(b), but without matching lower exponents and interacting propagation this does not prove a finite nonzero continuum mass. It demonstrates precisely the missing renormalization/selection condition.

## 3. Repair the full squared supercharge while retaining fermionic structure

Extend to four mutually anticommuting Hermitian gamma matrices
    Γ1=τ1⊗σ1, Γ2=τ1⊗σ2, Γ3=τ1⊗σ3, Γ4=τ2⊗I,
    C=τ3⊗I,
where C is the chiral grading. Introduce an internal complex mass polynomial W=W1+iW2 with
    Q=Γ1 p_x+Γ2 p_y+Γ3 W1+Γ4 W2,
    H=Q²/2,
    {Q,C}=0.
For W=g z^n, z=x+i y, the bosonic term is g² r^(2n)/2 while spin terms involve first derivatives of W and grow only as O(r^(n−1)). Thus by quadratic-form comparison H>=p²/2 + (g²/4)r^(2n)−const, yielding compact resolvent. The square-positivity is not broken; instead the old flat valleys are removed by the second anticommuting mass channel.

For a direct two-channel repair of the original quadratic crossed valley, after rotation/rescaling choose W1 proportional to xy and W2 proportional to t(x²−y²), t>0. The mass vector has no zeros except the origin and |W|² >= c_t r^4. At t=0 the original valley and critical cancellation return; at any t>0 confinement is restored. W winds twice around infinity for t≠0 (sign depends on channel convention). Such chiral zero-mode indices are established in vortex-Dirac theory (Jackiw and Rossi, https://doi.org/10.1016/0550-3213(81)90044-4; Weinberg, https://doi.org/10.1103/PhysRevD.24.2669). The index guarantees the protected difference in chiral zero-mode counts under admissible deformations; we now give complete explicit zero modes for the isotropic polynomial.

## 4. Exact n-dimensional chiral zero-mode sector, direct proof

In the C grading, Q=[[0,D†],[D,0]], where
    D = [[W,p_x−i p_y],[p_x+i p_y,−W*]].
For W=g z^n, g>0 and positive integer n, seek a D† zero mode with components f(r)e^{ilθ}, i h(r)e^{imθ}, l,m integers. The angular balance requires m=l−n+1. The real radial equations are
    f'−(l/r)f=−g r^n h,
    h'−((n−1−l)/r)h=−g r^n f.
Set ρ=g r^(n+1)/(n+1), c=n/(n+1), ν=(n−l)/(n+1). The unique decaying radial branch is
    f=ρ^c K_ν(ρ), h=ρ^c K_(1−ν)(ρ),
where K is the modified Bessel function of the second kind. This follows by eliminating h: f=ρ^c F solves ρ² F''+ρ F'−(ρ²+ν²)F=0; the growing I solution is excluded, and derivative recursions produce h. For l=0,…,n−1, f∼r^l and h∼r^(n−1−l), so both are regular at zero and decay exponentially at infinity. All these n modes are orthogonal by angular momentum. For l<0, ν≥1 and f grows as r^l, nonintegrably; for l>=n the h component grows as r^(n−1−l), also nonintegrably. Thus no other D† zero modes occur.

For D instead, angular balance is m=l+n+1. In the radial variable the two derivative coefficients are A=l/(n+1), B=−m/(n+1), A+B=−1, giving c=0; the unique decaying pair is f=K_ν, h=K_(1−ν) with ν=−l/(n+1). At least one Bessel order has absolute value ≥1/2, so near r=0 that component behaves at least as r^(-(n+1)/2), nonintegrable in two dimensions (including the logarithmic borderline for n=1). No D zero modes exist. Hence

    dim ker H = n, all with C=−1, index difference = −n in this convention.

This is a direct proof, not merely a count inferred from index or spectral numerics. Compact resolvent makes the next distinct spectral energy strictly positive. For the anisotropic deformation t>0 winding is unchanged, so at least n chiral zero modes are preserved by index; the exact absence of extra opposite-chirality pairs under arbitrary anisotropic perturbations is not proved here.

The squared norm of each raw angular mode follows from integral ∫_0^∞ ρ K_ν(ρ)^2 dρ=πν/(2 sin πν):
    norm_l = [2π/(n+1)] [(n+1)/g]^(2/(n+1)) π/(2 sin πν).
The verifier checks all n=1,...,6 mode functions (21 modes) by Bessel derivatives and independent quadrature. Maximum relative radial equation residual 1.34e−10, all normalization tests pass. A separate harmonic Galerkin calculation constructs Q² directly from untruncated polynomial matrix products (rather than squaring a truncated Q, which would force equal finite chiral kernels and artificial mirror zeros). For n=1,2,3, the correct sector develops respectively 1,2,3 low levels approaching zero while the other sector stays gapped. For n=3, N=28, the three residual energies are 3.54e−5, 6.78e−5, 6.78e−5; the opposite chirality lowest gap is 1.304695. N=18 values are less converged, as documented. These residuals are discretization/truncation, not physical splitting; the analytic modes are exactly zero.

The excited spectral scale changes exactly as g^(2/(n+1)) by internal coordinate dilation. For n=2, the repaired anisotropy t=.25,.5,1,2 gives opposite-chirality lowest estimates .531967,.840384,1.172415,1.334031 at N=18. This is a continuously tunable positive confining tower around protected zero modes, but explicitly supplied coupling/shape, not autonomous measured masses. n=2 corresponds to a quartic scalar potential in 4D field scaling; n=3 a sextic potential is not a standard renormalizable quartic interaction. These are local configuration-space comparators; the connection to spatial field propagation, continuum mass and realistic fermion chirality is open.

## 5. The n=3 chiral sector is an exact spin-1 qutrit with controllability via shape moments

Choose n=3. Its exact ground basis l=0,1,2 provides a three-dimensional chiral subspace. Angular selection says P z P raises l by one and nothing else. Both adjacent matrix elements are positive radial overlaps. Reflection l↔n−1−l swaps the f,h Bessel functions and gives equal nearest transition weights for n=3. Thus in the normalized zero-mode basis
    P z P = w (|1><0|+|2><1|), w>0.
Consequently P x P and P y P, multiplied by sqrt(2)/w, are precisely spin-1 transverse generators with J_z following from their commutator. This is an exact spin representation in the chiral ground sector, not the identification of a physical spin-1 particle.

The radial observable P r² P is diagonal by angular selection; its endpoint entries coincide and the center differs. This follows from the exact Bessel-product integral
    B(μ,a,b)=∫rho^(μ−1) K_a K_b d rho
            = 2^(μ−3) Γ((μ+a+b)/2) Γ((μ+a−b)/2)
                         Γ((μ−a+b)/2) Γ((μ−a−b)/2)/Γ(μ).
Here endpoint ν=3/4 or 1/4 and center ν=1/2. At μ=5/2, after cancelling common factors the endpoint radial mean is proportional to sqrt(pi/2) and the center to Γ(3/4)^2. The latter is strictly larger; e.g. lower-bound Γ(3/4) via the alternating cubic Taylor bound for exp(−t) on [0,1] plus integrals over [1,2],[2,3] to get Γ(3/4)>1.14>(π/2)^(1/4). Thus the diagonal is genuinely a quadrupole. Numerically at g=1,
    w=.97774106745,
    P r² P = diag(1.04604962005,1.25331413732,1.04604962005).
The spin-1 generators plus this traceless quadrupole generate su(3): commutators of the diagonal with the two transverse sums distinguish their two neighboring transitions; separating those transitions and commuting supplies both Cartan directions and the third pair. Numerical anti-Hermitian commutator closure yields exact numerical rank 8, corroborating the algebraic argument.

Therefore the winding-three internal neutral quantum cell supports an explicit chiral qutrit manifold with universal projected control, without fixed charge or a classically imposed three-level spectrum. It still requires the supplied polynomial mass channels and adiabatic weak controls; arbitrary local operators can split or leak from the zero sector, and the calculated operations are not topological gates or a fault-tolerance proof. This is a promising analogue of the earlier qutrit temporal and orientation geometry, not a claim that the model is nature's photon or particle spectrum.

## Scope and replay

The exact results are the |λ|=1 threshold, partial-cancellation eigenpair degeneracy and upper collapse law, square-positive confinement with anticommuting mass channels, explicit n chiral zero modes for W=z^n, and spin-1/su(3) compressed algebra for n=3. The spectral tables and finite-cutoff gaps are numerical. Both the cancellation threshold and the winding construction use supplied microscopic interactions, not native emergence. In particular a physical relativistic field theory requires a reciprocal propagation law, stable refinement and shared dispersion with light, and a dynamical mechanism selecting n, couplings and geometric scale.

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python mass.py. NumPy/SciPy. All assertions passed.
