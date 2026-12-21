# Pass 13039: the natural coupling lands in a fixed mix (√3−1)/2 of the Δ and D triplets; the odd profile is sourced by fixed-point charges; the 6D anomaly asks for a conjugate Higgs

Claude track, 21 December 2026. Follows [Pass 13038](PASS13038_ROUND.md). Script: `toe_pass13039.py`, data `data/toe_pass13039.json`.

## 0. Parallel track (070c29598): their gravity obstruction and their reproduction of 13038

- `HISTORY_FLUX.md` reproduces the parity-odd link of Pass 13038 in their history basis (T = OP/√3, T†T = P, KT = −T, intertwining to
  5e−15). They find the clock fixes the origin only mod 3, so "the clock by itself cannot select the partner triplet without another
  phase reference". Section 1 below finds the same gap in the spatial wavefunctions.
- `GRAVITY_RESPONSE.md` proves that a one-way exchange U = Σ|Fx⟩⟨x| ⊗ V_x cannot respond to matter (U†(g⊗1)U = (g∘F)⊗1). **Our
  continuum analogue:** fields charged under the flux have τ-independent Landau levels (Pass 13035), so they cannot move the torus
  shape, a part of the 6D metric. Neutral fields do move it, with the integer weights of Pass 13038 (−12, −4, +4, 0). That is a concrete
  example of their conclusion that matter must take part in the geometry: here neutral matter backreacts and flux-charged matter cannot.
  This covers one modulus, not Newtonian gravity.

## 1. Triple overlaps: families × Higgs profile × partner modes

I used families with flux 3, a flux-9 Higgs profile φ and partners with flux 12, all rotation covariant (residuals 1e−15). The product
ψ₃φ₉ lies exactly in the flux-12 modes (7e−15). For φ I took the three joint eigenvectors of the one-third translations that are also
rotation eigenvectors. Two convention errors were caught and fixed: the coefficient vectors must be conjugated, and the profile is φ†ψ.

| φ | rotation eigenvalue | parity | plain coupling lands in | odd-profile coupling |
|---|---|---|---|---|
| #0, #2 (a parity pair) | −1 | swapped | **+3 and A only**, intertwiner | +3 and A, intertwiner (complementary weights) |
| #1 | ω̄-type | −1 | **B only**, intertwiner | mixed, not an intertwiner |

- The Higgs profile's rotation eigenvalue selects the block exactly.
- In the useful block, the plain image has weight **(√3−1)/2 = 0.366025** in the +3 triplet and (3−√3)/2 in A. These are exact to 6
  digits. The odd image has the swapped weights, and the two images largely overlap (|Q₀†Q₁| = 1.67 of √3).
- The only parity-definite φ (#1) lands in B. So **no symmetric Higgs profile separates the Δ triplet from the D triplet**. A further
  reference is needed, as the parallel's history construction found independently.

As things stand, Δ and D coupling through the same plain overlap would both see the compression of K on the mixed subspace, not 3 : −1.
The clean assignment requires an internal Z2 that, combined with the 180° rotation, acts differently on D and Δ. Not built.

## 2. The odd profile as a sourced field

Take charges +1 and −1 at the two nontrivial rotation-fixed points of the one-third torus, (2/9, 1/9) and (1/9, 2/9). The resulting
potential:
- has first-level Fourier coefficients ±√3 i, alternating in the parity-odd, rotation-invariant pattern;
- has cosine 0.94 with the pure first-level odd profile;
- links the +3 triplet to **A only** (2.67; others 4e−15).

So the background needs no spontaneous breaking. Opposite brane-localised charges at two fixed points supply it.

## 3. SO(10) operators on the 10

| background | on D | on Δ |
|---|---|---|
| B−L (45) | ±2/3 | **0** |
| T3R (45) | **0** | ±1/2 |
| 54 (Pati–Salam) | 2 | −3 |
| 1 − ½·54 (direction) | **0** | −5/2 |

A ψφΣX coupling with Σ ∝ B−L touches D only; one with T3R or a singlet+54 combination touches Δ only. The T3R option breaks SU(2)_R;
the singlet+54 option needs the ratio a = −2b. Neither forbids the plain ψφX term by itself. That needs a Z2 under which X and the
inserted fields are odd.

## 4. 6D anomaly and hyper count

The quartic traces computed from weights give a_R = 1 (10), −1 (16), 2 (45), 18 (54), with b_16 = 3/4. The irreducible tr F⁴ condition
a_adj = Σ_hypers a_R fails for the minimal content (16, 16, 10, 45, 45): 2 against 3. **One more 16 or 16̄ hyper fixes it**, for example the
conjugate Higgs φ̄ that left-right models use anyway. Then, with one tensor, H = 273 − 29 + 46 = 290 and the charged hypers number 148,
so H₀ = 142 ≫ T + V₀ + 3 = 5. **The shape rule of Pass 13038 is met with large margin.** The reducible part (Green–Schwarz) was not
checked.

## Status

- **Established:** the coupling picks the right block, but in a fixed parity-mixed combination (√3−1)/2. The odd link has a sourced
  origin. The minimal content needs φ̄. The shape rule is satisfied.
- **Cross-track:** the parallel's origin ambiguity and our parity mixing are the same missing reference. Their gravity obstruction has a
  continuum analogue here.
- **Open:** the internal Z2 that separates D from Δ, the Green–Schwarz check, and the S hierarchy.

This is not a theory of everything.
