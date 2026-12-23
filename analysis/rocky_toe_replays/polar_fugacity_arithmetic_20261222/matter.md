# Actual mirror-free quintic Yukawa is a Fermat cubic: a real cubic family field and anomaly-safe extension of H27

## Provenance and scope

Read current `analysis/PASS13105_ROUND.md` and `analysis/toe_pass13105_ideas.py`: their corrected singlet-only fit withdraws the 2 exp(-2π/3) coefficient and disfavors the exact two 2π steps with x_u=g; Z12×Z3 supplies a separate conditional U/D selection. We do not reinstate the withdrawn fit. Read `analysis/TOE_20261211_BALANCED_THREE_FAMILY_TIANYAU_YUKAWA_UNLOCK.md`, `analysis/TOE_20261211_BALANCED_TIANYAU_CUBIC_DOWN_RANK_RESET_CURVED_HAAR.md`, `analysis/TOE_20261211_QUINTIC_CUBIC_PHOTON_CODE_NONLINEAR_FCC.md`, and the original exact rational cubic script `analysis/toe_20261211_quintic_exact_rational_cubic_dflat_obstruction.py`. Targeted repo searches for Aronhold, the polynomial coefficient 1188833, totally real cubic fields and Fermat family cubic; no identical certificate located but no exhaustive priority claim.

The earlier balanced split Tian-Yau model has only the mixed cubic; its cohomological wedge evaluation does not magically yield diagonal cubic. The earlier *different* C5 quintic rank-three monad is mirror-free (h1=3,h2=0), and has a smooth rational ternary family tensor, computed by the 409-rank exact residue quotient. Here we use that actual supplied tensor, not a newly tuned cubic. No new ten-dimensional compactification, full vacuum, kinetic normalization or mass fit is claimed.

## 1. Exact arithmetic discovery

Let Y_{ijk} symmetric be the ten primitive integer Yukawa tensor entries in the prior exact-rational script. They are embedded verbatim in the replay. Define the cubic F(x)=sum_{i,j,k}Y_{ijk}x_i x_j x_k, using the multiplicities 1,3,6, and slice matrices A_j=(Y_{jkl}). We found two independent exact identities:

