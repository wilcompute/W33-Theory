# The binary signature restriction as a dynamical pair-lock

Following the actual K5 signed tree selector (quantum_tree_fields_20261231/signature.py and fermionsign.py), not a prescribed binary subspace. All 125 trees are uniformly weighted in the projected four-fermion comparator. Write theta_e for ten relative compact phases and W=(1/125) sum_T cos(sum_(e in T) theta_e). In the earlier work the binary w_e=±1 restriction gives 50 Lorentzian metric assignments with W=-27/125, next binary value -15/125. But the unrestricted common theta_e=pi/4 gives W=-1 with no signed-metric interpretation. Here a separate, local pair transfer produces a competitive lock.

## Actual pair transfer and its continuous sufficient threshold

Use two two-spin-orbital sites with one mobile pair and a positive destination energy Delta. Supply a number-conserving pair transfer with two distinguishable coherent routes: a reference route t and a route t exp(2i theta), the latter carrying two unit-charge transfers through the relative phase. In the two-dimensional pair subspace the exact projected hopping Hamiltonian is

    [[0, t(1+exp(-2i theta))], [t(1+exp(2i theta)), Delta]].

A physical realization of the two-state comparator is a quartic pair creation/annihilation term between occupied source/destination orbitals, with the singly split states decoupled by the supplied pair-only dynamics (or a separately enforced positive energy cost). Local site parity is conserved. There is no supplied binary phase in this Hamiltonian. Its ground energy is E=(Delta-sqrt(Delta²+16t² cos² theta))/2. This exact energy has degenerate minima at theta=0,pi, and

    E(theta)-E(0) >= Kmin sin²(theta),
    Kmin=4t²/sqrt(Delta²+16t²).

This follows by rationalizing the radical denominator. Pair-only transport and a coherent reference path have been supplied; global fermion parity by itself does not imply a cos(2theta) lock or select either phase, nor is ordinary single-route transfer enough (its phase is a basis convention). Charge-two Higgs phases and two-pair tunneling are established comparators, e.g. https://doi.org/10.1103/PhysRevD.19.3682 and https://www.nature.com/articles/s41534-019-0231-2 . Four molecular parameters and 65 phases each checked exact two-state eigenvalues.

Consider g W + sum_e(E(theta_e)-E(0)), g>0, in the tree-projected static phase model. Round each theta to its nearest multiple of pi, set delta to the remainder in [-pi/2,pi/2] and w to that sign. For any tree's four edges,

    |cos(sum delta)-1| <= 4 sum (1-cos delta_e) <= 4 sum sin² delta_e.

The first inequality is the squared telescoping triangle inequality for the product of unit phases, followed by Cauchy. The weighted signed tree difference is bounded by this absolute error; each edge appears in 50 of 125 trees, so

    V(theta) >= g T(w)/125 + (Kmin-8g/5) sum_e sin² delta_e.

Therefore if Kmin>8g/5, the global minima over ALL continuous phases are exactly the previous fifty binary Lorentzian assignments. No numerical phase search or binary truncation is required for this sufficient inequality. E.g. Delta=4,t=2 gives Kmin≈1.78885 so suffices for g=1. It is not an exact necessary threshold.

For a supplied sinusoidal lock K sum sin² theta the common-angle counterexample minimizes cos(4theta)+10K sin²theta at cos(2theta)=5K/4 when K<=.8. Its energy is -1+5K-25K²/8. This is lower than -27/125 when K<(5-sqrt(25-4*(25/8)*(.784)))/(25/4)≈.176. Thus weak pair locking fails even though binary stationary points exist. The numerical optimization includes both common-angle and Lorentzian starting points, plus 12 generic starts, not a global continuous classification in the intermediate interval.

## Exact compact four-angle threshold and dynamical Hamiltonian

Retain four local angles 0,pi/2,pi,3pi/2 and no binary restriction. All 4^10=1,048,576 assignments are evaluated exactly using integer real fourth roots of unity in every tree. With n off-binary angles, the minimum unnormalized tree scores for n=0..10 are

    -27,-27,-27,-31,-51,-61,-51,-31,-27,-27,-27.

