# Pass 13116 — one beginning for neighbour-only laws; blank memory as food

Continues 13114/13115. Parallel work used: d87f84fd0 / 9d1be6b03 (reversible return counter, mu = 1/(ab), "not a permanent source of blank bits").

## 1. Theorem: at most one beginning, for neighbour-only laws (`toe_pass13116_local.py`)

**Theorem.** Let G be a graph on N qubits whose connected pieces all have at least three sites. Let H be a sum over sites and links of G of all Pauli words with real coefficients. For almost every choice of coefficients and almost every product state psi, no other product state has the same weights |<E_i|psi>|^2.

This closes the gap left in 13115 (local laws were a null set there). It covers chains and lattices in any dimension.

Proof.
1. *Complexify.* For x, y in (P^1)^N the numbers y^T P_i x (P_i the energy projectors), or equivalently y^T H^k x, define a map to P^(D-1). y = conj(x) gives the weights. Such points are Zariski dense, and so are real coefficients. It is enough to show that the fibre through a general (x0,y0) is one reduced point.
2. *One example suffices.* The fibres form a proper family with a section. If one member (also mod a prime) is a single reduced point, then so is the general member (semicontinuity of dimension and length).
3. *Three sites, exact.* On a path of three sites, in multidegree (1,2,3,4,5,6) the fibre ideal has rank 5039 in 5040 monomials. Codimension one means one reduced point. Found for p = 32749 and 30029, two laws each.
4. *Attach a site.* Let A satisfy the claim. Join a new site, without its own law, by a weak link eps*V. As eps -> 0 the projectors have the limit P_i x (1 +- n_i.sigma)/2, where n_i is the image of the local arrow of energy state i. Hence w(i,+-) = a_i b(i,+-). The sum over +- gives a_i, so A's state is fixed. The ratios give y^T(n_i.sigma)x / y^T x, which fix the new site's state if the n_i span space. They do: tr(sigma_a H^k) has rank 3 at the end and middle site of the path (exact, mod p), and any site of a connected piece lies on a path of three. Now use step 2 in eps. Repeat until G is complete. Different pieces: w_ij = a_i b_j, which fixes a and b. QED

Controls. With a law equal to its own mirror image (real H) the same computation gives **2**: the state and its mirror twin. For two sites it does not drop to one (60, 108). Numerical check of step 4: error 1.6e-3, 1.6e-4, 1.6e-5 for eps = 1e-2, 1e-3, 1e-4.

Not covered: exceptional states ("almost every", not "every"); laws with extra symmetry; parts with more than two levels. It does not say that a beginning exists.

## 2. What sets the weights? (`toe_pass13116_weights.py`)

- A list that holds a beginning is special. Random lists stay 8-26% away (total variation) from every product state, thermal lists 5-18%; the distance grows with N. True beginnings are found to 1e-11 or better. "Maximum ignorance" is therefore not the rule.
- "Longest history" (largest number of energy levels in play) is a rule that can be computed, but it is not a good selector. The best product state uses 100, 97, 92, 84, 76, 70% of the levels for N = 3..8 (typical 55 -> 40%). Runners-up are within 1-2%, and for N >= 7 almost every search ended in a different local optimum, so those best values are lower bounds. The winners sit at the middle of the spectrum (infinite temperature).
- Open: a rule that picks the weights.

## 3. Blank budget of the gravity counter (`toe_pass13116_budget.py`)

- Overwriting mu = 1/(ab) forgets 3.3 bits per update on a 16-step grid (7.3 bits on 256).
- **The counter does not need a supply of blank memory.** Order: clear mu from the old (a,b), move (a,b), write mu from the new (a,b). Then one register serves for ever: 5000 steps use 1 register and run back exactly; the naive order uses 5001. This answers the caveat in d87f84fd0 for any quantity that is a function of the present state. Blank memory is used up only by lasting records. (Toy: integer dynamics, exact arithmetic, not their full program.)
- Cosmic numbers. Blank memory inside the horizon 3.3e122 nats. Planck-cell updates in one horizon time 4.6e244. The allowed waste is 7e-123 nats per update, which is Lambda*l_P^2/4. One lasting record per cell of 5.6e-5 m would use up the budget. These are restatements of the horizon entropy and the known dark-energy length (Cohen-Kaplan-Nelson), not predictions; the factors depend on the volume chosen (4 pi R^4/3). What they add: a microscopic rule at the Planck scale must be reversible to about one part in 1e122. Share used today: about 1e-18 (Egan-Lineweaver entropy 3.1e104).

## 4. A second universe with the same list? (`toe_pass13116_second.py`)

Ising chains with free couplings and fields, fits from random starts, known relabelings removed.

| sites | data | laws | tries | exact fits | the original | others |
|---|---|---|---|---|---|---|
| 3, energies+weights | 14 unknowns, 14 numbers | 8 | 7356 | 1719 | 264 | 2 to 9 different ones in 6 of 8 laws |
| 4, energies+weights | 19 / 30 | 8 | 6040 | 87 | 87 | 0 |
| 4, energies only | 11 / 15 | 8 | 20587 | 548 | 548 | 0 |
| 5, energies+weights | 24 / 62 | 3 | 744 | 3 | 3 | 0 |

So a second universe exists when numbers and unknowns are equally many, and none was seen once there are more numbers. In this family the energies alone already fix the law at four sites. For 2 of 8 laws (weights) and 3 of 8 (energies) no exact fit was found at four sites, so these laws are untested. Searches, not a proof; general chains (13115) still have no successful random start.

## 5. Digital life with a task (`toe_pass13116_task.py`)

Reversible law, whole-genome copy (13115), plus five arithmetic instructions. Reward = the partner is blanked before the copy; nothing else. Targets: x, x+y, 2x+y, (2x+y)^x, (3x+2y)^x (xor). Control: the same amount of blank memory, handed out regardless of skill.

| world | runs | mean skill of working copiers, end (0-5) | copiers at top level, last half | share of copiers |
|---|---|---|---|---|
| reversible, food for skill | 5 | 3.9 - 4.3 | 74-81% | 22-26% |
| reversible, same food at random | 5 | 0.1 - 0.3 | 0% (1 copy) | 7-9% |
| overwriting law, food for skill | 3 | 0.2 - 0.3 | 0% | 26-31% |
| overwriting law, random | 3 | 0.2 - 0.4 | 0% | 26-30% |

Evolved winners beat the plain ancestor 5300-5700 to 280-730 copies.
**Under a reversible law blank memory is food, and paying for skill with it makes programs climb to the hardest task in 5 of 5 runs.** Under an overwriting law the same reward does nothing, because copying does not need blanks.

Limits. The task ladder and the reward are ours, and progress stops at the last rung. A background supply (30% of places per round) is needed: in two earlier versions without it copiers nearly died out and nothing climbed. Tasks rewarded with energy are known from Avida, and arXiv:2607.09211 (July 2026) finds copying and task solving evolving together in an overwriting soup. We have not found the reversible version with blank memory as the only reward, or the equal-supply control in it, but made only one search.

## Status against the goal
Proved: the state of a generic neighbour-only universe can have only one beginning. Not explained: why it has one, and what picks the weights. No new number of nature is predicted.
