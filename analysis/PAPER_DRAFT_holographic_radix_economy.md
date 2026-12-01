# Holographic radix economy: perfect-tensor codes count bonds, so qutrits maximise boundary information per unit local dimension

*Draft (Claude track, Passes 12749–12759). Code: `analysis/qudit_stab.py` (a prime-d stabilizer engine) and `analysis/explore_pass127{49..59}_*.py`; data in `data/`; figures in `analysis/figures/`. Not submitted.*

## Abstract
- **Construction:** we build {5,4} hyperbolic perfect-tensor (HaPPY-type) codes, up to 201 tiles and 355 boundary qudits, from AME(6,d) graph-state tiles for d = 2, 3, 5, using an exact GF(d) stabilizer engine.
- **Radix-agnostic in bond units:** boundary interval entropies follow a logarithmic law. The effective central charges, c = 6.61 ± 0.31, 6.81 ± 0.33 and 6.44 ± 0.28 in log-d units, agree within errors. The codes are radix-agnostic when measured in bonds, so in nats c ∝ ln d.
- **Radix economy:** assign each leg a cost equal to its local dimension. The holographic information per unit cost, c ln d/d, then inherits the classical radix-economy optimum at d = e, and **d = 3 is the optimal integer radix**. Independently, d ≥ 3 is required for the smallest (4-leg) perfect tensor, since AME(4,2) does not exist.
- **Exact checks** in the qutrit codes:
  - RT, FLM and JLMS;
  - entanglement-wedge reconstruction from less than half the boundary;
  - a discrete Bekenstein–Hawking law, S(boundary) = (horizon bonds) × log 3;
  - Page curves;
  - island-like decoding of a hole after the Page time.
- **Two side results:**
  - The perfect ternary Golay code gives a CSS qutrit code [[11,1,5]]₃. Its code-capacity pseudo-threshold is 0.136, against 0.102 for the perfect binary Golay code [[23,1,7]]₂ under fair separate decoding.
  - The tetracode, which is the AME(4,3) tile's code, has automorphism group GL(2,3). That shares the SL(2,3) core with the Hesse group of the qutrit SIC.

## 1. Introduction
- **Background:** holographic codes realise AdS/CFT features in tensor networks of perfect tensors (Pastawski–Yoshida–Harlow–Preskill 2015). Qudit versions exist (Kohler–Cubitt 1810.08992).
- **Our question:** *does the local dimension matter, and is any radix preferred?*
- **Classical answer:** for number representations, the "radix economy" d/ln d is minimised at e, i.e. ln d/d is maximised there.
- **What we find:** holographic codes reproduce this exactly once their entropies are expressed in natural units.

## 2. Methods
- **Tiles:** AME(6,d) qudit graph states. A random search over GF(d) adjacency matrices requires every 3|3 cut to have full rank, i.e. 3 log d entropy. Searches found them for d = 2, 3, 5 after 951, 103 and 15 tries. AME(4,d) was found for d = 3 and 5, but not for d = 2.
- **Geometry:** a {5,4} tiling generated in the Poincaré disk by reflection. Rings 0–3 contain 1, 10, 40 and 150 tiles. Bonds are shared edges, contracted by Bell projection (X_a X_b, Z_a Z_b⁻¹). Bulk legs are fixed by Z measurement.
- **Entropies:** S_A = |A| − dim S_A for a stabilizer state, computed in log d units by ranks mod d.

## 3. Results
### 3.1 Log law and radix economy (Fig. 1, `figures/pass12759_radix_economy.png`)
- **Fit:** 355 boundary qudits, 12 interval starts, and S(L) = (c/3) ln L + b over L = 4–177.

| d | c (log-d units) | c (nats) | c ln d / d |
|---|---|---|---|
| 2 | 6.61 ± 0.31 | 4.58 | 2.29 |
| 3 | 6.81 ± 0.33 | 7.48 | **2.49** |
| 5 | 6.44 ± 0.28 | 10.36 | 2.07 |

