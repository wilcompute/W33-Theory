# Exchange history and interacting sectors

Read alongside [the exchange construction](EXCHANGE_CLOCK.md) and [the optical theorem and circuit](QUTRIT_BOUND.md). Run real_space_check.py, exchange_spectrum.py, optical_exchange.py, optical_bound.py and mirror_cell.py in this directory with Python, NumPy and SciPy, redirecting stdout to the corresponding JSON. For group computations run frame_orbits.py, orbit_pairs.py and short_types.py with mmgroup, then packing.py with SciPy. The earlier twists.json, residual.json and quotient.json fix the representation.

## One projector changes the dynamics

Let S swap the complete blocks, H be the earlier exchange and $S_L,S_R$ swap their two Pauli factors. With $P_j=(1-S_j)/2$,

$$H=S_L+S_R-I=S-4P,\qquad P=P_LP_R=|\mathrm{vec}(I_4)/2\rangle\langle\mathrm{vec}(I_4)/2|.$$

The last identity uses the original real computational basis. The relative propagator is $I+(e^{4it}-1)P$. Its determinant winds once between 0 and π/2. This winding compares the two fixed phase conventions. It is not a classification modulo arbitrary global phases. On adjacent bonds $P_{12}P_{23}P_{12}=P_{12}/16$ and conversely, so $4P_j$ obey Temperley–Lieb relations with loop weight four. Here j labels a bond. Disjoint bonds commute.

For a path of three blocks, apply the first bond then the second with equal durations. Transport $Z\otimes I$ from block one by conjugation and take the squared Frobenius norm of its commutator with $X\otimes I$ on block three, divided by 256. At π/4 the H and S values are 0.46875 and 0.328125. Both end at one. This distinguishes intermediate information transfer within identical circuit connectivity.

## A tensor pole with the wrong dispersion

Choose continuous ferromagnetic ring dynamics $\sum(P_L+P_R-gP_LP_R)$ on neighboring blocks, with both factors polarized. This sign and vacuum are assumptions. The endpoints are $(I-H)/2$ and $(I-S)/2$. The local simultaneous lowering of both factors is the magnetic weight −2 component of an internal rank-two tensor. Its momentum superposition creates a uniform relative-momentum vector u in the one-flip-per-factor sector.

At total momentum k the exact Hamiltonian is $\mathrm{diag}(2-\cos p-\cos(k-p))-gvv^\dagger$ with $v_p=(1-e^{ip})(1-e^{i(k-p)})/(2\sqrt N)$. The two factors are distinguishable. The product of the two antisymmetric bond projectors gives the outer product. The positive-frequency resolvent is $u^\dagger(z-H_k)^{-1}u$. At zero coupling and first nonzero k on an even ring each energy carries weight $2/N$. At g=2, the whole-block swap translates a double flip intact and the correlator is exactly

$$G(z,k)=1/[z-(1-\cos k)].$$

The pole has residue one even where other states share its energy. It is quadratic and need not be spectrally isolated. At N=128 and first nonzero momentum the largest weights at g=0,1,1.9,2 are 0.015625, 0.04801, 0.32787 and 1. This is the coupled spin–orbital setting studied in [Physical Review B 58, 10276](https://doi.org/10.1103/PhysRevB.58.10276). An internal tensor on a ring does not establish spacetime helicity, Lorentz symmetry or a gravitational Ward identity.

## A charge-preserving mirror cell

Take eight same-chirality Weyl flavors in two quartets with charges (−10,−6,4,12) and (−11,−1,3,9). Each sums to zero, their cubic sums are +576 and −576, and no pair admits a neutral mass. These are model charges. They cancel the perturbative cubic and mixed gravitational U(1) anomalies.

In each quartet let $b_{ij}^\dagger$ create the normalized two-spin singlet. Use $b_{01}^\dagger b_{23}^\dagger+\mathrm{h.c.}$ on the 256-state local Fock space. Its lowest two distinct energies are $-\sqrt2,-1$, with unique neutral spin-singlet ground state, half-filled one-body density and zero anomalous bilinear. The combined cell has gap $\sqrt2-1$.

The two separate quartets would retain unwanted independent phase symmetries. The seven independent rows of mirror_cell.json specify neutral quartic terms. Use creation at positive entries and annihilation at negative entries, convert annihilator doublets with the invariant epsilon tensor, and contract consecutive pairs to normalized spin singlets. Each row and its adjoint together have norm at most four by triangle inequality. Adding the last five terms with coefficient .005 each leaves a gap of at least $\sqrt2-1-0.2$ by eigenvalue perturbation bounds and leaves one continuous diagonal flavor phase. This bound concerns one cell. It does not prove that the mirror stays gapped in a slab with hopping, that modes cannot migrate inward or that the surviving wall has a consistent gauge dynamics. See [symmetric mass generation](https://www.mdpi.com/2073-8994/14/7/1475).

## Resolving the regular representations

The representation is monomial on the selected lift in the mmgroup coordinate frame. Decode each generator on all 196884 coordinates using base-three digits, recover signs separately, and check against an independent vector. The K-fixed frame has 24852 coordinates including the trace. The three branches have 7, 105, 80 invariant lines after accounting for stabilizer signs. Removing the trace leaves 191. Free coordinate orbits already give 36 regular copies in BCTX and 48 in YZ. The choice of frame matters here.

The independent real_space_check.py test builds the two-flip Hamiltonian in position space on rings of size 3 through 12 and verifies the stated Fourier reduction at every momentum and four couplings. Maximum residual was below 2e-14.

For the shorter signed orbits, evaluate every quotient word and verify all generator edges. There are 39 character types. A regular character vanishes away from identity and has exactly one invariant. Thus packing.py takes one orbit with a trivial constituent and fills the remaining dimension with orbits without one, respecting supply. A partial character larger in absolute value than the remaining dimension at any element cannot be cancelled. Keeping just distinct character columns preserves the vanishing test.

Exactly two type combinations survive, index pairs (1,7) and (4,9) in short_types.json, each combining two degree-96 actions. Each supplies four disjoint copies. Including the whole 300-dimensional A sector, even the extra trace, does not increase the maximum. The eight displayed seed pairs all lie outside A. Thus 84 + 8 = 92 copies can be realized on disjoint unions of whole coordinate orbits. The remaining capacity of 24 out of 116 complex regular summands requires splitting orbit modules. The smaller pairs have regular character, not a free action on the underlying points. This is a statement about this specific frame and lift.
