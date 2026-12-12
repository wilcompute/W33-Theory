# Pass 12903: the pseudo-Goldstone hybrid survives two loops (56% of vacua) and every coupling prior tried (27–56%); with both X and X′ exchange no dimension-6 channel reaches Hyper-K in a unifying vacuum (e⁺π⁰ ≥ 2×10³⁵ yr, ν̄π⁺ ≈ e⁺π⁰, K⁺ν̄ ~100× longer); counting the unification odds puts the hybrid at 0.0009–0.0034 against the SM; A's ordering costs it ×0.84–0.92 (0.025–0.039); the other track's "3+2" E₆ vacuum gives vector thresholds from −2.1 to 0, which cancel the +0.26 mismatch exactly at |x|²/|A|² ≈ 3

> **Erratum (Pass 12904).** Every proton lifetime here used the unsourced Pass 12717 normalisation 1.6×10³⁴ yr (M_X/10¹⁶)⁴. The review value ([arXiv:2202.01404](https://arxiv.org/pdf/2202.01404)) is 1×10³⁵, and a direct lattice estimate is longer still. All lifetimes are therefore ≥ 6.25× longer than stated (the conservative direction), and no hybrid channel comes near Hyper-K. See `PASS12904_ROUND.md`.


Claude track. Follows Pass 12902. **Not a theory of everything.**
- Scripts:
  - `analysis/toe_pass12903_so10.py` (≈2 min);
  - `analysis/toe_pass12903_evidence.py` (<1 s);
  - `analysis/toe_pass12903_e6_3plus2.py` (≈10 s).
- Certificates: `data/toe_pass12903_so10.json`, `data/toe_pass12903_evidence.json`, `data/toe_pass12903_e6_3plus2.json`.
- Tests: `tests/test_toe_pass12903.py`, 5 tests passing (with Pass 12902's 5).

**Control.** The new SO(10) script runs Pass 12902's code with the same seed. It reproduces 12902's one-loop fraction (0.5920) and its first-row δ to 10⁻⁶ before anything new is added.

## (1) Two loops and the coupling prior (pseudo-Goldstone SO(10) hybrid)

**Two-loop method (an estimate):**
- **What is added:** the two-loop gauge running across the heavy spectrum.
- **Chiral states:** each heavy chiral state carries the SUSY two-loop coefficients B_ab = 2S_a C(G_a)δ_ab + 4⟨C_aC_b⟩/dim G_a. These are computed from the state's Casimir expectation values, which stay linear inside degenerate multiplets.
- **Vector multiplets:** these get c_V times the chiral form. The central choice is c_V = −2 (as at one loop), varied over −6 and +2.
- **Couplings and scale:** the couplings are set to α_G between the thresholds, and the GUT scale is refitted with the two-loop piece included.
- **Not included:** the heavy-sector Yukawa part (λ, κ of O(1)), which is an open systematic of similar size.

| vector coefficient | median δ shift | 90% range | max \|shift\| | \|δ\| < 0.5 |
|---|---|---|---|---|
| (one loop, Pass 12902) | — | — | — | 59.2% |
| −2 (central) | +0.008 | −0.145 to +0.170 | 0.60 | **56.1%** |
| −6 | +0.041 | −0.173 to +0.246 | 0.74 | 55.6% |
| +2 | −0.018 | −0.128 to +0.117 | 0.48 | 56.8% |

**Prior sensitivity** (1500 vacua each):

| prior on (λ, μ, κ), v_H/a log-uniform 0.03–30 | \|δ\| < 0.5, one loop | two loops | median δ | min τ(e⁺π⁰) when unifying |
|---|---|---|---|---|
| Pass 12902: λ log-uniform [0.1, 3], μ, κ uniform [−3, 3] | 59.2% | 56.1% | −0.19 | 2.0×10³⁵ yr |
| all log-uniform [0.1, 3], random signs | 53.5% | 51.1% | −0.24 | 2.2×10³⁵ yr |
| all O(1): \|·\| uniform [0.5, 2], random signs | 30.5% | 27.1% | −0.22 | 9.8×10³⁵ yr |

**Two loops cost about 3 points. The prior matters more:** forcing all couplings to O(1) halves the success rate, because κ ~ O(1) with λ ~ O(1) gives the large positive shifts. The median stays near −0.2 in every prior.

## (2) All dimension-6 channels, with X and X′

**Formulas:**
- **Operator coefficients:** taken from [Nath and Fileviez Pérez, hep-ph/0601023](https://arxiv.org/abs/hep-ph/0601023), eqs. (20)–(32), with k₁ = g/√2M_X and k₂ = g/√2M_X′.
- **Fermion mixing:** trivial apart from the CKM, which gives:
  - c(e^c, d) = k₁²(1 + |V_ud|²);
  - c(e, d^c) = k₁² + k₂²|V_ud|²;
  - c(ν_e, d, d^c) = V_ud(k₁² + k₂²);
  - c(ν, s, d^c) and c(ν, d, s^c): k₁ only;
  - K⁰e⁺: ∝ k₁⁴ + k₂⁴.
- **Normalisation:** Pass 12717's e⁺π⁰ formula at k₂ = 0, with chiral-Lagrangian width ratios (D = 0.81, F = 0.44, m_B = 1.15 GeV).
- **Hadronic uncertainty:** a factor 2–10, larger for the kaon modes.

**Limits used:**

| mode | Super-K 90% CL |
|---|---|
| e⁺π⁰ | 2.4×10³⁴ yr ([arXiv:2010.16098](https://arxiv.org/abs/2010.16098), still current) |
| ν̄π⁺ | 3.5×10³² yr ([arXiv:2510.26232](https://arxiv.org/abs/2510.26232), 2026) |
| ν̄K⁺ | 5.9×10³³ yr ([arXiv:1408.1195](https://arxiv.org/abs/1408.1195)) |
| n → e⁺π⁻ | 5.3×10³³ yr |
| K⁰e⁺ | 1.0×10³³ yr |

**Results:**
- **X′ masses and their effect:** M_X′/M_X has median 1.10 (5–95%: 1.00–11.5). X′ exchange lowers τ(e⁺π⁰) by a median factor ×0.69 (at most ×0.63).

| mode | excluded (all vacua) | excluded (unifying) | shortest τ when unifying | unifying inside Hyper-K reach |
|---|---|---|---|---|
| e⁺π⁰ | 3.4% | 0 | 2.0×10³⁵ yr | 0 (reach 10³⁵) |
| n → e⁺π⁻ | 2.6% | 0 | 9.8×10³⁴ yr | — |
| ν̄π⁺ | 0.6% | 0 | 2.9×10³⁵ yr | — |
| ν̄K⁺ | 0.4% | 0 | 1.7×10³⁷ yr | 0 (reach 3.2×10³⁴) |
| K⁰e⁺ | 0 | 0 | 5.7×10³⁷ yr | — |

**Median lifetime ratios to e⁺π⁰:**

| mode | ratio |
|---|---|
| n → e⁺π⁻ | 0.5 |
| ν̄π⁺ | 1.1 |
| ν̄K⁺ | 109 |
| K⁰e⁺ | 247 |

- **No Hyper-K signal, now in every gauge channel.** Pass 12902's conclusion survives the X′ bosons and two loops. With e⁺π⁰ ≥ 2×10³⁵ yr, the hybrid sits above Hyper-K's 10-year 90% sensitivity of 7.8×10³⁴ yr ([design report](https://arxiv.org/abs/1805.04163)) by a factor of about 2.5, which is inside the hadronic uncertainty. **"No signal" therefore holds only up to that factor.**
- **ν̄π⁺ as large as e⁺π⁰ is the SO(10) fingerprint:** X′ feeds c(ν, d, d^c), which SU(5) X bosons barely touch. An SU(5)-type hybrid would give ν̄π⁺/e⁺π⁰ ≈ 2V_ud²/(1 + (1 + V_ud²)²) ≈ 0.4 in width instead.
- Dimension 5 (K⁺ν̄ through coloured Higgsinos) is suppressed by (1 TeV/M_SS)² (Pass 12702) and forbidden by the Z₁₀ (Pass 12718). So **ν̄K⁺ at Hyper-K or DUNE would also disfavour the hybrid.**
- 96.6% of all vacua satisfy every Super-K limit; 56.1% both unify (two loops) and satisfy them.

## (3) The evidence ledger, rerun

**Convention.** Passes 12710 and 12733 neither credited nor charged unification: the hybrid was assumed to unify. The threshold result is therefore a **penalty** F, the probability that a vacuum of the realisation reproduces α₃:
- F = ⟨exp(−δ²/2σ²) × [all Super-K limits]⟩;
- σ is the combined matching and two-loop tolerance on α₃⁻¹.

| | F |
|---|---|
| σ = 0.3, Pass 12902 prior (central) | **0.41** |
| σ = 0.2 / 0.5 | 0.28 / 0.57 |
| σ = 0.3, other priors | 0.36 (log-uniform), 0.21 (O(1)) |

**A's neutrino-ordering factor:**
- **What A predicts:** P_A(IO) = 0.579, from the leptogenesis success rates (IO 0.123, NO 0.090), against 1/2 for the SM reference.
- **Ordering data:** L_IO/L_NO = 0.0012–0.30 over the four combinations of Pass 12902 (KamLAND-Zen × DESI × NuFIT).
- **Factor:** K = [P_A(NO) + P_A(IO)·r]/[½ + ½r] = **0.84–0.92**.
- **Why it is mild:** A prefers IO slightly, and the data prefer NO. Within each ordering, A's m_ββ is the same light-ν exchange as the SM's at m_lightest = 0, so that likelihood cancels.
- **Axion constraints:** A's (θᵢ tuning, H_I, overclosure) are already inside its 0.030–0.043 (Pass 12744).

| SM top-mass prior width W | B′ | A | hybrid |
|---|---|---|---|
| 15 GeV | 0.055 | **0.025–0.039** | **0.0009–0.0034** |
| 5 GeV | 0.018 | 0.008–0.013 | 0.0003–0.0011 |
| 2 GeV | 0.007 | 0.003–0.005 | 0.0001–0.0005 |

- **Ranking unchanged:** B′ > A > hybrid, with all three 15–1000× below the SM. The hybrid falls by a further ×2.5 (central).
- **The other reading:** counting unification instead as a successful prediction against an SM with a flat α₃ prior of width w would multiply the hybrid by F·w/(√(2π)σ). That is a gain for any w ≳ 1. The ledger does not do this for any completion, so it is not done here either.
- **FCC-hh discrimination (≈45:1, Pass 12716) is unchanged.** y′(M_VL) is set below M_SS, and GUT thresholds do not enter it.

## (4) The other track's "3+2" pure-650 vacuum (answer to the Pass 12902 cross-track request)

**The vacuum.** It is rebuilt from `analysis/toe_20261201_pure650_hessian_remote.py` (other track, 2026-12-01; generators copied verbatim):
- x = e₁₀ and y = e₁₁ (two 27 VEVs);
- A = diag(W·(2,2,2,−3,−3,0,0,0)/2) (a 78 VEV, the "3+2" direction);
- the 650 mediator integrated out.

**Checks (computed):**
- the E₆ algebra closes with real structure constants;
- **the unbroken algebra is 12-dimensional, as their rank-66 certificate says;**
- the Casimir of its semisimple part on itself gives 3 (×8) and 2 (×3), so it is su(3) + su(2);
- its u(1) gives exactly the SM hypercharge content of a 27 = 16 + 10 + 1;
- the 78 has index 12 in every factor.

So the vacuum is E₆ → SM directly. The breaking splits into stages: A alone breaks 62 generators, and x and y alone break 54, the 54 of E₆ → SU(5).

**What can be computed.** The vacuum has no superpotential, so its heavy chiral thresholds cannot be computed. The vector part can, since every SUSY completion shares it. It is −2s per massive vector multiplet, with the scale fitted on the vectors alone. The ratio ρ = |x|²/|A|² is not fixed by their toy potential, which has no canonical kinetic normalisation, so it is scanned:

| ρ = \|x\|²/\|A\|² | 10⁻⁴ | 10⁻² | 0.1 | 0.3 | 1 | **3** | 10 | 100 | 10⁴ |
|---|---|---|---|---|---|---|---|---|---|
| vector shift | −2.12 | −2.03 | −1.53 | −1.07 | −0.57 | **−0.26** | −0.09 | −0.01 | 0.00 |
| δ (vectors only) | −1.86 | −1.77 | −1.27 | −0.81 | −0.31 | **0.00** | +0.17 | +0.25 | +0.26 |

**Results:**
- **Exact cancellation:** the vector part cancels the +0.26 mismatch at ρ = 2.998 for |x| = |y|, and at 12.7 for |x|/|y| = 10 or 0.1.
- **Why the shift vanishes at large ρ:** the 27s then break E₆ → SU(5) far above A's SU(5) → SM stage. Each stage is then a complete multiplet of the group below it.
- **Coverage of the grid:** 39% of the (ρ, |x|/|y|) grid gives |δ| < 0.5.
- **Reading:** unlike the SU(5)-symmetric 650 + 78 vacua (Passes 12901–12902), this vacuum's thresholds are not trivially zero. Its vector part alone can produce or cancel the whole mismatch. A prediction needs the chiral part, so the other track should supply a superpotential (or the canonical kinetic terms fixing ρ). The routine is ready in `toe_pass12903_e6_3plus2.py`.

## (5) Experimental status checked this pass
- **JUNO** published its first oscillation result ([Nature, June 2026](https://english.ihep.cas.cn/nw/han/y26/202606/t20260610_1161472.html)), but it is not yet a mass-ordering measurement.
- An exploratory combination with JUNO's first data ([arXiv:2601.09791](https://arxiv.org/abs/2601.09791), not a collaboration result) gives p(IO) = 2–2.6%. That lies inside the range of Pass 12902's ordering rows, so it does not change K.
- **Super-K** has no new e⁺π⁰ limit. The 2026 results are ν̄π⁺ ([2510.26232](https://arxiv.org/abs/2510.26232)), e⁺π⁰π⁰ ([2604.10975](https://arxiv.org/abs/2604.10975)) and p → e⁺X ([2608.30361](https://arxiv.org/abs/2608.30361)). Only ν̄π⁺ bears on the hybrid, and it is 3–4 orders of magnitude from it.

## Prior art and scope
- **Two-loop SUSY gauge coefficients:** Martin–Vaughn ([hep-ph/9311340](https://arxiv.org/abs/hep-ph/9311340)).
- **d = 6 operator coefficients and widths:** Nath–Fileviez Pérez ([hep-ph/0601023](https://arxiv.org/abs/hep-ph/0601023)).
- **The 3+2 vacuum and its stationarity:** the other track's (cited above). Only the vector spectrum and its threshold are new here.
- **Upstream passes:** the model is Passes 12716–12718; the one-loop scan is Pass 12902; the evidence ledger is Passes 12733 and 12744.
- **Still open:**
  - the heavy-sector Yukawa two-loop term;
  - lattice (rather than chiral-Lagrangian) hadronic matrix elements per channel;
  - the hybrid's doublet–triplet splitting in the 4D realisation;
  - the 3+2 vacuum's chiral thresholds.
