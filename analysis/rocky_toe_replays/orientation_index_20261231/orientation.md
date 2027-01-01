# A relational Weyl sign, including its failure modes

## From an ordered exchange to a clock

Work first on four addressable spin halves in the total singlet plane. Write C=S12 S23 for a real three-cycle. Direct compression in matter.py gives

    C+C^T = -I,   Q=(C-C^T)/(i sqrt(3)),   Q^2=I,   V=sqrt(192) Q.

A multiplicity Bell pair in matched real bases has (Q_R+Q_F)|pair>=0. This implements the nonzero orientation sector. In a larger symmetric branch a chosen quadruple can instead have zero volume. Four resolved slots or a separate logical implementation are required. A bare slot volume does not preserve the permutation-symmetric space.

For a three-address translation T set D=(T-T^T)/(i sqrt(3)). Then

    exp(2 pi i Q_R tensor D / 3) = P_+ tensor T + P_- tensor T^-1.

The generator Q_R tensor D is real. In the paired state the clock direction has mean zero, correlation +1 with spin sign and -1 with family sign. The period and coupling scale are supplied. A trit tells time modulo three. Longer signed counts require a winding record or a larger clock. They are not the unsigned number of exchanges.

## A concrete interface to matter

Use a four-dimensional Wilson band, in the tradition of [Kaplan's domain wall](https://arxiv.org/abs/hep-lat/9206013). The supplied coupling is a normal hopping multiplied in its odd part by Q_F. Denote the branch eigenvalue by f, the clock sign by q=-f. With Gamma_1..3=X tensor (X,Y,Z), Gamma_4=Y tensor I and Gamma_5=Z tensor I, use

    H_f(k) = sum_{a=1..3} sin(k_a) Gamma_a + f sin(k_4) Gamma_4
             + (M - sum_{a=1..4} cos(k_a)) Gamma_5.

Here M=3 is representative of 2<M<4. The sign-sensitive term uses the antisymmetric part of the actual cycle, not its trace. The placement of Q_F in the normal hopping and the existence of a normal dimension are extra assumptions. The opposite choice of coupling flips the common sign below.

The normalized five-vector has degree f with the specified negative-mass corner convention. At a preimage of the negative mass pole every sine vanishes. Only the all-zero corner has negative mass and its kinetic Jacobian has sign f. The direct sum has degree zero. At M=3 the bulk squared energy is 1+2 sum_{i<j}(1-cos k_i)(1-cos k_j), so the whole torus is gapped. On an open normal slab, the tangential kinetic part anticommutes with the remaining terms. Therefore an exact zero requires each tangential sine zero. At the origin the hopping is a partial isometry and the two faces leave two spin states each. At any other corner the onsite mass is at least two while the open normal hopping has norm one. Thus the corner test is exhaustive for exact zero energy. At generic M, finite thickness can hybridize the faces.

The computed chirality is tr(v1 v2 v3)/(2i) on each two-dimensional zero subspace. The first and last faces give (f,-f). This is the orientation of a linearized Weyl Hamiltonian. No Standard Model gauge representation has been derived.

## Stronger than a low-energy sign match

Let R=Gamma_4 on every site. For arbitrary Hermitian spatial coefficients of the displayed Clifford terms, independent of orientation, one has

    H_- = -R H_+ R.
    R exp(+i n H_-) R = exp(-i n H_+).

On the first face the lab Hamiltonian is -q sigma dot k in matched bases. Using signed ticks n=q t gives -sigma dot k in either branch. The second face gives the opposite. The bulk identity uses opposite laboratory time intervals, also for the disordered cases in relational.py. A positive count of updates by itself does not reverse orientation. A common reference for which way a clock pointer advances must be specified. The tests compare conditional propagators. They do not implement an autonomous history-state constraint.

A common scalar onsite potential spoils the generator identity (a uniform scalar can be an unobservable global phase). An explicit mixing term m X_sector tensor R anticommutes with the full doubled Hamiltonian. It gives squared energies E^2+m^2 exactly, including the boundary. Distinct cycle eigenvalues forbid this term if the single-sector cycle is conserved. Joint spin-family cycles can act trivially on the paired space, so that conservation is an extra requirement.

## Energy and charge audit

Tick identification sends the two lab generators to opposite signs of the same h. At zero chemical potential and common positive inverse temperature beta, the Fermi factors obey n_beta(h)+n_beta(-h)=I. Except at zero energy or infinite temperature, the two cannot both be equilibrium populations for the same positive-temperature tick Hamiltonian. A state preparation conditioned on orientation would need an explanation.

Independently, rewriting the second cone using holes changes h(k) to -h(-k)^T, reversing its cone sign and its Abelian charge. For two independent equal-charge lab species of opposite handedness this produces two equal-handed species of opposite charge. Their linear and cubic charge sums vanish and a neutral pair mass is allowed. This alternative is a change of field convention. The two orientation branches of one controlled system need not be simultaneous species. Neither interpretation establishes chiral gauge matter.

## Arrow audit

clock.py uses two rings. With probability r reverse the orientation at fixed address, otherwise step in its direction with probability p or against it with probability 1-p. The stationary uniform measure has a naive forward versus backward path KL per step of

    (1-r)(2p-1) log(p/(1-p)).

Complex conjugation reverses Q. With the physical involution of this model theta(q,x)=(-q,x), the transition matrix obeys P(i,j)=P(theta j,theta i) exactly. The corresponding path KL is zero. At p=.95,r=0 the naive 2.65 nats are entirely due to the choice of reversal. See [generalized reversal and parity](https://arxiv.org/abs/2504.05980).

Now let a passing pointer reversibly XOR a fresh fair bit into a tape bit initially wrong with probability e. The tape gains log(2)-h(e) nats of mutual information per independent pair. Comparing forward paths to reversed paths reinitialized from the same fresh distribution gives (1-2e) log((1-e)/e)/2. Both quantities vanish at e=1/2 and are independent of which way the pointer travels. The joint Shannon entropy is conserved by XOR. Using the exact final ensemble for the inverse restores the initial state. This identifies a low-entropy record resource, not an intrinsic irreversible law. A single fixed sign copied many times contains at most one bit in total.
