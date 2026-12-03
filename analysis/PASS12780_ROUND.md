# Pass 12780 round (Claude track)

Baseline 1f5e44bc2 (Pass 12779 addendum). We reviewed the other track's 12-02 c-f commits, including the gravity line: positive dual-prepotential spin-2 comparator, finite-field obstruction, symplectic penalty IR limit, and the E8/E6 x A2 reductions.

## 1. The minimal non-gauge phase set: two sites (`explore_pass12780_minphase.py`)
SM holonomies cannot touch the gauge-neutral hopping core (LLe^c, LQd^c, LQ-bar u-bar^c), because those operators carry identical SM charges. We added Z3 phases on s individual sites on top of every SM holonomy, exhaustively for s = 0..5:

| code | s = 0 (SM holonomy only) | s = 1 | **s = 2** | global Z3 optimum |
|---|---|---|---|---|
| balanced 15 | 7.1x | 28x (e^c) | **140x (Q#3, d^c#10)** | 140x (7/240) |
| original | 12.2x | 47x (Q#7) | **169x (e^c#0, d^c#12)** | 169x |

Full caging is therefore **SM colour flux plus two local phases**. The non-gauge ingredient is minimal.

## 2. The emergent gauge charge is the custodial left-right Cartan (`explore_pass12780_*`, inline check)
The code's logical Z3 charge, which is the emergent gauge charge, satisfies exactly **c = 2(T3_L + T3_R) (mod 3)** on all 15 sites. Neither c nor the triality check Q_4 is a mod-3 combination of SM charges (6Y, 2T3, colour, 3B, L, 1), because T3_R = Y - (B-L)/2 needs division by 3.

- **One fact, two earlier results.** T3_L + T3_R separates the bidoublet components (neutral 0, charged +-1). The charged-scalar theorem (Pass 12779) and the code's left-right twist are the same fact.
- **The emergent Z3 is neither the E6 centre nor the colour centre.** So the Pass 12779 E8 dictionary holds at the level of anyon categories (both D(Z3)) but **not** at the level of which microscopic Z3. This limit is now stated explicitly.

## 3. Nonperturbative simultaneous matter + hopping: qutrit Shor (`explore_pass12780_simultaneous.py`, `_shor_separate.py`)
The model has two 9-qutrit blocks with onsite drives on both and the link hopping, all at once, diagonalised exactly. It is 27 x 27 x 2187 = 1,594,323 states, built as a 49M-nonzero CSR matrix (Hermitian to 1e-16) and solved by LOBPCG from the 27 code states. The 27 lowest levels are fitted to the link H_eff = E0 - g_m(X_A + X_B + h.c.) - (J e^{i phi} Z_A Z_B^dag + h.c.).

The Shor hopping class is three block-phase representatives of equal amplitude, so the Z3 pattern omega^j on block j cancels it: 1 + omega + omega^2 = 0.
- **Separate (hopping-only) exact J with that pattern is zero to all orders** (|J| ~ 1e-15 at g = 0.1-0.25). The cage is exact and symmetry-protected, not merely leading-order.
- **Simultaneous, no phases, at g = h = 0.1:** g_m = 0.1246 (separate 0.1260) and |J| = 2.10e-3 (separate 3.59e-3). Matter suppresses hopping by 41% nonperturbatively, confirming the other track's sign. The fit rms is 1.8e-4.

**Running** (about 17 min per point): simultaneous caged vs uncaged at g = h = 0.1, 0.15, 0.2, 0.25. Because the separate caged J vanishes to all orders, any caged J in the simultaneous model measures purely how matter-hopping mixing breaks the cage, the analogue of interaction-driven breakdown of AB caging (Rydberg flat-band experiments). Results follow as an addendum.

## 4. Colour filtering as a design rule (`explore_pass12780_colourfree.py`, `_cf15_exact.py`)

| family | distances (3,3) | colour-free | best R | corr(coloured fraction, R) |
|---|---|---|---|---|
| 15-qutrit single extra check r = c - a (the 68 candidates) | 68 | 4 | 4.23 (colour-free) | -0.55 |
| 16-qutrit ancilla splits keeping all 4 invariants | 57 | 1 (8+6) | 6.04 (colour-free) | -0.89 |

**In both families the best code is colour-free.** Three equivalent colour-free 15-qutrit codes, with the extra check's conjugate logical a supported on a holomorphic triple (e^c L L, or the L Q d^c variants), keep all four holomorphic invariants. Exact two-block g_m/J is **4.22, 3.52, 2.20, 0.95** at g/Delta = 0.05, 0.1, 0.15, 0.2. **That is an SM-labelled code deconfined at equal penalties with 15 qutrits, no ancilla and no phases,** for g/Delta <~ 0.13 (8+6: 16 qutrits, up to 0.23). Pass 12777's balanced code used a different a, the other track's best by a preserved-representatives criterion, and has R = 0.98.

## 5. N-dressed triality RPV and the seesaw scale (`explore_pass12780_nudressed.py`)
The code allows L Q d^c only as L Q d^c N^n. With <nu-tilde^c> = v_N, lambda' ~ (v_N/M)^n. The one-loop lambda' neutrino mass (order of magnitude) is m_nu ~ (3/8 pi^2) lambda'^2 m_b^2 / m_susy, so m_nu = 0.05 eV needs lambda' = (2.7-8.7)e-4 for m_susy = 1-10 TeV. Then:
- **N^2 with M = M_GUT** gives v_N ~ (3-6)e14 GeV, which is the type-I seesaw scale for unit Yukawa (6.1e14 GeV; ratio 0.55-0.97);
- **N^1 with M = M_Pl** gives v_N ~ (0.7-2)e15 GeV (ratio 1.1-3.4).

If nu^c condenses at its own Majorana scale, the code-allowed RPV loop gives neutrino masses comparable to the seesaw itself. That predicts two comparable contributions with different flavour structure (the RPV one tracks m_b^2). Order-of-magnitude only.

## 6. Gravity: the finite-field obstruction is the characteristic-3 diagonal (`explore_pass12780_isotropic.py`)
The other track found that their positive spin-2 stiffness loses rank over F9 because some lattice momenta are isotropic (q.q = 0, q != 0). Chevalley-Warning guarantees isotropic *vectors* for any quadratic form in >= 3 variables over a finite field, but lattice momenta take only the values w^k - w^-k, so whether isotropic *lattice momenta* exist depends on (field, L).

Census of nonzero-q momenta with q.q = 0:

| field | d = 2 | d = 3 |
|---|---|---|
| F5 (L=4), F7 (L=3, 6), F13 (L=3, 4, 6) | 0 | **0** |
| F11 (L=5) | 0 | 24/124 |
| **F9, F27, F81 (every L >= 4 tested)** | 0 or some | **always > 0** (e.g. F9 L=4: 8/56, F27 L=13: 96/2196) |

The reason is one line: **in characteristic 3, every momentum with three equal-magnitude components has q.q = 3 q^2 = 0.** The 3D body diagonal is null because 1 + 1 + 1 = 0, and in characteristic p the d = p diagonal is null in general. That exactly reproduces F9 L=4: the 8 isotropic momenta are (+-k, +-k, +-k). **Ternary arithmetic in three spatial dimensions is the critical case;** other characteristics with small L avoid it entirely.

The colour cancellation 1 + omega + omega^2 = 0 (complex amplitudes) and the char-3 diagonal 1 + 1 + 1 = 0 (field arithmetic) are the same three-way cancellation. It helps in C (caging) and hurts in F3 (stiffness rank). A ternary gravity comparator should therefore carry its Z3 in phases, not in the field.

## Corrections and limits
- **E8 dictionary (Pass 12779 section 10).** The emergent Z3 is the custodial T3_L + T3_R, not the E6 or colour centre. The dictionary is categorical only.
- **"Unavoidable" isotropic momenta.** That is wrong for general fields. It holds for characteristic 3 in d = 3 because of the diagonal.

## References
- Chevalley-Warning theorem (standard).
- Henneaux-Teitelboim, gr-qc/0408101 (dual prepotentials), as used by the other track.
- Dorsner-Fajfer-Kosnik, arXiv:1204.0674 (S-tilde_1).
- Dreiner-Luhn-Murayama-Thormeier, hep-ph/0610026 (baryon triality, neutrino masses).

## 7. Addendum: the leanest deconfined SM code (`explore_pass12780_cf15_cage.py`)
The colour-free 15-qutrit code (extra check along e^c L L) has 7 gauge-neutral hopping representatives, relative rank 6 (caging capacity 3). Z3 link phases cancel the leading class sum from 0.946 to 0.081.

Exact two-block g_m/|J| at g/Delta = 0.05 ... 0.3:

| phases | 0.05 | 0.1 | 0.15 | 0.2 | 0.25 | 0.3 |
|---|---|---|---|---|---|---|
| none | 4.22 | 3.52 | 2.20 | 0.95 | 0.73 | 0.75 |
| **Z3** | **62** | **81** | **117** | **225** | **484** | **382** |

**15 qutrits, no ancilla, Z3 link phases: deconfined across the whole range by 60-480x.** As with all two-block numbers, the mixed matter-hopping term is excluded; section 3 quantifies that effect on Shor.

## 8. Addendum: finite-field spin-2 stiffness keeps both polarisations outside characteristic 3 (`explore_pass12780_spin2_field.py`, `_staggered.py`)
We evaluated the other track's positive stiffness K h = PhP - P tr(Ph)/2 (P = (q.q)I - qq^T, 6-dim symmetric h, 4 gauge directions) over finite fields, with both derivative conventions. The other track pointed out (2026-12-02i) that our first census used the centered q = w^k - w^-k, while their comparator is staggered, q = u^k - u^-k with u a primitive 2L-th root (analogue of 2 sin(k/2)).

| field | L | derivative | isotropic / nonzero | stiffness rank |
|---|---|---|---|---|
| F7 | 3 | staggered | 0/26 | **2 everywhere** |
| F7 | 3, 6 | centered | 0/26, 0/208 | **2 everywhere** |
| F13 | 2, 3, 6 | staggered | 0 | **2 everywhere** |
| F13 | 3, 4, 6, 12 | centered | 0 | **2 everywhere** |
| F5 | 2 | staggered | 0/7 | 2 everywhere |
| F9 | 2 | staggered | 1/7 (the (1,1,1) diagonal) | rank 1 there |
| F9 | 4 | staggered | **21/63 = their count** | rank 1 on 21 |
| F27 | 13 | both | 96/2196 | rank 1 on 96 |
| F81 | 2-10 | staggered | always > 0 | rank 1 there |
| F11 | 5 | both | 24/124 | rank 1 on 24 |

- **The staggered census reproduces their 21 exactly.**
- **The characteristic-3 diagonal argument (3 q^2 = 0) is convention independent,** and it already bites at L = 2 in F9 through the (1,1,1) momentum.
- **Fields of characteristic 5, 7 or 13 with small L keep both graviton polarisations on every lattice momentum.** A finite-field spin-2 comparator without rank loss therefore exists.

This complements their higher-derivative repair, which restores full rank mod 3 at fixed L, and their "complex cyclic qutrit register, not characteristic-three classical phase space" conclusion.

**Remark (curvature quantum).** The other track showed a rational spin-holonomy trace that is not an algebraic integer has infinite order. For a normal-plane rotation with rational cos(delta), as in any rational-length Regge cell, finite order forces cos(delta) to be in {0, +-1/2, +-1} (Niven), i.e. delta in {0, pi/3, pi/2, 2pi/3, pi} mod 2pi. Z3 holonomy realises exactly delta = 2pi/3: a finite (e.g. ternary) holonomy group can encode only these quantised deficits.
