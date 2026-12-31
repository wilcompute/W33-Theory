# Uniform collective mirror chain: exact physical reduction, projective LSM obstruction and microscopic second-order anisotropy

The previous two-cell pure-quartic mirror construction paired two local Kramers doublets into a unique Bell singlet, preserving canonical particle-hole (PH), spin and charge. A product of such dimers gives uniform gap but an explicitly enlarged cell. This pass removes the dimerization and couples identical mirror cells uniformly along a one-dimensional line. We establish an exact fixed-coupling **one-dimensional translation/PH obstruction** using the physical singlet reduction and the established projective Lieb–Schultz–Mattis theorem. We also derive the finite-size projected spectrum and exact second-order anisotropy, and directly solve the full coupled local singlet model through six cells. We do not claim a three-dimensional Wilson-surface chiral gap.

## 1. Uniform microscopic model and exact ground-sector reduction

As in the previous mirror dimer packet, each cell has 10 complex fermion modes in the five spinful charges q=(-9,-5,-1,7,8), and onsite pure-quartic Hamiltonian

 H_Q=H4+40(Q²+S²),

without the sextic term. H4 is the five supplied charge-neutral spin-singlet CAR quartic exchanges. Its exact neutral even singlet space has dimension six; onsite eigenvalues −2,1−√3,1+√3 each twice. All states outside neutral singlets have energy ≥10 by ||H4||≤20 and Q²+S²≥3/4 (there is no neutral odd spin-singlet state).

Let X=n_0−1, Y=n_1−1−(n_0−1)/2 be the same centered occupation bilinears as before. Use the uniform ring Hamiltonian

 H_ring=Σ_i H_Q(i)+JΣ_i[X_i X_{i+1}+4Y_iY_{i+1}], J>0.

Every interaction commutes with each site's Q, spin Casimir, and parity separately, and has norm at most 10J. We can therefore **exactly reduce the full physical ground problem** to tensor products of six-dimensional neutral-singlet spaces, not just project approximately onto doublets. Suppose a conserved sector specifies an outsider site i. Remove its two incident bonds and let E_rest be the lowest remaining Hamiltonian eigenvalue in the specified rest sector. The outsider-sector energy is at least E_rest+10−20J. A trial state using the same rest ground but the neutral-singlet atom ground at i has energy at most E_rest−2+20J. Hence the outsider sector lies at least

  12−40J

above the actual full ground energy. For J<.3 this gap is strictly positive, independent of the ring length. Repeating for any outsider site proves the exact six-dimensional reduction for all ground states. For N=2 with two repeated directed periodic bonds the same bound with both counted holds. This is stronger than the previous 1024^N model restricted by numerical truncation. The result is for the density interaction; ordinary intercell fermion hopping would invalidate the local Q/S² decomposition.

## 2. Odd-ring exact Kramers and full one-dimensional LSM obstruction

Canonical antiunitary PH maps each local c_j to c_j†, preserves H_Q and reverses X,Y. All intercell density products are invariant. Its square is −I on each 10-complex-mode cell. On the full uniform chain of N cells its square is (−1)^N (total 10N complex modes, even; sign (−1)^(10N/2)). Thus on every odd ring, **all energy levels are exactly Kramers-degenerate**, at any J, not just first order.

More importantly, inside the exact neutral even singlet space of one cell, PH restricts to an antiunitary with square −I. The local observable algebra is a six-dimensional bosonic spin-site algebra because local parity is fixed even and all retained operators are even. The physical uniform chain for J<.3 is therefore an ordinary finite-range one-dimensional spin system with one identical onsite projective antiunitary Z2 symmetry representation per translation cell. The nontrivial factor-system class is exactly its Kramers sign. The generalized one-dimensional projective-representation LSM theorem of Ogata, Tachikawa and Tasaki, https://arxiv.org/abs/2004.06458 (related discrete time-reversal theorem https://arxiv.org/abs/1808.08740), forbids a translation-invariant symmetric pure split ground state in this class; in particular a unique fully symmetric gapped infinite-chain ground is forbidden. This is an **application of an established theorem** to the exact microscopic local reduction, not a new proof of LSM. It applies at every fixed J in the indicated range, without requiring projected effective U(1) symmetry. A uniform chain may remain gapless or acquire degeneracy/symmetry breaking. The dimer tiling evades the obstruction by an enlarged cell with two Kramers signs. No analogous claim is made here for unrestricted three-dimensional tangential surfaces, charge-hopping models, or Wilson matter coupling.

## 3. Exact projected XX spectrum and finite-N control

The previous calculation gave doublet-projected X=√2/3 τ^x, Y=√2/6 τ^z, with τ anticommuting Pauli axes. The first-order projected Hamiltonian above onsite ground energy −2N is

 J H_1=(2J/9) Σ_i(τ_i^x τ_{i+1}^x+τ_i^z τ_{i+1}^z).

