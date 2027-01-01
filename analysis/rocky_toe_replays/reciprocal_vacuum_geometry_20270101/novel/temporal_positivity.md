# Irrational information exchange and a robust Pascal/Sperner temporal-memory witness

## Context and priority

Base master inspected: 0b4e023084b5073d866dbc6ee8249ce23d3b4b7a (Life v0.206). The existing Singer-Hankel experiment in `analysis/rocky_toe_replays/physical_discriminators_20261230/onephoton_hankel.md` realizes finite periodic phase spectra and compares exact finite quantum and classical dimension. `analysis/rocky_toe_replays/sourced_curvature_exchange_mass_20261231/temporal.md` supplies the ordinary SU(3)-invariant order-three primitive, the SU(3) octet's two-dimensional ordinary-exchange multiplicity and the irrational product trace 5/4. Earlier temporal-comb, Witting, Schmidt-number and controller work includes `analysis/toe_20261105_quantum_memory_interventions_and_dimension_bound.py`, `analysis/rocky_toe_replays/mediated_exchange_causal_memory_20261229/temporal.md`, and `papers/life/sections/08j_memory.tex`. The new question is not ordinary linear rank, nor merely whether a particular endpoint channel is entanglement-breaking: can a bounded **classical positive state-space** reproduce the native exchange phase for arbitrarily many independently chosen temporal interventions? The answer is no in the specified model, even though the observable matrix has rank only three.

