# Pass 13082: corrected spectral-cover integrality (Passes 13080-81 imposed the wrong parity); three-family E6 covers with smooth, reduced matter curves exist on F0, F1, F2 and every del Pezzo dP2-dP8; the hidden sector closes with the corrected parity (12 completions on F1); family charges (0,1,2) with O(1) coefficients make the measured step ratio typical; five-brane moduli; the cover meets the torsion singularities; a seven-strand experiment target

Script: `analysis/toe_pass13082.py`, data `data/toe_pass13082.json`, test `tests/test_toe_pass13082.py`.

## 0. Correction

The FMW integrality condition depends on whether the bundle rank n is odd or even:

- **n odd:** lambda in Z + 1/2, with **no** condition on eta.
- **n even:** lambda in Z with eta = c1 mod 2, or lambda in Z + 1/2 with c1 even.

Re-derived from the integrality of c1(N) = n(1/2 + lambda) sigma + (1/2 - lambda) eta + (1/2 + n lambda) c1. Consequences:

- Pass 13080 imposed eta = c1 mod 2 on the SU(3) cover. Its "unique solution" (F1, eta = 8S + 9E) came from an over-restricted scan and is **withdrawn as unique**.
- Pass 13081's hidden SU(2) used lambda in Z + 1/2, which is wrong on F1 (c1 odd). It is redone in section 6.
- Pass 13081's caveat (non-reduced matter curve 2S) applied only to 8S + 9E and is avoided below.

## 1. Three families with smooth matter curves

The index is N = lambda D.(D + 3c1), with D = eta - 3c1 the matter-curve class. For nef D != 0, D^2 + 3 c1.D >= 3. So **three families need either D a (-1)-curve (index 2, lambda = 3/2) or D a conic class (D^2 = 0, c1.D = 2: index 6, lambda = 1/2).** Both are smooth rational curves.

| base | eta | lambda | matter curve D |
|---|---|---|---|
| F0 | 6S + 7E or 7S + 6E | 1/2 | a ruling (P1, D^2 = 0) |
| F1 | **7S + 9E** | 3/2 | S, the (-1)-curve |
| F1 | **6S + 10E** | 1/2 | E, a fibre |
| F2 | 6S + 13E | 1/2 | E |
| dP2, dP3, dP5, dP8 | 3c1 + (-1)-curve, or 3c1 + (H - E1) | 3/2 or 1/2 | (-1)-curve or conic |

In every case eta is nef and the hidden room 12c1 - eta is nef. **Three families with a smooth P1 matter curve are generic across del Pezzo and Hirzebruch bases.** Every three-family solution has its families on a P1, so the spin-1 / U(1) charge (0, 1, 2) structure of Pass 13081 is universal here.

## 2. Is the measured step ratio natural?

Take Froggatt-Nielsen-type Yukawas Y_ij = c_ij eps^{i+j} with the P1 charges, c_ij log-normal(0.5) with random phases, and eps fixed per sample by step1 = 6.269 (4000 samples):

- The step ratio has median 1.04 and 68% range [0.71, 1.33].
- 93% of samples lie further from 1 than the measured 0.973.

**The measured hierarchy is typical of the P1 charges with O(1) coefficients: natural, but not predicted.** The sharp predictions (the pole Higgs, 1.11) fail (13081).

## 3. Five-brane moduli

- **On the base curve 4S + 6E** (13081 completion): genus 9, so 9 U(1) vectors and 24 deformation moduli.
- **On fibres:** each fibre-wrapping five-brane brings one U(1) (genus 1) and 2 + 1 position moduli. The completions need 73-112 of them.
- **This is the price of the hidden sector: about 100 extra U(1)s and about 300 brane moduli, none stabilised.** It is a real cost. A hidden bundle with larger instanton number would reduce it; that requires a G2 or F4-preserving bundle beyond the index-3 SU(2).

## 4. The visible cover on the torsion locus

The cover 3 sigma + eta meets the type-IV singular curve (over a3 = 0, class 3c1) in eta.3c1 points:

| eta | 8S + 9E | 7S + 9E | 6S + 10E |
|---|---|---|---|
| intersection points | 78 | 75 | 78 |

Since the intersection number is positive, every such cover passes through the singular fibres. **Putting the family bundle on the Z3-torsion threefold requires the bundle on the resolved space; it is not automatic.** Open.

## 5. Seven-strand experiment target

Braid word (1, 1, 2, -3, 4, 6, 6, -5, 2, 3) on 7 strands:

- 2 crossing gates, register dimension 21, so 42 settings;
- exact bracket 0.11803 + 0.36327i, equal for the truncated and full Temperley-Lieb representations;
- about 3 s per setting at 1e6 pairs/s (13081).

## 6. Hidden SU(2) with the corrected parity (F1)

The index-3 short-root embedding has commutant F4 x SU(2). lambda in Z and eta_W = c1 mod 2 give **12 completions**. Examples:

| visible eta | eta_W | lambda | five-brane base | fibres |
|---|---|---|---|---|
| 7S + 9E | 4S + 7E | 0 | 5S + 6E | 103 |
| 7S + 9E | 4S + 9E | +-1 | 5S | 73 |
| 6S + 10E | 6S + 7E | +-1 | 5E | 88 |

## Attempted, not included

A central charge for the golden chain from entanglement. The extraction failed its own Ising control (c = 0.29-0.34 instead of 0.5, with or without the anyonic quantum-dimension term), so no Fibonacci value is reported.

## Status

Not a theory of everything. New: three-family E6 with a smooth P1 matter curve on many bases, a corrected hidden sector, and the measured hierarchy shown to be natural for the P1 charges. Costs and open items:
- about 100 five-brane U(1)s;
- the bundle on the torsion threefold;
- the light-family coefficients;
- gravity dynamics.
