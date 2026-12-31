# Genuinely chiral five-charge onsite mirror: quartic Kramers obstruction and minimal sextic escape

The previous packet activation_record_dynamics_20261231/chiral.md gave an exact pairing repair for the real geometric charge triplet (-1,0,+1). That is not a genuinely complex chiral charge representation. Here we use the anomaly-free same-chirality multiplet q=(-9,-5,-1,7,8), for which sum q=sum q^3=0, with neither neutral charges nor opposite-charge pairs. Gauge-invariant Weyl bilinear pairing is impossible since all q_i+q_j are nonzero. We construct a finite onsite interacting mirror atom, but **do not** infer a fully interacting 3+1D mirror gap from a single cell.

## 1. Flavor-phase symmetry of the quartic interaction menu

There are two spin components per flavor, ten complex fermions, Fock dimension 1024. A local parity-even monomial changes the flavor occupation vector by integer v in [-2,2]^5. Gauge invariance requires q·v=0. All nonzero occupation changes of total absolute value four, up to overall sign, are

  (1,1,0,2,0), (1,0,0,-1,2), (1,0,-2,1,0),
  (1,-2,1,0,0), (0,1,2,1,0).

There are none with total absolute value two. These five vectors give a rank-four integer matrix with Smith normal form diag(1,1,1,2,0). Thus the subgroup of diagonal U(1)^5 flavor phases preserving all five interactions has one continuous gauge U(1) and a Z2 component group. Fermion parity represents the nontrivial component: it cannot equal a gauge phase since q has both odd and even values. Equivalently the charge-neutral parity-even change lattice has index two in ker_Z q, and the quartic vectors already span it. This excludes an accidental continuous flavor-number symmetry as an unavoidable reason for failure of quartic gapping.

## 2. Exact obstruction to a unique ground state of any pure Majorana-quartic atom

Let C be canonical antiunitary particle-hole conjugation on N complex modes, defined by C c_j C^{-1}=c_j† and C i C^{-1}=-i. In the occupation basis for even N it can be realized as C=K Π_j(c_j−c_j†), where K is complex conjugation (the CAR operators are real in this basis). Every Majorana γ_{2j}=c_j+c_j†, γ_{2j+1}=i(c_j−c_j†) is invariant. Since the factors anticommute and square to −I,

   C² = (−1)^{N(N+1)/2} I = (−1)^{N/2} I      (N even).

For N=10 this is −I. A Hermitian grade-2r Majorana monomial has coefficient proportional to i^r times a real number, and transforms with sign (−1)^r. **Every Hamiltonian consisting only of constants and Hermitian grade-four monomials is C invariant**, including arbitrary real coefficients in a Hermitian Majorana basis. All states then have an orthogonal, equal-energy Kramers partner. The neutral, even, spin-singlet sector is itself C invariant (charge and S_z reverse; S² and parity invariant). It cannot have a unique ground state. The argument generalizes to an odd number of spinful flavors in one onsite cell. It does not constrain a Hamiltonian with grade-two or grade-six components, extra orbitals, intercell entanglement, or normal-ordered quartic terms which may contain lower Majorana grades. The canonical C is not required by the actual chiral U(1) gauge symmetry. It is an accidental symmetry of the pure centered grade-four ansatz.

## 3. Minimal interaction-grade escape, without a bilinear mass

Use spin singlets p_i†=c_i↑† c_i↓†, B_ij†=c_i↑†c_j↓†−c_i↓†c_j↑† and F_ij=Σσ c_iσ†c_jσ. Flavor indices run 0,...,4. Define

  T1=B_01† p_3†, T2=p_4† F_03, T3=B_03† p_2,
  T4=B_02† p_1, T5=B_13† p_2†.

Each T has the listed charge-neutral occupation change, is spin SU(2) invariant, and preserves fermion parity. Every term T_i+T_i† has exactly Majorana grade four, since its four distinct fermionic mode indices preclude contractions. Set

 H4=−Σ_i(T_i+T_i†),
 H6=(n_4−1)(T1+T1†),
 H=H4+H6/2+40(Q²+S²).

The spectator n_4−1 is Majorana grade two and commutes with T1; hence H6 is pure grade six. Total charge Q and spin components are centered grade-two Majorana operators, so Q² and S² only have grade four and constant parts. The model has no grade-two bilinear: all 190 independent traces Tr(H iγ_aγ_b) vanish exactly in the verifier. Gauge, spin and parity commute with every term; canonical C conjugates H4 to itself and H6 to its negative. Thus the smallest nonzero even Majorana grade beyond grade four is sufficient to lift the accidental Kramers degeneracy. This is an interaction-order result within this explicit supplied model, not a claim all sextic interactions suffice.

