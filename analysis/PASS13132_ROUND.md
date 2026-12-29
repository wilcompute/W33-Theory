# Pass 13132 (Claude track)

- order: containment of pasts from the table of shared marks; exact without loss; keep=.5 needs ~100-1000 copies. A first threshold rule (two humps) failed badly and was replaced by a test against the estimated keep.
- strip: 3+1 slices, N=6000 [9.3, 12.2, 14.2, 17.0, 17.0] at l=.2,.25,.3,.4,.5; density factor (N x2) 1.57 (edge 1.41) and 2+1 1.51 (edge 1.26): still too fast.
- exact: grid says flat within 3% from l=.2.
- uneven: capacity ~ events^p, p=(2/3)/(2-4q/sqrt6); learning time 9600/12450/18450/33000 rounds for 40x40/10x160/4x400/2x800.
- dice: only smearing .1 grows (12 of 13), spread .20, not smaller in a larger ring; .03, .3 fail always, raw 5 of 8.
- unseen: I+AB -> A,B 6/6; I+A -> 0/5; census 72/72 for programs <= 8 symbols, so generalisation is forced in this family.
