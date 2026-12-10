# TOE-first agenda (2026-12-09, Pass 12811)

This note starts from what a theory of everything (TOE) must deliver, not from W33. W33 then appears only where it fits a TOE-level structure that is already established.

## Requirements ledger

| Requirement | Status in this programme | TOE-first reading |
|---|---|---|
| Gauge couplings | α = 1/(2πS) for finite links; 40/27/26 conjecture | **Couplings are inverse current-algebra levels** (spin-S link = top integrable rep of SU(2)_{2S}; α⁻¹ = πk). This is the same rule as the heterotic string's k_a α_a = α_str. |
| Hypercharge normalisation | S = 40, q0 = 1/2 | Only S·q0² = 10 is measured, so α_Y⁻¹ = 20π. This is equivalent to **k_Y ≈ 4/3** at α₂ = α₃ (computed 1.338; Cho–Hagiwara hep-ph/9709279 found 1.33–1.35). It is a known number, not a W33-specific prediction. |
| Unification scale | μ* ≈ 10^16 GeV | At k₂ = k₃ = 1 the Kaplunovsky scale lies 0.98 dex above the α₂ = α₃ point. String thresholds must close that gap. Integer self-consistency without thresholds needs (k₂, k₃) ≈ (21, 22), which is unnatural. |
| Three generations | S3 family symmetry from W33 lines | Orbifold: W33 seen from p is PG(3,3) = AG(3,3) ∪ PG(2,3). This matches the 27 fixed points of T⁶/Z3 plus their 13 directions. Lines missing p are affine fixed-point triples. With two Wilson lines a triple carries three families (Kim hep-ph/0305002). AGL(1,3) = S3. N_gen = 3 = the order of the twist. |
| Yukawa structure | Koide circulant, quark phases | The space-group selection rule "f1 + f2 + f3 = 0" is the same as collinearity in AG(n,3) (verified on all 2925 triples). Translations along a line give circulants. Untwisted E8-bracket Yukawas (ε_ijk) are antisymmetric, give the eigenvalue pattern (0, ±v) and are excluded (Kim hep-ph/0308160). So families must come from the twisted sector. |
| Chirality | not addressed | It must come from topology: the CY/orbifold index, or a lattice QCA index (parallel note: Jones–Lim Fibonacci index). E8's (27,3) + (27̄,3̄) is vectorlike on its own. |
| Gravity | tensor-block scale ~2e17 GeV | The heterotic M_s ≈ 2.8e17 GeV (g ≈ 0.52) is the same ballpark: independent agreement on the scale where gravity joins. |
| Λ, hierarchy | hilltop DE fit; no hierarchy mechanism | Open. |

## What the parallel commits changed

- **Hypercharge audit** (96c5046f1, 6af276d25):
  - Y + t/3 is anomalous if gauged on its own.
  - A period-2 hypercharge circle mixes in α₃.
  - The paper now states only S·q0² = 10, with two equivalent carriers: S = 40 with q0 = 1/2, or S = 10 with q0 = 1 (the e^c hop).
- **E8 gluing** (c4867ce62): 248 = 78 + 8 + (27,3) + (27̄,3̄). The SU(3) commutant acts as a family group, which supports the orbifold/CY reading in which three families sit in a triplet structure.
- **Fibonacci/ADE QCA**: the index (chirality as transport) is the right language for the chirality requirement.

## Null result

The species bound Λ_sp = M_Pl/√N with N = link Hilbert dimensions (81, 7714, 1.7e9) does not reproduce μ*: it would need N ≈ 10^5.

## Scripts

- `analysis/explore_pass12811_kacmoody.py` → `data/explore_pass12811_kacmoody.json`
- `analysis/explore_pass12811_orbifold.py` → `data/explore_pass12811_orbifold.json`
- `tests/test_toe_pass12811.py`

## Next TOE-first attacks

1. Build an explicit heterotic Z3 orbifold with two Wilson lines and a non-standard hypercharge embedding with k_Y = 4/3. Check its massless spectrum (lattice search over E8×E8 shift vectors).
2. String threshold Δ needed for the 0.98 dex gap: compute it from the Dixon–Kaplunovsky–Louis formula for the Z3 orbifold moduli.
3. Δ(54) flavour: fit charged-lepton and quark masses using fixed-point instanton suppression e^{−cA}. Test whether the Koide phase 2/9 arises from triangle areas.

## Pass 12812 lattice checkpoint

Pass 12812 starts attack 1 by constructing the 240 E8 roots exactly and
enumerating order-three shifts.  Shift
`(0,0,0,0,0,1,1,2)/3` leaves 78 roots split into components of 72 and 6,
giving an exact E6×A2 root commutant.  There are 1,120 such shifts.
The Wilson pair search already yields explicit phase constraints leaving
24 residual roots, but these candidates remain phase-only certificates:
massless spectra, hypercharge, chirality and kY are still open.

## Pass 12813 exhaustive pair checkpoint

Pass 12813 enumerates all 896,260 unique rank-two Z3 subspaces of the
F3^8 Wilson vector space for the same E6×A2 base shift.  Individual
Wilson vectors give residual histograms from 10 to 78 roots, while
rank-two subspaces give residual histograms from 0 to 42 roots.  Exactly
20,160 pairs fix no residual roots and 725 leave 24 roots.  These counts
remain root-phase evidence only; massless spectra and chiral indices are
not inferred.

## Correction absorbed (Pass 12812-Q43, after parallel commit 5fa0024c8)

The E6 trinification graph is **Q(4,3)**, the point–line dual of W(3,3). Both are SRG(40,12,2,4), but their non-collinear triples have different common-neighbour counts: 0/2 for Q(4,3), 1/4 for W(3,3). Trinifications are therefore W(3,3) *lines*. Verified directly on E6 roots (`explore_pass12812_q43.py`):

- The 27 trinifications opposite the vacuum p form AG(3,3) in su(2)³ coordinates.
- The 36 lines missing p are the **full parallel classes** of the 4 directions (1,±1,±1). These are the null points of the conic x²+y²+z² = 0, and each line through p is one of these directions.
- The colour plane is p^⊥/p ≅ PG(2,3), the plane at infinity of AG(3,3). Its incidence spectrum is unchanged (±4, ±√3).

This version fits the orbifold reading *better* than W(3,3) did, where only 3 of the 9 lines per direction occur. A two-Wilson-line configuration (kernel direction d) partitions the 27 fixed points into 9 triples, and these are exactly the lines meeting a line through the vacuum. The paper has been corrected accordingly.

Spin-1/2 GFMC at L = 14 is still photon-like: g² = 4.5 ± 0.4 at the smallest q, about 3.6 at intermediate q; the law gives 4.0.

## Pass 12813 (string realisation: all four attacks)

1. **Explicit three-generation Z3 model** (`explore_pass12813_z3orbifold.py`, `explore_pass12813_three_gen.py`). An exact massless-spectrum engine for E8×E8 on T⁶/Z3 with Wilson lines.
   - Check against the standard embedding: E6×SU(3)×E8 with 36 net generations.
   - One Wilson line breaking E6 → SU(3)³: 12 net generations.
   - Two Wilson lines: a modular-invariant model with SU(3)_C×SU(3)_L×SU(3)_R and **exactly 3 net 27s**. They sit one per fixed point (0,0,0), (0,0,1), (0,0,2): an affine line along the direction no Wilson line distinguishes, with nothing from the untwisted sector.
