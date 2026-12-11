# 2026-12-11 — nonlinear closure, primary cocycles, geometric Yukawa tensor, protected carrier, common FCC kinetics

Continuation of TOE_20261211_HIGHER_GAUGE_FCC_GRAVITY_CY_TRANSducer_POTTS.md.
Initial master 104c66588f28 (Pass 12870). Reviewed 25 recent commit summaries
and targeted searches, plus predecessor code reused by the verifiers.
New isolated files; corrections limited to this pass's own files.
No entire weekly patch review or full repository regression suite.

## 1. Nonlinear constraint closure
analysis/toe_20261211_fcc_nonlinear_constraint_audit.py
- Primitive 1D restriction of FCC vector-field generator L_f=diag(f)D.
  Forward D=T-I and improved staggered derivative transported to collocated
  variables D=(T-I)[1+(2-T-T^-1)/24+3(2-T-T^-1)^2/640].
  Integer scaled improved by 1920. Naive bracket fDg-gDf fails Jacobi
  at N=5,7,9, explicit basis witness (0,1,2).
- True commutator Lie closure modulo 1009 has dimension 20,42,72,
  saturating N(N-1) upper bound (annihilates constants). Integer minors
  certify characteristic-zero closure of the same full row-sum-zero algebra.
  This obstructs the naive local representation, not all discrete gravity.
  Pointwise finite-set algebra has no nonzero derivations by idempotents.
  Literature Kato/Sakamoto/So arXiv:0803.3121 and 1212.1533.
- Local completed-square curvature polynomial (R+lambda R^2)^2 preserves
  linear momentum and scalar constraints because R is linear double curl,
  tested 50 momenta. Positive added term changes quadratic dispersion,
  is higher derivative and Abelian; not nonlinear Einstein closure.

## 2. Nonabelian primary associators
analysis/toe_20261211_nonabelian_primary_associators.py
- G=C12 semidirect C2 by inversion, signed integral carry C(g,h).
  Omega_p=exp(2pi i p a(g) sign(g) C(h,k)/12).
  Cup product of twisted 1-/2-cocycles, exact cocycle checks on all 24^4
  quadruples for p=6,4,10. Restrictions p mod n on cyclic C3,C4,C6,C12:
  p6=(0,2,0,6), p4=(1,0,4,4), p10=(1,2,4,10).
  p10 combines primary pieces but changes original exceptional parent;
  no selection principle for new class or reference character.
- Cyclic block permutation and reflection swapping A,B with all
  transposed preserve detA+detB+detC-trABC, quotient S3 action.
  Product-one cube-root block phases combine to C3^2 semidirect S3
  order54. Not identification with D4 homological representation,
  no physical higher-gauge dynamics or braiding calculation.

## 3. Exact equivariant Tian-Yau divisor-sector cubic
analysis/toe_20261211_tianyau_equivariant_divisor_yukawa.py
- On each Fermat cubic surface, 27 lines from 3 coordinate partitions
  and 9 pairs of cube-root exponents. Intersections computed by exact
  consistency of phase-labeled coordinate relations. 27x27 intersection
  matrix rank7, diagonal -1, each line meets10. Z3 action has 9 orbits
  of size3, Picard eigenmultiplicities 3,2,2.
- Use seven independent line classes and Fourier eigenbasis over Q(zeta3).
  Pairing matrix invariant block [[3,3,3],[3,-3,6],[3,6,-3]],
  opposite-character block [[-6,3],[3,-6]]. Anticanonical degrees
  (3,3,3,0,0,0,0). On X anticanonical section of product surfaces,
  cubic integral = 3 I(u,u)L(v)+3 L(u)I(v,v).
- All 14^3 ordered tensor entries checked; 162 nonzero (0,0,0),
  144 nonzero (0,1,2), rest zero. Invariant quotient cubic cover/3
  in rational descent basis. All six individual slices rank4;
  weighted sum with coefficients 1..6 rank6, det -14102082180.
  Exact rational arithmetic corrected for zero entries and replayed.
- Classical Kahler/anti-family sector in standard embedding only;
  no normalized complex-structure (27)^3 Yukawa, kinetic metrics,
  instanton corrections, singlet vectorlike mass or observed hierarchy.
  Context: physical Yukawas and Tian-Yau Kodaira-Spencer method,
  https://science.ai.cam.ac.uk/publications/2024-02-15-physical-yukawa-couplings-in-heterotic-string-compactifications

## 4. Algebraic protected transducer
analysis/toe_20261211_exact_distance2_transducer.py
- Exact 16-support state in Q(sqrt3,i), unnormalized squared norm
  16(3+sqrt3), second column P1*v. All normalization, Pauli intertwiners
  and H=C6 character covariance exactly checked. 18 weight1 errors
  detected; 12 of135 weight2 fail. Base distance2 only.
