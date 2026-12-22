# Pass 13059: the symmetric de Sitter sector has no stationary points at all (correcting the "saddles" of 13058); the ALP's Z12 needs six chiral Δ pairs, available in the E6 contents (8,1) and (9,0); the cascade's coefficient is automatic in a supersymmetric Higgs mechanism; two scalars are not dynamical gravity; the radial mode thermalises for loop factors b ≳ 1e−6

Claude track, 21 December 2026. Follows [Pass 13058](PASS13058_ROUND.md). Scripts: `analysis/toe_pass13059.py`, `analysis/toe_pass13059_ds.py`
(uses the authors' `check_minimum.py`, scratch copy, not committed); data `data/toe_pass13059*.json`. No new parallel commits.

## 1. The symmetric de Sitter sector (and a correction)

Analytic gradients (the authors' value_gradient plus the exact derivative of the mirror wall term) and root solves in the symmetric
subspace (X = Y, U = V, dx = ±dy), 24 starts per case, 8 flux cases (n₁ = n₂ ∈ {2/3, 4/3}, g_eff ∈ {8e3, 4e4, 8e4, 1.6e5}):

**No genuine stationary point in any case.** Every root solve runs to infinite lengths, where the energy tends to 0⁺ and the gradient
vanishes. One run (n₁ = 4/3, g_eff = 79966) was flagged as a stationary point with no negative modes. On inspection its energy was
2e−321 at X = 3e45, a runaway endpoint, not a minimum.

**Correction to Pass 13058.** Its "12 saddles" came from a finite-difference solver that accepted exactly such runaway endpoints, and its
script stored only minima, so their energies cannot be checked. With the stricter solver here none survive. **The correct statement:
the symmetric sector of the paper's potential with a mirror wall has no stationary points; it is a pure runaway.**

Consequence for "add a flux triple": the paper's r₁ and r₂ fluxes with n₁ = n₂ already act symmetrically on x and y, so the failure is not
an unstabilised anisotropic direction. It is the loss of the second-tier balance in the symmetric configuration. A flux triple does not
supply that. **A hexagonal de Sitter vacuum needs a different second-tier mechanism** (another negative term of intermediate power in
the symmetric sector). This closes the route "modify the paper's potential".

## 2. Discrete anomaly of the ALP's Z12

Only couplings of Φ to Δ partners alone are non-universal (complete SO(10) multiplets contribute equally to SU(3) and SU(2)).
- **Conditions:** Z4–SU(2)²: Σ q T ≡ 0 mod 2. Z3–SU(2)²: Σ q 2T ≡ 0 mod 3.
- **Contribution:** each chiral Δ pair (two doublets, difference ±1) contributes ±2.
- **Opposite signs** cancel the anomaly but also the hypercharge coupling the ALP needs.

**Result: six same-sign chiral Δ pairs are the minimum.** The E6 contents of Pass 13044 with at least six 10s are (6,2) (H₀ = 4: the shape
rule fails), **(8,1) (H₀ = 28)** and **(9,0) (H₀ = 79)**. Both of the latter pass Green–Schwarz and positivity (Pass 13045). So the ALP's
protection is anomaly-free **if Φ couples to six Δ partners**, i.e. the content must have at least six 10s. This is a concrete requirement on
the UV spectrum.

## 3. The radiative cascade

A one-loop tadpole induces the next stage's vev: v_{n+1} = c (g²/16π²)(M_X²/m²) v_n. The ratio α/4π needs c · M_X²/m² = 1:

| M_X/m | 0.5 | 0.75 | **1** | 1.5 | 2 |
|---|---|---|---|---|---|
| step | 7.66 | 6.84 | **6.27** | 5.46 | 4.88 |

(α_F was fitted from the first step, so the match at M_X/m = 1 is circular.) The physical content is the requirement **m = M_X**: the
scalar induced at stage n+1 must have the mass of the stage-n gauge boson. **In a supersymmetric Higgs mechanism this is automatic**: the
physical scalar of the broken direction sits in the massive vector multiplet with exactly M_X. With the unit Yukawa of Pass 13058, a
supersymmetric family-breaking sector makes both O(1) ratios equal to one. The coefficient c (group theory) still needs a concrete model.
That, the remaining condition, is identified but not computed.

## 4. Dynamical two-field gravity

The static two-field solution reproduces β = γ = 1 and M_ADM = M_Komar (Pass 13058). Dynamically, two scalar fields radiate scalar
(monopole and dipole) waves, while GR radiates only the two tensor polarisations. Binary pulsars bound dipole radiation below about 10⁻³
of quadrupole. **So dynamical gravity needs the traceless spatial tensor, not two scalars.** That is the parallel track's
crystal_constraints direction (two tensor polarisations on the acoustic branch).

## 5. Thermalisation of the ALP's radial mode

With Δ heavier than the plasma, Γ ≈ b α₂² T³/S². At S = f = 1.87e8 GeV, Γ/H = b × (6.8e3, 2.3e4, 2.3e5, 2.3e6) at T = 3e5, 1e6, 1e7, 1e8 GeV.
Thermalisation before 3e5 GeV therefore needs **b ≳ 1e−6 to 1.5e−4**. Loop factors for heavy-fermion-mediated scattering are typically
1e−3 to 1e−2, so **the rotation thermalises in time**. b is not computed from first principles.

## Status

| item | verdict |
|---|---|
| hexagonal de Sitter in the paper's potential | no stationary points (pure runaway); 13058's saddles corrected; a new second-tier mechanism is needed |
| Z12 anomaly | six chiral Δ pairs needed, available in the E6 contents (8,1), (9,0) |
| cascade | requires m = M_X: automatic with supersymmetry; group factor c open |
| dynamical gravity | two scalars fail (scalar radiation); tensor needed |
| radial thermalisation | fine for b ≳ 1e−6 to 1e−4 |

This is not a theory of everything.
