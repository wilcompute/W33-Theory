# Pass 13024: the Clifford phase is a rotation of a hexagonal flux torus; one flavour field aligns up and down; the CP phase needs all three arrow components

Claude track, 20 December 2026. Follows [Pass 13023](PASS13023_ROUND.md). No new parallel commits.

## 1. Where the quadratic phase comes from (`toe_pass13024_rotation.py`, `_ss.py`, `_conj.py`)

The three lowest flux modes with three flux units (Pass 13021 conventions) are tested for a rotation symmetry. A rotation maps the
modes to themselves up to a gauge phase, so it is solved from the gauge-invariant products ψ_a ψ_b*.

| torus, boundary phases | rotation | result |
|---|---|---|
| square, (0,0) | 90° | Fourier element, order 4; with the translations a group of 108 |
| hexagonal, (0,0) | 60°, 120° | no solution (odd flux needs boundary phases) |
| hexagonal, **(½,½)** | **60°** | order 6; with the translations **a group of 162** |
| hexagonal, (½,½) | 120° | order 3, eigenphases {1,1,ω}: the quadratic-phase class |
| hexagonal, (1/6,1/6), (5/6,5/6) | 120° | order 3, eigenphases {1,ω,ω²}, group of 81 |

Mod phases, the Clifford group has 216 elements, and both G162 = ⟨P,Q,R,D⟩ and the geometric group ⟨P,Q,U60⟩ have 54. A Clifford
element conjugates one onto the other.

**So G162 is exactly the symmetry group of a hexagonal torus with three flux units and boundary phases (½,½): magnetic translations
plus 60° rotations.** The quadratic phase is the 120° rotation. The arrow's character ω means the arrow field carries angular
momentum 1 mod 3. The (½,½) phases for odd flux on Z3 tori are standard in the magnetized-orbifold literature (e.g. Abe, Kobayashi,
Ohki et al.).

**Prior art in the parallel track (cite, earlier commit b32c365d2, THETA_TWELVE.md §5).** That note already realizes G162 in every
flux triplet as a representation identity of the level-12 modular transformation, T₁₂⁸ = I⊗D. It adds the caveat that modular
transport is not automatically an internal symmetry at fixed modulus. **What this pass adds:** on the hexagonal torus (τ = ω) the 60°
rotation is such an internal symmetry at fixed modulus, with boundary phases (½,½). The same note shows that χ(D) = ω arises
automatically if the arrow is the symmetric off-diagonal bilinear of two triplets (V*⊗V* = V ⊕ χV ⊕ σχV).

**Scope:** this holds for fields that see the flux. The parallel track (7b214cb3c) showed the 45 is neutral under the family flux, so
for the partners the same group has to act through another charge. That obstruction remains.

### 1b. The square torus is excluded by the leptons (`toe_pass13024_square.py`)

The parallel ruling curve has j = 1728 (the square torus). Its geometric group on three flux modes is ⟨P,Q,F⟩, of order 108. Under it
the lepton arrow X X a is a fixed mixture of δ and |ε| with **δ : |ε| = 1+√3 or 1−√3** (for χ(F) = ±1). The data need δ/|ε| < 2e-3
(Pass 13022), so the square torus is excluded and the equilateral torus (j = 0) is selected. The antisymmetric quark arrow ε and the
identity coupling are allowed on both. Note that 1+√3 is the Hesse parameter a of THETA_TWELVE §1.

## 2. Alignment of up and down partner masses

Under G162 any partner mass from a mass-flavour triplet t is diagonal (Pass 13023). If one triplet t gives both X̃X̃t and XXt, then
M_D ∝ M_U automatically. The fitted ratio is r = 9.92e-5. Proposal:
- give the 10-partners one unit of a new charge, compensated by a field Φ;
- then XX t Φ²/Λ² gives M_D = (Φ/Λ)² t, so r = ε² with ε = Φ/Λ;
- and ψXφΦ/Λ gives x_D ∝ ε.

