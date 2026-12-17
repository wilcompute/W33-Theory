# Finite orbit density, spin-two test and circuit faults

16 December 2026. See [carrier selection](TOE_20261216_EXCHANGE_CARRIER.md) and the [previous determinant and memory](TOE_20261216_OPTIMAL_CUBIC.md). These are three independent tests with separate assumptions.

## 1. Three scales from finite orbit volume

The classical determinant at fixed norm prefers equality. A finite ensemble has an additional effect. Use the flat volume on the complex 27, condition on unit norm, divide out compact orientations by integration, and report the density in the **squared** ordered singular coordinates a,b,c of the background. These are parameters of the cubic Hessian, not three observed particle masses. Write a=x², b=y², c=z² in the previous real slice, P=abc and Delta=(a-b)(a-c)(b-c).

[Orbit density script](toe_20261216_orbit_density.py) differentiates the actual 45-term polynomial to get the infinitesimal unitary generators. It includes the common phase. For each real and imaginary tangent block, a kernel basis at (1,2,3) is checked to vanish identically on the slice. Thus fixed independent columns give a common complement to the generic stabilizer. Their two square determinants, up to constant sign, are

\[
 \Delta^4,\qquad 3xyz\,\Delta^4 .
\]

The normal coordinates are orthogonal to the tangent directions. This follows for real skew generators from the zero entries on the triple and for imaginary ones by reality of the slice. The generic intersection multiplicity is constant on an ordered chamber. The three squared entries are recovered as roots from S,Q,P, and independent sign changes on the triple are available from the three diagonal phase generators (their projections span all three phases). Permutations are also symmetries, for example the grid description sends an internal determinant triple into itself by simultaneous row and column permutations transported around the three matrices. The real and imaginary determinants multiply, and the factor |xyz| cancels on changing variables to a,b,c. The density on the simplex is proportional to |Delta|^8. This agrees with the multiplicity-eight structure of the exceptional symmetric space. No sign preference between chambers is implied.

For n copies of the zero-momentum determinant, each contributing 4P^9, the density becomes

\[
 \rho_n\propto |\Delta|^8 P^{9n}.
\]

For positive n the log is strictly concave on an ordered chamber and tends to minus infinity on its boundary. Its unique maximum solves

\[
 9n/a_i+8\sum_{j\ne i}1/(a_i-a_j)=27n+24 .
\]

By the Laguerre differential equation take the roots of \(L_3^{9n/4-1}\) divided by their sum. Selected [values](toe_20261216_orbit_density.json) follow.

| Copies | Small | Middle | Large |
|---:|---:|---:|---:|
| 1 | .084425 | .279001 | .636575 |
| 8 | .210196 | .322138 | .467666 |
| 1024 | .321359 | .333237 | .345404 |

The interior split survives one zero mode plus up to 27 positive momentum factors of the same normalization. Each extra factor adds eight concave log(t+a_i) terms summed over i and log(C+4P), C=t(t+1)^2. For a variation with u_i=da_i/a_i the latter second variation is
\(-r\sum u_i^2+r(1-r)(\sum u_i)^2\), with r=4P/(C+4P). It is at most one third of the sum of u_i² since r(2-3r) is at most 1/3. The zero mode supplies minus nine times that sum. The same script solves five one-extra-factor cases. This bound is sufficient only. At fixed positive momentum t=1 plus one zero mode the maximum is approximately (.08603,.28121,.63276).

This bypasses the previous stationary-point obstruction only at the level of a finite marginal density. The Jacobian depends on the reported coordinates. Repeating the zero mode drives the peak to equality. A physical extensive mechanism or physical measure is still missing.

## 2. What a linear spin-two mode costs

Consider six fluctuating spatial exchange coefficients, assembled into a real symmetric spatial tensor. Extend by lapse and shift perturbations to h with ten components. Supply continuous time and cubic lattice space, with staggered derivative momentum k_i=2 sin(p_i/2) in lattice units. Half-cell placements implement this symbol by nearest-neighbor differences, with tensor component ij offset by half a step in each spatial index modulo whole cells. Lower indices use metric (-+++).

Test a parity-even, Lorentz-form self-adjoint two-derivative kernel in k. Its four terms are k²h, the two symmetrized k times divergence terms as one sum, kk tr(h) plus metric times double divergence, and metric times k² tr(h). Allow mass terms h and metric times tr(h). Requiring the operator to annihilate k v^T + v k^T fixes the coefficients up to scale to

\[
 (1,-1,1,-1,0,0).
\]