2. **k_Y = 4/3 no-go in Z3** (`explore_pass12813_kY_nogo.py`).
   - Any state forces k_Y ≥ 2y²/|w|². For e^c this gives k_Y ≥ 1 (untwisted), 3/2 (twisted) or 3 (twisted with oscillator).
   - So k_Y = 4/3 requires untwisted e^c. Untwisted couplings are ε^{ijk}, which gives lepton masses (0, m, m), so this is excluded at the renormalisable level.
3. **Z_N table** (`explore_pass12813_zn_table.py`).
   - Only Z3 and Z7 admit no e^c sector at k_Y = 4/3, and they are exactly the orbifolds without N=2 sectors.
   - Apart from Z6-I, every admitting sector is an N=2 sector, which also carries the moduli thresholds. Z6-II (the Mini-Landscape orbifold) is the target.
4. **Light-state thresholds** (`explore_pass12813_thresholds.py`; one loop). Z3 has no moduli thresholds. Two vector-like (3,2)_{1/6} plus three (3,1)_{-1/3} (the 27's D quarks) at 10^14.8 GeV move α₂ = α₃ onto the Kaplunovsky scale with required k_Y = 1.325.
5. **Instanton flavour** (`explore_pass12813_instanton_koide.py`). The Koide circulant comes out at T = 0.262 + 1.330i, so the phase 2/9 is a Kähler-modulus value. The quark B-field ratios are 1 : 0.54 : 0.42, not a halving.

Caveat: orbifold spectra are N=1 supersymmetric. Using the non-SUSY running assumes SUSY is broken near M_s.

## Pass 12814

- **Couplings of the explicit 3-generation model** (`explore_pass12814_couplings.py`).
  - All four E6 components of 27³ survive the space-group rule and 16D charge conservation.
  - The space-group rule gives the texture: O(1) at one fixed point, instanton-suppressed across the three points, zero otherwise.
  - With the Higgs at one point, each sector has one heavy family and two light ones.
- **Proton decay decides the threshold mechanism** (`explore_pass12814_dkl_twoloop.py`).
  - QQD and QLD^c are allowed at O(1), so light D quarks are excluded: λλ ≲ 10⁻⁸ at 10^12 GeV.
  - The one-loop light-state fix does not survive two loops: 2Q′+3D closes the gap only at 10^11.4 GeV, with k_Y ≈ 1.44.
  - Moduli thresholds are needed: (b′₂−b′₃)ImT = −16.7 and (b′_Y−4/3 b′₂)ImT = −45.0, so the **ratio 2.69** is the target for Z6-II.
- **Hidden sector** (`explore_pass12814_hidden.py`).
  - SU(3) has b = 0. SO(8) has b = 9 and confines at 10^3.1 GeV.
  - Condensation gives m₃/₂ ~ 10⁻²⁷ GeV, so SUSY breaking is not internal to the model.
  - It predicts a TeV-scale dark confining SO(8) (glueball DM candidate).

## Pass 12815

- **E8 roots cannot carry a generation at k_Y = 4/3.** All orthogonal A2×A1 in E8 are conjugate, with commutant SU(6), so Y = diag(y), k_Y = 2Σy².
  - Over 637,800 assignments the minimum is k_Y = 23/21.
  - The exact rational test finds 0 of 42,075 solution spaces with k_Y = 4/3. The control at 5/3 finds 700. The generation must use twisted states.
- **Hidden sector resolved:** 18 SU(3) triplets and 9 SO(8) eights, with no bifundamentals.
  - Hidden SU(3): b = 0 above M_h, then confines at Λ₃ = 4.7×10⁻¹⁵ M_h. Λ₃ = 2.3 meV (the dark-energy scale) needs M_h ≈ 0.5 TeV; M_h is free.
  - Its θ-potential gives a CP hilltop at θ = π. This is a mechanism, not a prediction, and the CC problem is untouched.
- **Proton safety:** D masses from ⟨N⟩ (trinification breaking, M_V = g⟨N⟩) stay within the gauge-boson rate for λ ≲ 1. The D channel contributes at the same order, so τ_p ~ 10³⁵ yr.
- **SO(8) glueball DM:** m₀ ≈ 6.7 TeV and stable. Ω h² = 0.12 needs T_h/T ≈ 1×10⁻⁴ (asymmetric reheating).

## Pass 12816

- **General Z_N engine** (`explore_pass12816_zn_engine.py`). Multiplicities use D = (1/N) Σ_l χ̃(k,l) Δ^l, with χ̃ counting θ^k-fixed points also fixed by θ^l.
  - Benchmarks are exact: Z3 standard embedding gives 36; Z6-II (G2×SU3×SO4) gives 24 = χ/2, split 2+12+3+4+3.
  - Two bugs were fixed first: the fixed-torus counting, and a spinor cutoff that dropped the θ³ right mover (½,−½,−3/2,3/2).
- **Z6-II SO(10) shift** (`explore_pass12816_z6_so10.py`): SO(10)×SU(2)²×SO(14)×U(1)ⁿ with 16 net 16s, 12 of them local at θ fixed points. These have k_Y = 5/3, so 4/3 needs non-16 θ²/θ³ states. The next step is Wilson lines plus a hypercharge search.
- **Hidden-quark mass** (`explore_pass12816_hidden_mass.py`).
  - No anomalous U(1) (Tr Q_A = 0), so there is no FI term.
  - The space-group rule forbids cubic 3·3̄·S terms.
  - M_h ~ M_s ε^n with n ≥ 2: natural hierarchy, not predicted.
- **Gravitational reheating** (`explore_pass12816_grav_reheat.py`). The hidden sector couples only gravitationally. Freeze-in with T_rh ≈ 10¹³ GeV gives T_h/T ≈ 9×10⁻⁵, exactly what SO(8) glueball DM needs.
- **From parallel commits**:
  - The minimal unimodular completion of the intrinsic W33 E6 forces an A2 complement, i.e. E8 ⊃ E6×SU(3), the standard-embedding decomposition.
  - E6 antipodal root pairs correspond to the 36 symplectic spreads (complete two-qutrit MUB sets).
  - An equal-amplitude cubic gives no hierarchy, while the source chain gives g^j hierarchies.

## Pass 12817

- **Reheating recalibrated** against Redi–Tesi–Tillmann (arXiv:2011.10565, eq. 11, c_D = 560): **T_rh ≈ 3.5×10¹³ GeV** for SO(8) glueball DM.
  - The gravitino is consistent only for high-scale breaking (m₃/₂ ≳ T_rh) or an ultralight gravitino (m₃/₂ ≲ 16 eV).
- **Hidden quarks are massless to all orders in the explicit Z3 model** (`explore_pass12817_higher_order.py`).
  - The singlet charges span rank 4. 486 of 729 pairs have charge outside the span, along a hidden U(1).
  - The rest have no operator with ≤ 4 singlets under the R-charge and space-group rules.
  - So the hidden SU(3) is IR-free and does not confine. The dark-energy route is not realised in this model; the sector is cold dark radiation instead.
- **Z6-II Wilson lines:** the simplified local-shift extension **fails** its own validation (non-integer θ³ multiplicities, SU(5) anomaly ≠ 0). A full space-group treatment is needed; the Orbifolder (arXiv:1110.5229) is the tool.
- **Literature leads:**
  - Non-SUSY heterotic SO(16)×SO(16) model building (arXiv:1502.03604) is the natural home for non-SUSY SM running.
  - Abel–Dienes–Mavroudi (PRD 91, 126014): tachyon-free non-SUSY models with suppressed one-loop Λ.

## Pass 12818

- **Inflaton channel into the hidden sector** (`explore_pass12818_inflaton_channel.py`).
  - Mechanism: an oscillating inflaton acts on other fields only as an oscillating conformally flat metric. It therefore produces gauge bosons only through the trace anomaly (∝ (b g²/8π²)²: SO(8) with b = 9 yes, SU(3) with b = 0 no), and scalars ∝ (1−6ξ)².
  - Checks: exact Bogoliubov modes on Starobinsky and T-model (α = 0.1, 1, 10) backgrounds. The ξ = 0 ODE matches the analytic rate to 3–10%. The Born anomaly channel matches the oscillation-era rate to 15–25%.
  - Result: the gluon channel gives 24–46% of the glueball DM, so **T_rh ≈ (2.9–3.2)×10¹³ GeV**, almost independent of r (4×10⁻⁴ to 3×10⁻²).
  - Minimally coupled hidden scalars are produced about 2.4×10³ times more efficiently per degree of freedom. The 144 SO(8)-octet scalars must therefore be heavier than m_φ ≈ (1.5–3)×10¹³ GeV, or have |1−6ξ| ≲ 10⁻²; otherwise T_rh ≈ 10¹¹ GeV.
  - The heavy-gravitino corner (soft masses ≳ m_φ) is self-consistent with this. The DM fixes T_rh, not r.
- **Correction to pass 12817** (prompted by the parallel agent's caution). The hidden quarks are **not** massless to all orders.
  - Exact integer programming over all linear selection rules (gauge, Z3 space group, R mod 9) gives: 486/729 pairs forbidden at all orders, and the other 243 all first allowed at **seventh order** (3·3̄·S⁷).
  - These 243 pairs have a perfect matching, so the mass matrix has full rank at order 7 (`explore_pass12818_hidden_allorders.py`).
  - Consequence: M_h ~ M_s ε⁷. The hidden SU(3) does confine, and Λ₃ = 2.3 meV needs ε ≈ 0.008. The dark-energy route is live as a mechanism, but ε is a flat direction and not predicted.
  - The earlier bounded search missed order 7 because of a rounding/tolerance bug, now fixed. It serves as a cross-check.
- **Orbifolder** (`orbifolder_runs/`, `explore_pass12818_orbifolder_kY.py`): built without sudo (prebuilt binary + GSL 1.16 in user space).
  - The Orbifolder fixes |t_Y|² = 5/6 through SU(5), so it only ever reports k_Y = 5/3. Our own exact rational hypercharge search runs on its spectra; on BHLR it gives a minimum of 5/3.
  - Theorem (simple): a family in a complete local 16, 27 or 10+5̄ has Y = Y_GUT + Y_⊥ with Y_⊥ orthogonal to its weights, so k_Y ≥ 5/3. Local-GUT constructions therefore cannot reach 4/3.
  - Random-shift scan of 6020 Z6-II models with 2 Wilson lines: only 2 admit a 3-family rational hypercharge, with minimal k_Y 7/3 and 13/3. 4/3 needs a targeted construction.
- **Parallel sparks**:
  - The unique two-copy Spin(10) quartic (Λ²S⊗Λ²S) equals Σᵢ(aΓᵢb)² by uniqueness. That is 10-exchange, i.e. what integrating out a heavy 10 gives from the E6 cubic 27_a27_b27_c ⊃ 16_a16_b10_c, which survives in our explicit model. Their symmetric-mass-generation gap is therefore E6-native.
  - Their E7/(Spin12·SU2) Kostant multiplet and the 56 = (12,2)+(32,1) branching put the mirror pair 16⊕16̄ = 32 inside E7 ⊂ E8. This is the same E8 our heterotic models live in.

## Pass 12819 — parallel synthesis: one E8 for both exceptional chains

- **Verified** (`explore_pass12819_exceptional_chain.py`, on the E8 roots): the parallel E7 ⊃ Spin(12)×SU(2) and our E6×SU(3)_fam sit in one E8.
  - SU(2)_q ⊂ SU(3)_fam has commutant E7 ⊃ E6, with 133 = 78 + 1 + 27 + 27̄: E6 plus the third family.
  - The E8 decomposition is the 2+1 family split: (27,3) → (27,2)₁ + (27,1)₋₂.
  - Spin(12) ⊂ E7 contains the Spin(10) of E6. The EVI tangent (32,2) is 16 ⊕ 16̄, i.e. one family plus its mirror, as SU(2)' doublets.
- **Paper:** new section `sec:e7` ("One E8: three families, the mirror family and E7") and an abstract line. It covers:
  - the embedding;
  - the mirror-family gap: the unique quartic is the 10-exchange of the E6 cubic, with the parallel's rigorous gap 4.7678–4.7680, the 63-irrep GKRS multiplet and the two remaining decoupling conditions;
  - the internal Dirac geometry: Ric = 18g; the Sym¹⁶ twist uniquely minimises energy among twists with a zero mode; the tower V_{mθ}; the noncompact dual is the magic N=2 quaternionic manifold (c-map of SO*(12)/U(6));
  - what spacetime must add: the Lorentzian metric needs an independent solder field; free embeddings force Einstein's equations but give bulk causal shortcuts unless confined.
- **Responses to the parallel audit of pass 12818:**
  - The 486 forbidden pairs rest on the exact span certificate, not on MILP infeasibility.
  - "Full rank" now reads "full structural rank" (generic coefficients) in the paper.
- **Honest status:** this is not yet a complete TOE.
  - Open: decoupling the mirror family in the interacting 3+1D theory (correlated dynamics, not self-energy insertion); a dynamical selection of the Lorentzian solder field; k_Y = 4/3 in an explicit string model; fixing ε.

## Pass 12820 — free embedding as ten complex fields; birefringence protected by cubic symmetry

- `explore_pass12820_field_space_embedding.py` (exact sympy):
  - The parallel's 24-D free embedding equals ten complex fields φ_k = ρ_k e^{iθ_k} on spacetime, in the crystal condensate θ_k = ω k·x. The metric is g = M + Σ(dρ² + ρ² dθ²).
  - The 20 normals split into 10 amplitude + 10 phase. Phase normals give δg = 0 exactly at first order: the invisible sector is the phase sector, with zero quadratic Einstein–Hilbert kinetic matrix (strongly coupled).
  - The amplitude-sector symbol has rank 6/6/4, so 0/0/2 physical modes: gravitons on the intrinsic cone.
  - So causal shortcuts are paths in field space. Only fields propagating in the ambient are constrained by the parallel's theorem.
  - The free scale ω has a natural candidate in the link lattice: ω ~ 2π/a, a = l_p√(32πS).
- Birefringence (parallel's open gate): the cubic point symmetry of our light-cone lattice forbids all 10 birefringent components at dimension 4. Spin 2 → E⊕T₂ and spin 1 → T₁ have no invariant; only the isotropic trace remains, and the common-cone condition removes it.
- Paper: "What spacetime must add" extended; Euler characteristic 63 noted as a consequence of equal rank, not an independent check; birefringence paragraph added to the light-cone section.

## Pass 12821 — phase sector must be gauge; D4 isotropy; Sakharov check

- Accepted the parallel critique: in a metric-only action the phases are a formal redundancy, not "strongly coupled". The paper is corrected.
- **Trichotomy** (`explore_pass12821_phase_sector.py`): for any phase Lagrangian P(X^{rs}), the vacuum-like stress condition Σ P_rs k_r k_sᵀ ∝ η has three cases:
  - impossible for healthy positive P_rs (relative residual ≥ 0.63; generalises the parallel canonical result);
  - possible for indefinite P_rs, but only with ghosts;
  - satisfied at stationary P_rs = 0 (multi-field ghost condensate).
- In the stationary case the phases are Stückelberg fields of a Lorentz-violating graviton mass (Dubovsky).
  - The TT mass² is anisotropic and polarisation-dependent for the 10-channel set (birefringent gravitational waves), but exactly isotropic (36) for the 12 D4 roots.
  - GWTC-3 (m_g < 2.42e-23 eV) gives a phase scale below 2.4e-7 GeV, i.e. 10⁻⁹⁶ of the link-scale value. **The phases must be an exact redundancy**, as compact link phases are in lattice gauge theory.
- **Sakharov** (`explore_pass12821_sakharov.py`): the explicit model has N_χ = 405 and N_V = 64, so Σ = 170.5 ≈ 16π² and the induced M_P needs Λ = 0.96 M̄_P (ξ = 0). At the string scale the light spectrum gives about 1/70 of M_P²; the tree term supplies the rest. Regulator-dependent, but the sign (attractive) is robust.
- Parallel 857125aa3 / 203d7f241 read: QEC leakage is no causal proof; formal phase redundancy; modular dilation needs an unbounded limit; Spin10 anomaly restrictions don't select 3 families; induced G is not fixed by the flat spectrum; [[4,2,2]] encoded causal net; D4 root design; canonical-gradient vacuum-stress obstruction.
- **Full 10-exchange is exactly solvable** (`explore_pass12821_full_10_exchange.py`, `explore_pass12821_so11_casimir.py`).
  - Integrating out a real 10 gives −½Σ(P_i+K_i)² = −(Q+Q†) − ½(C12−C10−D²). Since P_i+K_i and so(10) close into so(11), this is **H = −(C_so11 − C_so10)**.
  - The 32 states form the so(11) Dirac spinor. The max C11 is 136, from the unique weight (8,0,0,0,0) with multiplicity 1, so the ground state is a unique singlet at −136.
  - First excitation: the 10 at −127. Everything else is ≥ −126.5 (branching bound). **Exact gap 9** on all 2³² states, versus 4.77 for the pair-only quartic.
  - The mirror gap is a Casimir difference along Spin10 ⊂ Spin11 ⊂ Spin12 ⊂ E7.

## Pass 12822

- **Correction (parallel a6262e7e0):** my phase trichotomy missed positive-semidefinite kinetic matrices. The sharp statement is: vacuum-like stress forces C K = 0, rank C ≤ n−4, saturated by the projector Π.
  - Only the 4 condensate phases must be redundant. The other n−4 may be healthy massless gravitational spectators.
  - The distance bound is the sharp 1/2, replacing my random-sample 0.63. The paper is corrected.
- **SMG lattice phase** (`explore_pass12822_smg_lattice.py`): a hopping 10 adds −J X(x)·X(y), so each site is an so(11)/so(10) rotor.
  - Exact susceptibility χ = 2·27.2/9 = 6.04 per component.
  - Mean-field symmetric phase for zJχ < 1: on a cubic lattice κ/M₁₀² < 0.028, i.e. the mediator must be localised within a lattice cell.
- **Family-centre anomaly** (parallel 093d35e62, arithmetic rechecked): complete (27,3) passes the Z3 Dai–Freed conditions, (16,3) alone fails (48 ≡ 3 mod 9), and (10+1,3) supplies 33 ≡ 6. So the exotic D quarks and singlets are required by the centre symmetry. Added to the paper.
- **Targeted Z6-II:** 48 seed shifts with exactly 3 net quark doublets, each with 100 random Wilson-line variants (4800 models). The k_Y scan is pending.
- **Targeted Z6-II scan:** fixing each seed's shift and randomising the Wilson lines gives 13/4800 three-family models, 15× the random rate. Minimal k_Y: 5/3 (three models), 19/9, 7/3, 17/6; none below 5/3.
  - This is consistent with Dienes–Faraggi–March-Russell: k_Y < 5/3 needs fractionally charged states bound by a hidden confining group (quirks if Λ ≪ M).
  - A broadened fractional-charge search timed out (leaf cap); it needs a smarter algorithm.
- **Audit fixes (parallel d593db5cc, 9da32ec82):**
  - My D5 ρ had a factor-2 error. The bound outside the top so(11) irrep is −121.5 (not −126.5); gap 9 unchanged. Paper fixed.
  - Exact two-site result: unique gapped ground state for |t| < 9/136. Their Bogoliubov softening agrees with my RPA J = 0.0276.
  - Centre: making the exotics heavy needs centre-breaking vevs ((27,6̄) scalar for the 10; dim-5 operators for singlets). Added to paper.
- **Gravity: exact constraints.** Parallel finite-penalty and curvature-only obstruction (z = 3 in the IR) versus Gu–Wen / Pretko (exact constraints plus gauge potentials give z = 1 helicity ±2). Quantum links impose Gauss laws exactly, so finite-S tensor links are the natural z = 1 carrier. New paper paragraph.
- **Parallel 91cc17ab8 / f0b84eeca noted:**
  - Exchange-energy geometry selection favours clustering and compact directions to all orders (thin torus wins at first winding order). An extra selection mechanism is needed.
  - Golay-sextet AME(6,4) perfect tensor, exact min-cut law on a 2-tensor network, 4-local parent Hamiltonian (3-local impossible).
  - Degree-6 locking lifts the 6 vacuum moduli (Hessian rank 769, 41 Goldstones); gauge-mass ratio 8/3; no global Lorentzian congruence frame.
- Parallel 9fce9fc63: SO10 sign holonomies along short axes reverse the compactification bias (sector not selected); looped Golay rings lose 4 bits in exactly 1/3 of balanced cuts (monodromy); 2-body clock gadget gives the AME parent as unique ground state; exact constraint-preserving symplectic/Clifford tensor dynamics (ω = (2/τ)asin(τ√q/2)), added to the paper's exact-constraint paragraph.

## Pass 12823

- **Randomised-basis k_Y search** (`explore_pass12823_kY_random_basis.py`): only SM-type states are constrained; every other state may carry any (fractional) charge. Validated on BHLR (5/3).
  - On all 10,820 Z6-II models it finds 15 three-family models, among them new minima the strict search missed (W2605 at 5/3, W1954 at 47/24). The union still has **min k_Y = 5/3**.
  - **DFM Table 6.27, verified verbatim:** at level one the only charge-integral route to k_Y = 4/3 is hypercolor SU(6)₅ (current J_A^(1,5)). Lattice E8×E8 orbifolds give only level-one groups, which explains all our no-gos.
  - c(SU(6)₅) = 175/11 ≈ 15.9 fits in the 18 units left after the level-one SM. The E8 commutant of SU(3)×SU(2) is SU(6), but at level 1.
  - **Route:** a higher-level hidden sector (free-fermionic, asymmetric orbifold, diagonal embedding) with SU(6)₅. Paper and next steps updated.
- **Conformal mode** (`explore_pass12823_conformal_mode.py`): with only the momentum constraint exact, the scalar mode has zero kinetic term and potential −qφ². A penalty gives qφ²(2λq−1) < 0 for q < 1/(2λ): an infrared instability at any finite λ. So the Hamiltonian constraint must also be exact, which over F_p (p = 3, W33's field) is a CSS pair of commuting stabiliser types. TT: ω = |p|.
- **Shape selection** (`explore_pass12823_casimir_shape.py`): bosons and antiperiodic fermions favour the thin torus; periodic fermions favour the cube with exactly the opposite sign. The gapless contribution scales as W⁻⁴, so it beats the gapped exchange bias, which falls as (ct)^W.
  - Cube wins if N_f^P > N_b + 0.56 N_f^A. SM-like light content (96 F vs 28 B) selects extended space for the periodic spin structure; SUSY is neutral.
- Parallel f4d508f13: a gauged family SU(3) needs an anti-decuplet compensator (T = 15/2) and loses asymptotic freedom. Paper notes this does not arise in the orbifold, where family SU(3) is the twist-broken holonomy and families are fixed points. Also noted: thermal entropy comparator; multi-cycle Golay networks; exact bouquet clock gap.

## Pass 12824

- **SU(6)₅ realisability** (`explore_pass12824_su6_level5.py`): c = 175/11 fits the 18-unit budget, but diagonal embedding needs rank 25 > 18 and free fermions need c ≥ 21 (6 ⊕ 15). It needs a non-free coset or parafermion sector.
  - Integer charges (DFM Eq. 6.32, p = 1: 4k₃ + 3k₂ + 3k_Y ≡ 0 mod 12) with k₂ = k₃ = k, k_Y = rk: r = 5/3 is fine at any level; **r = 4/3 needs k ≡ 0 mod 12** (rank 36 > 22).
  - DFM's level-two lists don't contain 8/3.
- **Brane quivers** (`explore_pass12824_brane_kY.py`): in 4-stack U(3)×U(2)/Sp(1)×U(1)², equal couplings, 184 embeddings give k_Y ∈ {2/3, 13/18, 8/9, 7/6 (Madrid), ...} but never 4/3. sin²θ_W = 3/7 there needs tuned abelian-stack couplings.
  - Conclusion: the 4/3 ratio is not generic in standard string constructions. It needs exotic worldsheet sectors, or it is native to the link geometry.
- **F3 graviton code** (`explore_pass12824_f3_graviton_code.py`): CSS code with X = gauge shifts and Z = Hamiltonian constraints over F3, with exact commutation. k = 2L³ + 4 (L = 5: [[750, 254]]₃; L = 7: [[2058, 690]]₃). The linearised Riemann R₁₂₁₂ is a 10-qutrit local nontrivial logical.
- **Spin structure** (`explore_pass12824_spin_structure.py`): periodic fermions cost energy; NS < R = 0. So extended-space selection needs the Ramond structure as a topological superselection sector (inherited from the SUSY phase), not an energy choice.
- Parallel d05796247: heat-trace proof that the periodic spin structure maximises the fermion-sea energy on every geometry (agrees with pass 12824; Ramond must be superselected); AF field-theory family embedding E6×SU5_F with (27,5)+3(1,15̄); native SWAP-I Golay clock encoding; Harper/Hermite continuum; single-clock scalability obstruction.

## Pass 12825

- **No Narain realisation of SU(6)₅** (`explore_pass12825_su6_embedding.py`): over all products of level-one simply-laced factors embedding SU(6) with total index 5, the cheapest is SU(15)₁×SU(6)₁ (antisymmetric 15, index 4, plus fundamental, index 1), with rank **19, one more than the 18 available**. The 4/3 hypercolor route needs a non-lattice CFT.
- **Integer graviton code** (`explore_pass12825_integer_graviton_code.py`): forward/backward-difference stencils give C·G = 0 over Z, so the code works for every Z_N link (spin S) and U(1), with no doublers. k = 2L³ + 4 for N = 3, 5, 7, 11.
  - The forward-difference Riemann operators generate all Z-logicals except **6 = the constant h_ij (flat-T³ metric moduli)**.
- **Lifshitz theorem** (`explore_pass12825_lifshitz.py`): in finite clock systems an operator commutes with a Weyl stabiliser iff every Weyl component does. So exact-constraint Hamiltonians use Riemann (2 derivatives) and symmetric-curl momenta (1 derivative; no constant u in ker C). Harmonic ω ∝ k³ (fit 2.999): the Xu–Hořava Gaussian Lifshitz point (fcc!).
  - **Correction:** the earlier claim that tensor links are the "natural z = 1 carrier" is removed. z = 1 comes from the matter-induced Sakharov √g R (Λ²Σ/2π, Σ = 170.5), dominant below the cutoff, Hořava-style.
- **Spin structure:** the lattice translation quotient gives Ramond by default; NS needs a (−1)^F seam holonomy, i.e. a dynamical Z₂ coupled to fermion parity. Added to the paper.
- Parallel 94c882064: ordered Z2 Higgs on the (−1)^F holonomy makes twists cost 2J N/L_i, so periodic transport is selected for J > J_c ~ W⁻³ (cited in paper). Also: finite-density spin-one exchange encoding with size-independent gap; oscillator spectral convergence proof; curvature correlator; E6×SU5_F singlet repair.

## Pass 12826

- **W33 natively carries flat Z₂ holonomies** (`explore_pass12826_w33_z2_cohomology.py`): the clique complex (40, 240, 160, 40) has Betti numbers (1, 81, 0, 0) over F₂, F₃, F₅ and F₇ (free, consistent with a wedge of 81 circles). So there are 2⁸¹ flat Z₂ connections.
  - b₁ = 240 − 40 + 1 − 3·40 = 81 = 2·40 + 1, the dimension of the spin-40 rotor representation.
  - This supplies the Z₂ field for the Higgs-selected periodic spin structure (paper).
- **Crossover** (`explore_pass12826_crossover_and_complement.py`): ω² ≈ k²(1 + ηk²/M̄²)², so k* = M̄/√η. With M̄a = 12.8, z = 3 lies above the link cutoff unless η = Ja > 164. The graviton is relativistic across the whole lattice band.
- **SU(6)₅ complement:** c_X = 23/11. No product of ≤ 4 unitary minimal models or Z_k parafermions (p, k < 200) gives it; the controls c = 1 and 8/5 are recovered.
- Parallel 390f5f163 / 00e448872: Higgs selection at J > N_f/2 holds for arbitrary non-flat signs (nuclear-norm bound); fermion-dominated vacuum energy favours tree-like high-girth graphs over cubic, so the Casimir mechanism selects isotropy among tori but not dimension (paper caveat added); E6×SU(N)_F with all compensators massive, AF for N = 6..12; the Clifford-normalizer z = 1 circuit doesn't contradict the centralizer z = 3 theorem (local positive z = 1 Hamiltonian still open).

## Pass 12827

- **The 81 is the Steinberg module** (`explore_pass12827_steinberg.py`): the clique complex is homotopy equivalent to the Tits building of Sp(4,3), so H₁ = Steinberg (Solomon–Tits).
  - Verified on all 51,840 elements: trace = 1 − L(g) (Lefschetz: fixed points + lines − flags) is 0 on every 3-singular element and ±|C(g)|₃ otherwise. Zero mismatches over 14 classes.
  - 2·#points + 1 = q⁴ only at q = 3, so the spin-40 rotor dimension equals Steinberg only for W(3,3).
- **3D selection** (`explore_pass12827_flatness_selection.py`): fermion traces Tr√(6−A)/N are 2.3876 for Z³, 2.3923 for the tree and 2.3299 for K66.
  - A linear square reward (= cubical Regge EH action, deficit (4−n_e)π/2) lets cubic beat both for 0.053 < K < 0.125, among these candidates.
  - Curvature-squared λΣ(n_e−4)² selects flat cubic for λ > 0.0033.
  - The target 4 encodes 3D, so this is not an explanation of dimension (stated honestly in the paper).
- **Coset search** (`explore_pass12827_coset_search.py`): 1309 current-free unitary cosets (Virasoro, W_N minimal, SU(N)_k parafermions, N ≤ 12) give no sum of ≤ 4 pieces with c = 23/11. Controls pass.
- **Credit:** b₁ = 81 and the Steinberg identification were already in the repo (`analysis/CANON_240_81_3.md`, the [[240,81,3]] code with k = 240 − 39 − 120; "W33 Levi homology/Steinberg space" in the 2026-07/09 notes). Pass 12826/12827 re-derive them independently (full-group Lefschetz check) and connect them to the Z₂ Higgs / spin-structure mechanism.
- **Parallel 6e294fadf:**
  - The W33 flat line signs factorise into 40 independent 8-state lines (8⁴⁰/2³⁹ = 2⁸¹ classes); quantum flips keep local flatness, but Wilson loops decay.
  - A symplectic Ky Fan theorem: positive local matter in a direct sum cannot remove the O(k³) slow graviton modes. Paper corrected: the induced Einstein term needs matter inside the constraint algebra (open step).

## Pass 12828

- **Induced graviton from matter in the constraints** (`explore_pass12828_induced_graviton.py`): coupling h_xy to the conserved T_xy of a lattice scalar gives χ ≈ χ₀ − Bk² + B′ω² with B, B′ > 0, so z = 1 is induced.
  - But **c_g² = B/B′ depends on the regulator**: 0.417 (sine lattice), 1.41 (linear dispersion on the cubic zone), 1.57 (spherical spatial cutoff).
  - On a spacetime-symmetric Euclidean lattice, τ ↔ z symmetry forces c_g² = 1 (numerically 1 − 10⁻¹²).
  - **Common matter/gravity cone requires discrete-time dynamics with equal spacings** (e.g. constraint-preserving circuits).
- **Rotor ≠ Steinberg** (`explore_pass12828_rotor_and_c2.py`): the rotor is the fully symmetric S = 40 ferromagnetic multiplet (Laplacian 0, 10²⁴, 16¹⁵, gap 10J), with trivial automorphism action; Steinberg is irreducible and nontrivial. The 81 = 81 match is numerical (q = 3 only).
  - Apartments: 1620, and 1620·8/160 = 81 apartments per chamber (the Steinberg dimension).
- **C2 residue principle:** the Z^d edge link is the (d−1)-cross-polytope boundary, a C2 apartment (square) only for d = 3. "Edge residues of space have W33's Coxeter type C2" gives 4 squares per edge and d = 3 together. A principle to derive, but it ties the dimension to the internal building type.

## Pass 12829

- **Equal spacing is required** (`explore_pass12829_anisotropic_cone.py`): the induced graviton speed c_g² is 0.44, 0.54, 0.73, **1**, 1.73 at τ/a = 0.25, 0.5, 0.75, 1, 1.5, while the matter speed stays 1.
  - With parallel c499e08ee (discrete-time Clifford normalizer steps evade the continuous-time centralizer z = 3; kick-drift-kick cos(ω dt) = 1 − dt²q/2): for dt = a the bare graviton, induced graviton and matter share one cone.
- **Induced Newton constant** in the spacetime-symmetric scheme: 1/G = 16πB = 0.211/a² per real scalar. With 6Σ = 1023 scalar-equivalents, M̄a = 2.9 (1/a ≈ 8×10¹⁷ GeV) vs the spin-40 link M̄a = 12.8: within a factor of 4 in a. Caveat: continuum heat-kernel weights for fermions and vectors.
- **Bruhat–Tits realisation** (`explore_pass12829_c3tilde_residues.py`): the Sp6(Q3) building has C̃3 type and 3D Euclidean apartments. Edges of types {0,1} and {2,3} carry C2 residues, the order-3 generalized quadrangles W(3,3) and Q(4,3); edge {0,3} carries PG(2,3).
  - So 3D space is an apartment whose thick edge structure is W(3,3).
  - Caveat (parallel): local balls can't certify macroscopic dimension (Z²×C_M ≅ Z³ locally); the global Casimir term must do that.
- Parallel e613b357d: over F_p, isotropic momenta (≈1/p of all; every 3-nonzero-component k over F3) keep 2 canonical pairs but have a nilpotent constraint-preserving flow. Paper caveat: oscillator gravitons need large-N links. Also: pure Golay marginal incompatible with a unique two-site ground state; gap–fidelity bound Δ/Λ ≤ 4√ε/(1−4ε).

## Pass 12830

- **Normalisation fix:** the real-scalar TT response has two Wick contractions (factor ½), so per scalar 1/G = 0.105/a². Pass-12829 numbers corrected: continuum weights give M̄a = 2.07 (not 2.9).
- **Wilson fermions** (`explore_pass12830_lattice_fermion_G.py`): metric coupled through the vierbein and the Wilson Laplacian. c_g² = 1 exactly (symmetry). 6.7 real-scalar equivalents per Dirac at r = 1 (continuum 2); strongly r-dependent (16.5, 6.7, 1.95 at r = 0.5, 1, 1.5).
  - Explicit model with lattice fermion weights: M̄a = 3.0 vs link 12.8 (factor 4–6). Non-universal Λ² coefficient.
- **Courant** (`explore_pass12830_courant_transfer.py`): explicit leapfrog / kick-drift-kick is stable only for dt < a/√3, and unstable on 79% of the zone at dt = a. Equal spacing must use the transfer matrix of the symmetric action, cosh(Ea) = 1 + q/2 (real everywhere, speed 1). Paper corrected: matter and the bare TT graviton then share the dispersion at all k.
- **Steinberg = flat continuations:** at a C2 edge of the Sp6(Q3) building, flat continuations are apartments of the W33 residue through a chamber; by Solomon–Tits these 81 apartments are a basis of the Steinberg module. Paper.

## Pass 12831

- **Gauge bosons on the symmetric lattice** (`explore_pass12831_lattice_gauge_G.py`): gauge fixing and ghosts are BRST-exact, so the Maxwell T_xy = ΣF_xλF_yλ correlator is the physical response.
  - With point-split field strengths (forward differences carry half-link phases; scalar check reproduced exactly): c_g² = 1, **+14.4 scalar-equivalents per vector** (attractive; covariant proper-time value −4, so the sign is regulator-dependent).
  - All-lattice explicit model: M̄a = 3.7 vs link 12.8 (factor 3.5).
- **Reduced transfer matrix:** the DeWitt form has eigenvalues 1 (×5) and −½ (the conformal mode), so the Euclidean action is unbounded off-shell; constraints must be solved before forming T.
- **Steinberg selection** (`explore_pass12831_steinberg_selection.py`): St is irreducible (Σtr²/|G| = 1). By Schur, any Sp(4,3)-symmetric dynamics leaves all 81 flat continuations degenerate.
  - Invariants: point stabiliser 0, line stabiliser 0, Borel (flag) 1, unipotent radical 1.
  - So a flag choice (point + one of the 4 lines through it), not the trinification point alone, selects a unique flat continuation.

## Pass 12832

- **Line choice = A4 → Z3** (`explore_pass12832_lines_through_vacuum.py`): the vacuum-point stabiliser acts on the 4 lines through p as A4 = PSL(2,3) (order 12, all even; orders 1, 2³, 3⁸). The permutation character is 1 + 3 (an A4 triplet); the flag stabiliser leaves Z3.
  - This is the tetrahedral lepton-flavour group, and Z3 is the charged-lepton residual symmetry in tribimaximal models. Structural only; not shown to act on lepton flavour.
- **Flag mechanism** (`explore_pass12832_flag_potential.py`): for an A4-triplet order parameter V = −|φ|² + ½|φ|⁴ + cφ₁φ₂φ₃ + λ₂Σφ⁴, any c ≠ 0 (λ₂ = 0) puts the minimum on a line (Z3). λ₂ < 0 with small |c| gives the axis (Z2) phase. Both tribimaximal residual symmetries appear as phases of one potential.
- **G gap:** M̄a = 12.8 needs 3.9×10⁴ scalar-equivalents, 12× the light spectrum. Naive fermions with 16 doublers give only M̄a = 6.2, so the remainder must be massive states below the cutoff (the first massive string level).
- Parallel edc149526: the improved stencil (2+cos)/3 makes equal-spacing kick-drift-kick stable (a²q ≤ 8/3, group velocity ≤ 1), but it is not the symmetric regulator; the continuum rectangular Casimir minimum is uniquely the cube (Faulhuber convexity). Both added to the paper. Also: finite-field TT step orders; cat gadgets; E6 → Spin10 → SU5 → SM chain with seesaw.

## Pass 12833

- **A4 and families** (`explore_pass12833_A4_families.py`): the 36 lines missing p fall into 4 classes of 9, keyed by the line through p they meet. Each class partitions the 27 opposite points (the family affine space) into 9 triples, and A4 (order 12) permutes the 4 partitions. So the flag selects a family partition.
  - **But** the subgroup fixing every triple is only ±1 (trivial on points). No W33 symmetry cycles all families at once; the regular action on the 27 is Heisenberg (order 27), not AG(3,3) translations.
  - The cyclic family Z3 must come from the orbifold space-group translation (Wilson-line direction). Paper updated.
- **Heterotic tower** (`explore_pass12833_heterotic_tower.py`): Z_L = θ_E8²/η²⁴ = q⁻¹ + 504 + 73764q + ... The first massive level has 73764 × 256 = **18,883,584** states (massless check 504 × 16 = 8064), ≈ 525× the induced-G shortfall.
  - So G is dominated by the tower near the cutoff. The light spectrum can't fix it; the heterotic tree-level M_P–M_s relation controls.
- **Improved stencil** (`explore_pass12833_improved_stencil_cone.py`): leapfrog time with improved space gives c_g² = 0.30. Improved in both directions gives 1, but **its transfer matrix has extra eigenvalues ≈ −0.27 ± 0.02i** (`explore_pass12833_reflection_positivity.py`): not positive, with ghost-like states.
  - The nearest-neighbour symmetric action (single positive eigenvalue) remains the consistent microscopic choice.
- Parallel 64b716b2f: skew (shear, FCC, BCC) locally cubic tori beat the rectangular cube in fermion Casimir energy. Paper corrected: Casimir selects extension in all directions; the preferred global identification is skew/FCC-like (Epstein ζ, Sarnak–Strömbergsson local optimality), not rectangular. Also: exact cat spectator algebra (multiplicity divisible by 4096); global-width spectral crowding theorem for two-site Golay encodings.

## Pass 12834

- **Vacuum stabiliser = Δ(27) ⋊ SL(2,3)** (`explore_pass12834_vacuum_stabiliser_flavour.py`):
  - Unipotent radical Q: order 27, non-abelian, exponent 3, centre 3, 11 classes, i.e. 3^{1+2} = Δ(27).
  - Levi on p⊥/p: order 24, det 1, element orders 1, 2, 3⁸, 4⁶, 6⁸, i.e. SL(2,3) (image on lines = A4).
  - P/±1 = 3^{1+2} ⋊ SL(2,3), order 648: the structure of Σ(216×3).
  - Q is regular on the 27 opposite points, so functions on family positions contain each Δ(27) triplet 3 times. The family cycle is the triplet shift matrix (resolves pass 12833's negative result).
- **Global Casimir optimum is FCC** (`explore_pass12834_epstein_optimum.py`): exact Ewald Σ′|v|⁻⁴; all 40 random starts converge to FCC (15.9621, kissing number 12), vs BCC 15.9719 and SC 16.5323. (A naive truncated sum gave a spurious non-FCC optimum.) This is the lattice of the gravity normalisation.
- **Tower closes G** (`explore_pass12834_tower_cutoff.py`): level degeneracies 1.89e7, 6.21e9, 8.41e11, 6.56e13 (right 256, 2304, 15360, 84224). With proper-time weights and ν = 1/3, the cutoff converges to Λ/M_s = 1.07, 0.94, 0.92, 0.91.
  - **Λ ≈ 0.91 M_s ≈ 2.5×10¹⁷ GeV reproduces the observed G**, within 30% of the spin-40 link scale 1.9×10¹⁷ GeV. A consistency check at the tens-of-percent level.
- Parallel e7073a60a: in the E6×SU(N)_F family alternative the scalar quartics have no stable one-loop fixed flow for N = 6–12 (even with the symmetric compensator Yukawa), so complete AF fails. Paper qualified.

## Pass 12835

- **Vacuum stabiliser = qutrit Clifford group** (`explore_pass12835_qutrit_clifford_mixing.py`): ⟨X, Z, F, S⟩ in SU(3) has order 648 and centre Z3, with 9 involutions and no commuting pair (so no Klein group).
- **Lepton-mixing test (falsification):**
  - Majorana neutrinos, Z3 (flag) × Z2: the only column with θ13 ≠ 0 is (0.647, 0.276, 0.078), giving sin²θ12 = 0.339. This is 2.8σ from NuFIT 6.0 (0.307 ± 0.012), 3.4σ from JUNO (0.3092 ± 0.0087) and **4.4σ combined**.
  - Dirac neutrinos, Z3 × Z3: all 4 patterns excluded (χ² ≥ 2670).
  - So the full Clifford group with the flag residual is not the lepton flavour symmetry.
- **Orbifold Δ(54) inside** (`explore_pass12835_orbifold_delta54.py`): the families at the 3 fixed points of the Wilson-line-free torus carry Δ(54) = ⟨X, Z, P⟩ (Kobayashi et al.), which is ⊂ Clifford(648) with index 12 = |A4|. The viable flavour group is at most Δ(54), with the A4 extension broken (loopholes: generalized CP, further breaking).
- **Scheme caveat** (`explore_pass12835_lattice_massive_weight.py`): the lattice massive weight decays as a power, ≈ μ^(−5.3), vs the exponential proper-time weight, so the string tower can't be summed in the lattice scheme. The 0.91 M_s closure is proper-time specific; induced G is not scheme-independent. Paper updated.
- Parallel 07f841e80: the C3 roots generate D3 = FCC (coroots give Z³), so the Casimir-selected FCC is the C3 root lattice of the W33-edge building; FCC is the unique signed-permutation-invariant index-2 sublattice; global FCC Epstein minimisation for s > 3/2 reported (Luo–Wei); SUSY E6 alternative with complete AF. All added to the paper. Also: finite-oscillator shears; Golay subsystem (Bacon–Shor) code.

## Pass 12836

- **Parallel bd71b4a3a / e87ea45ca (read):** affine C3 Coxeter sign characters nontrivial on translations evaluate t_v as (ε₀ε₃)^Σv, so their common kernel is D3 = FCC, an intrinsic origin of FCC parity. Two of them give normalizable mixed-sign Hecke states (exact norm 112/3). Added to the paper.
- **Generalised CP** (`explore_pass12836_cp_yukawa_anomaly.py`): Δ(54) Z3 (clock) × Z2 gives θ13 = 0 (excluded). P as CP gives μ–τ reflection: θ23 = 45° and |sin δ| = 1 exactly (verified on random matrices).
  - vs NuFIT 6.0 without SK: 4.5σ (θ23), 4.8σ (δ). With SK: 1.8σ, 2.2σ. DUNE/Hyper-K decide.
- **Δ(54) Yukawa texture:** two cubic invariants Σφ³ and φ₀φ₁φ₂ (= orbifold selection rule).
  - Aligned vev gives (a, b, b), the one-heavy texture; symmetric vev gives (a+2b, a−b, a−b); generic vev has no hierarchy (median m1/m3 = 0.23).
  - A hierarchical vev (1, ε, ε²) with b ≪ aε² gives a(1, ε, ε²), i.e. m1m3 ≈ m2². Up quarks within a factor of a few; down quarks and leptons not. So hierarchy is an input.
- **Scheme-independent sector:** trace anomaly a = 20.44, c = 24.88, a/c = 0.82, inside the Hofman–Maldacena N=1 window. These fix the universal log running of Weyl² and Euler couplings.

## Pass 12837

- **All generalised CP of Δ(54)** (`explore_pass12837_generalised_cp.py`): 108 consistent CP transformations within Clifford(648). Over 648 (CP, row-assignment) cases:
  - 162 CP-conserving (δ ∈ {0, π}, angles free);
  - 54 μ–τ reflection;
  - 432 unconstrained.
  - **Viable sharp prediction: δ = π** (0.15σ NuFIT without SK, 0.8σ with SK). DUNE/Hyper-K test it.
- **Flag Froggatt–Nielsen** (`explore_pass12837_flag_hierarchy.py`): the 144 order-3 SL(2,3)-type flag elements have eigenvectors spread over the fixed points with weights (0.712, 0.202, 0.086), not mutually unbiased (an earlier note was corrected). FN in that basis gives m1/m3 → 0.35, m2/m3 → 0.53: no hierarchy. The family hierarchy remains an input.
- **Weyl ghost** (`explore_pass12837_weyl_ghost.py`): a ghost below the cutoff requires c ≥ 4π²e (M̄/Λ)², i.e. 1.8×10⁴ (link) or 1.5×10³ (lattice), vs c = 24.9. Safe by factors of 700 / 60.
- Parallel 19fff5493 … 108082330 (tomotope / Golay combinatorics): no bearing on the paper.

## Pass 12838

- **CP-conserving Δ(54) neutrino texture** (`explore_pass12838_neutrino_fit.py`, `explore_pass12838_mass_profile.py`): with no singlet in 3⊗3, m_ν = a diag(φ) + b E(φ) (flavon triplet), real couplings, charged leptons in the clock basis. 3 parameters vs (θ12, θ13, θ23, r): χ² ≈ 3–4 for 1 dof.
  - **Quasi-degenerate spectrum forced:** ρ = m_min/m_max ≤ 0.6 costs Δχ² > 190.
  - Best fit (SK θ23, normal ordering): m = (0.047, 0.047, 0.069) eV, **Σm_ν = 0.163 eV, m_ββ = 0.044 eV**.
  - Status: excluded in ΛCDM (DESI DR2 + CMB < 0.064 eV); at the edge of evolving-DE (< 0.163); excluded with SN (< 0.129). m_ββ is inside the KamLAND-Zen band (28–122 meV). Next-generation 0νββ and cosmology decide.
- **No instanton hierarchy:** the three fixed points are Δ(54)-equivalent, so all distinct-point instantons are equal and only the (a, b) couplings exist. The hierarchy needs Δ(54) breaking (Wilson lines or higher-order singlets).
- **Anomaly inflation** (`explore_pass12838_anomaly_inflation.py`): Starobinsky anomaly-driven H² = 8π²M̄²/a gives H = 4.8×10¹⁸ GeV (super-Planckian) vs the r-bound H < 4.7×10¹³, so excluded. The Weyl correction to tensors is ~5×10⁻¹¹: a/c has no observable inflationary effect.
