# Higher gauge, improved FCC gravity, three-family CY quotient, transducer circuit, and condensation spectra — 2026-12-11

Continuation of TOE_20261211_PHASE_LIFT_STAGGERED_GRAVITY_TWISTED_CONDENSATION_INDEX_RG.md.
Starting head 46c9c0712ce43bc1529c29d9ecc01ac36514f533. Reviewed latest
20 commit summaries and prior phase-lift, frame-repair and canonical-gravity
verifier sources. Not a complete weekly patch audit. All new paths except
one follow-up improvement to this pass's own fault audit; no unrelated
parallel work modified. Seven primary/bonus scripts replayed on TheHeavyCrown.

## 1. Finite higher gauge model and phase obstruction
analysis/toe_20261211_crossed_module_phase_audit.py
- Crossed module C4 -> C24, boundary x -> 12x, target action inversion
  for odd g. pi1=C12, pi2=C2, trivial action on pi2. Check crossed-module
  identities exhaustively. Quotient representatives carry defect lifted to
  C4, twisted coboundary is 2a floor((b+c)/12) mod4. This gives precisely
  the previous exceptional p=6 sign cocycle; all cocycle equations checked.
- Product omega(1,b,1) over b = -1 certifies nontrivial U(1) class.
  Restrictions to subgroups C1,C2,C3,C4,C6,C12 have p mod d
  0,0,0,2,0,6. Every homomorphism C6 -> C12 has trivial pullback.
- Slant beta_m=(-1)^(m carry), coboundary of exp(2pi i m a/24).
  Electric characters multiply a trivialization independently; the
  order-three transducer character is not forced by this order-two twist.
- CRT: twist pulled back from C4 via reduction, gauge cochain
  (-1)^(a floor(b/4)) verifies equality up to coboundary. C3 factor untwisted.
  No derivation of gravity or transducer phase from a common higher law.
  Standard background: Hu, Wan, Wu PRB 87 125114 (2013).

## 2. Local free FCC gravity and high-order improvement
analysis/toe_20261211_fcc_oblique_canonical_gravity.py
- FCC primitive B columns (0,1,1),(1,0,1),(1,1,0); g0=B^T B.
  g_ij=g0_ij cos((theta_i-theta_j)/2), g=C g0 C+S g0 S>=I.
  Staggered q_i=2sin(theta_i/2), A=adj(g). All operators are finite
  Laurent polynomials with required component parity. Momentum
  constraints G pi=2 pi.q, C h=(Aq)^T h(Aq)-(q^T A q) tr(Ah).
  Kinetic T(pi)=g pi g -g tr(g pi)/2. FP potential E from A contractions,
  divided by det(g0)^3=64. G C^T=0, G E=0, C T=det(g)^2 q^T G/2.
  Canonical transformation with g^1/2 gives two positive TT oscillators,
  omega²=det(g)^3 q^T g^-1 q /64. No derivative doublers; zero mode separate.
  63 nonzero sample momenta plus reciprocal sign tests; continuum theta=B^T k.
- analysis/toe_20261211_fcc_gravity_high_order.py:
  q=2sin(t/2)[1+sin²(t/2)/6+3sin^4(t/2)/40] = t-5t^7/7168+O(t^9).
  f=cos(t/2)[1+sin²(t/2)/2+3sin^4(t/2)/8]=1-5t^6/1024+O(t^8).
  g_ij=g0_ij f(theta_i-theta_j). Uniform bound g>=
  [1-7/(6sqrt3)]I by off-diagonal perturbation norm. q only Gamma zero.
  Exact Taylor => omega²=|k|²+O(|k|^8); still finite range and same
  first-class identities. At |k|=.5, original axis/face/body
  .2600502243/.2511722182/.2431322585; improved
  .2500313978/.2499659869/.2499875951 vs .25. ~295x worst of those
  three errors. Not exact FCC point-group invariant at finite k,
  no intrinsic Regge/Palatini derivation, nonlinear closure or
  universal causal-cone theorem.

## 3. Anomaly-balanced explicit Tian-Yau three-family quotient
analysis/toe_20261211_tianyau_explicit_three_family.py
- Known CICY (3,0),(0,3),(1,1) in P3xP3, explicit Fermat cubics and
  monomial bilinear x0y0+2x1y1+3x2y3+4x3y2. Invertible monomial M,
  critical point on product would have My=alpha x², M^T x=beta y²;
  nonzero coefficients imply sum of positive w_i^3 on support =0,
  contradiction. Thus smooth. Z3 diag(1,1,z,z²) both factors preserves
  equations/volume, each cubic fixed locus 3 points, bilinear on pairs
  cannot vanish (ratio cube 1 vs -1/8). Quotient smooth, pi1=Z3
  by weak Lefschetz on ample bilinear section of simply connected product.
