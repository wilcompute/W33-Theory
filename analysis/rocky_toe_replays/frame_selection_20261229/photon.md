# Fixed elementary-coupling pure compact flux tails, and a sharper electric-pole/Coulomb theorem without global chart localization

Intake 330ad929456dbda3c401e1e971f2579ab7e70b71 (Life v0.52). Builds on [previous native coexact compact harmonic theorem](https://github.com/wilcompute/W33-Theory/blob/291cf1254fb984ebeca0eaa6429be32b3a2e7e98/analysis/rocky_toe_replays/reciprocal_constraints_20261229/photon.md) and [critical-group and high-charge coupling](https://github.com/wilcompute/W33-Theory/blob/330ad929456dbda3c401e1e971f2579ab7e70b71/analysis/rocky_toe_replays/record_field_dynamics_20261229/photon.md). The previous h=g²=L^-20 theorem gave actual compact photons but excessively strong elementary-coupling dilution. This pass proves a volume-uniform fixed-weak-h bound on large equal-time plaquette angles and monopole clusters for the *actual Hamiltonian pure Wilson ground*, then uses a new periodic primitive to get photon and static statements at substantially slower weakening. Important: the fixed-h cluster bound is not a fixed-h photon theorem. The argument proves sharp relative spectral concentration for h=o(L^-1), and inverse-weight soft response for h below an explicit c/log L threshold. Individual spatial coordinate reflection symmetry is essential to the new tail proof, so this specific result is cubic (not automatically the unsymmetrized native Freudenthal). The earlier native theorem remains valid.

Standard primary context and imported inequality: [Biskup, Reflection Positivity and Phase Transitions, Les Houches lecture notes](https://www.math.ucla.edu/~biskup/PDFs/private/2008-2010/Biskup-LNM08.pdf) (classical site-plane RP and chessboard estimates); [Osterwalder–Seiler, Ann. Phys. 110, 440, 1978](https://doi.org/10.1016/0003-4916(78)90039-8); [Fröhlich–Spencer, massless phases](https://doi.org/10.1007/BF01213610), [Guth, Villain nonconfinement](https://doi.org/10.1103/PhysRevD.21.2291). The project result is the specific Hamiltonian ground-state large-deviation-to-chessboard combination, periodic phase trial, moment and static consequences; not a claim to invent reflection positivity or solve fixed-h Euclidean compact QED.

## 1. Elementary uniform ground energy and exponential extensive flux tail

Cubic even periodic side L (L>=4 suffice), N=L³, E and F both 3N. Pure compact Hamiltonian on full link torus:
  H_h=(h/2)∑ E_e²+(1/h)V(A), V=∑_p(1−cos[(BA)_p]), E_e=−i∂_e.
Full elliptic torus Schrödinger ground ψ is unique strictly positive, so gauge-invariant and invariant under spatial rotations, reflections and translations, with zero global electric winding. Thus its gauge-invariant statistics agree with physical ground. Use product trial on link angles supported |A|≤w√h, normalized scaled cos(π A/(2w√h)). This trial need not itself satisfy Gauss, because full ground is neutral. Each link kinetic h/2 contributes π²/(8w²); variance of each angle is c w² h with c=1/3−2/π², independent zero mean. Each plaquette V/h≤2c w² by 1−cos t≤t²/2. Choose w²=π/(4√c), giving
   0≤E0≤B0 N, B0=3π√c=3.4071708503,
for w√h<π (true in all regimes below).

The cubic plaquette curl B has ||B||²≤12 by exact Fourier symbol, and ||∇V||²=||Bᵀ sin(BA)||²≤24 V. For any smooth F, ground-state energy identity
  〈Fψ,(H−E0)Fψ〉=(h/2)∫|∇F|² ψ².
Use F=exp(α V/h), α=1/√24, so kinetic positivity gives
  ∫[V/(2h)−E0] exp(2αV/h) ψ²≤0.
Negative integrand only at V<2hE0, magnitude ≤E0 exp(4α E0). For any v>0 with h≤v/(4B0), the event V≥v N lies at V≥4hE0 and its positive integrand prefactor is ≥E0. Hence
  Pr(V≥v N)≤exp(4αE0−2α v N/h)≤exp(−α v N/h).
This is an exact bound for an extensive equal-time potential tail at every positive sufficiently small *fixed* h. It uses no weak-coupling perturbation expansion, monopole restriction, Higgs field, or product-state assumption on actual ψ.

## 2. Site-plane reflection positivity and arbitrary-set tails

The positive full-torus ground density ψ² inherits spatial site-plane reflection positivity. To see this concretely, represent thermal diagonal Tr[e^-βH F] by finite Trotter path integrals. Each spatial link has circle heat kernel between successive time slices, each spatial plaquette at a slice carries positive exp(−dt V_p/h). A reflection through a coordinate plane of sites (and opposite plane) partitions spatial links into two halves with shared links lying in the planes. All plaquette weights are contained entirely in a half or boundary, and heat kernels involve only time histories of a single link, so the two halves are conditionally independent given boundary link histories, and reflected copies of one another. Orientation reversals preserve cos and the heat kernel. Integrating conjugate reflected function times original gives nonnegative conditional square. Site-plane RP follows even for equal-time observables depending on boundary edges. Trotter and β→∞ preserve the inequality for bounded functions; discontinuity of the threshold event is harmless by absolute continuity of finite-volume ground. The site-reflection chessboard estimate on unit cubes therefore applies: joint events on distinct blocks are bounded by the product of their fully disseminated-event weights to the 1/N power. This is the one standard imported combinatorial inequality; all action/ground hypotheses checked here.

Define a plaquette bad if |principal(BA)|≥θ for 0<θ<π, vθ=1−cos θ. Choose any of the six faces of a single unit cube. Reflected dissemination to every cube forces at least N/2 distinct plaquettes to be bad (each actual face can occur for at most two neighboring blocks). Hence fully disseminated event implies V≥vθ N/2. Its chessboard seminorm is bounded by εθ=exp[−α vθ/(2h)] if h≤vθ/(8B0). A single plaquette event thus has probability ≤εθ. For arbitrary set S of distinct plaquettes, assign each to cube with same lower corner; at most three assigned per cube, so choose ≥|S|/3 different cubes witnessing different events. Chessboard gives
  Pr(all S bad) ≤ exp[−α vθ |S|/(6h)].
This is a uniform correlation upper bound, not just density or independence. Connected bad-face clusters in the dual graph (dual edges share endpoint) have adjacency degree ≤10; #connected n sets through a marked face ≤10^{2(n−1)} using depth-first tree walks. Thus for small fixed h exponent beats entropy, certifying exponential cluster tails. The cubic conditional-independence reflection does not preserve the actual seven-different-positive-binary-direction native graph; cannot assume same estimate there.

A monopole cube has signed sum of six principal face angles =2π times a nonzero integer. At least one face has magnitude ≥π/3. For any set T of n cubes, choose one bad witness face per monopole (6 possibilities); each chosen face shared by ≤2 cubes so there are ≥n/2 distinct bad faces. Union bound using joint estimate at vθ=1/2 yields
  Pr(all T monopole) ≤ [6 exp(−α/(24h))]^n.
Connected cubes have degree6. Using ≤6^{2(n−1)} n-sets rooted at a cube,
  Pr(monopole cluster through cube has size ≥n) ≤ 6^-2 [216 exp(−α/(24h))]^n.
Thus h<α/(24 log216)=.001582275758 suffices for volume-uniform exponential monopole cluster tails on the **actual pure Wilson Hamiltonian ground**; threshold extremely conservative, not a phase transition estimate. Bound covers all spatial scales in one equal-time slice. It controls neither time-extended monopole loops nor their action on global compact twist. Widely separated monopoles can occupy different spatial clusters; isolation is not pair binding. In particular equal-time defect rarity alone does not establish 3+1 Coulomb phase, since compact tunneling can accumulate over long time/length.

An additional consequence for moments, valid uniformly: X=1−cos b∈[0,2], P(X≥u)≤e^(−αu/(2h)) for u≥8B0h; otherwise bound by 1. Integrating tail yields
  E X^s ≤ C_s h^s, C_s=(8B0)^s+s! (2/α)^s,
for integer s≥1. In particular E cos b=1−O(h), Var cos b=O(h²), volume uniform. This is stronger than estimating global magnetic fluctuation by total energy, and remains true at fixed nonzero h.

## 3. A nonlinear periodic primitive proves compact twist response without global chart

Let f be real unit coexact mode, BᵀB f=ω² f, ω>0. Choose plaquette g=Bf/ω² so Bᵀg=f, ||g||=1/ω. Define smooth periodic s with derivative 1 for |b|≤θ and compensating derivative elsewhere so its circle integral is zero. One explicit C¹ derivative on [-π,π]:
  s'(b)=1−[π/(π−θ)](1−cos[2π max(0,(|b|−θ)/(π−θ))]).
Integral zero, sup|s'−1|≤Dθ=2π/(π−θ). Thus s exists globally periodic; no principal-branch discontinuity or matter phase needed. Define φ(A)=Σ g_p s((BA)_p), an A-only, gauge-invariant globally defined multiplier. Then exactly
  ∇φ−f=Bᵀ diag(s'−1)g.
Therefore weighted Hodge error under actual ψ²:
  r_f≤||B||² Dθ² ||g||² Pr(one bad plaquette)
     ≤ 12 Dθ² εθ /ω².
No product over all plaquettes, no global field cutoff, no small-monopole-free sector assumed. Rare failures are handled term by term in the exact ground norm.

Our prior perturbation identity for transverse electric P_f=√h E_f: twist family H(s)=½(√h E+s f)²+V/h, simple ground E0; d=2m_{−1}=1−E0''(0), with m_{−1}=〈P_fψ,(H−E0)^−1_perp P_fψ〉. Ground-transform minimization gives E0''(0)=inf_real periodic φ ∫||f−∇φ||² ψ² (rescale variational global multiplicative phase; exact linear response). Thus 0≤1−d≤r_f. In particular at θ=π/3, Dθ=3, cθ=α/4, r_f≤108 exp(−cθ/h)/ω². For smallest cubic ω~2π/L, h≤cθ/(3 log L) eventually gives r_f→0. Positive inverse response now certified with only logarithmically weakened elementary coupling, vastly better than L^-20. At fixed h this yields a finite, exponentially large preasymptotic wavelength range but not arbitrarily small k. The nonperiodic unwrapped coordinate guess is unnecessary. Residual divergence at ω→0 fixed h is exactly where a true multiscale periodic phase, possibly dependent on field defects, must improve this ansatz.

## 4. Observable spectral moment concentration with h=o(1/L)

Let μ_spec be electric spectral measure of P_fψ over positive excitation E (ground expectation zero by time-reversal). Exact commutator sum rules:
 m1=½ Σ_p|(Bf)_p|²〈cos b_p〉,
 m3=½ 〈||Bᵀ diag(cos b)Bf||²〉.
For m3, [H,P_f] is multiplication by i/√h Σ(Bf)_p sin b_p and ground-state transform applies. Cubic symmetry gives same μ=〈cos b〉 at all plaquettes. Subtract mean in m3: average cross term zero, fluctuation norm ≤||B||² Var(cos b)||Bf||². Thus
 m1=μ ω²/2,   μ² ω⁴/2 ≤ m3≤[μ² ω⁴+12 Var(cos b)ω²]/2.
Fixed-coupling μ≥1−C1h positive at sufficiently weak h; variance≤ C2 h². So magnetic first moment is controlled uniformly. The high-moment error O(h²ω²) need not be o(ω⁴) at fixed h or even logarithmically weakened h; no unsupported claim of a sharp photon from susceptibility.

For d=2m−1 and normalized inverse-weight probability ν(dE)=μ_spec(dE)/(m−1 E), exact
 Eν[(E²/ω²−1)²] = m3/(ω⁴ m−1)−2 m1/(ω² m−1)+1
 ≤ [(1−μ)² + 12 Var(cos b)/ω²]/(1−r_f).
The cancellation uses d−1≤0, retaining a quadratic (not linear) local error. If h=o(ω)=o(1/L), then r_f→0, bound tends zero. Hence E/ω→1 in ν and m0/(m−1 ω)=Eν[E/ω]→1 by L² control. Reweighting by E gives actual normalized electric measure also convergent to δ1 in scaled excitation energy. This certifies two independent visible transverse sharp spectral-concentration modes and intensity ||P_fψ||²/(ω/2)→1, with speed ω/(2π/L)→1. It is not exact spectral isolation at each finite volume. An explicit sufficient sequence is h=L^-1.2, compared with former L^-20. For h∼cθ/(3log L), inverse-moment saturation plus m1 gives ν(E>Rω)≤μ/[d R²], i.e. substantial inverse spectral response at energies O(ω). Holds uniformly over the two-dimensional transverse eigenspace, so low-energy inverse Gram has rank at least two for R>1 sufficiently large. No sharp-residue conclusion at logarithmic scaling. Fixed h asymptotic pole remains unproved.

## 5. Same primitive gives improved absolute/static Coulomb comparison

For integer charge q, choose integer path flow J with D J=q, and real Hodge decomposition J=c_q+J_harm+a (a coexact). Multiply positive neutral ground by exp(iJ·A−iφ_a(A)), where φ_a uses same primitive with Bᵀg=a, g=(Bᵀ)^+a. This is periodic, Gauss covariant; multiplication phase kinetic cost is exact since ground real and magnetic potential commutes. Thus energy upper is
 E_q−E0 ≤ h/2(||c_q||²+||J_harm||²)+h/2 ∫||a−∇φ_a||² ψ²
         ≤ h/2(||c_q||²+||J_harm||²)+ (h/2)12 Dθ² εθ ||(Bᵀ)^+a||².
The previous diamagnetic Hodge lower is h/2(||c_q||²+min winding||J_harm||²). For a pair of unit charges, choose shortest lattice path of length R (<=3L/2) achieving minimal winding residue componentwise (signs of shortest displacements). Then ||J||²=R, ||(Bᵀ)^+a||²≤R/ω_min². Exact normalized static error beyond gradient plus minimal harmonic floor bounded by C R L² exp(−cθ/h); at h≤cθ/(5 log L) it is o(1/L) uniformly R≤O(L), and at h=o(L^-1) exponentially small. This replaces prior h²-volume-cutoff theorem and simultaneously supports normalized Coulomb response and sharp vacuum poles at h=L^-1.2, no global chart. For high charge Q≈λ/√h, use QJ in the same trial; absolute electrostatic error ≤C λ² R L² exp(−cθ/h). Harmonic term of tracked nonminimal local-motion winding is still O(λ²/L). Thus previous high-charge finite effective static coupling also needs much less elementary weakening (not a proof of the previous interacting dynamical Duhamel comparison at this faster scale).

At fixed h the phase trial is not a distance-uniform upper bound: coefficient norm for growing strings/low frequencies can diverge. Arithmetic exact statics remain distinct (and do not imply mobility). Need new multiscale reduction of periodic branch jumps in actual joint spacetime monopole/vacuum measure; equal-time cluster estimate is a useful necessary input but not sufficient. No fixed-h deconfinement or photon claim.

## 6. Actual controls

- Exact dissemination combinatorics for all six cube-face block prototypes on even L=2,4,6,8,16; every disseminated set has precisely N/2 distinct faces. 500 random cube subsets with explicit signed-face witnesses (25k+ witnesses) verify any selected face shared ≤2. These support, not replace, the analytical chessboard/Agmon argument.
- Six actual compact Fourier sparse ground eigensolves on two perpendicular plaquettes sharing one link (curl Gram [[4,1],[1,4]]) at h=.4,.2,.1,.05,.025,.0125. Equal-time positive Fourier density reconstructed on a 512² angle grid. All 150 reflection Cauchy-Schwarz threshold comparisons pass. Smaller exponential Agmon weights checked numerically to avoid amplifying floating remote tails; full large-volume theorem analytical.
- Exact inverse-moment linear solves and smooth periodic primitive trial for both oscillator directions. h=.2 true twist curvature 1.09e-6 and 6.55e-7; smooth primitive upper .000641884/.000385265 versus sine trial .034049/.0244898. At h=.05 smooth error 7.48e-14/4.49e-14, sine .002218/.001585. At smaller h inverse curvature from numerics roundoff (some negative at 1e-15), *not* evidence of exactly zero; very small probabilities through 1e-30 numerical floor, no certified rare event rates inferred.
- Exact external shared-edge charge transverse twist excess compared with same smooth phase. h=.4 actual .000446063, upper .003368217; h=.2 actual 2.29309e-8, upper 1.54106e-5, smaller h numerics roundoff noted. This is compact actual 2-plaquette fixture, not simulated large 3D interacting vacuum.
- Explicit bound scaling rows for fixed h=.001, h=L^-1.2, h=cθ/(3 log L), cubic side through 16384; proof constants deliberately conservative, no claim numerical inequalities optimal.

Replay OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python photon.py; standalone executed. No hardware/full CI. Strongest new fixed-h result: exponentially sparse equal-time clusters plus local moments on actual cubic pure Hamiltonian ground, not reference model. Strongest spectral/static advance: controlled elementary weakening now h=o(L^-1) instead of L^-20, and logarithmic weakening supports soft channels plus static comparison. Native proof still needs reflection-symmetric microscopic construction or another local tail estimate, and actual fixed-h real-time pole remains unresolved.
