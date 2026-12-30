# A static two-body orientation parent and an exactly closed cooling law

This advances the controlled orientation preparation from master 75944d6ada1a4120e291d053468be190935da0c9 (hodge_clock packet and Life claims L902–904). Those results established scalar pair controllability and a 145-pulse clock record, but required initial cooled singlets. Here a static strictly two-body parent Hamiltonian has exactly the previous extremal orientation glove manifold as its ground space, and a supplied symmetry-preserving bath cools toward it with an exact eight-state master equation. The bath is an explicit physical resource rather than hidden unitary purification.

## Exact parent, no arbitrary many-body projector
Use the same four dimension-four Dirac spinors, with Clifford generators Gamma_a. Let K_i=Gamma_1 Gamma_2 Gamma_3 Gamma_4 at pointer i, Ksum=sum_i K_i. Let C=sum_{a<b}(sum_i i Gamma_a^(i) Gamma_b^(i))² be the collective Spin(4) Casimir; D=16I-Ksum². Both are positive, reflection-even and commute. Each consists only of onsite constants and pair interactions, since all square cross terms have support on two sites. In particular D=12I-2 sum_{i<j} K_i K_j. Define H=λ C+μ D with λ,μ positive.

The old signed orientation operator A has maximum magnitudes ±8sqrt(3) and both extremal eigenspaces are dimension two Spin(4) singlets. On the rank-ten singlet space the exact identity

A² P_singlet = 12 Ksum² P_singlet

holds, checked by integer matrix multiplication with the scaled Casimir spectral projector. Thus the simultaneous C=D=0 ground space is exactly the rank-four extremal orientation space, i.e. the sum of both perfect-glove supports. This ground is not a unique handed vacuum: A and the total chirality Ksum anticommute, and although parent H has this extremal ground degeneracy, its reflection-invariant thermal state has zero mean A.

The complete joint spectrum (C,D; multiplicity) is:
(0,0;4), (0,16;6), (12,12;64), (16,0;18), (16,16;36), (32,16;54), (36,12;64), (48,0;10).
This also follows by decomposing each spinor as (2,1)+(1,2), counting sites of each chirality and adding SU(2) spins; C=8[j_L(j_L+1)+j_R(j_R+1)]. D=16-(2r-4)^2 for r left sites. At λ=μ=1 the parent has spectrum 0^4,16^24,24^64,32^36,48^128; general exact gap 16 min(λ,μ). All eight joint projectors are integer matrices divided by small denominators 6,4,3,4,2,4,3,12, verified by exact polynomial projection and dimensions.

This is a local cluster Hamiltonian using a tetrahedral complete interaction graph. Independent cells at bounded degree have a volume-independent gap and product Gibbs ensemble. A single cell ground state does not select absolute orientation, and independent cells do not spontaneously give macroscopic sign order. A sign-blind initial density on each ground cell is P_ground/4 = (rho_++rho_-)/2. The prior clock readout can be compiled for both extremal multiplicity states using independent parity-sector controls. Conditioning on sign yields the uniform rank-two quantum glove of the corresponding sign, with exactly identical proper marginal states. The clock must be initialized, and discarding/resetting its unbiased sign record loses one bit (unless coherently uncomputed or other side information is retained).

## A local symmetry-preserving bath
Couple each pointer i to an independent vector-component bath by the four Hermitian operators Gamma_a^(i), with identical component spectra. The total Hamiltonian can preserve Spin(4) and reflection if the bath transforms as a vector, so the bath can take angular momentum away; a bath coupled only through scalar exchange operators cannot change the singlet population. In the supplied Davies weak-coupling generator, decompose each Gamma into components at Bohr frequencies. Set downward transition strengths to one and upward strength exp(-β ΔE), corresponding to a prescribed thermal spectrum satisfying detailed balance. No physical bath material is inferred. Because the local Gamma matrices generate every local matrix algebra and all rates are nonzero for β finite, their spectral components have only scalar joint commutant; this gives a unique faithful stationary Gibbs state in the finite comparator. No closed-system unitary cooling is claimed.

More than stationarity is available: the algebra spanned by the eight joint projectors is closed under this quantum bath's dissipator. Indeed for every joint shell B, the operator sum over all 16 conjugations Gamma_a^(i) P_B Gamma_a^(i) equals an exact linear combination of the eight projectors. We verified all coefficients in integer arithmetic using the small-denominator projectors and signed-monomial Gamma actions. The normalized shell population transition rates (destination rows, origin columns) are recorded in JSON. Columns sum to 16, and dimension-weighted rates obey reciprocity d_a R_ba = d_b R_ab. The Bohr energy projections preserve this shell algebra even for equal-energy coincidences, so a shell-uniform initial state has exactly eight autonomous population equations. The reported relaxation gaps are those of this closed population generator, not guaranteed full quantum-Lindblad gaps.