- Chern expansion c1=0, c2=3x²+xy+3y²,
  c3=-8x³-x²y-xy²-8y³. Triple intersections [0,9,9,0],
  c2 pairings [36,36], chi(X)=-18. Hodge cover (14,23), quotient
  (6,9), chi=-6. Standard embedding TY balances c2 exactly, index=-3.
  Equivariant H11 [6,4,4], H21 [9,7,7] by Lefschetz; all three
  eigencharacters differ by 3. A2^3 glue H=(1,1,1) gives E6 roots
  18+27+27, 27 weight coset with three 9 branches, order-three
  Wilson character first glue coordinate gives distinct phases.
  Wilson-line projected pairs (9,6),(7,4),(7,4), net3 each.
  Vectorlike and within-27 extra matter remain; no clean SM vacuum,
  masses or stabilized moduli. Established Tian-Yau geometry
  independently instantiated and checked, not claimed as new discovery.
  Literature: Complete intersection CY manifolds II,
  https://doi.org/10.1016/0550-3213(88)90173-3.

## 4. Coherent reference transducer circuit and fault audit
analysis/toe_20261211_reference_transducer_circuit.py
- Base |0_L> prep via prefix conditional Ry (10) and selective phases (4).
  Controlled logical X, then H on input, controlled logical Z, H resets
  unknown input to |0> while transferring it coherently into carrier.
  Frame-controlled preunitaries D_r^dagger and output linear permutations
  U_r; Gaussian row elimination yields CNOT counts 23,21,25,24,25,20,19,22
  (179 controlled CNOT in this synthesis). All 16 basis data/frame
  inputs match previous Vframes, max residual 2.29e-16.
  These are high-level controlled gate counts, not native hardware/T
  counts. Base carrier distance1: six individual Z errors undetected.
  Full unprotected reference interface distance1.
- analysis/toe_20261211_reference_representation_fault_audit.py
  Permutation image order24; 672 of 5040 relabelings fixing frame0
  make all permutations affine. 8 constant-phase, 40 nonconstant-phase
  group matrices in given convention. Relative cube roots obstruct
  monomial Clifford gates; fixed points 0,7 of one element have z,z²,
  so relabeling and diagonal rephasing cannot remove this obstruction.
  Arbitrary basis changes or larger codes not excluded.
  Character-compatible multiplicity space dim10. Numerical least
  squares of all 18 single-site Pauli compression conditions and
  normalization gives residual 1.093089e-12; 90 of 135 weight2
  Pauli detection tests fail. Numerical distance2 carrier candidate,
  not exact algebraic certificate or physical FT circuit. Full reference
  unprotected. Independent topological memory can store 3 reference
  logical qubits, but reference non-Clifford operations need FT synthesis.

## 5. Condensation dynamics and criticality
analysis/toe_20261211_condensation_potts_torus_scaling.py
- Flat holonomy orbit with trivial global gauge-stabilizer phase can be
  rephased to ordinary vertex-shift averaging. Edge restriction to d Z12
  depends on potentials mod d. In local residual-translation invariant
  sector the exact reduced Hamiltonian is -sum Pplus +lambda sum(1-delta)
  on d-state vertex Potts labels, global shift quotient, holonomy seam.
  Perron-Frobenius ground state lies in that invariant sector.
- 2x2 periodic triangular multigraph comparison q12^3=1728 full
  rephased flat model vs reduced d^3, d=3,4,12. Ground energies agree
  at .25,.6,1.2. Full gaps can differ: d3 lambda .6/1.2
  .821690/.733233 vs quotient 2.609067/6.417837; d4
  .634088/.557004 vs 2.482631/6.371306. Residual characters matter.
- Reduced 2x2,2x3,3x3 tori, d=3,4. On 3x3 twist energy at
  lambda .25,.6,1.2 is .131218,2.825234,6.855463 (d3) and
  .071126,2.996336,6.966887 (d4). Finite-volume confinement diagnostic
  only, no thermodynamic transition/exponent. No twist-specific nonflat
  excitation spectra. 3x3 d3 reduction 12^8 to 3^8.
- 1D selfdual neutral Potts chains benchmark: d3 L*gap from
  4.665156 at L4 to 4.552491 at L9; d4 from 3.805861 L4 to
  3.565991 L8. Consistent with known continuous criticality and z=1,
  not extraction of physical velocities. Product of independently
  scaled critical Hamiltonians still critical with unequal velocities.
  No interacting velocity-locking fixed point or UV matching.

All five primary scripts ran exit0 (15.92s incl fetch), two bonus
scripts exit0 (8.49s incl fetch), prior scripts imported and replayed.
The final fixed-point witness was also directly tested on workstation.
No full repository regression suite; exact algebra/standard external
constructions separated from finite numerical tests and unproved physics.