Known antecedents: [Wolf and Perez-Garcia, Assessing Quantum Dimensionality from Observable Dynamics](https://doi.org/10.1103/PhysRevLett.102.190504) gives the signal-processing and stochastic-spectrum distinction; [Moore and Crutchfield](https://arxiv.org/abs/quant-ph/9707031) and [Ambainis and Freivalds](https://arxiv.org/abs/quant-ph/9802062) establish quantum-automaton separations. [Gallego et al.](https://arxiv.org/abs/1010.5064) develop prepare-and-measure dimension witnesses. The zero-diagonal Euclidean distance matrix's nonnegative-rank connection is standard, e.g. [Gillis and Glineur](https://arxiv.org/abs/1009.0880), whose paper also cautions against assigning a generic full nonnegative rank from geometry alone. The antichain inequality follows from the standard [Lubell proof of Sperner's theorem](https://doi.org/10.1016/S0021-9800(66)80035-2). The project-specific contribution is the exact physical exchange word and full-angle contrast, the robust antichain consequence for actual timed cuts, noise and shot accounting, and the explicit finite precision comparator. No priority claim over general finite automata, communication complexity or nonnegative rank is being made.

## 1. The primitive itself generates an irrational full-contrast clock

On three ordinary SU(3) fundamental qutrits let

    U_ij = (I+S_ij)/2 + omega (I-S_ij)/2,  omega^3=1, omega !=1.

These exchange operations preserve global SU(3) exactly and obey U_ij^3=I. In Schur-Weyl form the physical 27-dimensional space decomposes as

    3^3 = 10 x triv + 8 x std + 1 x sign.

The octet multiplicity plane std is one logical qubit. Prepare the globally invariant density matrix

    rho = (P_23^- - P_det)/8,

where P_23^-=(I-S_23)/2 and P_det is the totally antisymmetric projector. The operator P_23^- has rank nine, includes the determinant singlet, and commutes with global SU(3); removing the latter leaves rank eight. On the octet this is I_8/8 tensor the pure negative S_23 multiplicity line. Read the symmetric S_23 outcome E=P_23^+=(I+S_23)/2. This is an invariant physical initialization/readout, not arbitrary externally aligned internal color measurement. Preparation/measurement interactions are supplied, and the full physical system still uses three qutrits, not a physical single two-level particle.

Take W=U_12 U_23. On std, remove its common phase omega to obtain an SU(2) matrix with trace 5/4. If cos(phi)=5/8, the Cayley-Hamilton relation gives

    P_W(n) = Tr(E W^n rho W^(-n)) = (12/13) sin^2(n phi).

Here P_W(1)=9/16, sin^2(phi)=39/64, fixing the coefficient exactly. But a better word is

    V=U_12^2 U_13,    V^(-1)=U_13^2 U_12.

Both have exactly three positive primitive contacts. On std the determinant of V is one, its trace is -1/4 and cos(chi)=-1/8. The first transition probability equals 63/64=sin^2(chi), hence the native readout has **unit visibility**:

    P_V(n) = sin^2(n chi).

The physical forward probability is real rational at every integer n; c_n=cos(2n chi) obeys c_(n+1)=-(31/16)c_n-c_(n-1), c_0=1,c_1=-31/32. For W the corresponding coefficient is -7/16. Exact Eisenstein S_3 group-algebra multiplication verifies both traces and all 162 probabilities through n=80 independently of rounded phases. Numerical 27x27 matrices verify the same physics for longer sequences with all eight global SU(3) generator commutators zero. V is a full-visibility equatorial circle in the qubit's Bloch ball, reached by one supplied three-contact word; no adjustable phase angle occurs.

## 2. A finite homogeneous classical simulator cannot exactly reproduce the clock

Suppose a finite C-state stochastic memory, a fixed write distribution r, fixed transition T and fixed read effect q produce p_n=q^T T^n r. Every such sequence satisfies the characteristic recurrence of T. But p_n=(1-cos(2n chi))/2 has three independent exponential terms with frequencies 1, lambda, lambda*, where

    lambda + lambda^(-1) = -31/16.

The minimal annihilating polynomial contains the two complex frequencies. Consequently lambda must occur as an eigenvalue of T if the equality holds for every n. A finite stochastic matrix has unit-circle eigenvalues only at roots of unity. To see this for row-stochastic T, choose a maximum-modulus component of an eigenfunction with |lambda|=1. Equality in the triangle inequality requires every positively connected successor to have maximal modulus and phase multiplied by lambda. Follow such a successor path until a finite cycle repeats a vertex. The eigenvalue raised to that cycle length is then one. On the other hand, lambda cannot be a root of unity because lambda+lambda^(-1) would be an algebraic integer, whereas -31/16 is rational but not integral. Therefore no finite homogeneous classical stochastic model exactly reproduces the unbounded native sequence. The same reasoning applies to W, and to W^3 (a positive integer power of a non-root of unity cannot be a root of unity).

No claim that Nature has infinitely many classical bits follows: exact real probabilities at arbitrarily long times are an ideal limit, and an unfixed external timing controller, or continuous classical memory, changes the model. The result does not violate the Holevo bound. It concerns the complete family of distinguishable *settings*, not the number of independently recoverable classical bits from one qubit.

## 3. Stronger arbitrary temporal-cut result: Pascal's middle row controls the classical memory

The fixed homogeneous transition hypothesis is not even necessary for a finite two-input experiment. Randomize an early setting i and run V^i. At a designated temporal cut erase all extraneous control records and transmit only the counted memory. Randomize an independent late setting j, run V^(-j), and measure E. This gives the matrix

    P_ij = sin^2((i-j)chi)
         = (1-cos(2i chi) cos(2j chi)-sin(2i chi) sin(2j chi))/2.

The early and late setting choices are local to their respective stations and neither is supplied to the other. For a label set with R=max(i,j), pad each early and late word with U_12^3 blocks so that both always use exactly 3R contacts. Thus the duration does not carry the setting. The W^3 variant uses 6R and 12R contacts, respectively, with the same exact padding. A shared hidden persistent record crossing the cut counts as additional memory. Classical shared randomness correlated across the cut cannot be regarded as free; fresh independent local randomness is allowed. The experiment is causal, not retrocausal. If no-click events are present use unconditional outcome probabilities rather than setting-dependent postselection; zero diagonal and positive off-diagonal unconditional probabilities still suffice in the exact model.

There is a geometric interpretation: P_ij is one quarter of the squared chordal distance of unit planar points with angular coordinates 2i chi. Thus ordinary rank is exactly three for at least three distinct phases (the displayed factorization shows rank <=3, and any three-index principal determinant is 2P_ij P_jk P_ki>0). Irrationality ensures every off-diagonal entry is strictly positive and every diagonal is zero.

Let a finite classical memory of C possibilities have arbitrary early-setting distributions r_i on {1,...,C} and arbitrary late-setting effects q_j in [0,1]^C, so P_ij=r_i dot q_j. This factorization is necessary even with time-inhomogeneous classical processing and unlimited fresh local random numbers. It is stronger than the spectral test, and does not constrain the classical dynamics before and after the cut. Define A_i={m:q_i(m)=0}. Since P_ii=0, r_i is supported in A_i. If A_i were contained in A_j, P_ij would vanish. Thus the A_i are pairwise incomparable subsets of a C-element set. By Sperner, they form an antichain of size at most the largest binomial coefficient:

    N <= binomial(C,floor(C/2)).

For completeness, count permutations whose maximal subset chain contains an A_i: an antichain meets each chain at most once, giving sum_i 1/binomial(C,|A_i|)<=1; the bound follows. The largest layer attains the bound for the abstract antichain. It need NOT attain a nonnegative factorization of every specified probability matrix; we are proving a lower bound, not an exact classical minimum for all N. A finite N-label test can always be reproduced exactly by C=N (store the label and use the lookup effect). Four labels give the exact minimum C=4 versus 2 active quantum dimensions. The arbitrary N family requires unbounded C. Ordinary rank three alone cannot establish this.

This is an operational version of an information pattern in Pascal's triangle: the largest collection of zero-compatible causal histories carried by a finite positive record is bounded by the central binomial entry, while a two-dimensional coherent multiplicity can supply unbounded exact phase settings. It is not a derivation of physical spacetime dimensionality, nor a statement that the photon contains infinitely many accessible bits.

## 4. A robust finite-shot witness, including its cost

For empirical true probabilities satisfying P_ii<=epsilon, define

    A_i = {m: q_i(m)<=tau},  tau=sqrt(epsilon).

Then r_i(A_i^c)<=epsilon/tau. If A_i is contained in A_j, then

    P_ij <= tau+(1-tau)epsilon/tau = 2sqrt(epsilon)-epsilon.

Therefore the very same antichain bound holds whenever every off-diagonal entry exceeds 2sqrt(epsilon)-epsilon. At epsilon=0 interpret by a limit or use the exact proof. Taking delta to be the exact minimum ideal off-diagonal entry, a uniform absolute perturbation e<delta^2/4 suffices. This is a dimension witness under the counted-cut assumption, NOT a fully device-independent test of arbitrary ontology.

Exact integer Chebyshev recurrences certify the minimum ideal off-diagonal of each selected phase table after searching a range of possible concrete settings. The numerical search is for useful candidate words and is not claimed globally optimal; the ensuing certificates make no optimality assumption. Both 14 tables together were checked by actual physical 27D matrix evolution (max residual 3.15e-13; padded gate-word check <=6.01e-13):

| branch | N settings | excluded C <= | min delta | total primitive contacts | strict uniform entry error budget |
|---|---:|---:|---:|---:|---:|
| V | 4 | 3 | .40861985 | 42 | .0417425 |
| W^3 | 7 | 4 | .14937885 | 108 | .00557851 |
| V | 11 | 5 | .03648452 | 72 | .000332780 |
| V | 21 | 6 | .01361065 | 216 | .0000463124 |
| V | 36 | 7 | .00565327 | 648 | .00000798985 |
| W^3 | 71 | 8 | .00152037 | 1530 | .000000577882 |
| V | 127 | 9 | .000282003 | 966 | .0000000198815 |

For the four-setting V experiment use integer labels [0,6,1,7]; for W^3 seven settings use [0,6,5,4,3,2,1]. Other choices are in the frozen JSON. An ideal IID experiment with exactly zero true diagonals can use a less pessimistic shot allocation than a uniform Hoeffding bound. Set epsilon=delta^2/16. Observing zero events in each diagonal setting for M=ceil(log(.005/N)/log(1-epsilon)) independent trials gives all true diagonal probabilities <=epsilon with confidence at least 99.5% by binomial inversion and union bound. For off-diagonals require each estimated probability >=3delta/4, and take at least ceil(8 log(2N(N-1)/.005)/delta^2) shots each; the simultaneous Hoeffding error <=delta/4 follows at confidence 99.5%. Then the lower bound delta/2 exceeds 2sqrt(epsilon)-epsilon. Combined confidence at least 99%, preselecting the tested branch. The ideal four-setting design uses 638 trials each of its four diagonal settings and 407 each of its 12 off-diagonal settings, total 7,436; the seven-setting design uses 182,875 total. Nonzero observed diagonal events require proper recalculation of the one-sided confidence bounds, not the zero-event formula. These are statistical design figures, not hardware noise budgets.

## 5. Physical noise and a finite approximation clarify the distinction

Model one independent isotropic depolarizing channel of probability p on the active multiplicity qubit after every elementary contact, preserving the octet and all other degrees. At equal total contact count L, visibility is eta=(1-p)^L and the noisy matrix is P' = eta P+(1-eta)/2. Put epsilon=(1-eta)/2. Then the smallest off-diagonal is epsilon+(1-2epsilon)delta. The robust antichain certificate survives for

    sqrt(epsilon) < delta/(1+sqrt(1-2delta(1-delta))),
    p < 1 - (1-2 epsilon_max)^(1/L).

For V4 the per-contact p ceiling is .00285184 and for W^3_7 it is .0001197404. Full 27D density matrices using the chronological primitive words, explicit depolarizing to the maximally mixed 16-dimensional octet isotypic sector, and identity padding check both sides at 0.5 and 1.1 times these diagnostic values. Matrix residual <=1.35e-14; certificate true below, false above. Failure of this sufficient certificate does not establish a classical model. The larger tests become increasingly fragile: the table's exact unbounded memory lower bound is not a large-depth experimental threshold.

Conversely a finite classical approximate simulator exists for *all* phase choices, allowing arbitrary local early/late setting processing. Use C equally spaced phases as hidden states. For given ideal write point on the unit circle, choose probabilistically the endpoints of the regular polygon edge intersected by its radial ray, so that the mixed planar vector equals this radial intersection. The receiver evaluates the desired chord-distance probabilities of the two hidden endpoints, without access to the ideal phase. The radial error is at most 1-cos(pi/C), hence the probability error is uniformly bounded by

    (1-cos(pi/C))/2 <= pi^2/(4 C^2).

This is a legitimate classical prepare-and-measure model with finite alphabet, no hidden shared random phase, though local preparation and read control may use external continuous computation from their respective settings. It is not a fixed homogeneous stochastic-transition simulator. The bound was reached in explicit 2,048 x128 setting controls for C=3,4,8,16,32,64 (C=16 error .00960736; C=64 error .000602272). For W multiply the bound by its visibility 12/13. The exact-cut obstruction and this constructive finite-precision upper bound together distinguish unlimited precision from unlimited accessible information. They suggest a useful TOE design constraint: quantify finite record capacity and calibration separately from coherent exchange amplitudes; if clock physics only supplies finite precision, an exact irrational orbit cannot by itself rule out all classical information laws.

### The free shared-reference loophole is real, not merely hypothetical

The unbounded exact classical-state lower bound counts every persistent shared record. If a continuously valued shared random reference is declared free, the complete single-qubit phase family admits a two-bit classical message. This is a direct use of the established [Toner–Bacon protocol](https://arxiv.org/abs/quant-ph/0304076); indeed [Renner, Tavakoli and Quintino](https://arxiv.org/abs/2207.02244) extend two-bit simulation to arbitrary qubit POVMs and prove minimality for their general scenario (not this restricted orbit). Specifically take two shared independent uniform random unit vectors x,y. Early direction a sends alpha=sgn(a dot x) and c=alpha sgn(a dot y). Late direction b computes beta=sgn(b dot (x+c y)); the output event is alpha beta=-1. The established expected product is a dot b, giving exactly the full-visibility phase probability (1-a dot b)/2. Even the diagonal is zero on every random seed, because the two terms of a dot (x+c y) have the same sign alpha. A 100,000-sample Monte Carlo sanity check per setting on the seven-label V orbit gives zero total diagonal events and agrees with the target to within .01. The shared continuous seed crosses the temporal cut and is precisely the resource forbidden by the finite-total-memory premise. In other words, no claim of distinguishing the restricted quantum clock from every classical hidden-variable ontology is warranted; the physical cost of retaining references must itself be specified and tested.

## 6. Replay and boundary

Run `OPENBLAS_NUM_THREADS=1 python temporal_positivity.py` (Python + NumPy); it writes `temporal_positivity.json`. Includes exact S_3 group-algebra checks, all physical phase-table entries, antichain enumeration through C=4 (3,6,20,168 antichains including empty), noise controls, shot estimates and approximation controls. No access to a physically single photon, autonomous clock scheduler, physical gauge interactions, loss-corrected laboratory phase reference, or hidden cosmological process has been assumed. This is a positive-semantics discriminator for a specified temporal memory bottleneck and native exchange word. It neither derives a new QED correlation nor proves temporal entanglement or a completed TOE.
