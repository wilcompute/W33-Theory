# Many-body record spectroscopy with a local, volume-independent noisy phase clock

Checked master 12e68c4a0dfdde62b3900bd0b1658010c7309ed1 (Life v0.7, incorporating previous visibility defect). Targeted search found related spectroscopy across older work, not this local work-moment/Fejér comparator. See dec29a packet for the exact Blaschke correction. All results below are derived within Life's prepared finite spin model, without claiming exact gravity, the Coulomb phase, or new generic phase-estimation methods.

## 1. Local quench: low moments and a volume-uniform clock error

Let H0 have initial ground eigenstate |0>, energy E0 (known phase reference), and H1=H0+V with V Hermitian and confined to a fixed region. Let W=H1−E0 be the work-energy operator for the final spectral distribution measured in |0>. Write v=||V|| and c=||[H0,V]||. No bound on total system energy is needed for the following exact identities:
 W|0>=V|0>,
 W²|0>=([H0,V]+V²)|0>.
Consequently E W²≤v²; E W⁴≤(c+v²)²; E|W|³≤v(c+v²), by Cauchy–Schwarz. For a finite-range H0 the commutator involves only terms overlapping V, so these constants are independent of volume at fixed support and coupling strength.

The complex Ramsey amplitude A(t)=E exp(−itW), where actual quench protocol measures energy relative to E0. If the clock times are known to accuracy |Δt|≤η, then |A(t+Δt)−A(t)|≤η E|W|≤ηv. This is sharper than a bandwidth-times-jitter estimate based on the extensive many-body spectrum. If measurement error in the complex amplitude is ≤ε, set e=ε+ηv. Estimate the mean work by m_hat=−Im A_measured(t)/t. For t>0,
 |m_hat−E W|≤v(c+v²)t²/6 + e/t.
Choose t≈(3e/[v(c+v²)])^(1/3) when allowed by the clock. This follows componentwise from |sin x−x|≤|x|³/6, so heavy high-frequency tails are controlled by local moments rather than the many-body dimension. In the transverse/longitudinal Ising model below, V=−f Z0, one can sharpen E W⁴=4 f²+f⁴ exactly: [H0,V] has magnitude 2|f| times a single anti-Hermitian Pauli, V²=f²I, the real cross term vanishes. The replay uses the more general conservative c=2v bound (also records exact moments).

## 2. Finite noisy-time Fejér support-edge detection beyond low overlap

With independently justified lower bound p_star>0 on weight of the final ground space, full complex A(t) can recover an interval containing the lowest work energy w0. Let B>v, choose a scan E in [−v−1,v+1] and δ with δ(B+v+1)<π. The work above effective bandwidth obeys P(|W|>B)≤v²/B² by the second moment. This is a volume-uniform effective cutoff, not exact finite-frequency support.

Use N complex Ramsey readings A(nδ), n=0,...,N−1, with negative times obtained by conjugation. Define F_N(E)=Σ_{|n|<N}(N−|n|)/N² A(nδ)e^{inδE}. Ideal F_N(E)=E K_N(δ(E−W)) where K_N(x)=[sin(Nx/2)/(N sin(x/2))]² in [0,1], with limit 1 at x=0. Nonnegative coefficients sum one; each timing and measurement perturbation changes F_N by at most e. At E=w0, F_N≥p_star. At E≤w0−r in the scan, (provided r≤π/δ) the in-band part of F_N≤1/[N² sin²(δr/2)]; out-of-band part is ≤v²/B² even if aliasing is maximal. Choose
 r=(2/δ) asin(2/(N sqrt(p_star))); e+v²/B² < p_star/4,
 then all scan points at least r below w0 are provably below observed threshold p_star/2. In addition there must be a crossing at or near w0. A grid with spacing h ensures one point within h of w0, where K_N≥1−(Nδh)²/8 (one direct proof uses sin x≥x−x³/6 or the second moment of the triangular time coefficients); take h small enough that p_star[1−(Nδh)²/8]−e>p_star/2. Weyl guarantees |w0|≤v, so scan includes it. Let ell be earliest detected threshold crossing. Then w0∈[ell−h,ell+r]. Combined with the local first-moment bound above, Q=E W−w0 lies in a certified interval
 [m_hat−m_err−(ell+r), m_hat+m_err−(ell−h)].
 Upper/lower endpoints are deterministic for *bounded complex noise, calibrated timing and promised ground support*. Noise can be adversarial, not iid. In simulation use additive phasor noise of norm .001 and sinusoidal clock jitter .0001; tests do not simulate shot-estimation overhead, clock generation, or infer p_star from contrast (impossible as shown in dec29a). The elementary Fejér method is prior-art-style Fourier filtering; project-specific contribution is the local moment cutoff and noise bounds, volume-uniform under fixed support, and actual Life model strong-quench comparison. Generic phase estimation can be more precise/efficient; no priority claim.