- Tetrahedral contraction of four Y with four alternating tensors
  S'=Σ Y_{abc}Y_{def}Y_{ghi}Y_{jkl} ε_{adg} ε_{bej} ε_{chk} ε_{fil} = 0.
  All 6^4=1296 signed terms summed by BigInt, zero exactly. This is the nonzero degree-four SL3 invariant up to scaling (e.g. test XYZ gives nonzero), the Aronhold invariant. The prior exact smoothness certificate mod 101 implies smoothness over C. Its vanishing means the cubic is projectively equivalent over C to the Fermat cubic (see Ottaviani, [Effective methods for plane quartics ...](https://doi.org/10.1007/s11565-024-00528-2), §3).
- A0 is invertible. Set M=A0^{-1}A1, N=A0^{-1}A2. Their commutator vanishes exactly over Q; the replay proves using adjugates with no rounding.

The primitive characteristic polynomial of M is (overall sign irrelevant)

  P(t)=-1188833 t³ -15802854 t² +49829040 t -28576800.

Discriminant = 244601451614705247694627660800, strictly between 494571988303730² and 494571988303731². It is strictly positive, nonsquare. P has no root modulo 29, leading coefficient nonzero; hence irreducible over Q by the cubic criterion. Thus M has three real distinct eigenvalues, its real eigenbasis simultaneously diagonalizes N. For distinct eigenaxes v,w, A0(v,w)=0 because M is self-adjoint for A0. All A_i(v,w)=0, since A_i=A0 M_i and M_i preserve their eigenlines. Symmetry of the tensor implies all mixed trilinears vanish. Smoothness guarantees no diagonal coefficient vanishes; rescaling gives x³+y³+z³. In fact real equivalence holds since the eigenvectors and cubic root rescalings are real. This proof is independent of the invariant-theory result and does not rely on finite-field point counts. Counts at 21 primes are included, all primes p≡2 mod3 giving #=p+1 (some primes may have bad reduction; these counts are only corroborative).

## 2. Totally real cubic field of the family tensor

M e0=e1 and N e0=e2 follow from full tensor symmetry. The exact commuting slice matrices and the irreducibility of P imply N in Q[M], which is a field K of dimension 3. The map a=(a0,a1,a2) ↦ a0 I+a1 M+a2 N is a linear bijection to K. It transports field multiplication back to the original family coordinates, with unit e0. This algebra is attached to the chosen nonsingular slice, not an invariant independent of all choices of rational basis/unit. The Galois group of the normal closure is S3 by the nonsquare discriminant. Three real embeddings are the three diagonal family evaluations. Numerically (root, embedding N) pairs:

- (-16.00534517176819, -23.128998685215127)
- (0.7751839819103763, 5.925835852130379)
- (1.9374161196923616, 0.9856150842779966)

Thus W, with rows (1,M_i,N_i), is invertible. There is an exact trace functional ℓ on K given by ℓ(a)=Y(e0,e0,a). Since the matrices representing multiplication preserve A0 and commute, moving the multiplication operator across the bilinear form gives Y(a,b,c)=ℓ(abc). Nondegeneracy of the field trace identifies ℓ(a)=Tr_{K/Q}(s a) for unique s∈K. Consequently the cubic splits into ∑ s_i(Wx)_i³. After dividing tensor by its last entry, numerical s_i = (-0.00008229171349754837,-0.0000833082080187565,-0.0008869966040132241). This reconstructs all 27 entries to 4.3e-15 absolute residual. The absolute trace-amplitude ratio is 10.7786867755. The arithmetic field structure supplies a real three-channel decomposition, not a prediction of physical masses or a new global family gauge group.

## 3. Physical metric gate and symmetry selection

For ordinary Euclidean metric in the original monomial basis, normalized diagonal axes have absolute mutual overlaps 0.82624095698, 0.70374027153, 0.35117412138. Therefore the transformation is certainly not unitary in that comparator. The genuine compactification's HYM/Kähler matter metric must be computed. Two constructive positive comparison metrics:

1. G_trace = W^† W, i.e. the positive trace form on the three real embeddings extended Hermitianly. It orthogonalizes but leaves unequal amplitudes s_i.
2. G_sym = W^† diag(|s_i|^(2/3)) W. This makes the physically normalized tensor exactly ±sum z_i³ with equal coefficients (up to scale fixed by tensor normalization), and is the unique positive metric up to scalar invariant under the full linear cubic-preserving phase+cyclic symmetry. Indeed independent phase rotations make the metric diagonal in cubic-normalized coordinates, and cyclic permutations equalize its diagonal entries.

The candidate numerical G_sym (scaled by the preceding normalization) is [[.0130310912,-.0109166516,-.0233560763],[-.0109166516,.5204547573,.7267579789],[-.0233560763,.7267579789,1.0880366902]]. This is a falsifiable metric target, not a derived Ricci-flat/HYM metric. The canonical trace metric is rational and positive, but does *not* establish equal slopes; the prior near-tuned signed-loop 1/8 potential requires more. Even exact group symmetry allows independent quartic channels ∑|φ_i|⁴ and ∑_{i<j}|φ_i|²|φ_j|² and independent soft scale, so it cannot alone fix κ or the threshold. Previous measured large sensitivity of the three-level stationary point remains a serious issue.

The full linear stabilizer of the Fermat cubic over C is the monomial group (Z3)^3⋊S3 order 162: Hessian determinant proportional xyz, so any automorphism permutes its three lines and must be monomial; preserving cubic forces each multiplier a cube root of unity. Determinant-one subgroup has order 27: product of three cube roots equal 1 and even permutations only. This is the H27 family action. Its phase invariants among degree-three monomials include x0x1x2 as well as individual cubes; cyclic permutation leaves two independent invariant cubic coefficients. The order-81 subgroup (Z3)^3⋊C3 includes H27, enforces diagonal-only cubic and equal coefficients. It is the minimal such monomial extension containing the given H27: groups of index 2 cannot add nontrivial determinant phase of order3, and odd permutations alone do not rule out the all-distinct monomial. Exact monomial enumeration included.

This cannot come from the continuous SU3 family centralizer of E6 in E8 alone, since its determinant is one even after multiplying by E6-center scalars. Extra effective family symmetry has to arise through compactification or new dynamics; this cubic is an actual algebraic point at which it is available holomorphically.

## 4. Full global anomaly consistency (including the faithful center quotient)

An effective family group candidate can be made rigorous without relying only on individual cyclic anomaly tests. Let z generate the center of simply connected E6 and act on 27 by ω. Let L=(Z3)^3⋊C3 (or full S3). Form the faithful group

  G=(E6×L)/⟨(z,(-1,-1,-1))⟩.

The 81-dimensional Weyl representation R=27⊗C³ is faithful modulo precisely this central kernel. H⊂G fixing coordinate 0 has index 3. Its first-family representation is the pullback of the E6 27 by the genuine homomorphism φ:H→E6, [g,a,p]↦g z^{a0}, because p fixes 0 and changing representative by kernel cancels a0 shift. The 81-dimensional representation is exactly Ind_H^G(27∘φ), since the three cosets are the three family labels.

For any closed spin five-manifold with principal G bundle, the associated G/H cover is a possibly disconnected 3-sheet spin manifold carrying an H reduction. Sections of the R-twisted spinor bundle downstairs are unitarily identical to sections of the 27∘φ twisted spinor bundle upstairs: this is the standard induced-vector-bundle pushdown on finite covers, and the local Dirac operator is intertwined using the pulled-back metric and connection. Hence spectra including zero modes and reduced η agree exactly; the exponentiated anomaly equals that of an ordinary E6 27 on the cover. This anomaly is trivial: local E6 cubic gauge trace vanishes, and Ω_5^Spin(BE6)=0 (García-Etxebarria & Montero, [Dai-Freed anomalies in particle physics](https://doi.org/10.1007/JHEP08(2019)003), §3.7 Eq.3.72). Thus no additional discrete mixed or global anomaly of this representation on ordinary spin G backgrounds, including nontrivial quotient bundles. This proof is exact and extends to S3 permutations by same point stabilizer. The replay checks the algebraic center-kernel conditions and subgroup counts; the covering proof is mathematical, not numerical bordism enumeration. If extra fermions including Higgsinos, spectators or gauginos with new family charges are added, they require separate anomaly accounting. No claim on non-spin manifolds or symmetry realization in actual monad.

## 5. Limitations and next gate

The concrete monad already evades the holomorphic mixed-cubic obstruction chemically faced by split Tian-Yau; the field and exact diagonalization are new consequences of the previously computed rational tensor. The prior quintic monad remains mirror-free but all SM-preserving charged singlets have positive U(1)_psi. No nonzero D-flat VEV at zero FI from those singlets alone, and neither diagonalization nor anomalous-free family extension repairs that. The HYM comparison metric, exact symmetry action on the full light spectrum and massive tower, phase/soft dynamics and the actual low-energy vacuum remain essential gates. Parallel Pass13105 singlet fits are separate hypotheses, not verified by this family-field discovery.

Replay: Node JavaScript `matter.js`; executed exact BigInt and V8 numerical checks. No full historical audit/CI, no changes to existing scripts, no push by worker.