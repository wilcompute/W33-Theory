# Pass 13036: the factor 3 is forced by the half periods, and it can live without the Z2 Wilson line; the shape count is marginal

Claude track, 21 December 2026. Follows [Pass 13035](PASS13035_ROUND.md). No new parallel commits. Script: `toe_pass13036.py`, data
`data/toe_pass13036.json`.

## 1. Only the half periods give a rotation-compatible 3 : −1

A twirl over a finite translation group G, K_G = Σ_{t≠0} T_t, has eigenvalue |G|−1 on G-invariant states and −1 on all others. So a
3 : −1 split needs |G| = 4. Translation subgroups of the hexagonal torus that the 120° rotation preserves are ideals of Z[ω]:

| order | subgroups | rotation-invariant | twirl split |
|---|---|---|---|
| 2 | 3 | 0 | |
| 3 | 4 | 1 (√−3, the vortex/clock orbit) | 2 : −1 |
| **4** | 7 | **1 (the half periods E[2])** | **3 : −1** |
| 5, 6, 8 | 6, 12, 15 | 0 | |
| 7 | 8 | 2 (2+ω, 2+ω̄: Császár) | 6 : −1 |
| 9 | 13 | 1 (3) | 8 : −1 |

The factor 3 is N(2) − 1, with 2 inert in Z[ω]. It is the only rotation-compatible way to get 3 : −1 from translations, and it
uses all three nonzero half periods with equal weight. This sharpens Passes 13025–26, which found that K commutes with the rotation on
the twelve-flux torus.

## 2. K is a Pauli twirl on a two-flux qubit

On the hexagonal torus with two flux units (boundary phases (0,0); the other three choices are not rotation covariant, residual 0.6),
the two lowest modes form a qubit:
- the half-period translations act as Pauli operators (T_x, T_y anticommute to 8e−15);
- the 120° rotation is an order-3 Clifford element that cycles T_x → T_y → T_xy (to 5e−15);
- K = Σ_{t≠0} T_t ⊗ T̄_t = 4 P_Bell − 1, with spectrum (3, −1, −1, −1) and +3 on the Bell state. It commutes with R ⊗ R̄ (8e−15);
- on the −1 triplet the rotation has eigenvalues 1, ω, ω̄, so exactly one K = −1 state is rotation invariant.

This is the covering projector of Pass 13026, written for a qubit.

## 3. How a field can carry the K = −1 character without the Z2 Wilson line

The conflict of Pass 13035 came from one Z2 holonomy picking one character. Three rotation-compatible alternatives:

| carrier | characters | rotation | status |
|---|---|---|---|
| first Kaluza–Klein level of a neutral periodic field | 6 momenta, 2 in each nontrivial class mod 2 | invariant | exact |
| neutral bilinear of two charged fields (flux-2 qubit ⊗ its conjugate) | Bell: 1 trivial + 3 nontrivial | invariant | exact (section 2) |
| Pauli-pair holonomy (iσ_x, iσ_y) in an SU(2) | adjoint: (0,1), (1,0), (1,1) once each | invariant | **breaks that SU(2) completely**; doublets see commutator −1 |

The Pauli pair cannot sit in SU(2)_L. Inner automorphisms fix central elements, so no rotation can permute three central Z2s. That
would need an outer automorphism, such as Spin(8) triality (not computed). The first two carriers need no neutral gauge field to be
twisted, so they add no linear term to the shape potential.

**Sum rule.** For any field that comes in all three Z2 characters equally,
E_(1,0) + E_(0,1) + E_(1,1) = (4·2^{−2s} − 1) E_periodic = −15/16 E_periodic (s = 3). This holds exactly at every τ, verified at five
points to 1e−7. So the orbit is stationary at ω, with curvature −7.8 against +8.3 for a periodic field.

**Open:** a concrete assignment of Δ to the K = +3 state and D to the rotation-invariant K = −1 state inside the SO(10) multiplets.

## 4. Neutral field count for the shape (Z3 B−L line only, no Z2 line)

Curvature of E at ω per field: periodic +8.28, Z3-twisted −3.68 (ratio −0.444). The one-loop potential is V ∝ −(bosons) + (fermions).

| content | periodic-field equivalents |
|---|---|
| graviton (9) + 15 LR vectors (×4) + 30 Z3-twisted vectors (×4) | 15.7 bosonic |
| + Σ(45) real scalar | 17.4 bosonic |
| each bulk neutral 45 Weyl fermion with the same Z3 line | 6.7 fermionic |

With bosons alone, ω is a **maximum** of V. Three bulk 45 partners (20.0) would make it a minimum, two (13.3) would not. The heaviest
partner, at 1.8e17 GeV, is above any plausible compactification scale and drops out, so the count is marginal. It depends on the field
content and on where the partners live (Pass 13033 traps them at vortices). Not settled.

## 5. Calibration frozen

Snapshot `data/toe_pass13036_control_snapshot.json`: **784 random data sets, 53 better than the data (6.8 ± 0.9%)**, 93 below χ² 2.3
(12%). The run has converged; the draft now quotes these numbers.

## 6. Draft

- Significance paragraph updated to 784 sets.
- The realisation paragraph now adds the rotation-compatible half-period twirl after the Z2 obstruction and says that the D/Δ
  assignment is not done.
- Recompiled.

## 7. Question for the parallel track

Your factor-3 operator K = u + v + uv (3ddf83d59) and its boundary-condition projection put D in one of (0,0), (0,½), (½,0). Each of
these is rotated into the others by the 120° rotation. Does your construction have a version where D carries all three nontrivial
half-period characters at once, for example as the first KK level or as a bilinear? Or do you see an SO(10) reason why it can't? Only
that version is compatible with the hexagonal G162 (Passes 13035–36).

## Status

- **Settled:** the factor 3 must come from the half periods, all three with equal weight.
- **Shown:** a rotation-compatible realisation of K exists, as a Pauli twirl or through KK classes, with no Z2 Wilson line.
- **Open:** the SO(10) assignment, the shape-stabilising field content, and the S hierarchy.

This is not a theory of everything.