## 3. Independent majority-weight certificate from background gap

If H0 has unique ground and first gap Δ0, ||V||=v and Δ0−2v>0, every excited eigenvalue of H1 is at least E0+Δ0−v, and the initial work mean is ≤v. Thus the excited probability is at most Var(V)/(Δ0−2v)². In particular,
 p0≥max(0,1−Var(V)/(Δ0−2v)²)
 if Δ0−2v>0; otherwise trivial. Therefore the visibility integral recovers exact excess energy for all local perturbations with Var(V)<(Δ0−2v)²/2. If the parent many-body phase has a certified uniform gap, this is a genuinely volume-uniform sufficient zero-free region, derived without a fresh independent ancilla for every cell. Not a proof of uniform spectral gap on the Life spin rings: below are finite eigenvalue checks. Nor is majority overlap necessary.

## 4. Interacting-ring calculations

Rebuilt Life's H0=−Σ(X_i+0.4 Z_i Z_{i+1}+0.15 Z_i) on periodic 4,6,8 site rings, H1=H0−f Z0. Real symmetric cyclic Jacobi diagonalization of full 16,64,256 dimensional matrices; checked every eigenpair residual and orthonormality. 12 runs total: f=.2,.46,−1,−2,−4 at n=4,6 and f=.2,−4 at n=8. All moments, overlap bounds, phase intervals and defect lower bounds checked. Max residual on n=8 strong run 3.87e−13 and orthogonality deviation 8.24e−14 (floating point, not interval arithmetic).

At f=.2:
| n | Δ0 | p0 measured | p0 lower bound |
| 4 | 1.363507972 | .991028544 | .962135714 |
| 6 | 1.368681184 | .991496964 | .962712072 |
| 8 | 1.370672357 | .991565899 | .962882512 |
Moderate f=.46 has p0>.963 in n=4,6 checks, but this elementary pre-gap norm certificate is inconclusive (showing its conservatism). At f=−2 p0 remains above .538 in n=4/6. At f=−4 opposing the native longitudinal bias:
| n | p0 | Q exact from energy | visibility integral truncated at T=80 | sum of first 12 conjugacy-pair defect lower estimates |
| 4 | .417858671 | 4.224382539 | 3.421082376 | .778348932 |
| 6 | .421477896 | 4.220992345 | 3.395136582 | .801234462 |
| 8 | .422567149 | 4.219712217 | 3.392439494 | .803065423 |

The computed lower half-plane zero nearest the positive real axis interval of interest at n=8 is z=.418922307978−i .0275677579055. At rounded numerical candidate centres z0, use comparison F(z0)+(z−z0)F'(z0) to check r|F'|−|F(z0)|−r² sup_disk|F''|/2>0, with sup bound Σ p_jω_j² exp[−ω_j(y−r)]. A positive value gives one zero inside radius r=10^-4 for *these supplied spectral coefficients*. In the n=8 first disk the margin is .000333049682. Conjugate reflected lower-plane root at −t−iy follows real p. Each pair contributes at least 4(y−r)/[(t+r)²+(y+r)²] to Blaschke deficit of dec29a theorem; first pair already gives ≥.6230452. Sums over 12 disjoint disks give table. Calculations numerically stable but coefficients are floating approximate eigenpairs: not a mathematically interval-certified zero location for the exact Hamiltonian. Existence for exact coefficients would require interval/rational enclosures or direct Taylor residual certificate. Finite T quadrature uses Simpson 8000 subintervals; its value is descriptive only, not an upper bound on full integral. Defect lower estimates depend on the zeros, not this truncation.

### Noisy phase control, same model

For all 12 rings choose p_star=min(.2,.8 p0) as promised overlap (oracle calibration from the simulated ground state; experimental need independent lower bound), B=4v/sqrt(p_star), δ=.95π/(B+v+1), N=512. Phase intervals include exact Q in all runs, use actual coherent amplitude with known deterministic phasor errors and clock offsets. Example n=8,f=−4: B=35.77708764, δ=.07319093, e=.0014, alias bound .0125, actual out-of-band mass 0, r=.2386839858. Estimated ground work interval [−2.911515124,−2.665372263], actual −2.801583408. Estimated mean 1.380693668±.059597303. Resulting Q interval **[3.986468628,4.351806095]**, true 4.219712217. This excludes the truncated contrast estimate (~3.39), but a stronger distinction uses the computed zeros giving full contrast integral ≤3.416646794 (up to the non-certified spectral errors discussed above). The one-cell two-level exact ambiguity from dec29a is bypassed because both complex quadratures, not just magnitude, are measured. Smaller f, e.g .2, intervals are broad relative to very small Q; no high-precision spectroscopy claim.