### Exact ground certificate

The charge-zero sector has 50 occupation basis vectors. Its even spin-singlet space has six independent occupation configurations (the four interior ones each contain a singlet of two singly occupied flavors):

  (0,0,0,0,0), (0,1,2,1,0), (1,1,0,2,0),
  (1,1,2,0,2), (2,1,0,1,2), (2,2,2,2,2).

Neutral odd states have five singly occupied flavors and cannot have spin zero. Using unnormalized singlets, the exact restricted matrix of H is

  [[0,-2,-3,0,0,0],
   [-1,0,1,-1,0,0],
   [-3/2,1,0,0,1,0],
   [0,-1,0,0,1,1/2],
   [0,0,1,1,0,1],
   [0,0,0,1,2,0]].

The Gram of that basis is diag(1,2,2,2,2,1); the matrix is self-adjoint with respect to it. The characteristic polynomial is

  (4λ⁶−52λ⁴−32λ³+153λ²+176λ+32)/4.

All six roots are simple, with rational isolating intervals in the JSON. The two lowest are within (-58/23,-237/94) and (-73/46,-46/29), respectively. Hence the singlet gap is >1010/1081 >0.9, numeric 0.9347399178978195. The ground is negative, E0≈−2.521459251. Every term T_i+T_i† has norm ≤4 by the triangle inequality and CAR, and ||n_4−1||≤1, so ||H4+H6/2||≤22. Outside the neutral singlet sector, Q²+S²≥3/4 (integer charge or nonzero half-integer spin). Thus all outside energies are ≥30−22=8. The exact polynomial proves the full 1024-dimensional ground unique and strictly gapped. With the sextic term deleted the exact singlet polynomial has repeated even multiplicities, as required by Kramers. Product unperturbed atoms are uniquely gapped; this only establishes local symmetric (gauge, spin, parity) mass-generation ingredients. It is not a proof for a physical extended surface.

### Coupling warning from the exact atom response

The ground linear anomalous pairing amplitude vanishes by charge, because no pair of charges has sum zero. Its flavor-resolved normal zero-frequency Lehmann Green function is G_j(0)=r_j^-−r_j^+, with

 r_j^+=<ψ|c_j (H−E0)^{-1}_{Q=q_j} c_j†|ψ>,
 r_j^-=<ψ|c_j† (H−E0)^{-1}_{Q=−q_j} c_j|ψ>.

The five per-spin values are approximately −5.8782e−5, −3.2430e−4, −1.15688e−2, −4.03e−11, −2.03115e−4. Particle-hole breaking need not maintain a zero Green function; at least one response is clearly nonzero. For an extra free neighbor cell coupled by flavor-preserving hopping t Σ_j(c_j†a_j+h.c.), projection onto the interacting ground kills first order. At second order, charge and spin prohibit offdiagonal normal or anomalous terms and the exact effective operator on the neighbor is

  −t² Σ_j [r_j^+ a_j†a_j + r_j^−(1−a_j†a_j)].

These are level shifts, not Weyl bilinear masses. More generally, multiplying H by g and coupling the 10-mode free neighbor with bounded V (||V||≤10|t|), min-max gives 1024 eigenvalues within ||V|| of gE0, separated from higher levels when g gap>2||V||. Thus taking a single mirror site interaction infinitely strong freezes the onsite atom while leaving the neighboring modes, with no justification for claiming the slab mirror has vanished; the effective correction is suppressed as t²/g. In a full Wilson slab the actual location and dispersion must be rechecked rather than using the onsite gap as the physical mirror gap.

## Reproducibility

Run OPENBLAS_NUM_THREADS=1 python chiral.py. Checks exact CAR, charge/spin/parity, particle-hole square, all 190 grade-two traces, exact six-dimensional invariant rational matrix and polynomial isolation, 1024-state sector accounting, and finite Lehmann responses. Primary literature: Poppitz and Shang, https://arxiv.org/abs/0706.1043 (anomaly-free requirement for decoupling); https://arxiv.org/abs/0901.3402 (anomaly matching and gapless mirror failures); Golterman and Shamir, https://doi.org/10.1103/PhysRevLett.132.081903 (warning regarding propagator zeros in attempted gauge theories). These are independent comparators rather than a claim that the onsite atom completes their constructions. The model uses supplied couplings and ignores dynamical gauge fluctuations and intercell mirror dispersion. No nonperturbative 3+1D chiral gauge continuum theorem follows.
