# Pass 13033: the real vortex lattice gives two equal couplings and frees one slot for the top; the hexagonal point is stationary; M_Q ≠ M_U is harmless

Claude track, 21 December 2026. Follows [Pass 13032](PASS13032_ROUND.md). No new parallel commits.

## 1. A separate top partner (by symmetry)

Clock-charge conservation already allows it. Add one neutral partner with the top's clock charge. It can couple only to ψ₂ and mix
only with the vortex mode of the same charge, which has zero coupling (section 4). Each charge sector then still contains exactly one
light family, so the couplings stay aligned sector by sector. Integrating out the uncoupled mode gives a single real effective top
partner, which reduces to the aligned three-partner case at tree level.

Caveat: the two-loop formula of 2109.01630 is written for three partners, and the extra mode was not put through it.

## 2. The hexagonal point under the residual modular group

The 60° rotation found in Pass 13024 at τ = ω with (½,½) boundary phases is an element of the residual modular group that fixes ω. Its
derivative there is a nontrivial phase ζ, so any potential V invariant under it obeys V′(ω)(ζ − 1) = 0, i.e. **V′(ω) = 0**. The
hexagonal shape is therefore automatically stationary. Whether it is a minimum depends on the potential. With Pass 13032 (tolerance
~0.3%) the tuning question becomes: is ω a minimum?

## 3. M_Q ≠ M_U (review item; `research/flavour_check/rq_fit.py`)

M_Q = r_Q M_U. Approximation: the up factor 2x²/M becomes (1 + 1/r_Q)x²/M, with the Q thresholds kept at M_U.

| r_Q | 0.25 | 0.5 | 1 | 2 | 4 |
|---|---|---|---|---|---|
| χ² | 3.32 | 2.60 | 2.65 | 2.70 | 2.73 |
| γ | 64.09° | 64.14° | 64.15° | 64.16° | 64.17° |

The assumption M_Q = M_U does not drive the fit. Added to the draft.

## 4. The vortex condensate as a field (`toe_pass13033_abrikosov.py`)

A charged scalar in the lowest Landau level of the three-flux hexagonal torus, with a quartic potential, minimises the Abrikosov
parameter β = ⟨|Φ|⁴⟩/⟨|Φ|²⟩²:
- minimum **β = 1.159595**, the known triangular-lattice value 1.1596 (a check);
- the row configurations of Pass 13032 have β = 1.614, so they are **not** the ground state;
- the ground-state vortices sit on the triangular sublattice (⅓,⅓), (0,⅔), (⅔,0), each killing a different family: profiles
  (0,a,a), (a,a,0), (a,0,a) with a = 0.80058.

The coupling matrix of partners trapped at these vortices has singular values **(1, 1, 0)**. Two family combinations couple with
exactly equal strength, and one decouples. A gauge-phase covariance sub-test in the script did not converge (residual 2.0) and is not
used.

So the physical vortex lattice gives exactly the structure section 1 needs: two equal couplings, which the fit wants for the first two
families, plus one empty slot filled by the separate top partner.

## 5. Calibration and draft

Snapshot `data/toe_pass13033_control_snapshot.json`: **244 random data sets, 17 better than the data (7.0%), 30 below χ² 2.3 (12%).**
The draft now quotes these numbers and the r_Q result.

## Status

The up sector now has a consistent picture:
- the first two families get exactly equal couplings to partners trapped at the vortices of the three-flux condensate;
- the top gets its own clock-charged partner;
- strong CP rests on alignment;
- the hexagonal shape is automatically stationary.

Open: whether ω is a minimum, the top partner inside the two-loop formula, and the S hierarchy. This is not a theory of everything.