- Induced monomial reference phase implemented as 24-state permutation
  (i,j)->(p_g(i),j+a_g(i)) with qutrit Fourier eigenstate kickback.
  All 2304 products, 48 kickback maps checked. Cross-primary control
  is not ordinary mixed-prime Clifford; no free non-Clifford resource.
analysis/toe_20261211_all_frame_exact_carrier.py
- Sparse search found stronger four-block, 32-support exact state,
  squared norm 64(3+sqrt3). Algebraic reconstruction from weights
  1/4 each and appropriate phases; exact intertwiners and H covariance.
  All 144 transported weight1 errors scalar, AND all 18 scalars
  identical across all 8 frames. Thus full coherent data+reference
  isometry detects any weight1 data-coordinate Pauli, and corrects
  known-site erasure by Knill-Laflamme. Base weight2 failures 6/135.
  Reference error protection still absent, whole interface distance1
  under general reference errors. Data coordinates are logical toric,
  not physical cells. No fault-tolerant preparation or hardware budget.
- Numerical multistart d>=3 optimization in selected dim10 character
  space best residual .755928946096422, no witness; no impossibility
  claim. Earlier 16-support base carrier fails some transported errors,
  so all-frame audit is essential.

## 5. Shared free FCC symbols
analysis/toe_20261211_fcc_shared_free_symbols.py
- Improved metric offdiag f=cos(t/2)(1+u/2+3u²/8), u=sin²(t/2).
  1-f²=5u³/8+15u⁴/64+9u⁵/64. Pairwise polynomial Gram rows
  give L (12x3), g=L^T L. Cauchy-Binet gives q^T adj(g)q as
  sum of squares of q.dot(cross(L_a,L_b)).
  D=(det g)/8 times 66 minors; K=D^T D=det(g)^3 q^T g^-1 q/64.
  Scalar, Maxwell (two polarizations), TT (two), incidence walk
  (two +/-sqrt K bands plus65 flat) match exactly at 63 sample
  momenta; staggered reciprocal signs checked. Not chiral Dirac.
  Shared free normalization supplied. Grid sample speed 2.58406375
  disproves unit global speed cap, not a certified max.

## 6. Coupled FCC gauge/matter/gravity finite control
analysis/toe_20261211_fcc_gauge_matter_graviton_control.py
- FCC triangle nearest-neighbor edges, compact Z12 electric basis,
  one particle each of opposite charges, exact Gauss physical basis
  dim108. Link-adjusted hopping and magnetic shift preserve Gauss.
  Positive gauge Hamiltonian (electric energy + cycle Laplacians).
  One physical TT and one scalar oscillator with common bare
  frequency .4710255188. Completed-square coupling to electric
  energy and contact projector preserves positivity. Fixed species
  counts; no chiral fermion, twisted nonflat topological order,
  full grav field, continuum QFT or anomaly/velocity RG calculation.
- Oscillator cutoffs 6,8, Hilbert dims3888,6912, lowest12 eigenpairs.
  Uncoupled E0 .6790948141; coupled (.35,.5) E0 .7002910813
  (cutoff diff 3.75e-9), gap .3383975719.
  Dominant grav/scalar/magnetic peaks .4702572963/.4504595834/
  .6290317593 vs bare .4710255188/.4710255188/.6281854255.
  Spectral cross weights appear. Common free normalization not
  enough to protect coupled excitation equality.

## 7. Exact improved FCC causal scalar/walk
analysis/toe_20261211_fcc_high_order_causal_stencil.py
- Six opposite nearest-root representatives r=ei +/- ej; sum rr^T=4I.
  f(t)=2sin(t/2)(1+sin²(t/2)/6+3sin^4(t/2)/40).
  f'=cos(t/2)(1+u/2+3u²/8), |f'|<=1 exactly by identity above.
  D_r=f(k.r)/2, K=sum D_r². Only Gamma zeros (roots generate FCC).
  Exact full FCC point group invariance, K=|k|²+O(k^8).
  ||directional derivative D||<=1; hence global group speed<=1.
  H=[0,D^T;D,0] local staggered incidence walk, 7 internal
  components (2 dispersive,5 flat). Analytic exponential conjugation
  Im H(k+i eta n)=eta d_n H(k)+O(eta³) uniformly, limiting
  directional exponential velocity <=1. No strictly sharp cone.
  31^3 grid max speed .9999999947. At |k|=.5 axis/face/body
  K=.2499947135/.2499791510/.2499875951. This solves free scalar
  and walk speed issue, not yet matched to rank-two gravity/Maxwell.
  No universal interacting Lorentz symmetry claim.

Verification: primary three scripts replayed exit0 (8.82s incl fetch);
updated exact divisor, base exact code, common free symbol and coupled
finite model exit0 (10.74s); all-frame and causal stencil exit0
(11.71s). Final stronger assertion rechecks the observed all-equal
scalar syndromes. Shared workstation git fetch encountered transient
concurrent ref lock, resolved by normal fetch/fast-forward only.
Parallel changes preserved. No claim of completed TOE.
