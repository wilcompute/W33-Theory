# Pass 12777 round (Claude track)

## 1. Consistent couplings: class sums on both sides (`explore_pass12777_twoblock.py`, `_classratio.py`)
Representatives of one logical class differ by stabilizers, so they implement the same logical operator and their amplitudes add. Pass 12769 summed C_m over the B-class but took C_J per representative, and quoted the C_J spread as a range. That mismatch inflated every g_m/J since Pass 12769.

**Exact two-block J.** Model the hopping error as the same single-site shift on both blocks of a link, so each violated S_A check costs 2Delta. The problem then reduces exactly to cosets F_3^n / rowspace(S_B): 3^5 states (original), 3^6 (balanced), 3^6 (8+6). The exact J sums every representative automatically. At small g it agrees with the perturbative class sum to 11-30 %.

Leading-order ratio R = C_m(class) / C_J(class):

| code | dA = dB | hopping class size | R | deconfined (R > 2.61)? |
|---|---|---|---|---|
| ternary Golay [[11,1,5]] | 5 | 66 | **16** (= 2^(d-1), self-dual) | yes |
| qutrit Shor, hopping = block phase | 3 | 3 | 36 | yes |
| qutrit Shor, swapped | 3 | 27 | 0.44 | **no** |
| balanced SM (r = c - a), 15 qutrits | 3 | 16 | **0.98** | **no** |
| local 8+6 balanced SM, 16 qutrits | 3 | 4 | **6.04** | **yes** |
| best ancilla-chain partition found (pieces <= 4) | 3 | 1 | 32.7 | yes, but keeps no holomorphic invariant at weight 3 |

For a self-dual CSS code, C_m and C_J sum over the same supports with penalties Delta and 2Delta. Each of the d - 1 denominators then doubles, so R = 2^(d-1) exactly; Golay's 16 confirms it.

Exact g_m/J over g/Delta = 0.05-0.5:
- **Original SM code:** at most 0.37, never deconfined.
- **Balanced 15-qutrit code:** 0.58-1.05, not deconfined.
- **Local 8+6 code:** 5.6-5.9 up to g/Delta = 0.15, falling below the band at g/Delta ~ 0.23. Deconfined for g/Delta below about 0.23.

**The working SM-labelled deconfined vertex code is therefore the local 8+6 code.** The ancilla chain does two jobs: it makes the long check local, and it shrinks the hopping class from 16 representatives to 4. In the random search, every balanced partition with pieces of 5 or fewer sites has R > 2.61. With pieces of 7 or 6 sites, only 14/39 and 31/39 do.

## 2. Exact baryon-number protection (`explore_pass12777_baryon*.py`)
Each untwisted check gives every site a Z_3 charge Q_k(i) = c_i b_k(i), and a monomial is code-allowed iff all four charge sums vanish mod 3. We classified **every** operator v in {-1, 0, +1}^15 (3^15 = 1.4e7: each site absent, present or conjugated):

| code | gauge-neutral | code-allowed | allowed with Delta B != 0 |
|---|---|---|---|
| untwisted | 18327 | 1107 | **0** |
| w4, w5 twists (electroweak) | 18327 | 1107 | 0 |
| w1, w2, w3 twists (colour) | 18327 | 1107 | 746 (|Delta B| = 1: 512, 2: 200, 3: 32, 4: 2) |

The untwisted code conserves baryon number exactly on everything it allows. The protection comes from the three colour-sign checks: drop one and the 3-field Q-bar Q-bar d^c becomes allowed, along with the dimension-6 proton-decay operators u^c u^c d^c e^c and Q Q u^c e^c. The check charges are not mod-3 linear in (6Y, 2T3, colour Cartans, 3B, L, field count), so this is not an ordinary field symmetry. It acts on gauge-neutral operators exactly as Delta B = 0.

## 3. Potts
Width-3 series, with 3x5 now complete (1.4e7 states, 5.4 h): g*/J = 2.559 (3x3), 2.614 (3x4), 2.629 (3x5); steepness 0.369, 0.353, 0.340. The crossover converges to about 2.63-2.65 J and the steepness keeps falling, so there is still no first-order sharpening at V = 15 (correlation length > 5 sites if the transition is first-order). Deconfinement thresholds should use g*/J ~ 2.65; the local 8+6 code (R = 6.04) is unaffected.

## 4. Phase-field transfer protocol on the full model (`explore_pass12777_protocol.py`)
Full 531441-state Trotter evolution from the product state |f_a>, with fields lambda = -0.02 x [link = 0] on links 4, 1, 7 and -0.04 on link 10, over the window t <= 1900:

| run | dt | max P_b | t at max | two-qutrit gates | error per gate for 50 % success |
|---|---|---|---|---|---|
| with fields | 0.2 | **0.851** | 1740 | 2.78e5 | 2.5e-6 |
| with fields | 0.4 | 0.582 | 1890 (edge of window) | 1.51e5 | 4.6e-6 |
| bare | 0.4 | 0.503 | 1900 (edge of window) | 1.52e5 | 4.6e-6 |

- The fields lift transfer from about 0.5 to 0.85 on the full model. The H_eff prediction was 0.98; the gap is dressing outside the flat manifold plus Trotter error.
- At dt = 0.4 the Trotter error detunes the resonance again, so dt = 0.2 is required.
- The error budget, 2.5e-6 per two-qutrit gate, is about 3 orders of magnitude beyond current qutrit hardware (1e-3 to 1e-2). The multiplet splitting is a classical-simulation result, not a near-term experiment, unless an algorithmic shortcut cuts the gate count by about 10^3.

## Corrections
- **Pass 12769 onward (couplings):** C_J must be the class sum, not the per-representative value. Consequences:
  - Pass 12774: qutrit Shor in the swapped orientation is not deconfined (R = 0.44). Golay is deconfined with R = 16, not 292-1703.
  - Pass 12775 section 6 and Pass 12776 sections 1 and 3: the other track's balanced 15-qutrit code is **not** deconfined (R = 0.98; exact 0.58-1.05).
  - The Pass 12776 gadget table's "deconfined: all" holds only for pieces of 5 or fewer sites.
  - The Pass 12776 crossover for the original code (g/Delta 0.19-0.42) is withdrawn: with class-sum J the original code never reaches the band (exact max 0.37 at g/Delta <= 0.5). Pass 12773's qualitative conclusion (SM code Higgs-side) stands.
- The 8+6 local code survives every correction (R = 6.04; exact deconfined for g/Delta below about 0.23).

> Corrected in Pass 12778: dropping one colour check admits only Delta B = +-3 operators; baryon number mod 3 is carried by the electroweak-bit check Q_4 (baryon triality). Delta B = 1 operators appear only under colour twists, which move c.
