# Pass 13027: three-plane partners, the factor-3 operator as a tetrahedron, the Wilson line as the centre of SU(2)_L

Claude track, 20 December 2026. Follows [Pass 13026](PASS13026_ROUND.md). No new parallel commits. Script: `toe_pass13027_structure.py`.

## 1. Charged up-type partners: why the 45 is forced, and a way around

**Why the 45 is forced.** The light–heavy coupling needs the partner X in 16⊗16 = 10 + 120 + 126 (with φ) or in
16⊗16̄ = 1 + 45 + 210 (with φ†). So the up-type partner must be a 45 or a 210; vector-like 16s cannot couple. Pass 13012's exclusion of
"partners in the 16" was a different, SU(2)_C reading.

**Why it is neutral.** In adjoint branchings of E6, E7, E8 and SO(n) ⊃ SO(10)×H, the 45 appears only as (45,1) (Slansky tables;
7b214cb3c for E8). Charged copies need SU(10k)-type groups, non-adjoint representations (3875, excluded as massless, PACKET_AND_PARTNER),
or composites.

**The way around: three planes.** 10D super-Yang–Mills on T²×T²×T² with three identical hexagonal tori has three adjoint fermions λᵢ,
one per complex plane. The G162 generators of Pass 13023 are lattice automorphisms of (Z[ω])³: P permutes the planes, Q and D rotate
them by cube roots, R swaps two. So the λᵢ form a **G162 triplet without any flux**, and ψ(3) λ(3̄) φ has the identity as its unique
invariant. P and Q lie in SU(3); R (det −1) and D (det ω²) do not, so this realisation breaks supersymmetry, which the model does
anyway.

The SYM coupling λλΦ with ⟨Φ_k⟩ = a_k Σ is the antisymmetric arrow already identified in Pass 13020. It is allowed by G162 for an
arrow field with χ(D) = ω (Pass 13023).

**Open:** the families' G162 (flux modes on one torus) and the planes' G162 must act as one diagonal symmetry. Flux on one torus breaks
the plane permutation P, so a permutation-symmetric flux pattern on all three tori is needed (cf. the parallel's three-torus index
search, 7b214cb3c).

## 2. The self term: K is the tetrahedron

K = u + v + uv is the adjacency matrix of the Cayley graph of E[2] = F4 with all nonzero elements, i.e. the **tetrahedron K4**:

| graph | role | adjacency spectrum |
|---|---|---|
| K4 | half periods; equals K | 3, −1×3 |
| K7 | Csaszar skeleton | 6, −1×6 |
| Heawood | Szilassi skeleton | ±3, ±√2×6 |
| K₃,₃,₃ | nine-hexagon analogue | 6, 0×6, −3×2 |

The factor 3 = n − 1 for n = 4 half periods. The self term vanishes exactly when the mass term is pure hopping between distinct images,
since an adjacency matrix has zero diagonal. The tetrahedron is the h = 0 solution of the Csaszar/Szilassi genus formula
h = (v−3)(v−4)/12. This states the condition precisely; it does not explain why on-site terms are absent.

## 3. The explicit Wilson line

h = diag(1⁶, −1⁴) on the 10 lifts on the 16 to γ₇γ₈γ₉γ₁₀, the SO(4) chirality. It is −1 exactly on the SU(2) doublets (Casimir 3/4) and
+1 on the singlets, so it is the **centre element exp(2πi T3L) of SU(2)_L**. It breaks SO(10) to Pati–Salam (with the Z3 B−L line of
Pass 13024 together: to the left-right group).

| field | sign | sector |
|---|---|---|
| q, l, Δ (1,2,2), (6,2,2) incl. the Q partner | −1 | together, with the families' (½,½) boundary condition (K = +3): full G162 |
| u^c, d^c, e^c, ν^c, D, (15,1,1), (1,3,1), (1,1,3) | +1 | twisted (K = −1): only Δ(27)⋊R |

Consistency with Passes 13022–23:
- the lepton arrow (|ε| without δ) needs the full G162 and lives on Δ, which is untwisted;
- the quark arrow (ε with Σ) needs only Δ(54) and lives on D, which is twisted;
- the identity couplings need only Δ(27).

So the split is consistent with every selection rule used so far.

## 4. Refit with the 3 : −1 structure

K gives S the factors −1 on D and +3 on Δ. Absorbing the sign of D into μ and a maps this exactly onto the fitted form with the lepton
arrow sign s = −1: χ² = 2.69, against 2.65 for s = +1. The freed factor c = 3.007 ± 0.023 gives the self term **ε = (c−3)/(c+1) =
0.0017 ± 0.0057**, consistent with zero, as the parallel's interval said.

## 5. Calibration

Snapshot `data/toe_pass13027_control_snapshot.json`: 92 random data sets, 6 better than the data (6.5%), 11 below χ² 2.3 (12%). Still
running outside the repository.

## Status

- **Partners:** with three-plane partners the neutral-45 obstruction has a geometric way out, at the cost of a diagonal symmetry still
  to be built.
- **Factor 3:** the operator is the tetrahedron's adjacency, and the data put its self term at zero.
- **Wilson line:** explicit (centre of SU(2)_L) and consistent with all selection rules.

This is not a theory of everything.

**Correction (Pass 13028):** the three-plane partners of section 1 cannot couple universally to flux families (invariant coupling rank at most 1); see [Pass 13028](PASS13028_ROUND.md).
