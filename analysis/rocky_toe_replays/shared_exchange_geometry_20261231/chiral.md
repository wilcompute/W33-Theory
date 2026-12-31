# Neutral multiquartet flavor conversion from one normal exchange vertex

The previous packet found rank-two attractive density responses from Wen syndrome excitations. Density interactions alone conserve every exterior flavor's particle number, an accidental symmetry incompatible with the desired general interacting chiral theory. Here a different consequence of the **same elementary ordinary fermion transfer** is demonstrated: it induces a complete minimal set of gauge-neutral multi-flavor conversion operators through four virtual hops, while preserving the local mirror doublet in the static comparator. These are distinct from gauge-charged Cooper pairs.

## 1. Minimal neutral conversions and a finite CAR path sum

Use the ten-complex-mode spinful atom H_Q with five charges q=(-9,-5,-1,7,8), pure quartic H4+40(Q²+S²), and exact neutral even Kramers doublet P. Its geometry-dependent energy cost when a charged excitation leaves the projected Wen layer is 4K (the four plaquettes touching its site disappear). Attach exterior modes a_j with the same charges and spin. The primitive normal transfer vertex is simply

 V=h sum_j (c_j†a_j+a_j†c_j).

This preserves total gauge charge and spin. The atomic interaction itself preserves charge but can change total occupation number, so exterior effective interactions need not preserve particle number. Consider a static exterior system with zero bare energy and an initial Wen ground. A conversion changing four distinct exterior occupation modes is specified by mode indices j_i and signs s_i, +1 meaning atom creation/exterior annihilation. Choose representatives up to reverse with sum_i s_i q_i=0, sum_i s_i m_i=0 (m_i=+1,-1 for the two spin orientations), and require every nonempty proper subset to have nonzero charge. Thus every intermediate virtual step leaves P, including the second step, and the charged resolvent is nonsingular. There is no path through the neutral low-band doublet at intermediate order, and no second-order process on disjoint mode subsets that can generate this particular minimal four-mode transition.

For each ordered sequence of the four distinct hops, use the actual CAR signs of the full atom/exterior ordering and exact charged atom eigenframes. Relative to the -2g local doublet energy the intermediate resolvents are

 R(Q,M)=[g(H_Q|_(Q,M)+2)+4K]^-1.

The fourth-order matrix on the mirror doublet is the sum

 M=-sum_permutations P O_4 R(Q_3,M_3) O_3 R(Q_2,M_2) O_2 R(Q_1,M_1) O_1 P

where the signed exterior matrix element is included, and O_i=c_j† or c_j. Multiplying by h^4 gives the leading transition coefficient between the two specified exterior Fock configurations. For the normal atom-first Fock ordering, an atom creation/exterior removal at step r (zero-indexed) contributes the Jordan-Wigner sign (-1)^r; an atom removal/exterior creation contributes (-1)^(r+1), in addition to the exterior occupation sign. All 24 chronological orders are included, not a product of independently projected one-particle Green functions. The reverse transition is exactly the Hermitian adjoint by the reversed history and real resolvents. In the supplied static model this is the minimal offdiagonal term of fourth-order degenerate perturbation theory; the usual folded counterterms formed from two lower-order returns cannot carry this minimal net four-mode change, since no proper subset has zero charge. It is not a denominator approximation to a moving gapless bath.

## 2. Full minimal conversion census and symmetry

There are precisely ten spin-resolved oriented patterns up to reverse, two for each of the following five occupation-change classes (overall sign immaterial):

 (1,-2,1,0,0);
 (1,1,0,2,0);
 (1,0,-2,1,0);
 (1,0,0,-1,2);
 (0,1,2,1,0).

Each of the five obeys q dot change=0 and even fermion parity. Two correspond to creation/annihilation of four particles, two conserve particle count while rearranging flavors, and the class with two +8 charges, one -9 charge and removal of +7 creates net two particles while moving four modes. The list's net particle changes are 0,4,0,2,4; all involve four elementary exterior mode changes. Thus the annihilation of -9,-5,+7,+7, for example, is a truly U(1)-neutral quartet, rather than an anomalous charged pair.

All ten amplitudes are nonzero in each of the four tested (g,K) choices (1,.1),(10,1),(10,.1),(100,1). At g=10,K=1 the magnitude ranges from 1.7492546e-14 to 1.8006453e-10, a ratio about 10294. Distinct virtual atomic charge costs and destructive/constructive CAR path interference give a hierarchy from a single normal hopping scale; no independent channel couplings were fitted. Scaling both g,K by ten produces the exact factor 10^-3 in M, as demanded by the three denominators. This is an induced coupling hierarchy in dimensionless microscopic units, not a particle-mass spectrum.

