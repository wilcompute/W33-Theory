# Pass 12755 (Claude track): the AS no-go has no gap; a {5,4} hyperbolic qutrit code; discrete black holes; the window is open; one-page summary

- **Script:** `analysis/explore_pass12755_round.py` → `data/explore_pass12755_round.json`.
- **Tests:** `tests/test_toe_pass12755.py` (3 pass).
- **Summary:** `analysis/TOE_SUMMARY_ONEPAGE.md`, with a "What's settled" section added to the page.

## 1. A partner that mixes with the top
- **Structure:** for y′ Q̄_L H̃ T_R, the Yukawa row Y = (y_t, y′) obeys β_Y = Y[(9/2)|Y|² − G], with identical G because t_R and T_R are both (3,1,2/3).
- **RG invariance:** y′/y_t = 0.319149 stays 0.319149 over 35 e-folds.
- **No effect on λ:** λ depends only on |Y|² and matches the single-Yukawa run exactly (−0.087994).
- **Consequence:** asymptotic safety fixes only |Y|, which is set by the top mass, so there is no lock. But the mixing partner cannot move the quartic zero (only O(y′²v²/M²) threshold effects).
- **Verdict:** the programme requires the "second-top" structure, which is exactly the case asymptotic safety excludes. **The no-go has no gap.**

## 2. A genuine {5,4} hyperbolic qutrit HaPPY patch
- **Patch:** 11 AME(6,3) tiles (centre, 5 edge neighbours, 5 vertex neighbours) and 15 bonds, giving 36 legs: 25 boundary and 11 bulk. It is a pure stabilizer state.
- **Reconstruction:** the centre is recoverable from **12/25** contiguous boundary legs.
- **Interval entropies** (mean, log 3 units): S(L) = L up to L = 7, then 7.6, 8.2, 8.8, 9.4, 10.0. The slope drops to 0.6 per leg, which is the onset of the hyperbolic saturation, though the patch is too small to show the log law.

## 3. Discrete black holes
The bulk legs of the remaining tiles are put in a pure state (Z measurements).

| configuration | horizon legs | S(boundary) |
|---|---|---|
| no hole | 0 | 0 |
| central tile removed | 5 | **5 log 3** |
| centre and edge ring removed | 10 | **10 log 3** |

- **Verdict:** S(boundary) = S(horizon) = the number of horizon bonds × log 3. This is a discrete Bekenstein–Hawking law with 1/4G = ln 3 per bond.

## 4. The decisive window against current limits
- **Limits:** CMS Run 2 excludes a singlet T below 1.48 TeV (as quoted in ATLAS 2605.28538). No Run 3 vector-like-quark pair limit was found.
- **Window:** 1.48–2.5 TeV is open, with floors from 0.428 down to 0.398. HL-LHC can discover most of it (pair reach about 2–2.3 TeV), and FCC-hh can measure y′ there.

## 5. One-page summary
`analysis/TOE_SUMMARY_ONEPAGE.md` lists what is settled, what is open, and which notes are ready. The page gained a matching "What's settled" section.

Sources: ATLAS 2605.28538 (quoting CMS 1.48 TeV); CMS 2610.03489; ATLAS 2307.07584; Han et al. 2302.14642; HaPPY 1503.06237.
