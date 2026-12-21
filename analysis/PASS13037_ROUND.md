# Pass 13037: on the twelve-flux torus exactly one K = −1 triplet transforms like the families, so D and Δ can share G162 with ratio 3 : −1

Claude track, 21 December 2026. Follows [Pass 13036](PASS13036_ROUND.md). Script: `toe_pass13037.py`, data `data/toe_pass13037.json`.

## 0. Parallel track (74ca31e9c, 7f711ec8e)

`research/coherent_pencil_20261218/INTRINSIC_SCHEDULE.md` answers the representation part of the Pass 13036 question independently:
`event_triality.py` finds a regular Klein group of double transpositions on the four lines of F3², cycled by a three-cycle, with
K = J − I and spectrum (3, −1, −1, −1). Its nonconstant subspace carries the three characters at once. They state that the SO(10)
embedding and the mass mechanism are missing. Cited; this pass works on that gap. Their event clock (a conserved q mod 3, exchange
rules on ternary rings) was read but not used here.

## 1. Flux condition for a 3 : −1 twirl on one charged field

Half-period magnetic translations need even flux M.

| M mod 4 | half periods | single-field twirl |
|---|---|---|
| 2 | anticommute (Pauli) | ±√3 |
| 0 | commute | 3, −1, −1, −1 |

With the qutrit families as well (3 | M), the smallest flux is **12**. This explains why the twelve-flux torus of Pass 13025 was needed. A
flux-2 or flux-6 field gives 3 : −1 only through bilinears (Pass 13036).

## 2. D and Δ on the twelve-flux torus

On the 12 modes with phases (0,0), the 120° rotation U commutes with K (1e−14). The group ⟨U, X⁴, Z⁴⟩ on the nine K = −1 states has a
three-dimensional commutant, so the nine split into three inequivalent triplets:

| subspace | tr U | tr U·X⁴Z⁴ | same representation as the K = +3 triplet? |
|---|---|---|---|
| K = +3 (families' G162) | 1.2247(1+i) | 0.448 − 1.673i | — |
| K = −1, triplet A | 1.2247(1+i) | 0.448 − 1.673i | **yes, exactly** |
| K = −1, triplets B, C | rotated by ω, ω̄ | | only up to the rotation phase |

So **exactly one K = −1 triplet carries the same G162 representation as the families**. If Δ sits in the K = +3 triplet and D in triplet
A, both partners obey identical selection rules, which is what the shared matrix S in M_U, M_D, M_Δ requires, and K gives 3 : −1.
This makes the parallel's "compatible at this level" specific. Still missing: a mass term that selects these two triplets for the two
SO(10) components (section 3 shows it cannot be a gauge holonomy).

## 3. Why D's three characters cannot come from a gauge holonomy

- **Schur.** A flat holonomy commuting with SU(3)_c × SU(2)_L × U(1)_Y acts on the irreducible D by one phase, so D carries one
  character. Three characters need a geometric index (KK level, flux mode), as in section 2 and the parallel's construction.
- **Order 3.** The colour-preserving automorphisms of the LR torus (signs, L↔R, B−L → −(B−L)) form a group of order 16 with element
  orders 1, 2, 4. None can cycle three Z2 holonomies.
- **SU(3) can.** diag(−1,−1,1) → diag(1,−1,−1) → their product is cycled by an inner permutation (det +1), and the 3 carries characters
  (1,0), (1,1), (0,1). This leaves U(1)² of that SU(3), so it could only be a family or hidden SU(3), e.g. E8 ⊃ E6 × SU(3). Not pursued.
  Spin(8) triality, the other option, was not computed.

## 4. The shape cannot be frozen by an orbifold

The 120° rotation on the three families has eigenvalues (1, 1, ω) up to an overall phase. A T²/Z3 orbifold keeps one eigenspace, at
most two families, so the rotation must stay a symmetry, not a gauge identification. The shape then has to be stabilised dynamically.
With the bosonic count of Pass 13036, that needs at least **4 periodic neutral bulk Weyl fermions (5 with the Σ scalar)**. Partners trapped
at vortices do not count. This is a requirement on the bulk content, not a result.

## Status

- **Sharpened:** the factor 3 needs flux ≡ 0 mod 4 (12 with the families). On that torus a unique K = −1 triplet matches the families'
  representation, so D and Δ can share G162 with ratio 3 : −1.
- **Excluded:** gauge holonomy as the origin of D's characters, and an orbifold-frozen shape.
- **Open:** the mass term that selects the two triplets, the bulk fermions for the shape, and the S hierarchy.

This is not a theory of everything.
