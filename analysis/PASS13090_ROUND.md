# Pass 13090: the model's gauge group is (SU(3) x SU(2) x U(1))/Z6 (minimal monopole one Dirac unit); the octonion chain ties the family number to the colour centre but allows N = 2, 3, 4, so it does not derive three families; J3(O)-triality families are inconsistent with the E6 content; the F4-scale inflaton must be a plateau (n_s ~ 0.96: fine for Planck, ~4 sigma below ACT DR6 combined); the brane axiverse spans 70 decades

Script: `analysis/toe_pass13090.py`, data `data/toe_pass13090.json`, test `tests/test_toe_pass13090.py`. PREDICTIONS.md (items 10, 11) and F1_MODEL.md updated.

## 1. The model's global gauge group

- Every SM piece of the E6 27 (the 16, 10 and 1) and 78 (the 45, including the X boson (3,2,-5/6), plus 16 + 16bar) satisfies t/3 + d/2 + Y in Z. Flux breaking keeps the E6 representation content, so **the Z6 acts trivially on the whole spectrum: Gamma = Z6.**
- **Prediction:** the minimal magnetic monopole carries one Dirac unit, with colour and weak centre flux, and there are no free fractionally charged colour singlets. A minimal monopole of 2, 3 or 6 units, or a free fractional charge, would exclude it.
- This turns the "missing datum" of Pass 13089 into a prediction.

## 2. Does the octonion chain fix three families? (No.)

- **The identity pairing.** In G2_1 > SU(3)_1 x Potts, the identity contains (1,0) and the pairs of a nontrivial colour Z3 primary (h = 1/3) with a nontrivial family Z3 primary (h = 2/3). Every colour centre charge must pair with a family charge, **so the family Z_N is the conjugate partner of the colour centre: |family Z_N| = N_colour.**
- **The general condition.** Without fixing the coset by hand, require G_1/SU(N)_1 = Fib x conj(Z_N). This needs c(G_1) = c(Fib) mod 8, so G in {G2, F4}.
- **The cosets:**

| G | N = 2 | N = 3 | N = 4 |
|---|---|---|---|
| G2 | 9/5 (SU(2)_3) | 4/5 (Potts) | — |
| F4 | 21/5 (Sp(6)_1) | 16/5 (SU(3)_2) | 11/5 |

**The chain ties N_family = N_colour but allows N = 2, 3, 4.** It does not derive three. An earlier version of this pass fixed the coset at c = 4/5 and found G2 with N = 3 as unique, which was circular and is corrected here.

## 3. J3(O), triality and families

- J3(O) = 3 diagonal entries + 3 octonions = 27. Under Spin(8) < F4, the 26 = 8v + 8s + 8c + 1 + 1, and triality permutes the three 8s.
- In this model each family is a full 27 of the visible E6, three copies from the P1 matter curve. The reading "three octonions = three families" (Dubois-Violette-Todorov) would put all families inside one 27, **which is inconsistent with the E6 content here.**
- Triality's Z3 lives in the hidden F4, not on the families. This is a genuine fork: one picture or the other, not both.

## 4. Inflation class at the F4 scale

| H (GeV) | V^{1/4} (GeV) | N* | plateau n_s = 1 - 2/N* |
|---|---|---|---|
| 1.7e4 | 2.7e11 | 49.0 | 0.9592 |
| 5.3e5 | 1.5e12 | 50.1 | 0.9601 |
| 4.6e7 | 1.4e13 | 51.6 | 0.9613 |
| 2.0e8 | 2.9e13 | 52.1 | 0.9616 |

- Hilltop p = 4 (n_s = 0.94) is excluded. **A plateau (Kahler-moduli-type) potential is needed, with r tiny automatically.**
- Data: consistent with Planck (0.9649 +- 0.0042).
- **Tension:** about 4 sigma below the ACT DR6 + Planck + DESI combination (n_s ~ 0.974 +- 0.003). If the higher n_s holds, low-scale plateau inflation at N ~ 50 is disfavoured. That is a real pressure point for this vacuum.

## 5. Brane-axiverse masses

Instanton actions S = 2 pi t rho with rho uniform in [0.1, 1] (an assumption) put the 24 Wilson-line axions at 10^8 down to 10^-62 eV, about 0.34 per decade. One random draw puts one axion in the supermassive black-hole superradiance window and none in the stellar window. The distribution, not individual masses, is the prediction class.

## Status

Not a theory of everything. New this pass:
- a concrete group-theory prediction (Gamma = Z6);
- an honest negative: the octonion chain does not derive three families;
- a fork with J3(O) family models;
- an inflation-class requirement under pressure from ACT DR6.