A particularly useful feature is that all twenty real 2x2 forward/reverse matrices at each parameter choice are numerically scalar to roundoff. There is also a symmetry explanation: the combined antiunitary PH has opposite signs on the atom and exterior, preserving real normal hopping. A real four-distinct-mode exterior operator maps to its own adjoint under PH (four signs and the six fermionic reordering transpositions give +1). Its coefficient matrix therefore satisfies Theta M Theta^-1=M† on the Kramers doublet. In a Kramers frame Theta=i sigma_y C, this identity for a 2x2 complex matrix forces M to be scalar: using the antisymmetric real unitary J, J M* J^-1=M† implies equal diagonal entries and vanishing offdiagonals. Hence the minimal induced conversion does not need to excite a Wen logical Pauli at this order; it acts identically on every local mirror doublet and on its topological ground sector. This argument is restricted to the stated PH-invariant comparator and does not imply higher-order interactions or full kinetic hopping preserve the doublet.

The five occupation changes form an integer lattice of rank four with Smith invariant factors (1,1,1,2,0), exactly as found for the original pure quartic atom. This is now derived in the exterior via the microscopic normal exchange path sum rather than inserted as an exterior interaction. The real kernel is one-dimensional, spanned by q. The connected continuous symmetry among flavor rephasings is therefore only the intended charge U(1), versus U(1)^5 for density-only couplings. The torsion factor corresponds to a residual discrete Z2 (total occupation parity is independent of gauge U(1) because charge +8 is even). The integer lattice statement is about flavor occupation transformations; it does not classify every symmetry of the full physical Hamiltonian.

## 3. Coherent neutral matter conversion in the full local exterior Fock space

Assemble all ten scalar coefficients and their adjoints into an exterior 1024-dimensional CAR Hamiltonian using the correct signs for every spectator occupation, yielding 1280 nonzero matrix entries. This is the **minimal conversion-only fourth-order component** of the static effective Hamiltonian, not its complete fourth order or all lower-order diagonal and spin interactions. The matrix commutes with the exact total charge Q and full spin Casimir S², preserves fermion parity, and is Hermitian. In the 46-dimensional total-neutral sector its eigenvalues span approximately -2.54777e-10 to +2.54735e-10 at g10,K1 (factor h^4 suppressed). No charge symmetry is violated.

Initialize exterior vacuum, with all physical charge zero. Unitary evolution under this induced conversion component alone converts vacuum into coherent neutral multiquartet configurations. At scaled time tau=11, with tau=|E_max| h^4 t and E_max the maximum absolute component eigenvalue, the exact probabilities are

 vacuum 0.0000153167;
 four particles 0.9995990653;
 six particles 0.0003856181.

All other particle counts have zero probability at this precision. No external charged pairing source is present: total charge stays zero throughout, and the atomic doublet has returned in the static effective interaction. The four-particle coherence is possible precisely because particle count is not the conserved gauge charge. This is a controlled demonstration of what the isolated conversion operator can do, not a prediction for the actual fully coupled vacuum: second-order density terms, other fourth-order components, kinetic energy, and dynamical gauge interactions alter the spectrum, especially because the derived conversion scales are tiny. In particular it does not establish spontaneous charged condensation, creation of unbalanced matter, or a chiral mass gap. The primitive atom interaction H_Q is supplied and already encodes the allowed neutral conversion; normal exchange transmits it into the exterior rather than deriving H_Q itself.

## 4. Relation to broader TOE and next physical gate

The previous density-mediated calculation had a potential drawback: charged Cooper pair formation can break the desired U(1) or Higgs the gauge sector. Here a different use of the same elementary exchange transports **neutral** quartic interactions across a constrained geometry, and all five flavors participate without extra conserved flavor numbers. This supplies a concrete microscopic route by which a neutral collective interaction might gap unwanted species without charged order, while leaving protected logical information unaffected at the leading minimal transition. The hierarchy and exact selection rules are physically useful but the full coupled interacting Wilson slab still must be tested. In particular four-fermion interactions can be perturbatively irrelevant at a 3+1D Weyl cone; no claim of fixed-coupling symmetric mass generation follows from a local conversion coefficient. A natural next step is to combine diagonal and conversion terms in the local effective theory, then test collective neutral composite propagation and spectral poles in an extended bath, including the possibility that the charge-conversion scale becomes too small to gap any unwanted mode.

Related literature: SMG review https://arxiv.org/abs/2204.14271; multi-fermion SMG proposals https://arxiv.org/abs/2212.14036; interacting mirror constraints https://arxiv.org/abs/2505.20436 and https://arxiv.org/abs/2603.15985. The earlier local pure-quartic atom and Weyl/Wen mirror packets are the repository baseline; this extends the previous density-only operator-valued normal hopping to a new class of exterior charge-neutral multi-flavor operators.

## 5. Replay

OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python chiral.py. Standalone CAR atom and exact prior doublet identities, enumeration of ten minimal spin-resolved charge-neutral patterns, 40 parameter-pattern cases and 1920 forward/reverse chronological paths, reverse-adjoint checks, Smith normal form, scale homogeneity, full exterior operator symmetry tests and 301 coherent time steps. All assertions pass in about 2.24 seconds. No hardware or full chiral interacting gauge theory simulation is implied.