With ε = √r = 0.00996, the coefficients are 1.0 and 1.2 (x_D = 0.0121), both natural. Φ = ε M_Pl = 2.4e16 GeV, the GUT scale.

**Caveat.** The light down masses depend mainly on x_D²/r, so ε ≈ 0.01 is equivalent to y_b(v′) ≈ 0.01. That makes it an
order-of-magnitude coincidence with M_GUT/M_Pl, not evidence. The mechanism removes the alignment assumption only if there is a single
mass-flavour triplet. μ·1 needs a second triplet with vev ∝ (1,1,1).

## 3. Can the Clifford group fix the CP phase? (`research/flavour_check/aligned.py`) No.

| arrow | χ² | γ |
|---|---|---|
| free (a₁,a₂,a₃) | 2.65 | 64.2° |
| (0,0,a₃), one fixed point | V_cb = 0 identically | |
| (0,a₂,a₃) | 4171 | 0 |
| (a₁,0,a₃) | 4899 | 0 |

The only CP-odd invariant of M_D = r(S + μ + i[a]×) with diagonal S is Im(M₁₂M₂₃M₃₁) ∝ a₁a₂a₃. Any zero component lets a family
rephasing remove the phase. The arrow must therefore point in a generic direction, and none of the symmetric vacua with zeros (one
fixed point, one edge) is allowed. The directions without zeros, (1,1,1) and (1,ω,ω²), are far from the fitted
(0.0008, −0.0087, 0.244). The CP phase is not fixed by vacuum alignment.

## 4. Calibration of the 819-texture search (`toe_pass13006_control.py`, resumable)

One random data set takes about 2.5 minutes for all 356 two-prediction textures, so 1000 sets take about two days. A run from seed 22
upward is in progress. Snapshot at commit (`data/toe_pass13024_control_snapshot.json`): **40 sets, 2 with a better best fit than the
data (0.98), 5 below χ² 2.3.** That is 5% and 12.5%, consistent with the earlier "of order 10%".

## 5. Factor 3 from fixed points (`toe_pass13024_wilson.py`)

On a second torus T²/Z3, take the Wilson line W = exp(2πi(B−L)):
- W³ = 1 on the 16, 10 and 45;
- the unbroken subgroup has dimension 15: **exactly the left-right group** of the model;
- the lepton-doublet partner (B−L = 0) is untwisted at all three fixed points, and the coloured partner D (B−L = ±2/3) only at the
  origin.

Equal brane masses at every fixed point where a component is untwisted would give M_Δ : M_D = 3 : 1. The catch: D is then twisted at
two points and has no light bulk mode (orbifold doublet–triplet splitting). A working version needs D on the SO(10) fixed point and Δ
from the bulk, and the mixing of the brane and bulk doublets would have to preserve the 3. That model is not built. The counting is a
candidate, not a derivation.

### 5b. Relation to the parallel factor-3 candidate (3ddf83d59, EXCHANGE_AND_PACKET.md)

The other track found, earlier, the exchange operator K = u + v + uv summed over the three half-period translations. It acts as +3 on Δ
and −1 on D under a boundary-condition projection of the 10. Both mechanisms count characters over three group elements; theirs needs
equal exchange weights, which hold by isometry on the equilateral torus (they note this; the square-torus heat kernel gives 3.38). Part
1b now independently selects the equilateral torus. A common background (hexagonal torus with flux) is therefore the natural place to
combine G162 and K. That combination is not built. Their PACKET_AND_PARTNER.md also excludes the charged 45 inside the 3875 as a
massless perturbative heterotic state (it needs level ≥ 18), so the partner problem stays open.

## Status

- **Geometric:** the symmetry that selects every mass shape (13023) is the symmetry of a hexagonal three-flux torus.
- **Reduced:** the alignment of the two partner masses becomes the assumption "one mass-flavour field", with r and x_D tied to one
  small ratio.
- **Excluded:** fixing the CP phase by symmetric vacuum alignment.
- **Candidate:** the factor 3 as a fixed-point count of a B−L Wilson line.

Open: the neutral-45 problem for the partners, and the factor-3 model. This is not a theory of everything.