The [linear test](toe_20261216_exchange_tensor.py) gets rank five on a finite momentum set. Substitution cancels for arbitrary k, proving sufficiency. At nonzero null momentum the kernel has dimension six and the gauge subspace dimension four. Plus and cross representatives rotate at twice the angle about the propagation axis. At generic non-null momentum only gauge survives. Lorentz changes of the symbol coordinates relate null momenta, without assuming continuous boosts are lattice symmetries. Dispersion is omega²=4 sum sin²(p_i/2). There is one zero on each tested even periodic grid against eight for a centered first derivative squared. Group speed is at most one by sin²(p_i) <= 4 sin²(p_i/2). [Data](toe_20261216_exchange_tensor.json). Compare [Gu and Wen](https://arxiv.org/abs/0907.1203) for a different microscopic emergence problem.

The earlier angular energy gives a positive Hessian 162 log 9 minus 144 on all six directions. Any nonsingular linear change preserves positive definiteness. Directly using those angular modes as h_ij adds a restoring force incompatible with the gauge identity. A separate collective field or cancellation is necessary. We imposed the linear gauge symmetry here. Its emergence, universal coupling and nonlinear gravity remain unresolved.

## 3. Rejecting a gate implementation and testing a replacement

[Fault script](toe_20261216_cat_injection.py) and [results](toe_20261216_cat_injection.json) use the previous 28-site code. The independent stabilizers selected are seven weight-12 X and nineteen weight-four Z checks.

**Measurement.** Prepare a cat by a CX chain. Verify each adjacent ZZ with a fresh target, before touching data. Use one controlled check Pauli per cat site and measure cat X parity. The script exhausts single Pauli fault labels after preparations and CXs and before verification reads, tracking the X part responsible for spreading data faults. An accepted cat has X weight at most one modulo the all-site flip, which acts by a stabilizer. Of 597 labeled faults for weight 12, 410 reject, 139 have zero residual X weight modulo complement and 48 have one. At weight four the counts are 106, 43 and 16. These counts include physically redundant fault labels. A phase fault can change a reported check.

Use three identical rounds or flag disagreement. In 13,260 abstract single-fault cases on clean data the affected bit was allowed arbitrary value and the residual data Pauli arbitrary weight at most one. Unanimity gave either zero or the true residual syndrome. With a fixed input syndrome and independent bit flips p, probability of disagreement is 1-((1-p)^3+p^3)^26. Wrong unanimity is bounded by 26p³. At p=.001 disagreement is about 7.51 percent. This separates readout noise from the hook test. It is not a full circuit noise simulation.

**Rejected compilation.** Compute each Pauli word's parity into a zero ancilla, rotate it by Rz twice the coefficient times the desired evolution angle, then undo. Use basis changes for X terms. The five generators in order Z1,Z2,ZZ,X1,X2 require 160,168,296,356,356 CXs respectively. One ancilla Z immediately after Rz propagates through the inverse ladder as the full logical word and leaves the ancilla readout clean. There are at least 99 such silent locations across these five compilations. Ideal error transparency of a concurrent sum gives no protection against this implementation fault.

**Replacement.** For nonzero binary logical parity f on two bits, provide an encoded resource with amplitudes exp(i theta f(j))/2. Transversal CX from data to resource takes 28 CXs and realizes both logical CXs by linearity of the cosets. Measure the resource in Z and decode logical m. The data amplitude at j receives exp(i theta f(m XOR j))/2. Apply the double-angle correction if f(m)=1. This implements the desired phase up to a global scalar, preserving spectator information. For theta=pi/4 the second stage uses pi/2 and then only a Pauli frame. All 24 branches for three parities and two angles pass.

The destructive decoder distinguishes 208,384 strings within radius two of the 512 basis strings. All 420 single transversal CX output Pauli cases leave at most one correctable data error and give correct decoded resource labels. Z on the measured resource contributes only a phase conditioned on the measured string. For independent faulty CXs of rate p in one stage with everything else ideal the probability outside this guarantee is at most 378p². No threshold for resource preparation, noisy repeated recovery or correlated hardware faults is claimed. The same injection in the X basis reverses the physical CX direction and uses X-basis resources. In that basis transversal CX acts as logical addition from data into the resource. The read strings have zero X-check syndrome and logical bits given by their pairings with the two logical X masks. The 29 possible syndromes from zero or one flipped bit are distinct. The dual test checks representatives of all four labels and another 420 CX fault cases. Adding an arbitrary Z stabilizer mask to the representative leaves both syndrome and decoded bits unchanged. Thus the ideal-resource construction covers X rotations too. The limiting step is now fault-tolerant preparation of both types of resources.

Run all linked scripts with assertions enabled and their tracked JSON inputs present. They require Python, NumPy, SciPy and SymPy.
