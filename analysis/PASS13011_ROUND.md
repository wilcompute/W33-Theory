# Pass 13011 — The factor 3 survives the full running, and one direction explains up, down and lepton

> **Correction (Pass 13013):** with complete SO(10) multiplets the limit on the down coupling is about 1.0, not 0.7.

> **Correction (Pass 13012):** partners in the 16 (sections 4 to 6) would need an extra SU(2) that becomes strongly coupled below the partner masses. That reading is excluded. The fits and the charge patterns stand; their origin is different.

Claude track. Scripts `analysis/toe_pass13011_*.py`, data `data/toe_pass13011_*.json`, test `tests/test_toe_pass13011.py`. Predictions with limits: [FLAVOUR_PREDICTION_SHEET.md](FLAVOUR_PREDICTION_SHEET.md).

## 1. The test

Passes 13007 to 13010 imposed the mass relation at v′ ≈ 9·10¹⁰ GeV. The partner matrices are set at 10¹⁶ GeV or above, and the nine charged partners decouple one at a time between 3·10¹⁶ GeV and v′. Here the relation is imposed at L = 3·10¹⁶ or 2·10¹⁷ GeV and run down (one loop, all partner couplings as matrices, each threshold separately, matching at tree level).

The singlet legs cancel in X M⁻¹X⁺, and the QCD factor is universal. What breaks the old relation is the running of the **doublets**, because partners of different families decouple at different scales.

## 2. Quarks

| x_d at L (x_u = 0.7, L = 2·10¹⁷) | 0.05 | 0.2 | 0.4 | 0.7 | 1.0 | 1.3 |
|---|---|---|---|---|---|---|
| χ² (8 numbers for 10) | 1.9 | 2.3 | 3.6 | 7.5 | 14.0 | 22.3 |

- The fit survives for a down-type coupling up to about 0.7. The main pull is m_d/m_s. x_u hardly matters.
- **Weaker V_us.** Predicted from masses, |V_ub| and |V_cb|: 0.2220 (x_d = 0.4) to 0.2200 (x_d = 0.7), ± 0.0019, against 0.2252. Pass 13007 gave 0.2248 without running. The other angles are stable: gamma 63.2° to 63.7°, alpha 93.2°, beta 23.2° to 23.5°.

## 3. Leptons: factor 3 at the high scale

M_e = r(c S + mu_e + i[A]x), coupling ratio x_e/x_d free, 1% lepton theory error, best of three coupling pairs:

| c | 2 | 2.5 | **3** | 3.5 | 4 |
|---|---|---|---|---|---|
| χ² | 1357 | 350 | **2.4** | 116 | 809 |

- Pass 13007 had χ² 10 at v′. So proper running **improves** the fit. It needs x_e/x_d = 1.11 at L without the neutrino partners.
- Fine scan: c between about 3.0 and 3.2 is allowed (two nearby minima), below 2.9 excluded.
- **Control:** 48 random sets of lepton masses with the same freedom (eight simple factors, mu_e, x_e/x_d within a 10% prior, x_u = 0.55, x_d = 0.6). Data score 7.5; **2 of 48** are as good and 6 of 48 are below 8.2. So the chance is about 4 to 12%. The factor 3 is suggestive, not established. (Pass 13007 found 1 of 64 with less freedom.)

## 4. One direction for S: hypercharge

With partners in the 16 of SO(10), S along hypercharge couples as u : d : e = 1 : 1/2 : 3/2 (up to sign). This fixes both the factor 3 and r = 1/2.

| S along | needed x_d/x_u | x_e/x_d | χ² with a 10% prior on each difference |
|---|---|---|---|
| **hypercharge** | 1.10 | 1.07 | **7.2** |
| B − L | 1.50 | 1.04 | 31 |

(x_u = 0.55; neutrino partners included; 3% lepton theory error)

- So with hypercharge the couplings of all types agree within 7 to 10% at L. Differences of this size can come from thresholds at the unification scale; they were not computed.
- **Exactly one common coupling**, with r free, does not work: χ² 26 at best (1% error), 15 (3% error). m_tau/m_b is then about 5 to 10% off.
- The mediator of the family-blind mass mu is not identified: mu_e/mu_d must be 0.58 to 0.67. The simple directions give 5/3 (bare mass), −1 (B − L) and 1 (same as A), all excluded (χ² 660, 39, 140). This stays a free number.

## 5. Up quarks skip the vector exactly

M_u = S + i k [A]x, fitted with S, mu and A free:

| k | −0.5 | −0.1 | −0.02 | −0.01 | 0 | +0.01 | +0.02 |
|---|---|---|---|---|---|---|---|
| χ² | 2122 | 358 | 19 | 8.6 | **1.5** | 37 | 114 |

- The vector is absent from the up sector to better than about 1% (one side) and 0.4% (other side) of its size in the down sector. A pure T3R direction (k = −r) is excluded, so are B − L, singlet and hypercharge. **Not a small number: a symmetry is required.** Reason: the up masses have the strongest hierarchy, and any admixture fills in m_u and m_c.
- **Candidate from the parallel track.** See section 6.