For λ=μ=1, the Gibbs ground weight is
p_g=4/[4+24exp(-16β)+64exp(-24β)+36exp(-32β)+128exp(-48β)].
At β=.3 it is .94166281; at β=.5 .99789235; at β=1 .999999324. But cooling is not instantaneous: starting maximally mixed, at time 16 the ground populations are .8925166, .5400393 and .1715571 respectively. The population relaxation gaps are .17780449, .03851571 and .000726616. A colder bath can strongly slow preparation even while it improves final fidelity.

## Exact activation barrier and bath cost
For the two nonground shells (C,D)=(0,16),(16,0), the nearest accessible lower-energy path requires activation through (12,12). The first trap has only that outgoing neighbor, and the second may also reach (36,12), which is always higher than (12,12). Their barriers are respectively positive parts of 12λ-4μ and 12μ-4λ. For all λ,μ>0 at least one is at least 8min(λ,μ), half the exact parent gap. Therefore a Gamma-only thermal relaxation mechanism cannot make both traps downhill by static reweighting. In fact the population spectral gap has an upper bound via testing a singleton trap in its reversible Dirichlet form, proportional to exp(-β barrier), whenever the trap's stationary weight is small.

At λ=μ=1 the two E=16 traps, ground E=0, and transient E=24 shell determine the cold asymptotics. The activated transitions into E=24 have rates 16 exp(-8β) and (32/3)exp(-8β); its downhill decay weights to ground and the two traps are 1,3/2,3. Eliminating that fast state gives the two-trap transient matrix for positive decay rates
[[128/11,-32/11],[-96/11,160/33]]
times exp(-8β). Other excited shells are fast in the zero-temperature limit. Hence the slowest population relaxation eigenvalue is asymptotic to ((272-16sqrt(157))/33) exp(-8β), approximately 2.16729014 exp(-8β). This is an activation mechanism in the supplied bath, not a physical universe temperature.

The initially maximally mixed parent state has energy 36 and entropy ln256 (units λ=μ=1, k_B=1). Equilibrium as β→∞ has energy zero and entropy ln4, so cooling exports heat 36 and removes ln64 of system entropy. At β=.5 the simulation exports 35.96548 heat, removes 4.13951 entropy, and produces total entropy 13.84323. Total entropy production is β Q_bath-(S_initial-S_final) >=0, with values recorded. This accounts for the entropy/energy resource that the previous closed scalar-exchange protocol explicitly could not supply. Ground-state cooling of M independent cells does not guarantee all ground simultaneously: probability p_g^M, requiring β logarithmic in M for fixed all-good tolerance. The construction is finite and scalable as disjoint cells, not a derivation of long-range orientation or a fundamental thermal bath.

Primary context: Davies, Markovian master equations, Commun. Math. Phys. 39, 91 (1974) https://doi.org/10.1007/BF01608389 ; Spohn, Entropy production for quantum dynamical semigroups, J. Math. Phys. 19, 1227 (1978) https://doi.org/10.1063/1.523789 . These established open-system principles support the supplied bath analysis, not the derivation of its microscopic origin.

## Removing the activation bottleneck without changing the parent

The activation barrier is specific to one-pointer vector bath couplings, so I tested an expanded but still strictly local interaction family. Add all local Hermitian bivectors i Gamma_a Gamma_b and all six scalar pair terms C_ij as additional bath couplings, at the same individual downward rate scale. The bath must carry the corresponding tensor representation for the bivectors, and scalar pair coupling is symmetry-preserving on its own. Both families preserve the exact eight-shell algebra; every additional rate, including intralevel transitions, is certified by integer identities on the small-denominator joint projectors.

Crucially, the (C,D)=(0,16) trap now decays directly to ground at rate 32 through the pair terms; the (16,0) trap directly at rate 16/3 through the on-site bivectors. Equilibrium weights and heat/entropy accounting are unchanged. At β=.5 the enhanced population gap is 4.763356 and ground weight at t=4 is .997892342, compared with Gamma-only .03851571 and .269782714; at β=1 the gap is 5.286740 and t=4 .9999993195, compared with .000726616 and .164130225.

The zero-temperature enhanced population generator has exact characteristic polynomial

z(z+32)(2z+11)(3z+16)(3z+92)(z³+76z²+1784z+12480)/18.

The cubic block has real roots (the same-energy subblock is reversible) and every root lies below -16/3: substituting z=u-16/3 gives u³+60u²+(3176/3)u+134336/27, positive for u≥0. Thus the exact cold-limit population relaxation gap is 16/3, and the exponentially small bottleneck is removed for equal parent weights. This is an autonomous *supplied local bath comparator* with an explicit fast-cooling Markov solution, not a proof that the original closed information system provides such bath fields or their spectral densities.

## Local links cannot simply act as handedness fields

The previous rank-two sign gloves have identical proper marginals. Any two-cell Hamiltonian term whose support misses at least one pointer in either cell therefore has identical product-state expectations for that cell's two uniform glove signs. A first-order classical energy preference for alignment between those encoded sign states cannot come from such terms. This does not exclude off-diagonal logical transitions or higher-order effective interactions. A scalable interacting sign-memory system thus requires a separate mechanism from the static cell parent and cooling.

