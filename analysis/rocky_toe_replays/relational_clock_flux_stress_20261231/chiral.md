# Actual coherent logical–fermion dynamics: Wen syndrome-mediated attractive interactions

The preceding full-gapless-Wilson pressure theorem showed that strong topological mirror freezing still leaves eight charged Weyl species in a controlled joint limit, but local CAR virtual hopping also generates a nonzero Kramers-doublet density operator. Here we retain its **actual syndrome excitations** and let charged fermions hop coherently while interacting with them. The new mechanism is a geometry-constrained attractive interaction, with exact finite many-body tests and a fourth-order cross-syndrome law. The resulting pairing tendency is not yet a symmetry-preserving chiral mass.

## 1. Actual microscopic axes and rank-two induced interaction

The ten-mode pure-quartic five-charge atom has neutral even singlet doublet P. Use the physical Wen Pauli axes A=(3/sqrt2)PXP and B=(6/sqrt2)PYP previously constructed from its densities. These anticommute and square to P. The preceding local normal hopping comparator yielded the second-order traceless Hermitian logical density coupling T_f=B_f-A_f, with A_f and B_f the charged-addition and removal resolvent matrices (notation separate from Wen Pauli axes), denominators g e +4K. It is spin-independent on the singlet atom and can be written

 T_f = a_f A + b_f B.

Here the coefficients are obtained in the **actual physical Wen axes**, not an arbitrary numerical doublet basis. All five spinful anomalously neutral multiplet charges q=(-9,-5,-1,7,8) are included; at g=10,K=1 the coefficient rows are approximately
 (-9): (1.44143e-5,0);
 (-5): (2.28748e-5,2.28748e-5);
 (-1): (-3.34678e-4,1.00428e-3);
 (+7): (2.36839e-5,0);
 (+8): (9.09907e-6,9.09907e-6).

Define n_f as the exterior onsite spinful occupation and d_f=n_f-1. Unequal charges prevent cross-flavor static second-order single-hopping return processes in the neutral doublet; spin-singlet symmetry prevents spin offdiagonal components. The supplied effective coupling is V_x=lambda sum_f T_f(x)d_f(x), with lambda=normal hopping amplitude squared in the isolated static comparator. Extending this vertex to mobile bath modes is a model choice: dynamical bath propagation also changes its microscopic denominator. In the following we solve the retained logical-syndrome Hamiltonian exactly, not claim it is the exact finite-g full Wilson slab. The larger lambda controls are explicitly extrapolations of this effective model, not controlled original microscopic hopping amplitudes.

On a Wen ground, single A and B each create two plaquette violations, of total energy E=4K. Different one-site nonidentity Pauli operators have distinct nonzero syndromes (also distinct between sites), so in the static limit the second-order elimination of the gapped logical excitations gives

 H_ind^(2) = -lambda²/(4K) sum_x [(sum_f a_f d_xf)^2+(sum_f b_f d_xf)^2].

Each term is manifestly negative semidefinite. The 5×5 density coefficient Gram is G_ff'=(a_f a_f'+b_f b_f')/(4K), rank exactly two numerically from the full atomic matrices. Its two positive eigenvalues at g10,K1 are 2.80228552554e-7 and 4.15353209308e-10. The attractive eigenvectors are not simply electromagnetic total charge. Offdiagonal flavor coefficients need not all be attractive in the original coordinates, and only the whole quadratic matrix has the stated sign. This is an additional microscopic constraint on the candidate interaction.

For one spinful flavor q=-1, write alpha=(a²+b²)/(4K)=2.80148706118e-7. The leading potential becomes -lambda² alpha(n-1)^2, equivalent up to constant and chemical potential to attractive Hubbard onsite interaction U=-2lambda² alpha. No symmetry-violating pairing term is inserted. A pair binding tendency thus emerges from virtual physical toric syndromes even though the scalar zero-frequency normal Green correction vanishes. In the presence of mobile fermions this is an adiabatic leading-order effective attraction when their energies are much smaller than 4K, not a general derivation of Hubbard dynamics at arbitrary bath bandwidth.

## 2. Exact 16-state spin orbit embedded in the toric ground

On a 6×6 periodic Wen torus choose any ground |Omega> and two specified sites x,y. Generate all 16 states

 |u_x,v_x,u_y,v_y> = A_x^u_x B_x^v_x A_y^u_y B_y^v_y |Omega>, u,v in F2.

Their syndromes are distinct because any nonidentity Pauli on support at most two sites is detectable. Hence they are exactly orthonormal for *every* normalized ground state. Each A toggles its u bit and each B toggles its v bit with sign (-1)^u. The unperturbed energy of each state above ground is 2K times its actual syndrome Hamming weight. This yields an exact invariant orbit under the two-site field and Wen Hamiltonian. There are no approximate bosonic syndrome substitutions or independently supplied excitation energies. The model's full Hilbert space includes every ground-sector orbit; all have identical local matrices, and ground states chosen orthogonal give orthogonal orbits. Our calculation only controls these local orbits, not all other syndrome sectors of the full lattice or uniform stability against an extended gapless bath.