At n=8 weak quench f=.2 the effective band B=1.788854382 is much smaller than full spectrum and out-of-band population .00318856, bounded by .0125. Same operator bound works independent of how many tiny-weight high-frequency states grow. At f=−4 effective band happens to exceed the occupied finite-volume spectrum, but the volume-uniform guarantee persists if the spectrum widens.

## 5. Scope and literature

Replay: dec29b_spectroscopy.mjs (Node standard library only) and frozen numerical JSON; entire function body executed in tool V8 runtime after an earlier slower prototype was aborted. Node wrapper itself not separately launched. This is a 12-run dense quench test, not a finite-size thermodynamic limit or hardware simulation. Primary references:
- Lin and Tong, Heisenberg-limited ground-state energy estimation for early fault-tolerant quantum computers, PRX Quantum 3, 010318 (2022), https://doi.org/10.1103/PRXQuantum.3.010318 / https://arxiv.org/abs/2102.11340.
- O'Brien, Tarasinski and Terhal, Quantum phase estimation of multiple eigenvalues for small-scale (noisy) experiments, New J. Phys. 21, 023022 (2019), https://doi.org/10.1088/1367-2630/aafb8e.
- Dorner et al., Extracting quantum work statistics and fluctuation theorems by single-qubit interferometry, Phys. Rev. Lett. 110, 230601 (2013), https://doi.org/10.1103/PhysRevLett.110.230601.
- Local perturbations in gapped quantum spin models: https://doi.org/10.1007/s11005-021-01494-y. Here the volume-uniform majority-weight conclusion is conditional on the gap, not a new LPPL theorem.
 
Next: use adaptive filters to reduce conservative bandwidth and ground promise overhead, certify strong-quench zeros using rational eigenvector/residual bounds, and derive how the local exchange clock itself bounds η rather than supplying this parameter. Record phases alone still do not impose a universal gravitational law.

## 6. Exact rational zero certificate (added after numerical survey)
The first strong-field zero at n=4 is now certified for the exact Hamiltonian by a separate integer replay dec29b_spectroscopy.cert.mjs. It does not rely on floating eigenpairs or trigonometric evaluation. Fix integer vector u (stored in replay) approximating the H0 ground. Define A=20H0 with exact integral entries. Its normalized Rayleigh energy e_r=uᵀAu/(20uᵀu)≈−4.278996049. A fraction-free exact LDL inertia test on A+72I has precisely one negative pivot and 15 positive pivots; hence exactly one eigenvalue below −72/20=−3.6. The rational residual of u/||u|| at e_r has norm <10^-8 by comparing squared integers; e_r is below threshold by >1/2. Thus excited mass <(2e−8)², and after choosing phase the actual normalized ground vector differs by <3e−8.
Consider K=H1+11I for f=−4; 20K has exact integer entries; 0<K and ||K||<22 by triangle operator norm. Its scalar shift relative to ground has no effect on complex zeros. Evaluate F_u(z)=⟨u|exp(−izK)|u⟩/||u||² at exact rational z=.41819946−.02614872 i, using moments uᵀ(20K)^k u to order 81 and Taylor polynomials of degree 80 for value and derivative. All coefficients are rational complex pairs; common denominators and squares of magnitudes are compared by integer arithmetic. The code verifies |F_{u,80}|<10^-5 and |F'_{u,80}|>2. Taylor tail is <10^-30 because 22|z|<11 and 2·11^81/81!<10^-30; derivative tail ≤22 times that. Ground-vector error contributes <6e−8 to F and <1.32e−6 to derivative (lower half-plane K evolution contracts). On radius r=10^-4 the second derivative bound is 22². Therefore exact Rouché margin for comparison to F'(z)(ζ−z) exceeds r(2−10^-4)−1.1·10^-5−(22²/2)r²=.00018657>0. The disk lies strictly inside the lower half-plane. Conjugate reflection gives another disjoint zero disk. Their contribution to exact Blaschke defect exceeds **0.59315**, verified by rational integer inequality. This proves a substantial strict visibility-energy deficit for the actual interacting Life Hamiltonian, not merely for its floating spectral approximation. Other 4-, 6-, and 8-site zero disks in the table remain numerical. Replay certificate body executed independently with all assertions passing. No physical laboratory claim.