After rotation of spin axes this is the uniform XX chain. Write J'=2J/9. Jordan-Wigner gives single-fermion levels 4J' cos k, antiperiodic in even fermion number sector and periodic in odd. For even N≥4, half filling uses its appropriate parity twist and has ground energy −4J' csc(π/N). The lowest state in the opposite parity sector is −4J' cot(π/N), by the finite sum of negative cosines (zero-energy orbitals may be occupied as required). Within the ground parity sector, particle-hole or number-changing excitations cost more. Hence exact projected full gap is

 Δ_XX(N)=4J' tan(π/(2N)) = (8J/9) tan(π/(2N)) ∼ 4πJ/(9N).

This is a projected gapless limit, not yet an exact formula for the full interacting chain at fixed J.

At finite N the onsite doublet-product band is separated by d0=3−√3. The perturbation norm ν≤10NJ, so for 2ν<d0 the negative Schur correction to sorted low projected eigenvalues has norm ≤ν²/(d0−2ν). Thus for fixed small J with N not too large, or along joint JN³→0, the first-order low spectral gap comparison is controlled (the projected gap is order J/N, error order J²N²). This finite-volume norm bound alone cannot prove a fixed-J gapless spectrum. The LSM obstruction above does not need this expansion.

## 4. Exact second order breaks the accidental projected U(1)

We derived the local connected second-order effective terms

 H_eff = J H_1 − J² Σ_i [71 I/243 + (19/243) τ_i^y τ_{i+1}^y]
                  − J² Σ_i [(4/27) τ_i^x τ_{i+2}^x + (4/81) τ_i^z τ_{i+2}^z] + O(J³)

above −2N, for ordinary rings N≥4 (sum with multiplicities). Here τ^y=i τ^x τ^z. The expansion is perturbative at fixed finite N. The first part of H_2 comes from two applications on the same bond; the next-neighbor anisotropy comes from both orders of two adjacent bonds. Disjoint bonds do not contribute at second order: if a first bond excites any onsite level outside the doublet, a disjoint second bond cannot return it to the product ground space. At adjacent bonds the only possible intermediate excitation is the shared site. PH symmetry forbids odd-Pauli terms, consistent with the result.

This is an exact rational coefficient certificate, not rounding a projected numerical matrix. Let A0 be the rational Gram-self-adjoint neutral singlet 6x6 matrix, E_α=−2,1±√3, and P_α its spectral projectors from the degree-two polynomial Lagrange formula. In the doublet basis U, define

 F(D)=(Uᵀ G U)^−1 Uᵀ G D U,
 F_(a,u,v)=F(D_u P_a D_v),     (D_0,D_1)=(X,Y), c=(1,4).

For a same-bond contribution sum −Σ c_u c_v F_(a,u,v)⊗F_(b,u,v)/(d_a+d_b) over (a,b)≠(0,0), d_a=E_a+2. For adjacent bonds sum −Σ_{a>0,u,v} c_uc_v F(D_u)⊗[F_(a,u,v)+F_(a,v,u)]⊗F(D_v)/d_a. Exact symbolic simplification gives the asserted coefficients. Independent floating-matrix spectral projection checks reproduce them.

The second-order τ^yτ^y term is U(1)-invariant about τ^y, but unequal next-neighbor x,z couplings explicitly break the accidental first-order U(1). Hence one cannot simply extrapolate the XX free-fermion physics to finite J by assuming an exact emergent conserved spin. The exact discrete PH/translation obstruction persists despite this anisotropy. The second-order interaction could change the infrared phase (e.g. lead to spontaneous dimerization); this pass does not classify it.

## 5. Actual finite uniform-chain controls

The exact singlet reduction permits direct physical-sector diagonalization of 6^N states, instead of 1024^N or simply 2^N projected doublets. The verifier diagonalizes the local singlet Hamiltonian, then applies the actual X,Y couplings as full six-state tensor operators. Block LOBPCG starts from full projected low states with onsite-energy preconditioner. For N=3,4,5,6 and J=.002,.01,.05, all 12 finite spectra obey the prescribed residual bounds, odd rings exhibit exact predicted degeneracy, and even rings show the microscopic corrections. At J=.05, N4 measured low gap .01746021 vs projected .01840949; N6 gap .01100330 vs projected .01190885. Maximum Ritz residual among all four retained states ≤1.37e−6; gaps are much larger for even rings. These numerical controls do not prove a finite-J thermodynamic gap scaling or ground uniqueness beyond the explicitly exact symmetry statements. All outsider sectors are separated by the exact bound above (e.g. ≥10 at .05). The script also checks the projected gap independently by spin diagonalization on N4,6,8 and explicit Jordan-Wigner sums through N128.

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python chiral.py. Literature: Ogata/Tachikawa/Tasaki https://arxiv.org/abs/2004.06458, Ogata/Tasaki https://arxiv.org/abs/1808.08740, Tasaki https://arxiv.org/abs/2202.06243 for projective antiunitary LSM; Fidkowski/Kitaev https://doi.org/10.1103/PhysRevB.81.134509 for interacting Majorana reductions. The new project-specific results are the exact physical singlet reduction, identification of the nontrivial projective symmetry at each uniform mirror cell, rational second-order corrections and actual finite-chain spectra. They further constrain the collective route: explicit dimerization is a constructive gap, but uniform single-cell PH symmetry cannot have a unique gapped 1D ground at weak finite J. No statement is made here about the unconstrained 3D full Wilson surface, photon, or a completed TOE.
