# Two-body daughter-sector obstruction and charge-retaining scalar transfer

## Background and scope

The preceding Jan01h exchange packet showed that the order-three affine-memory collision can continue transparently after one common-reference dressed loss at arbitrary time. Its five-particle correction required fixed coherent projectors onto the daughter loss spaces. This follow-up establishes an exact lower-body obstruction for that construction, and gives a distinct physical escape route using a participating charged reservoir rather than an externally supplied daughter projector.

The earlier affine-memory generators in Jan01d matter.py are error-transparent on a stationary code using number-sector factors. Here the moving code and nonlinear hold require a different analysis. The general concept of error-transparent evolution and minimum body order is established in [Vy, Wang and Jacobs, arXiv:1210.8007](https://arxiv.org/abs/1210.8007), and bosonic single-loss protection in [Ma et al., arXiv:1909.06803](https://arxiv.org/abs/1909.06803); the following exact fermionic support witnesses and reservoir construction are specific to this affine collision.

## 1. Exact obstruction against every at-most-two-body continuation

Use the same two affine four-state memories as prior work, occupying six particles in eighteen modes. The exact beam-splitter code has Gaussian-integer amplitudes divided by 24. Let the integer matrix Y have 288 columns, the eighteen loss modes times sixteen logical basis states. Its rows label all 8,568 five-particle determinants. The verifier reconstructs the exact matrix and verifies Y†Y=192 I.

The desired old hold energy is f(m)=(0,1,6,25.5) for |m|=(0,1,2,3), with parent m=N_B−3. At daughter occupation N_B=b, the required energy for a site-A loss is f(b−3), but for site-B loss it is f(b−2).

Any fermionic Hamiltonian with body order at most two can connect an occupation determinant only to determinants formed by replacing at most two occupied modes. This is the necessary support condition independently of the coefficients, Hermiticity, gauge dynamics or conservation of the individual site populations. We allow even arbitrary independent matrix elements between every such pair, a class larger than ordinary two-body Hamiltonians.

A directly checkable exact witness is the same logical input and same lost species at different sites: columns 97 and 241 in zero-based numbering. At each of four daughter determinants (rows 5, 71, 483, 2254), these two columns are proportional throughout every active row in its allowed two-body neighborhood (552 active determinants per witness). Multiplying by any row of an at-most-two-body operator therefore preserves that proportionality. But the desired daughter-energy actions on the witness row have different energies, with differences −5, −1, +1 and +5 respectively. No single constant offset for either error-mode phase can repair all four differences. The result also allows site-changing physical hopping: the neighborhoods include every daughter determinant within two replacements without restricting N_B.

Consequently **no fermionic at-most-two-body Hamiltonian realizes the exact old hold intertwining in the common-reference daughter model**, even if each individual loss mode is permitted its own extra constant syndrome-phase energy. This does not exclude arbitrary non-diagonal syndrome rotations, final-only correction, extra participating degrees of freedom or three-body implementation.

## 2. An exact quantitative obstruction, not just a single witness

We exhaustively search common-support daughter rows and matching A/B columns for all nine species and sixteen logical inputs. For each proportionality witness, normalized daughter amplitudes are a,b, and required energies are e_A,e_B. The local neighborhood enforces the same row-output ratio, giving the residual lower bound

    |residual_A|² + |residual_B|²
      >= |a b|²/(|a|²+|b|²) * (e_B-e_A + syndrome_offset)^2.

The Gaussian-integer search finds 3,456 witnesses: for each flavor, the counts at b=1,2,3,4 are 48,144,144,48; exact summed integer-amplitude weights are 96,288,288,96. Different witnesses use distinct output-row and column pairs, so their squares can be summed. The optimum constant syndrome offset for each species is zero by the opposite-sign energy differences. The unnormalized weighted square is 48,384. With normalization sqrt(3)/24, the summed residual square has the exact lower bound 252 across 288 normalized loss columns. Thus the mean squared derivative mismatch is at least 7/8 and the RMS at least sqrt(7/8)=0.935414 in the old dimensionless energy units.

This is a bound on instantaneous generator mismatch on the specified code, not a universal lower bound on finite-time logical infidelity. Integer Gaussian coefficients are exactly representable in complex128 here: all products and sums are bounded by small integers. The witness comparisons involve exact equality, and the lower bound is calculated with rational arithmetic.

## 3. Different route: a parent with only two-body density and one-body exchange

The original pulse included an engineered fourth-order occupancy interaction. There is a simpler positive hold if an additional winding of the dynamical phase is allowed. Let signed3(m) be the centered representative of m modulo 3. Set

    f_new(m) = (5/3) m² + (16/3) signed3(m)²,

and hold for pi/3. Its values at |m|=0,1,2,3 are 0,7,12,15. On the reachable orbital-spin S<=2 subspace the extra phase at |m|=1,2 compared with the original hold is an integer multiple of 2pi. The same two forward pi/2 orbital-spin rotations (duration pi/4 at hopping strength one) therefore enact exactly the same logical order-three partial swap.

This hold uses a positive quadratic population imbalance (one/two-body density in fermions) and a positive compact-link electric energy. Splitters use pure orbital hopping with the electric-energy coefficient switched off; Gauss constraints remain exact. This relaxes the previous design preference of positive nonzero electric energy during all pulse legs. A common positive energy offset can be added in the total-six-particle sector without affecting the result. Neither the phase choice nor temporal switching is yet derived from a primitive selection rule.

## 4. Charge-retaining leakage: a physical escape from the no-go

Introduce a second fermionic reservoir flavor for each active flavor and site, likewise carrying charge. Denote annihilators c_Ai,c_Bi for data and r_Ai,r_Bi for the reservoir. Both colors participate in the same site hopping and same total-site occupancy energy. The compact electric link is determined by total site charge, including the reservoir. Initially the reservoir is empty. A scalar transfer into the reservoir is

    F_i = r_Ai† c_Ai + r_Bi† c_Bi.

This is a coherent sum of two local charge transfers, not a site-resolved loss. It physically moves the charged particle from the active system into a co-located auxiliary mode without removing charge or changing the local Gauss relation. Subsequent orbital motion of that charged record has the same Wilson link shift as any other particle.

Because the two colors are identical under the orbital rotation, the CAR Lie algebra gives

    [F_i, K_total] = 0,
    [F_i, N_A,total] = [F_i, N_B,total] = 0,

hence F_i commutes with the total electric-link energy and the entire positive hold. It follows that it commutes with the full instantaneous Hamiltonian throughout the collision, and with a static position-programmed relational clock Hamiltonian that selects those same stages. This is exact also for a finite clock: no arrival-time calibration is required for this commuting jump, beyond whatever approximation the fault-free clock itself incurs.

For an ideal parent collision, F_i at any unknown event time can therefore be moved to the end of the evolution. The joint end state is

    r_Ai† c_Ai V_0 U_L |ψ> + r_Bi† c_Bi V_0 U_L |ψ>.

Tracing out the reservoir gives a mixture of the two ordinary stationary-code mode losses. The original one-loss KL decoder corrects both without knowing which site was hit. The total transfer probability norm is 2/3, independent of any protected input state. All linear combinations of these orbital-scalar transfer operators obey the same algebraic conclusion with an initially empty reservoir.

The reservoir must remain part of the interacting charge/occupancy system until the gate ends. An actually escaped charged particle that no longer participates in the Hamiltonian is not modeled. Moreover, if the environment resolves the site of transfer into independent jumps, F_i is split into r_Ai†c_Ai and r_Bi†c_Bi, neither necessarily commuting with the orbital exchange. The numerical site-resolved control in the same enlarged model demonstrates the difference. This is a real physical distinction between orbital-scalar coherent leakage and site-tagged loss, not a claim that all environmental loss is harmless.

## 5. Multi-loss obstruction

Even in this improved reservoir architecture, arbitrary two transfers generally cannot be corrected by the existing active-only code. After two distinct flavor-scalar transfers F_i F_j, the reservoir can record four different site assignments. The norm squared, on a product of two direction-basis affine logical states d_A,d_B, is

    2/9 + (1/3) δ_(d_A,d_ij) + (1/3) δ_(d_B,d_ij),

where d_ij is the unique affine direction containing points i,j. The two different-site assignments each have probability 1/9. A same-site assignment has probability 1/3 if the chosen flavor pair lies in a line of the occupied logical direction, and zero otherwise. Because the probability depends on the protected state, the two-loss KL condition fails. All 36 distinct flavor pairs give precisely the three norm values 2/9,5/9,8/9. One known loss per original block remains correctable by product KL, but that does not imply correction for arbitrary two unknown transfers during a mixing collision.

## Reproducibility
Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python exchange.py > replay.json. No external repository dependencies; NumPy/SciPy only. The verifier constructs actual CAR hopping and loss matrices and the exact Gaussian integer affine code. The one-particle reservoir flavor sector has 17,136 states, and sparse commutators between parent/child transfer maps are checked exactly for all nine flavors. Direct tests of transfer at five times propagate the full selected reservoir sector, trace the reservoir through the stationary decoder, and compare against site-resolved leakage. The two-loss norm census uses exact integer matrix amplitudes. The positive two-body hold and reservoir coupling are supplied physical controls; neither a hardware threshold, complete local recovery circuit, free-escape charge-loss theorem, nor arbitrary two-loss correction is claimed.
