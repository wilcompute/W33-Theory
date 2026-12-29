# Pass 13122

Read first: Life v0.6 (other track, 042c780a2). Its remark on the capped page counter is right: at the cap two pasts share one future.

Merged with Life v0.7 and v0.8 of the other track (12e68c4a0, 81bcfcca0): combined paper is v0.9, my claims are L70-L77. Their L62/L63 (exact clock identity on a line, no-go in this class for two or more dimensions) agree with the scope of item 5. Checked their visibility-deficit identity independently on four random spectra (agrees to 5 digits).

1. **Backward run (theorem + test).** Counter that never stops => every meeting invertible. 8/8 worlds (1024 places, 600 or 2600 rounds, mutations and wipes on) return exactly to their beginning, also past empty stores. `toe_pass13122_film.py`.
2. **First copier.** All places blank, one fair coin per place as dice seed: copiers by round 40 and mean level 4.8-4.9 in 6/6. Scope: copying is one symbol of the language.
3. **Census.** All 8! = 40,320 permutation laws on two 3-state cells fixing (0,0): 3/7 have a copier, 1/14 two; mean number for d states 2/(d+1).
4. **Two edges.** Skilled at the end (12 worlds each), wipe 0.23/0.24/0.25/0.26: evolved founders 12/12/10/0, simple founders 6/4/2/0. `toe_pass13122_cliff.py`. Loss rate fixed by hand; its evolution not tested.
5. **Time as longest chain of record-making meetings** (known idea: Myrheim; Brightwell-Gregory). On a line, event probability 0.003: ratios 0.98 0.92 0.81 0.62 0.46 0.22 at v = .2 .4 .6 .8 .9 .98 (sqrt(1-v^2): 0.98 0.92 0.80 0.60 0.44 0.20). Probability 0.3: 0.886 at v=.6. One space dimension only: grid cones are not round in more.
6. **Fall.** Event rate p e^{2ax}, T=2400, p=0.005: middle 213+-34 (212 predicted), 499+-36 (399 predicted, 2.8 sigma high). p=0.02: 283+-24, 518+-22, about 30% high. Soup with spent right half: ticks 111 alive, 103 border, 9 spent; border bulge -39+-6 to the living side (control alive -13+-9). Not shown: that anything moves along the chain, or that the slowing follows energy.
7. **Gap** of the local-clock law on legal cuts ~ 1/T^2, slowly lower with more places.

Fixed on the way: a parity error gave zero ticks in the first soup test.
