# Pass 13046: the full 60° rotation lifts to the twisted torus; an orientifold by the 180° rotation keeps three families only with paired momenta; the de Sitter window is 2% wide; the paper's lengths do not give the S hierarchy

Claude track, 21 December 2026. Follows [Pass 13045](PASS13045_ROUND.md). Script: `toe_pass13046.py`, data `data/toe_pass13046.json`.
No new parallel commits (the parallel track is paused).

## 1. Hexagonal symmetry and orientifold points on the twisted torus

On the lattice Heisenberg group Γ₁ (twist 1, the families' space):

| map | automorphism | order |
|---|---|---|
| P: (a,b,c) → (−a,−b,c), the 180° rotation | yes | 2 |
| R₃: the 120° lift of Pass 13045 | yes | 3 |
| R₆ = P∘R₃², the 60° rotation | yes | **6** |

So the **full G162 rotation (60°) acts on the twisted torus**, not only the 120° part. P fixes the four half-period points of the base.
The 120° rotation splits them into orbits of 1 + 3, and the half translations permute all four. These are the natural positions for
orientifold planes from P combined with reflections of other directions, as in the paper's OM5 construction. There are 4 of them, matching
the paper's count of four physical planes. Charge balance and the wall were not built.

## 2. What the orientifold projection does to the families

P acts on the K = +3 triplet with eigenvalues (+, +, −) (Pass 13038).
- **Projection by P alone** keeps 2 of 3 states, which would destroy three families.
- **With a second momentum**, P maps (n_u, mode) to (−n_u, P·mode), so each pair gives one invariant combination and **all three
  survive**. This is the parallel track's observation (ec4adb634) that the twelve modes reappear only with one unit of u or v momentum.

So the families must carry a second momentum. This is a requirement of the construction, not an option.

## 3. The de Sitter window

For V = x⁶(A − Bx + Cx²) with x = ρ⁻³ (the paper's eq. 4.19), a positive local minimum exists iff **1/4 < AC/B² < 49/192**
(numerical check: 0.2500 to 0.2550). The window is 0.005 wide, about 2%. The paper meets it with a specific flux set.

In a hexagonal version, an equal flux triple at τ = ω costs 2√3 = 3.46 per unit quanta², against 2.00 for the paper's pair at τ = i.
The quanta have to be re-chosen to land in the window again. Whether integer quanta exist for it is open.

## 4. The paper's lengths and our S hierarchy

The fitted S ratios are 1.90e−3 and 2.25e−3. Among all ratios of the lengths (4.25) and their squares, the best matches are F/X = 7.4e−4 and
Y/X = 4.9e−3, off by factors of about 2.5. Random log-uniform lengths over the same range match both targets within 10% in **22%** of trials,
so even a match would carry no weight. **No support for a geometric origin of the S hierarchy from these lengths.**

## 5. K4 crystal as mediator

The parallel's K4-crystal Green function is massless (G ~ 2/πr). As a mediator for the exchange mass it would give an order-one self term
(Pass 13043: ε = 0.58 at μ = 1). The fit needs a gapped crystal with μ ≳ 6 per lattice length. The zero diagonal of the K4 adjacency (the
pure-hopping form) is what makes the self term vanish. It must come from the absence of a contact term, not from the long-range Green
function.

## Status

- **Lifted:** the full 60° rotation.
- **Placed:** four orientifold fixed points (orbits 1 + 3).
- **Required:** a second momentum for the three families.
- **Window:** 2% wide, quanta to be re-chosen.
- **Negative:** the paper's lengths do not give the S hierarchy, and a match would not be significant anyway.

This is not a theory of everything.