Couple to four exterior CAR modes (two spins at each site), with true spin-preserving hopping -t sum_s(c_xs†c_ys+h.c.) and the above density-field interaction lambda T_f(x)(n_x-1), similarly at y. This is a 256-dimensional exact coherent interacting model. It preserves total U(1) charge and spin; no external pairing source is included. The four-mode CAR signs are implemented directly in the occupation basis. Diagonalize all five total-particle sectors and record the charge-conjugation check, neutral spin excitation gap, single and pair charge gaps, pair binding E_2+E_0-2E_1, bond pair coherence, bond single-fermion coherence, local charge variance and overlap with the original zero-syndrome spin sector. A hopping edge between the two baths is supplied in each comparator, including the distant control; it is not claimed to be a native Wilson edge at those separations.

For nearest axial cells, lambda=100 and t=alpha lambda²=.00280148706118, the exact results are
  E_2+E_0-2E_1 = -.00346161398581,
  spin gap = .00905997465081,
  single-charge addition cost = .00346091510128,
  pair-charge addition cost = .00346021621674,
  pair coherence = .721610283681,
  local charge variance = .723628874829,
  zero-syndrome probability = .998990161853.
The five sector energies agree with the leading attractive Hubbard comparator to maximum relative discrepancy .0020803 in units of alpha lambda². At lambda=500,t=.0700371765294, binding -.0857320356797, pair coherence .6781591, zero-syndrome probability .9768410, Hubbard discrepancy .049824. This exceeds the strict small-field regime of the original CAR static vertex but solves the defined effective model exactly. Across 36 parameter cases the two-cell results exhibit the crossover from weak dressing to appreciable virtual syndrome occupation. Spin-gap and charge-pair behavior are finite-cluster results; the atomic exterior dimer has no Weyl dispersion or thermodynamic order parameter. In particular, finite pair binding does not establish superconductivity or a fully gapped chiral mirror.

## 3. A new fourth-order spatial response from overlapping syndrome pairs

Distinct sites have no second-order cross contribution because one-site Pauli syndromes are distinct. They can nevertheless share plaquettes. Let O_i,O_j be one field Pauli at distinct sites. Their operators commute. Their individual excitation energies are E=4K, and the joint excitation energy E_ij=2K |s_i xor s_j|>0. The four connected fourth-order exchange histories with two occurrences of each Pauli give -4/(E² E_ij) times the squared field strengths, and the two normalization contributions give +2/E³. Therefore

 delta E_cross^(4) = sum_(i at x,j at y) (2/E³ - 4/(E² E_ij)) h_i² h_j².

When the syndrome sets are disjoint E_ij=2E and this cancels exactly. If they overlap, E_ij<E+E and the term is strictly negative. Since the coefficient multiplies d_x²d_y², the sign denotes attraction between local **polarization magnitudes**, not necessarily between signed electric charges. This is a geometrically resolved cross-site interaction even though the second-order static term is onsite. The derivation uses commuting distinct-site field operators and nondegenerate ground within the invariant orbit. It does not apply to two noncommuting Pauli axes on the same site.

At lambda=100 and q=-1, the exact static nonadditive energy between two polarized nearest axial cells is -7.02989458e-7, versus fourth-order coefficient -7.06069952e-7; for diagonal cells it is -3.16545419e-6 versus -3.17888823e-6. The greater diagonal effect follows from the actual Wen checkerboard syndrome overlap and the microscopic unequal axis couplings. At disjoint distance (3,3) the response is zero to numerical precision, matching the exact factorization of the syndrome energy and operator orbit. This static discrepancy approaches zero in the expected perturbative regime; weak-scale tests independently verify the formula. The response constitutes a definite additional constraint on how a local topological sector could mediate longer-range matter interactions.

## 4. What this says about the chiral target

The previous CAR-derived nontrivial operator coupling is not merely a harmless traceless perturbation: retaining actual topological excitations yields an attractive interaction whose flavor rank and spatial overlap dependence are calculable. The exact finite dynamics preserves global U(1) and demonstrates mobile paired charge correlations. However, a thermodynamic condensate of a charged pair would break the charge symmetry (or Higgs the dynamical gauge field); it would not alone establish anomaly-safe symmetric mass generation. A finite nonzero spin gap is not evidence that unwanted Weyl nodes are removed. Pairing susceptibility, charge-neutral composite formation, topological stability, and relocation all have to be separately tested. A possible further direction is neutral composite channels built from genuinely unlike charges and higher-order virtual processes; the rank-two quadratic interaction alone does not supply such a composite mass.

Primary references on related attractive interactions and topology-mediated mechanisms: https://doi.org/10.1103/PhysRevB.50.635; https://doi.org/10.1103/PhysRevB.48.7598; topological bootstrap through Kondo coupling https://pmc.ncbi.nlm.nih.gov/articles/PMC5630238/; interacting SMG constraints https://arxiv.org/abs/2505.20436. The prior repository's physical Wen and five-charge Wilson packages motivated the model. New here: actual physical axis coefficients and rank-two attraction, exact syndrome orbit with mobile CAR bath, and geometry-dependent fourth-order cross interaction. This does not reproduce the earlier scalar self-energy or gapped spectator dimer.

## 5. Replay

OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python chiral.py. Standalone physical CAR atom, exact axis verification, rank-two Gram, 12 static and 36 dynamical cases in the full two-active-site 256-state orbit, all asserted charge-sector symmetries, nonzero syndrome checks and weak-scale fourth-order agreement. No external package beyond numpy/scipy/sympy. All assertions passed.
