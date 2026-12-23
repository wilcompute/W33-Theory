# Pass 13110: families, partners and Higgs doublets on one elliptic surface

**Setting.** E6 seven-brane on an elliptic surface S over a torus, chi(O_S) = 1, K_S = F. Flux alpha = P - O (B-L) and n (second U(1)). q, q^c, l, l^c see n, n - alpha, n - 2 alpha, n + alpha; net number n.F.

## Result
| field | class squared | number |
|---|---|---|
| q, q^c | -3 | 3, no mirrors |
| l, l^c | -7 | 4 + 1 conjugate = 3 families + one H_L and one H_R pair, no triplets |
| U | -8 | 3 pairs |
| (3,2,2) | -2 | 0 |

- **Explicit surface** (`toe_pass13110_explicit.py`): primes 31 and 43; 12 nodal fibres, exactly six sections disjoint from O (Groebner), Jacobian rank 18/18, so it lifts to characteristic zero.
- **Slopes** (`toe_pass13110_exact.py`): J = O + 86/69 F + p/2 + 10/23 (q+r), J^2 = 751/3174, min J.S = 17/69 on sections. Among the lattices tested (2A1, A2, 3A1, A2+A1, D4, A3, <2>+<4>) only n^2 = -3 on 3A1 and <2>+<4> passes. The values n^2 = -1, -5 fail on all of them, although they pass on sparser lattices (`toe_pass13110_surface.py`) for which no explicit surface is known.
- **Mirror count.** Slope zero and J ample exclude line and rank-two subbundles of degree >= 0 in the rank-3 push-forward; a generic flat twist removes the rest. The former assumption of semistability is needed only for the leptons.
- **Not proved:** J > 0 on multisections with C.F = 2, 3, 4. The crude bound C^2 >= -C.F cannot decide it, because n itself has C.F = 3, C^2 = -3 and slope zero.

## Two obstacles
1. **Coupling of rank one.** q Ubar Hbar needs one phi-type mode. Counts (A-type, phi-type): q (2,1), q^c (2,1), U (3,0), Higgs (1,0). Only one family couples at leading order. The fit uses a family-independent coupling.
2. **A Higgs pair becomes heavy.** For the adjoint field a(B-L) + c X the charges are U: 2a, l: c - 2a, l^c: c + a. H^1(D) -> H^1(D+K) is onto (fibre degree 3), so a pair is massless only if its charge vanishes. Both vanish only for a = 0, when U is massless.

E7: three D, D^c, Delta (class beta = alpha - n - n2, beta.F = -3); 29 lattices with n^2 = -3 have allowed slopes. D D^c has charge 2 beta, absent from the adjoint 133: massless. E8 allows the term; not worked out. This corrects the scope of the earlier sentence that the mechanism cannot give three D: that holds for flux of degree zero on the fibres.

## The other items
- **Threefold partners:** supersymmetry breaking would need masses of 10^12-10^17 GeV with three different values, i.e. supersymmetry broken at or above that scale. Dropped. Instantons are not excluded and not computed.
- **Wider bundle search** (`toe_pass13110_monads2.py`), 6 -> 2 on (2,2,3): 19994 with the right index, 7641 anomaly-allowed, 0 mirror-free (maximal-rank estimate). Stability was not tested.
- **Steps from the point formula** (`toe_pass13110_points.py`): (f(p_1), f(p_2), f(p_3)) has rank 3 on the 26 invariant quintics in 8 of 8 cases: 2 pi is possible, not predicted.
- **Parallel commits:** README and matter notes of 19a975c99, 200e3b807, 6602083e5 read, not the rest. They prove that the orbit exchanges at branch points happen at regular stable bundles, and find ten genuine singular members, each with one orbit on the quintic (f(p_a) = 0). Those are the points where our coupling 1/f(p_a) diverges.
- **Prior art:** arXiv:2608.14844 (E7/E6 flux breaking) was searched only in part; the explicit examples found there are on rational surfaces. No match found, which is not proof of novelty.