## 6. Both directions come from one vacuum of the parallel track

The parallel track derived, from one rank-one vacuum v of its graph model, the projector P = 1/2 + T3R and the central generator 6Y = B + 3T of the unbroken algebra ([GRAPH_RECONSTRUCTION.md](../research/coherent_pencil_20261218/GRAPH_RECONSTRUCTION.md), f12c514e2, **their result and earlier than this pass**). It left open which operators the interaction uses, and it took |B| for the symmetric term. The fits above answer both questions from data. Independent check with plain Pati-Salam matrices (`toe_pass13011_vacuum.py`):

| partner | u | d | N | e |
|---|---|---|---|---|
| central generator (couples to S) | −4 | 2 | 0 | 6 |
| P (couples to A) | 0 | 1 | 0 | 1 |

- **Choice for S:** the central generator, not |B|. It gives r = 1/2 and the factor 3 with the **same** sign for d and e, so no absolute value is needed. χ² 7.2 against 31.
- **Choice for A:** P = 1 − (reduced state of v on the doublet index). It is an exact projector because v has rank one. The data limit any admixture of the other doublet direction to about 1%. This is the exact zero needed in section 5.
- **N gets neither.** That fits two earlier facts: no neutrino matrix built from S and A works (Pass 13008), and a real neutrino matrix is needed for the delta_CP values.
- **Strong CP fixes a sign.** The minus sign of the up charge flips det M_u. theta = 0 and not pi then requires S with signs (+,+,+) for (u, c, t). That branch fits equally well (χ² 7.21 against 7.20).
- **Open:** gauge symmetry also allows A to couple to the unit matrix, T and Q. Nothing yet forbids those terms. And mu_e/mu_d stays free.

### Comments on their wall

- The two sides of the wall are a left-handed and a right-handed doublet vacuum. Each alone keeps the 12 generators of the Standard Model. On the aligned wall only SU(3) × U(1) survives, so **the W and Z would get masses of the order of the wall scale**. If the wall is far above the electroweak scale, we cannot live on it without a further mechanism. The flavour result uses a single vacuum and does not need the wall.
- The charges 2/3, 1/3, 1 on the wall follow from Pati-Salam with unbroken colour and one neutral state. They are a consistency check, not new evidence.
- Their uncommitted work (18 scripts, all replayed here with identical output) contains a warped wall. It **softens their main objection** to gauge localization: in flat space any constant kinetic floor destroys the massless mode linearly with the volume, in the warped case the inverse coupling only grows like a logarithm (slope 0.09 for a floor of 0.01), as in ordinary running. Their planned note WARPED_RESPONSE.md was not written.

## 7. Correction to Pass 13010: no tension with the top mass

Pass 13010 ran the partner couplings with QCD only and found that the baryon asymmetry requires M_t ≤ 172.1 GeV. **That was wrong.** The couplings also damp themselves while many partners are active. Corrected:

| x at L = 3·10¹⁶ (fitted ratios) | 0.6 | 0.8 | 1.0 | 1.3 | 2.0 |
|---|---|---|---|---|---|
| x_n at 3·10¹⁵ GeV | 0.63 | 0.79 | 0.93 | 1.09 | 1.35 |
| x_u(v′) | 0.60 | 0.71 | 0.78 | 0.86 | 0.98 |
| M_t (54 / 45) | 172.65 / 172.70 | 172.55 / 172.54 | 172.48 / 172.44 | 172.39 / 172.35 | 172.29 / 172.24 |

- The asymmetry (x_n ≥ 0.95) now allows M_t up to about 172.47 ± 0.33, against 172.60 ± 0.27: **no tension**. The top mass no longer tests leptogenesis, and the prediction of M_t is robust: 172.2 to 172.7 for any x.
- **New tension instead.** x_n ≥ 0.95 with nearly equal couplings means x_d ≳ 1.1, where the fit is poor (χ² 15 to 25 instead of 6). Leptogenesis and the quark fit agree only if neutrino couplings are clearly larger than quark couplings.

## 8. Other results

- **nu_R decays as CP source:** the largest possible asymmetry per decay is 1.4·10⁻⁹ (Davidson–Ibarra bound at 1.4·10⁷ GeV), about a thousand times too small. Their masses are proportional to the light ones, so no resonance helps. Closed.
- **Proton decay by gauge bosons:** pattern μ⁺K⁰ : e⁺K⁰ : μ⁺π⁰ : e⁺π⁰ = 0.088 : 0.012 : 0.0012 : 1, from the fitted mixing. It is close to the minimal pattern without mixing, so it does not discriminate, and at M_U ≈ 3·10¹⁶ GeV the rate is out of reach. A signal at Hyper-K would speak against the model.
- **delta_CP** with the high-scale lepton mixing: 196° to 198° or 213° to 215° preferred (Δχ² ≤ 0.3), next 161° to 163° (1.3).

## 9. Limits

One loop only; 3% lepton error in section 4; neutrino masses fixed to the best case of Pass 13009; the Higgs portal quartic dropped (zero in Higgs Parity at leading order); thresholds at L not computed.