- **Size dependence:** the log law appears only at three rings. The two-ring patch (85 legs) is still linear.
- **Validation (Pass 12760):** the combined c = 6.60 ± 0.18 per ln χ agrees with the analytic HaPPY/HyPeC value 9 ln χ / ln(2+√3) = 6.834 (Jahn–Zimborás–Eisert 1911.03485, vertex inflation; pull −1.3). It lies below their general bound 10/ln(2+√3) = 7.59.

### 3.2 Exact holographic relations (qutrits)
- **RT:** integer interval entropies, from trees to {5,4} patches.
- **FLM:** S(3-leg) − S(σ) = 2 log₂3 for random bulk states σ.
- **JLMS:** δ⟨K_A⟩ = δ⟨K_bulk⟩.
- **Wedge reconstruction fractions:** 10/20, 38/80, 12/25 and 41/85.
- **Erasure threshold:** 0.232 for a tree, independent of d.

### 3.3 Black holes, Page curves and islands (Fig. 2, `figures/pass12759_page_golay.png`)
- **Black-hole entropy:** S(boundary) equals the number of horizon bonds: 5 and 10.
- **Page curves:** the holographic codes sit just below random states (11 vs 12 trits at N = 25).
- **Islands:** a 5-leg hole decodes after 0.59 of the boundary is radiated, and a 25-leg hole after 0.72–0.79. The Page peak comes at 0.47–0.54.

### 3.4 Perfect Golay codes as qudit memories (Fig. 3, `figures/pass12759_golay_fair.png`)
- **Code:** [[11,1,5]]₃ (from ternary Golay, C⊥ ⊂ C).
- **Decoding:** separate X/Z lookup decoding under depolarizing noise.
- **Pseudo-thresholds:** 0.136 for [[11,1,5]]₃, against 0.102 for [[23,1,7]]₂. The ternary code uses 33 physical levels against 46 and stores 1.585 bits against 1. At low p the distance-7 binary code wins (p⁴ against p³ scaling). With noisy syndromes (3 rounds, majority vote) the qutrit advantage grows to 0.041 against 0.014, because the ternary code needs 10 syndrome digits against 22. The full single-qutrit symplectic Clifford group SL(2,3) is transversal on [[11,1,5]]₃.

### 3.5 Symmetry
- **Tetracode:** the monomial automorphism group has order 48 = |GL(2,3)|.
- **Hesse group:** order 216 = 9 × |SL(2,3)|, the single-qutrit Clifford group modulo phases and the symmetry of the SIC.

## 4. Discussion and limits
- **Finite size:** c is measured over about 1.6 decades in L. Larger patches would tighten it.
- **The cost model is idealised.** Today's two-qudit gates do not realise it: qubit CZ error is about 0.3%, qutrit CZ† about 2.7% (Goss et al. 2022). Per encoded bit, qutrits are about 6× worse in error, and the error scales roughly as d^5.4. The qutrit wins only below about 0.48% two-qutrit error.
- **Prior art:** qudit holographic codes and the HaPPY qutrit tensor are known. The radix-economy observation, the discrete black-hole and island demonstrations, and the Golay-duel numbers are our additions.

## References
- Pastawski, Yoshida, Harlow, Preskill, JHEP 06 (2015) 149.
- Kohler & Cubitt, JHEP 2019 [1810.08992].
- Higuchi & Sudbery (2000).
- Faulkner–Lewkowycz–Maldacena 1307.2892.
- Jafferis–Lewkowycz–Maldacena–Suh 1512.06431.
- Page 1993.
- Almheiri–Engelhardt–Marolf–Maxfield 1905.08762.
- Penington 1905.08255.
- Goss et al., Nat. Commun. 13 (2022) 7481.
- Goldman et al., Nature 494 (2013) 77 (DNA trits).
