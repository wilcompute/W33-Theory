# Pass 13065: the wall group matches G162/centre in order and element-order spectrum, but is not the same matrix group (correcting Pass 13048)

Script: `analysis/toe_pass13065.py`, data `data/toe_pass13065.json`.

| group | size mod phases | element orders 1 / 2 / 3 / 6 |
|---|---|---|
| wall group <D, S, C, J> | 54 | 1 / 9 / 26 / 18 |
| G162 from its definition <D, S, diag(1,w,w), J> | 54 | 1 / 9 / 26 / 18 |

The spectra are identical. But diag(1,w,w) is not in the wall group, C is not in G162, and the two sets differ.

**Correction to Pass 13048:** 'generate exactly G162/centre' is an overstatement. Same order and same element-order spectrum: yes. Same matrix group: no. Isomorphism or conjugacy (a different embedding): open. The draft is corrected.

Next: test isomorphism (invariants such as the derived subgroup and the centre, or an explicit search for a conjugating unitary).

**Update (Pass 13066):** the two groups are conjugate by a qutrit Clifford unitary (54 of 216 elements), so the identity holds up to a change of family basis. See [Pass 13066](PASS13066_ROUND.md).
