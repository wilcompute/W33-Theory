# Pass 13088: the chosen vacuum's QCD axion (1.33 neV) is inside DMRadio-GUT's range; axion dark matter there forces r < 1.3e-11 (a falsifiable prediction); the remaining five-brane has 74 moduli, 73 of them flat; the information-axiom minimum Fib x Z3 survives an extended scan; the lightest family needs a vanishing one-loop and an O(0.1) two-loop correction; photonic SUSY and Potts experiments added to the proposal

Script: `analysis/toe_pass13088.py`, data `data/toe_pass13088.json`, test `tests/test_toe_pass13088.py`. F1_MODEL.md and PHOTONIC_FIBONACCI_PROPOSAL.md updated.

## 1. The genus-24 five-brane's moduli

For C = 4S + 11E on F1 there are three kinds of moduli:
- 49 deformations (dim|C|);
- 24 Jacobian (Wilson-line) moduli, one per genus;
- 1 interval position, with its axion.

That is 74 complex moduli. Only the interval position couples to the F4 condensate (through the hidden gauge kinetic function), so **73 are flat at this order**. They need flux on the brane (worldvolume 3-form) or membrane instantons, neither computed. They are the largest remaining set of unfixed fields.

## 2. Im T as the QCD axion (vacuum t = 63.35)

| quantity | value |
|---|---|
| f | 4.3e15 GeV |
| m_a | **1.33 neV** (321 kHz) |
| g_a-gamma-gamma | 5.2e-19 (E/N = 0) to 2.0e-19 (E/N = 8/3) GeV^-1 |
| g_aNN | ~ 2e-16 GeV^-1 |

DMRadio-GUT targets GUT-scale QCD-axion dark matter over 0.4-120 neV. **m_a = 1.33 neV lies inside that range.** CASPEr-Electric phases II-III aim below about 1 neV with the EDM coupling.

## 3. Information axioms, extended scan

Scanned: SU(2)_k and SO(3)_k for k <= 10, Z_n and D(Z_n) for n = 2, 3, 5, 7, Ising, SU(3)_2, SU(3)_3 and D(S3), as products of up to three factors.

The lowest D^2 with universal braiding and an odd-prime qudit is **10.854: SO(3)_3 x Z3 = Fib x Z3 = SU(3)_2.** The other entries at this value differ only by the trivial factor SO(3)_1. The next options are 18.09 (Fib x Z5) and 21.71 (Fib x Z2 x Z3).

**The minimum is unique up to equivalence, and every minimal solution contains Fibonacci (golden) fusion.** Adding a "self-similar" axiom (a golden-ratio fusion rule) does not change the answer.

## 4. The lightest family

- The measured lightest/heaviest ratio is 4.3e-6. The one-loop factor 1/16 pi^2 = 6.3e-3 is **1500x too large**, so the one-loop contribution must vanish. This is a selection rule the bundle must supply; the P1 U(1) charge (2) of the lightest state is the natural candidate.
- The two-loop factor 4.0e-5 needs a coupling product of only 0.11.
- **Prediction (structural): the lightest family's mass is two-loop, with no one-loop piece.** Not yet derived from the bundle.

## 5. Photonic demonstrations

The proposal addendum specifies:
- **Experiment 3:** emergent supersymmetry on a 6-site ring (36 modes), with gap ratio target 5.42 at L = 6 (limit 6);
- **Experiment 4:** the Potts modular group (order 1440) on one photon's 6 modes, merging the Fibonacci and family-qutrit tests.

## 6. Extra: a gravitational-wave prediction

If Im T is the QCD axion and the dark matter (theta_i ~ 7.2e-3):
- **Isocurvature** (beta_iso < 0.038, PQ broken during inflation since f >> H) requires **H_inf < 8.8e8 GeV**.
- **Tensor ratio** therefore **r < 1.3e-11**.
- **Falsifiable:** LiteBIRD and CMB-S4 reach r ~ 1e-3. Any detection excludes this vacuum's axion-dark-matter scenario, or forces the axion to be a subdominant dark-matter component.
- It also points to low-scale inflation (H < 1e9 GeV), which the model must supply.

## Status

Not a theory of everything. New: the chosen vacuum now carries three observational handles: the axion at 1.33 neV (DMRadio-GUT), r < 1e-11 (CMB), and delta_CP near 180 degrees (Hyper-K, 13070). Open:
- the 73 flat brane moduli;
- the one-loop selection rule for the lightest family;
- low-scale inflation;
- dynamical gravity beyond the string graviton.