Adding K n to T/125 gives the exact threshold Kcrit=34/625=.0544. Strictly above it all ground assignments are the fifty binary Lorentzian signs; at equality 240 five-off-binary competitors tie with those fifty. For a local pair-transfer mediator on this four-angle clock, the exact increment between even/odd wells is (sqrt(Delta²+16t²)-Delta)/2, so this exact threshold applies to its projected local energy (not the stronger continuous guarantee).

Quantize ten four-angle registers with Hamiltonian diag(T/125+K n) -eta/2 sum_j(V_j+V_j^dag), where V shifts a register by one clock position. This is a reversible phase Hamiltonian, not a classical postselection. Ground is unique for eta>0 by Perron-Frobenius (connected shifts). Exact symmetries are vertex S5, global complement, and conjugation. Thus the full 1,048,576-dimensional ground search reduces without restricting its ground to 2798 normalized orbit vectors. Construct actual sparse shift matrix via orbit sizes, check symmetry, and perform numerical ground eigensolves at fifteen (K,eta) choices.

| K | eta | weight on the 50 Lorentz assignments |
|---:|---:|---:|
| .03 | .01 | 2.17e-10 |
| .06 | .001 | .9992023 |
| .06 | .01 | .9277348 |
| .06 | .1 | .0032134 |
| .1 | .01 | .9689601 |
| 1.61 | .01 | .9997866 |
| 1.61 | .1 | .9749336 |

High switching can destroy the signature even above the static threshold. No one time direction is selected, by exact symmetries. For K>Kcrit let gap d be the exact minimum energy contrast to the complement of the 50 assignments. Trial one of these basis states has energy E0 and hopping expectation zero; hopping operator norm <=10 eta, hence ground weight outside is <=10 eta/d. The complete numerical runs and three separate two-active-edge controls satisfy the bound. This is a local clock kinetic model with the tree energy and pair mediator already projected, not a proof of projection validity for arbitrarily fast clock or matter dynamics.

For the continuous rotor comparator H=-U sum d²/dtheta² +V, finite kinetic energy means there is no exactly binary supported normalizable state. Nevertheless choose a product cosine bump in intervals of half-width a around any minimizing signed tree, vanishing at interval boundaries. Its energy excess is bounded by 10 U pi²/(4a²)+10 (4t²/Delta+4g/5)a². The second term uses the upper derivative bound on the pair penalty and the angle-sum small-displacement estimate 1-cos x<=x²/2. For fixed couplings, optimizing a for sufficiently small U gives O(sqrt U). The previous pointwise lower estimate then bounds the probability of a rounded non-Lorentz assignment by excess/(12g/125), and the expectation of sum sin²delta by excess/(Kmin-8g/5). There is thus controlled concentration in the rotor limit U→0; not exact discreteness at nonzero rotor kinetic coefficient. This argument uses the supplied adiabatic projected potential, not an unbounded microscopic Born-Oppenheimer estimate.

## Gauge obstruction and relational repair

Residual Z2 gauge symmetry by itself cannot define the metric signs: vertex gauge products transform a uniform all-positive assignment into a negative star, hence Euclidean and Lorentzian signatures would be gauge-equivalent if the bare edge signs were treated as conventional gauge links. Ordinary Higgsing to Z2 is insufficient.

A relational implementation supplies five dynamical charge-one phase reference clocks c_i and ten links a_e, with Z4 gauge action a→a+D u, c→c+u, D edge incidence. The physical phase theta=a-Dc is invariant, so both the pair and tree comparator may depend on theta. Gauge averaging yields an exact physical basis |theta>_phys=4^(-5/2) sum_c |theta+Dc,c>. It is an isometry because the gauge orbits are disjoint and free; physical Hilbert dimension 4^10 within kinematic dimension 4^15. A link angle shift commutes with the vertex gauge action and acts on theta by the identical shift, so the quantum clock result survives exactly in this relational gauge-invariant realization. Tested sample transformations and every link shift. Nonzero reference kinetic terms also induce relational shifts and can compete with the lock; they are not required for this isometry and were not included in the previous diagonalization. Additional reference degrees and couplings are supplied, not derived from the original W33 information cell. Neither genuine Lorentz covariance nor chirality nor spacetime causal dynamics follows from local signature selection.

Replay python binary.py (NumPy/SciPy). The packet verifies exact discrete thresholds, continuous sufficient and counterexample conditions analytically, actual full compact clock dynamics numerically, plus all listed checks. No external physical constants or phenomenological fits enter.
