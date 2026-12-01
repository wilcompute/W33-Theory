# Pass 12774 (Claude track): balanced vertex codes are deconfined but no SM-labelled code is balanced; the crossover is a quantum Potts transition; the 12-fold multiplet splitting is J-independent but costs ~10⁶ gates; holomorphic invariants are SO(10)-Cartan neutral; a portal band figure

- **Scripts:** `analysis/explore_pass12774_{round,potts}.py` → `data/explore_pass12774_{round,potts}.json`.
- **Tests:** `tests/test_toe_pass12774.py`.
- **Map page:** the new section "Which E6 portal couplings keep the floor within reach".

## 1. Balanced vertex codes
| vertex code | d (hopping) | d (on-site) | g_m / J | phase (g\* = 2.34J) |
|---|---|---|---|---|
| SM code [[15,1,3]]₃ | 3 | 7 | (66.6/C_J)(g/Δ)⁴ | Higgs (perturbative regime) |
| ternary Golay [[11,1,5]]₃ | 5 | 5 | 292 – 1703 | **deconfined** |
| qutrit Shor [[9,1,3]]₃ | 3 | 3 | 108 (12 with the roles swapped) | **deconfined** |

- **Balanced codes:** when the two logicals have equal weight, g_m/J is a pure number, and it is large. The on-site logical acts on one block (no doubled penalties) and has many minimum-weight representatives.
- **SM-labelled codes:** all 16 384 weight vectors c on the 15 SM-labelled sign-bit sites give **(d_A, d_B) = (3, 7)**. No balanced SM-labelled code exists in this family, so the Higgs side is forced.
- **Why:** the conjugate weight 7 comes from the four sign-bit checks, independent of c.

## 2. The 12-fold multiplet: J-independent splitting, but expensive
- **Method:** fourth-order tunnelling between flat 4-link configurations that differ on 4 links (6 coupled pairs).
- **Result:** the multiplet splits **6 + 6** by δ = 1.85×10⁻⁵ K (h/K = 0.1) and **1.50×10⁻³ K** (h/K = 0.3). The ratio is 81 = 3⁴, so δ ∝ h⁴/K³. It is identical at A = 1 and 16, i.e. **J-independent**.
- **Consistency:** δ/2 = 7.5×10⁻⁴ matches the Pass 12772 single-configuration offset of 8.1×10⁻⁴ (the "+7 %"), confirming that it was this beat.
- **Cost:** resolving δ takes T = 2π/δ, which is 2.1×10⁴ Trotter steps (6.7×10⁵ two-qutrit gates) at h/K = 0.3 and 2.7×10⁷ gates at h/K = 0.1.
- **Verdict:** the deconfined signature is amplification-proof, but its cost scales as (K/h)⁴. Topological protection and measurability trade off directly.

## 3. Where g\*/J comes from: a quantum 3-state Potts transition
- **Reduction:** for h ≪ K the gauge-Higgs model with matter, restricted to the flat manifold, is H = −2J Σ_e cos(θ_w − θ_u + t_e) − g Σ_v(τ_v + τ_v†) in each holonomy sector. That is a Z₃ quantum clock (3-state Potts) model on the vertex lattice with twisted bonds.
  - Topological (9 degenerate sectors) = disordered; Higgs (twisted sectors cost) = ordered.
  - This explains why g\*/J is independent of h and J (Pass 12773).
- **Finite-size scaling** (r = ½ of the twist gap):

| torus | 2×2 | 2×3 | 3×3 | 3×4 |
|---|---|---|---|---|
| V | 4 | 6 | 9 | 12 |
| g\*/J | 2.362 | 2.366 | 2.559 | 2.614 |

- **Check:** the 2×2 value reproduces the full gauge model (2.31–2.36).
- **Trend:** g\*/J drifts upward with size. In Potts conventions (J_P = 3J, Γ = g) this is the order–disorder point of the triangular-lattice quantum 3-state Potts model, whose 2D transition is known to be first-order (SSE QMC 1702.02675, iPEPS). The 7/3 of Pass 12773 is a 4-site finite-size number, not a universal constant.

## 4. Why the holomorphic invariants sit at the top
- **Setup:** s_i counts the minus signs among the first four spinor signs of site i, so K/J depends only on the sign patterns.
- **Holomorphic invariants:** for every gauge-neutral logical-type triple with N, the signed sum of the 5 spinor signs is **(0,0,0,0,0)**. They are neutral under the full SO(10) Cartan, so each coordinate carries exactly two minus signs among the four fields. That allows only the s-patterns **(1,3,4)** (K/J 169/32: LLe^c, LQd^c) and **(2,3,3)** (K/J 51/16: the baryon-violating d^c d^c u^c, which is a logical only under the colour twist).
- **Mixed-chirality combinations:** they sum to **(2,2,2,2,2)**. They carry U(1)_X charge in SO(10) ⊃ SU(5)×U(1)_X and land in the 49/12 or 27/8 patterns.
- **Rule:** an operator that is gauge-neutral, holomorphic and electroweak-twist logical is SO(10)-Cartan neutral, which forces the most unbalanced syndrome pattern. The same holds for **all 16 384 weight vectors c**: the 4 holomorphic invariants (fully gauge-neutral with N, through e_L) are logicals in every one of those codes and always form the top K/J class. Logical status depends on c, but the s-patterns do not, and the sign structure fixes them.

## 5. Portal band figure
- **What it shows:** the copy-resolved bands (1σ [−0.055, 0.056], 2σ [−0.080, 0.083] in 2λ₇₈ + λ_x/4) as stripes in the (λ₇₈, λ_x) plane at 10¹⁶ GeV, with a hover readout and a table view. On the λ_x = 0 line the 1σ band gives |λ₇₈| ≲ 0.028.

## Sources
- Quantum Potts first-order transition: SSE QMC 1702.02675; tensor-network (iPEPS) results; triangular-lattice Potts background cond-mat/9311055
- Pass 12769 (vertex couplings), 12771 (flat configurations), 12773 (crossover, copy-resolved band)

> Corrected in Pass 12776: the 12-fold multiplet is not 6 decoupled pairs; the exact 243-state flat-manifold H_eff couples each configuration to 5 off-resonant flat states (max transfer 0.565).

> Corrected in Pass 12777: C_J must be summed over the hopping class; Golay R = 16 (deconfined), qutrit Shor swapped R = 0.44 (not deconfined).
