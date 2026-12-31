# Actual compact Wilson magnetic covariance and stochastic integer-string pairing

Baseline: master 49bbb38d (Life v0.88, coherent memory, moving embeddings and chiral controls), Pass13156/57 (parallel gravity and quiet-heir tests), previous anisotropic auxiliary theta/cycle-margin and sparse-defect counterexample. Reuse the actual pure Wilson ground weak-coupling volume-uniform local flux moments and reflection-positive cluster bound in frame_selection_20261229/photon.md, and prior inverse electric/magnetic curl Ward formulas. New: a magnetic frustration inequality in ALL plaquette directions, suppressed longitudinal sine covariance at fixed weak elementary coupling, and a genuine stochastic pairing theorem on the actual compact vacuum. This is still not a fixed-coupling photon pole or proof of exponential pairing. Background: [Kogut–Susskind, Hamiltonian formulation](https://doi.org/10.1103/PhysRevD.11.395), [dependent rounding, Gandhi–Khuller–Parthasarathy–Srinivasan](https://www.cs.umd.edu/~srin/PDF/2005/depround-dec05.pdf). The cycle-rounding argument below is given independently and does not presume a negative-correlation guarantee.

## 1. Exact magnetic frustration susceptibility in every plaquette direction

Finite periodic cubic L³, N=L³, link integer E, compact angles A, oriented plaquette curl C, actual pure Wilson H=U||E||²/2+K sum_p(1−cos(CA)_p), U,K>0. Unique positive full-angle ground lies in neutral zero-harmonic-winding sector. The uniform previous flux moment bounds use photon units U=h,K=1/h, fixed sufficiently weak h>0: X=1−cos B, E X^s≤C_s h^s with explicit C_s independent of L, notably C_2 from the chessboard/Agmon argument. We use that theorem, not a Gaussian replacement.

Let g be any real plaquette direction, no condition g∈im C. Introduce frustration twist H(s)=U||E||²/2+K sum_p[1−cos(B_p+s g_p)]. In the exact integer electric basis each plaquette shift T_p carries off-diagonal hopping −K exp(i s g_p)/2 and its conjugate; modulus replacement of a trial wavefunction decreases its Rayleigh quotient to that for H(0). This applies simultaneously to all shifts, even dependent plaquettes and loops, and preserves Gauss and harmonic sector. Thus ground E0(s)≥E0(0) for all real s, with no small-angle assumption. Differentiable nondegenerate ground at s=0 yields
 E0''(0)=K sum g_p²<cos B_p>−2K² m_(−1)(g·sin B)≥0.
Here m_j are positive-energy spectral moments of the centered observable. Cubic symmetry sets c=<cos B>, and charge conjugation centers all sine observables. Consequently
 0≤m_(−1)(g·sin B)≤c||g||²/(2K).
This is valid for ALL oriented plaquette probes; the earlier exact curl-projected Ward gave equality for g in im C. The frustration upper bound reaches also the complementary longitudinal and harmonic directions, which the electric commutator alone does not cover.

For a real multiplication observable F(A)=g·sin B, the exact ground Dirichlet identity gives
 m_1(F)=U/2 <||C^T diag(cos B) g||²>.
Split cos B=c+δc. The mixed term vanishes on averaging because every plaquette fluctuation is centered. On cubic graph ||C||²≤12, so with v_c=Var(cos B),
 m_1(F)≤(U/2)[c²||C^T g||²+12 v_c ||g||²].
The Cauchy inequality m_0²≤m_(−1)m_1 (spectral measure positive) implies the following operator norm on the entire longitudinal/harmonic complement P=projection onto ker C^T:
  Cov(P sin B) ≤ sqrt(3 U c v_c/K) P.
In photon units U=h,K=1/h, with v_c≤C_2 h² and 0≤c≤1, this is the volume-uniform O(h²) bound
  Cov(P sin B) ≤ sqrt(3 C_2) h² P.
For all plaquette directions without projection one also obtains Cov(sin B)≤sqrt(3Uc/K) I=O(h) I. These are actual equal-time covariance upper bounds at fixed weak h, not a dispersing excitation claim. They make the projected sine a much less noisy representative of longitudinal integer defects than the raw compact angles.

## 2. A real monopole flow with O(h) mean length density

Identify oriented primal plaquettes with dual oriented links. P is exactly the dual longitudinal+harmonic projector: its orthogonal complement im C is divergence-free and of zero harmonic sum. Let b∈[-π,π] be the principal-angle field. Its divergence divided by 2π is integer monopole charge q. Its directional sums divided by 2π are integers, because b=C A−2π k for some integer face k on any real link representative. An exact lift must cancel both the divergence and the harmonic sums of b.

Define the corrected real field
   b_tilde = P sin b + (b−sin b).
Then b_tilde−b=−(I−P)sin b lies in the real exact plaquette subspace. Thus b_tilde has precisely the same real divergence and directional harmonic sums as b, configuration by configuration, not just on average. This is a real transportation flow for the defects, not a claim that b_tilde itself has the same compact holonomies.

Bound its expected L1 norm under actual rho. The rank of P on cubic torus is N+2 (N−1 gradient directions plus three harmonics), and the projected sine has zero expectation. Hence
 E||P sin b||² ≤ (N+2) sqrt(3 C_2) h²,
 E||P sin b||_1 ≤ sqrt[3N(N+2) sqrt(3 C_2)] h.
Also |x−sin x|≤|x|³/6 and x²≤π²(1−cos x)/2 for |x|≤π. Thus E|b_p−sin b_p|≤(π²/2)^(3/2) C_2^(3/4) h^(3/2)/6, by Hölder of the known second moment of X. Uniformly,
 E||b_tilde||_1 / N ≤ A h + B h^(3/2),
 e.g. A=3(3 C_2)^(1/4), B=(π²/2)^(3/2) C_2^(3/4)/2.
The raw principal field only yields O(sqrt h) by the known local energy bound. The O(h) improvement is due specifically to the ALL-direction frustration covariance plus removing the exact transverse sine component.

## 3. Integral sign-preserving rounding and stochastic pairing

Take x=−b_tilde/(2π) on dual graph. Then div x=−q is integer and its harmonic sums are exactly those required for an exact magnetic lift. A fractional network flow with integer divergence admits integer rounding n_e∈{floor x_e,ceil x_e} preserving divergence. Here is a direct proof valid for arbitrary signed flows. The subgraph of currently fractional edges cannot have a degree-one vertex (the divergence would have a noninteger single fractional part), so it contains an unoriented cycle. Move along signed unit current on this cycle either direction until one edge becomes integral within its original floor/ceil interval. Each step keeps the divergence and makes at least one additional edge integral. The process terminates. Choosing the two directions with probabilities inversely proportional to their step sizes keeps conditional expectation of every edge unchanged; the final integer flow has E_round n=x. As each floor/ceil interval cannot cross zero in its interior, sign(n_e) agrees with sign(x_e) or is zero, and E_round||n||_1=||x||_1 exactly. Alternatively choose the direction whose signed linear cost does not increase to obtain deterministically ||n||_1≤||x||_1. No negative dependence over different path edges is asserted (that would fail for distant isolated sources).

Correct the harmonic sums by adding winding cycles. There already exists integer n0 making b+2π n0 exact (take k of the principal representative). Every integer flow n with the same divergence differs from n0 by closed integer circulation, so its directional sums differ by multiples of L, since homology on the cubic torus is integral. Add |difference_i|/L unit winding cycles of length L and proper sign to fix each directional sum. Their total cost is at most ||x||_1+||n||_1. With the deterministic cost-preserving rounding, the resulting n_* obeys
 div n_* =−q, P_harm n_* =−P_harm b/(2π),
 ||n_*||_1 ≤3||x||_1.
The same bound holds in conditional expectation for unbiased rounding. Thus b+2π n_* is an admissible exact real lift of the original compact holonomies and
 E||n_*||_1/N ≤ (3/(2π))(A h+B h^(3/2)).
This is a fixed-weak-coupling, volume-uniform stochastic magnetic string length-density bound in the actual Wilson ground state. No principal defect is projected away and required homology is handled explicitly.

Decompose a signed integer flow into unit source-to-sink paths plus closed cycles (remove a path or cycle, repeat; costs sum to ||n_*||_1). For any length threshold R, the number T_R of matched monopole units whose chosen path length is ≥R is at most ||n_*||_1/R. Consequently E T_R/N≤(3/(2π))(A h+B h^(3/2))/R. It follows that arbitrarily long paths occupy vanishing *count density* as R grows at every sufficiently weak fixed h. To phrase as a rooted conditional tail, randomize translations of the choice procedure and sample a unit positive charge using its charge-weighted rooted distribution. The earlier positive conditional Haar floor implies mean positive charge per cube ≥p/2>0 uniformly (charge conjugation, nonzero charge probability ≥p). Its mean matching length is therefore bounded by the string-density bound divided by p/2, and its tail by that constant/R. Constants are very conservative and may grow enormously as h becomes small because p is only a lower floor. The result is an integrable first-moment transport statement in the actual compact ground, not yet exponential pair-length suppression, bounded second moments, a local deterministic cycle margin, or a uniform auxiliary posterior covariance. Long strings can still make rare-event second moments large. Thus this advance is not a fixed-coupling photon or Coulomb law.

## 4. Verification and falsification controls

Replay OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python photon.py. Four actual compact open-cube Gauss-sector sparse spectral calculations (up to 70,993 integer flow states) check the full 6×6 inverse sine moment matrix including its longitudinal all-faces mode, and the frustration Hessian positive semidefinite up to roundoff. At K/U=10, R=6: c=.8561675244, max inverse moment .04280837622113 versus exact upper .04280837622111; longitudinal sine variance .00384052146 versus bound .09695382273. The exact frustration curvature in that longitudinal mode is 8.51876194. At K/U=1, R=4 independently evaluate twisted ground energies at ±.001; central finite difference .2615262846 versus moment curvature .2615263855. The longitudinal twist at very strong electric coupling is correspondingly near zero. Hard electric truncation preserves the frustration modulus inequality and first twist derivative, but the multiplication-Dirichlet identity from the exact untruncated theory is cutoff-sensitive; continuum first-moment RHS residual at K=10 decreases .00759708 to .00032037 as R increases 5→6. The cube's exact angular density on midpoint grid normalizes correctly and gives cos variances used in these comparisons. No actual infrared spectrum measured on this finite cube.

Nine periodic compact configurations (L=3,4,6; three random link scales) test corrected real divergence, harmonic sums, deterministic cycle rounding and winding restoration independently (these are constructed compact fields, not simulated large-volume ground samples). Each passes integer lift divergence and directional-sum tests and the 3||x||_1 bound. At L=6 scale=.9 the raw principal flow L1=134.8082, corrected real flow=85.4972, and resulting fixed-sector integer length=41. At scale=.3 no monopoles and the integer lift cost is zero. A separate 5,000 random cycle-rounding trial checks preservation of an input fractional cycle .37 (observed marginal error .0012). Exact rounding proof does not rely on the numerical frequency. All executable results and JSON are frozen; full CI/hardware not run.

The most useful new route is the combination of an exact all-direction magnetic Ward upper moment with network integrality: the actual vacuum admits short total monopole-string length even at fixed weak coupling. To turn this into a photon theorem we must improve the length-weighted tail (second moment or exponential estimate) in the actual equal-time and space-time measure, and control how the phase responds when the chosen pairing changes. A first-moment matching certificate does not alone control the gradient of a smoothly periodic compact phase.
