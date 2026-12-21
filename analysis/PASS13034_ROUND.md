# Pass 13034: the right clock is the vortex translation; whether the hexagonal shape is a minimum depends on which fields are twisted

Claude track, 21 December 2026. Follows [Pass 13033](PASS13033_ROUND.md). No new parallel commits. Script: `toe_pass13034.py`.

## 1. Four up partners in the strong-CP argument

The extra vortex mode couples to no light field and mixes only with the top partner, inside one clock-charge sector. In every
two-loop diagram the top-partner line is then the (top, top) element of a function of the Hermitian mass matrix of that sector, which is
**real at every momentum**. The sector acts as one partner with a real, momentum-dependent mass, so the alignment argument of Pass 13029
holds unchanged. This is an analytic argument; the generalised trace formula itself was not written down.

## 2. Is the hexagonal shape a minimum? (Casimir energy)

One-loop vacuum energy of massless fields on T² at fixed area (six dimensions, s = 3): bosons contribute −E_χ(τ), fermions +E_χ(τ), with
E_χ = Σ' χ(m,n) (Im τ)ˢ/|m+nτ|^{2s}.

| boundary condition | E at ω | E at i | ω is |
|---|---|---|---|
| periodic | 4.1413 | 4.6589 | the minimum (Rankin–Cassels–Ennola) |
| antiperiodic on both cycles | −1.2941 | −3.4942 | the maximum |
| antiperiodic on one cycle | −1.2941 | −0.4368 | not an extremum alone; the three one-cycle twists are permuted by the rotation |

So the hexagonal shape is a **minimum when periodic fermions or doubly antiperiodic bosons dominate**, and a maximum when periodic
bosons or twisted fermions dominate. In particular, with the standard Scherk–Schwarz assignment (fermions twisted) it is a maximum.
Stability is a field-counting condition, not automatic. Caveat: fields charged under the flux have Landau levels, which this sum omits.

## 3. Vortex basis versus clock basis: a correction to Passes 13029 and 13032

On the three-flux modes:
- the ground-state vortex translation t = (2/3, 1/3) commutes with the 120° rotation up to a phase (deviation 8e-16);
- the x-translation by 1/3 does not (deviation 1.0).

The G162 clock, the translation diagonal together with the rotation, is therefore the √−3 translation. Here (2+ω)/3 has norm 3 and
points along the rotation-fixed parallel class of Pass 13026. The x-translation clock used in Passes 13029 and 13032 is the wrong one for
the arrow selection rules, though the fits do not depend on the basis.

The ground-state Abrikosov lattice supplies exactly the right translation. The vortex picture of Pass 13033 is therefore the
**consistent** realisation: up-partner sites on the √−3 orbit, with the family basis equal to the rotation basis in which the arrows take
the ε / |ε| forms.

## 4. Hopping between vortex sites and the S hierarchy

For a three-site circulant the smallest-to-largest eigenvalue ratio is (s₀ − 2|s₁|)/(s₀ + 2|s₁|). The charm step 1.9e-3 needs
|s₁|/s₀ = 0.498, i.e. hopping tuned to half the on-site mass within 0.2%. Vortex hopping alone does not produce the hierarchy.

## 5. Calibration

Snapshot `data/toe_pass13034_control_snapshot.json`: 266 sets, 19 better than the data (7.1%), 34 below χ² 2.3. Still running.

## Status

The construction is now internally consistent: the vortex translation is the clock, and the extra partner is harmless for strong CP.
The hexagonal shape is a minimum only for a suitable field content (periodic fermions or twisted bosons dominating), and the S hierarchy
still needs its own source. This is not a theory of everything.

**Correction (Pass 13035):** the antiperiodic rows of section 2 were evaluated at the equivalent point 1+omega on a coarse grid. No nontrivial Z2 twist is rotation invariant, and at tau = omega such fields give a linear (non-stationary) term. Only the periodic result (minimum) stands. See [Pass 13035](PASS13035_ROUND.md).
