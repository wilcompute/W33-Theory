# Pass 12769 (Claude track): SM-code vertices fix K/J and put the gauge theory in the Higgs region; E6 portal Clebsches and the one-sigma window; the electroweak-twist rule holds in flipped SU(5); energy-optimal chiplet; random tiles concentrate reconstruction cost

- **Script:** `analysis/explore_pass12769_round.py` → `data/explore_pass12769_round.json`.
- **Tests:** `tests/test_toe_pass12769.py` (6 pass).

## 1. The SM code as the vertex code of the W33 track's protected Z₃ gauge construction
- **Setup:** X and Z roles are swapped so that hopping uses the weight-3 phase-type logical. Matter hopping J and the magnetic triangle term K then both arise at order g³/Δ².
- **Coefficients:** for the first representative, J = 1 · g³/Δ² (two blocks, doubled penalties) and K = 27/8 · g³/Δ².
- **Over all 25 representatives:** K/J ∈ {3.375, 4.083, 5.281}, a pure number with no (Δ/g)² factor. Golay vertices give K/J = 10.36 (Δ/g)², i.e. 259 at g/Δ = 0.2 and 1036 at g/Δ = 0.1.
- **Octahedron test:** the leading Z₃ gauge-Higgs model in unitary gauge (6 vertices, 12 links, 8 triangles, 3¹² states), with an added electric field h, scanned for h/K from 0.05 to 3:

| vertex code | K/J | fidelity-susceptibility peak | link ⟨Re U⟩ at h = 3K |
|---|---|---|---|
| SM code | 4.08 | broad, 1.09 at h/K = 0.93 | 0.059 |
| Golay, g/Δ = 0.2 | 259 | 6.80 at h/K = 0.43 | 0.001 |
| Golay, g/Δ = 0.1 | 1036 | **19.5** at h/K = 0.29 | 0.000 |

- **Verdict:** SM-code vertices fix the theory at strong Higgs coupling. There the Higgs and confinement regions are connected (Fradkin–Shenker), and the scan shows a smooth crossover. Golay vertices sit near the pure-gauge axis, with a sharp, growing susceptibility peak that marks the deconfinement transition. A distance-3 vertex code therefore trades topological order for strong matter–gauge coupling.

## 2. E6 portal Clebsches and the one-sigma window
- **E6 weights:** the 27 is minuscule (checked). 351′ is Sym²(27) minus the 27̄ (351 states checked). H sits in the 10 component.
- **78-channel |H|²|S|² coefficient:** this is the inner product of the weights projected onto the (Y, χ, ψ) U(1) subspace. Over the 18 (3,2,1/6)-type states of 351′ it takes two values: **−5/6** (12 states, two copies) and **+7/6** (6 states, one copy). So the portal is not universal across copies.
- **Window:** the fine RG scan gives |floor shift| < 0.017 (1σ) for κ(M_GUT) ∈ **[0.00, 0.04]**. The shift is minimal (+0.0002) at κ(M_GUT) = 0.02.
- **Constraint on the E6 quartics** (650 channel aside): both classes must satisfy λ₁ − (5/6)λ₇₈ ∈ [0, 0.04] and λ₁ + (7/6)λ₇₈ ∈ [0, 0.04]. That forces **|λ₇₈| ≤ 0.02**, with λ₁ in a band 0.04 wide.

## 3. Twist test across unified embeddings
- **Standard labels** (Georgi–Glashow and Pati–Salam share them; logical = νᶜ):
  - Twist along w₄ or w₅: the νSMEFT scalar operators O_LNLe, O_LNQd/O_LdQN, O_QuNL.
  - Twist along w₁–w₃: O_duNe and B-violating O_uddN.
- **Flipped SU(5)×U(1) labels** (u^c ↔ d^c, ν^c ↔ e^c; logical = **eᶜ**, the flipped singlet):
  - Twist along w₄ or w₅: exactly the SMEFT scalar operators **O_ledq, O_lequ(1,3)** (+ h.c.), plus O_LNLe.
  - Twist along w₁–w₃: B-violating **O_duu** and O_lequ.
- **Verdict:** in both embeddings, the electroweak twist selects baryon-number-conserving scalar four-fermion operators containing the singlet field once, and the colour twist admits B violation. The rule follows SO(4) ⊂ SO(10), not the particular SU(5).

## 4. Energy-optimal chiplet at UCIe-class targets (equal bit rate; analytic error rates)

| channel | raw symbol error rate: NRZ / PAM3 / 4b4s / 9b8s | cheapest scheme meeting 10⁻¹² and 10⁻¹⁵ |
|---|---|---|
| clean D2D | 5e-27 / 6e-11 / 2.5e-9 / 6e-11 | PAM3 3b2s + RS t = 1, **7.8 fJ/bit** (CV² = 16 fJ) |
| moderate | 9e-5 / 1.2e-2 / 6.6e-3 / 1.5e-3 | none with a slicer and t ≤ 3 (needs a DFE or stronger FEC) |
| harsh | 6.5e-2 / 0.11 / 0.10 / 5.4e-2 | none |

- **Wire-energy crossover:** sweeping the wire energy CV² on the clean link, NRZ is cheapest at 8 fJ and PAM3 at 16–32 fJ. **No-jump 4b/4s + RS is cheapest from CV² ≈ 64 fJ** (longer interposer wires) up to 768 fJ, and 9b/8s from about 1 pJ.
- **Verdict:** no-jump coding pays off once wire energy exceeds the codec logic cost.
- **Assumptions:** 0.5 fJ per cell toggle at activity 0.25; RS cells scale as 187t + 596t² (extrapolated for t > 1); 9b8s decoder taken equal in size to its encoder.

## 5. Reconstruction cost along the 55-leg boundary

| tiles | P(full) 10% → 90% | width | essential legs per minimal interval | Gini of per-leg essentiality | locality exponent s |
|---|---|---|---|---|---|
| perfect AME(6,3) | L = 27 → 34 | **7** | 2.4 (8%) | 0.71 | 17–28 |
| random stabilizer (6 sets) | L ≈ 24 → 42–49 | **18–24** | 2.0–2.8 | **0.81–0.89** | ~14–47 |

- **Verdict:** random tiles widen the reconstruction transition about 3× and concentrate essentiality on fewer legs, a discrete analogue of a lumpy entanglement wedge.

## Other-track commits read (23:11–23:15)
- **Electric term:** they generate one with a virtual mediator qutrit (U ≈ h³/Λ²).
- **Pure-gauge torus:** a 2×2 triangular torus simulation, whose topological sector splitting matches their Catalan dual-loop prediction to 3–12%.
- **Tetrahedral gauge-matter scan:** J/K from 0.001 to 0.5. The SM code's J/K ≈ 0.19–0.30 falls inside this range, now fixed by the code instead of chosen.
- **Also:** flat Pachner maps and a Z₃ Dijkgraaf–Witten 3-cocycle check.

Sources:
- Fradkin & Shenker (via cond-mat/0411163, 1502.04362)
- Flipped SU(5) assignments: Ranfone & Valle hep-ph/9602209; hep-ph/0606087
- Faist et al. 1902.07714
- Synopsys UCIe 3.0 articles (BER 1e-12 to 1e-15)
- Other-track commits 37fa07cf5, 310cb0c75, e09e5b00e, 1d852aaf2
