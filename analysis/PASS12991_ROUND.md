# Pass 12991 — One small isospin-odd coupling at one point gives all quark mixing, and a neutron EDM of about 3·10⁻²⁷ e·cm

Claude track. Scripts: `analysis/toe_pass12991_{loops,isospin}.py`. Data: `data/toe_pass12991_*.json`. Test: `tests/test_toe_pass12991.py`.

Setup: families on the flux-3 sphere, three shared mass points, six sizes fixed by the six quark masses, three free angles. Assumed errors: 1% on |V_us|, 3% on |V_cb|, 5% on |V_ub| and |V_td|, 0.05 on sin δ.

| correction to the universal coupling | extra numbers | χ² |
|---|---|---|
| none | 0 | 595 |
| running between partner masses, leading logarithms, seven coupling choices | 0–2 | 607–696 |
| at the lightest-partner point, equal for up and down | 1 | 376 |
| same point, down only | 1 | 29 |
| same point, up only | 1 | 17 |
| **same point, opposite for up and down** | **1** | **1.5** |

**Best fit:** s = 1.9%; points separated by 35° and 97°, with relative azimuth 24°. It gives |V_us| 0.226, |V_cb| 0.0425, |V_ub| 0.0040, |V_td| 0.0092, sin δ = 0.95.

- **Counting.** Four parameters (three angles, s) for five numbers, of which four are independent by unitarity. The mixing is therefore fitted, not predicted. What is non-trivial: all angles are ordinary, one 2% number replaces the nine parameters of Pass 12990, and the three alternatives with the same number of parameters fail.
- **Why running fails.** It corrects along partner mass eigenstates, which barely rotates the quarks. A coupling localised at the point does.
- **Prediction: |d_n| ≈ 3·10⁻²⁷ e·cm** for this solution, from the two-loop formula of [arXiv:2610.39697](https://arxiv.org/abs/2610.39697) with partner masses set at 0.76 v′ and 79 v′. Present limit 1.8·10⁻²⁶; n2EDM aims at about 10⁻²⁷. Gauge terms are estimated, so this is an order of magnitude. Only the best fit was evaluated, not the spread.

**Assumed, not derived:** the opposite sign. An operator at the point odd under the exchange of up and down partners would give it. Deriving it, and the size s, is the next step. Not a theory of everything.
