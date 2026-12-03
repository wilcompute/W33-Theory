# Pass 12788 round (Claude track)

Baseline dde4e6574 (Pass 12787). No new parallel commits during this pass.

## 1. An internal tension, and its correction
- Pass 12783 showed that QCD's confining (centre-symmetric) holonomy performs colour filtering.
- Confinement is an infrared effect at Lambda_QCD ~ 0.2 GeV.
- Pass 12787 showed that below v_R ~ 1e10 GeV the code sector is already Higgsed by Delta_R (Z3 charge 1), whatever the caging.

**Correction to Passes 12783-12784:** in the regime where code deconfinement matters (above v_R), colour fields are weakly coupled and their holonomy is not centre-symmetric. QCD confinement cannot be the colour filter there; filtering must come from engineered link phases or the ancilla chain. The "emergent sector locked to QCD" statement and the QCD-scale GW hook (already closed for weak transitions, Pass 12786) apply only if the code sector were un-Higgsed at Lambda_QCD, which the left-right completion forbids. The confinement = colour-filtering identity remains true as group theory: the centre-symmetric holonomy is exactly the filtering one.

## 2. Pati-Salam versus left-right: colour filtering does not discriminate (`explore_pass12788_chain.py`, A)
In Pati-Salam, colour and lepton number are unified in SU(4) (lepton = 4th colour). The best order-3 SU(4) holonomy, acting on quarks and leptons, gives the balanced code a leading class sum of **1.017**, slightly below the SU(3) colour holonomy's 1.029.
- **My expectation that SU(4) cannot filter was wrong.** The 3 | N lemma (Pass 12782) forbids exact per-operator cancellation of colour orientations in SU(4), but interference between families still reduces the total.
- **Colour filtering therefore does not select between the Pati-Salam and left-right breaking chains.**

## 3. The quartic-zero portal-sign theorem (part B)
Two-field reduction of the neutral directions: V = lambda_1 x^2 + rho_1 y^2 + alpha_1 x y (x = |Phi|^2, y = |Delta_R|^2), tree matching lambda_1 = lambda_SM(v_R) + alpha_1^2/(4 rho_1). Copositivity requires alpha_1 > -2 sqrt(lambda_1 rho_1). With alpha_1 < 0 this reads alpha_1^2 < 4 rho_1 lambda_SM + alpha_1^2, i.e. lambda_SM(v_R) > 0.

**Theorem:** if v_R lies above the quartic zero (lambda_SM(v_R) < 0), the potential is bounded below only for a **positive portal alpha_1 > 0**. Numerically: 0 of 182,013 negative-portal samples with lambda_SM(v_R) < 0 are copositive; positive portals are.

Two-loop SM running puts v_R = 2.75e10 GeV, just above mu_0 ~ 2.5e10 GeV, so the code-motivated left-right completion **predicts a positive Phi-Delta_R portal**. (If v_R were below mu_0, either sign would do.)

## 4. Matter parity, strings and dark matter (part C)
Delta_R carries B-L = 2, so the Z2 matter parity (-1)^{3(B-L)} survives the breaking at v_R. Consequences:
- **Z2 cosmic strings.** Possible at v_R, with G mu ~ (v_R/M_Pl)^2 ~ 1.1e-18 (v_R = 1.3e10) to 5.1e-18 (v_R = 2.75e10). That is below LISA's reach (~1e-17) and in the range of DECIGO/BBO-class proposals. Order of magnitude; string stability not analysed.
- **Dark matter.** The same exact matter parity is the known mechanism that stabilises a scalar dark-matter candidate from a 16 of SO(10) when the breaking uses a 126 (Kadastik, Kannike and Raidal). The code + left-right picture inherits it.

## 5. Not executed this pass
- **Item 1** (sign-free SSE QMC off the RK point): the design is recorded in Pass 12787, and the build remains open.
- **Item 3** (a 45 + 126 proton band at v_R = 2.75e10): needs that model's full threshold spectrum; the literature window 1e34-1e35 yr (Pass 12787) stands.

## Corrections
- **Passes 12783-12784:** QCD confinement cannot be the colour filter in the physically relevant regime (above v_R); the QCD-locked statements are conditional on an un-Higgsed code sector at Lambda_QCD, which the left-right completion excludes.

> Revised in Pass 12790: given the Super-K bound and the strong tau_p-v_R anticorrelation across thresholds, v_R is most likely below mu_0 (median 4-8e9 GeV, P(v_R > mu_0) ~ 0.05); the positive-portal requirement, valid only for v_R > mu_0, is therefore disfavoured as a prediction.
