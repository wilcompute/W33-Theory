# Pass 13006 — One tensor and one vector: a shared heavy-partner matrix fits all ten quark flavour numbers with nine, where 60 random data sets fail; it does not work for leptons

Claude track. Scripts `analysis/toe_pass13006_*.py`, data `data/toe_pass13006_*.json`, test `tests/test_toe_pass13006.py`. All inputs at v′ ≈ 9·10¹⁰ GeV with published running masses (Pass 13004).

**Status in one line:** a compact quark flavour candidate that fits inside the existing frame (parity, universal seesaw, SO(3) families) and replaces the CP² points for quarks. It makes one prediction, already satisfied. It is not a theory of everything.

## 1. The result

Give every heavy partner matrix the same two ingredients, a real symmetric S and a real vector a:

    M_f = mu_f + g_f S + i k_f [a]x ,   light masses = M_f^-1 ,   f = u, d

This is what SO(3) families with spontaneously broken CP allow at lowest order. The idea of S + i[a]x with real couplings is **not ours**: Chang and Keung, [hep-ph/0312139](https://arxiv.org/abs/hep-ph/0312139) (2003), used it to remove strong CP at tree and one-loop level, and left the masses for later. New here, as far as a search of the corpus and the web shows: putting it in the universal seesaw and testing it against the masses and the CKM matrix.

| shared form used for | χ² (9 numbers for 10) |
|---|---|
| **both heavy matrices (light = inverse)** | **0.01** |
| up heavy, down direct | 2.1 |
| up direct, down heavy | 1299 |
| both light matrices directly | 2744 |

- **Setting S1, S2, a1, a2, a3 or mu_d to zero gives χ² > 1500.** *Corrected in Pass 13007: k_u = 0 had not been tested. It gives χ² 1.5, so one number can be dropped.*
- **Control:** 60 random CKM matrices with the real masses. None gives χ² < 1, one gives 2.6, the rest > 7. So chance is below about 2% for one version and a few per cent after four versions. The random matrix that came closest had |V_us| = 0.2245: the model effectively contains the 1968 relation.
- **Exact top mass formula:** the seesaw limit is not valid for the top. Using the exact light states moves only one eigenvalue; χ² stays 0.01 for x/y_t from 1.01 to 3.

**Leave-one-out predictions** (each from the other nine; discrete branches):

| left out | measured | branches |
|---|---|---|
| \|V_us\| | 0.2252 | 0.2143, 0.2191, **0.2254 ± 0.0019**, 0.004, 0.0043, 1 |
| γ | 65.3° | ±19, ±44, **±64.7 ± 5.2**, ±75.5 ± 4.7 |
| \|V_ub\| | 0.00378 | 0.0022, 0.0026, **0.0036 ± 0.0013**, and others far away |
| \|V_cb\| | 0.0421 | **0.0438 ± 0.015**, 0.060, 0.072, and others |

These are one prediction seen four ways, not four. The γ match alone is weak: the branches with their errors cover about 40% of the circle. The |V_us| match is the strong one.

## 2. Leptons: the strict version fails

With the same S and a, charged leptons add three numbers for three masses, so their mixing is fixed (eight solutions).

- Neutrino masses diagonal in S (a Majorana mass cannot contain an antisymmetric a): sin²θ12 ≤ 0.06, sin²θ13 ≤ 0.007. Excluded.
- Adding a·aᵀ: χ² > 1000. Adding S² as well: 189. Excluded.

This was tested at the best quark point only, not along its error range. **Leptons need a further source.** The symmetric product of S with a·aᵀ was not tried.

## 3. How it was found

All 819 inequivalent pairs of Hermitian matrices with entries zero, real or imaginary, and at least two predictions, were fitted. None with three or more predictions works. Three with two predictions do: χ² 0.98, 2.2 and 4.7. The first two have **only imaginary off-diagonal entries**, i.e. diagonal + i × vector, and that pointed to section 1.

- The textures by themselves are weak evidence: 1 of 20 random data sets has a better best fit and 3 of 20 are below 2.3. None of the 20 has three fits.
- **Correction during the work:** the first solver missed the best texture on some starts. It was replaced by one with exact derivatives that finds the same minimum from 8 of 8 seeds, and all numbers here come from it.
- With the down-type texture for charged leptons and any real neutrino matrix, δ can only be 12 ± 2, 43, 132, 173 or their mirrors **187, 228, 317, 348** degrees. 187 and 228 agree with data (Δχ² 0.3 and 1.0).

## 4. Other ideas tested

- **"No interference" rule** (|V_us|² = |V_ub/V_cb|² + |V_td/V_ts|², the two paths add like probabilities). Bayes factor 6, against 22 for α = 90°: not better. Applied to leptons it requires δ = 277° or 83°, Bayes factor 0.3 to 0.5: mildly disfavoured.
- **Relation search:** 855 simple formulas among ten flavour numbers. Best: |V_us| = √(m_d/m_s). But random numbers produce something as good in 19% of cases. **Found by search, the 1968 relation would not be significant;** its weight comes from having been proposed first. The Bayes factor 254 of Pass 13005 has no such penalty. Slight overall excess of relations (p about 3 to 8%).
- **δ–Σm_ν link with cosmology** (half-Gaussian approximation to the published limits, CP² points): with ΛCDM, δ = 180°–210° is disfavoured by Δχ² of 4 to 7 and 240°–270° is preferred. With evolving dark energy the difference is 2 or less.
- **Top mass:** with the FLAG 2024 + PDG 2024 combination α_s = 0.1181 ± 0.0007 ([arXiv:2411.04268](https://arxiv.org/abs/2411.04268)) the prediction becomes **172.49 (54) or 172.90 (45) ± 0.33 GeV**, against 172.60 ± 0.27. It was ± 0.40.

## 5. What it means for the frame

The parity solution of strong CP, the universal seesaw and SO(3) families were already there for other reasons (Passes 12975 to 12999). Section 1 uses exactly these and needs no points on CP². For quarks this is more economical than the CP² model. Still put in by hand: nine numbers, the potential for S and a, and everything in the lepton sector.
