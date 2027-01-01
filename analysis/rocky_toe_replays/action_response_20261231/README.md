# Exchange response and protected records

Run `python -B verify.py` with NumPy and SymPy. This regenerates results.json. Small last-digit differences are expected across platforms.

[Commit inventory](commits.txt) covers the 33 intervening commits d2a78136a exclusive through Life 0.166 at f435ca815 inclusive. The reservation for 13180 supplies no results. The key dependencies and corrections are as follows.

* The depth and spectator work of 13176 and the tree hierarchy supply the flavor question. The texture perturbation and measured mixing inputs of later passes do not independently fix masses.
* The 13177 metric test must be read with the later tree sign correction in 13178. A volume determinant alone cannot choose attractive gravity. The reflection and irregular-star calculations motivate checking an entire circuit.
* The 13179 Hamiltonian and all-copy gap work in Life 0.165 distinguish selection of Young shapes from storage of a logical state. This distinction drives the new encoding.

## Replays

1. [Singlet proof](singlet.md) and records.py give a family erasure code, a branch-specific minimum and independent particle loss bounds.
2. [Gravity tests](gravity.md) and patch.py give an exact scalar action across two triangulations, also under deformation. Each row contains coordinate volume times 24, two signed correction coefficients, and norm of mean gradient on the affine stress vector.
3. loops.py tests curvature normalization, vacuum subtraction, shot noise and the loss of linear response in relative entropy.
4. response.py tests coherent amplification without changing the profiles used for masses.
5. arrow.py tests whether that contrast implies an arrow, using exact stationary ratios and first-passage recursions.

## Separating the probe from the mass operator

Use [hierarchy.py](../tree_exchange_20261231/hierarchy.py) at emission fractions 0.6 and 0.525. Keep its depth k and p=(fraction/9)^k. Apply a bounded odd polynomial only in the probe arm,

    z(y)=sin(n arcsin y),     n=4 round(1/(4 sqrt(p)))+1.

This is a signed Chebyshev polynomial. A coherent two-dimensional rotation by arcsin y repeated n times implements it if that rotation is available. This assumes reversible access to amplitudes. The heavy level stays 1. At any fixed 0<b<1 the two light levels tend after filtering to sin(sqrt((1+b)/2)) and sin(sqrt((1-b)/2)). Consequently the hierarchy contrast (product of the two Vandermonde magnitudes divided by respective centered sums of squares, then divided by sqrt(3)) has a positive limit. The unfiltered value decays as sqrt(p_u p_d). The cost grows as 1/sqrt(p) per arm. At depth one the filter actually worsens contrast.

Rows give the two orders, raw and filtered contrast at b=.9, an illustrative repetition gain one above the ceiling of a sampled minimum, a positive fixed point and its local derivative. At depth seven the orders are 13073 and 20861. No mass, CKM angle, localization depth or physical CP sign has been fitted or predicted by this procedure.

## Long persistence in a reversible model

At depth seven use the unsigned contrast C and impose the odd continuation F(b)=sign(b) tanh(g atanh C(abs(b))). The sign convention is extra physics. Simultaneously exchanging the light levels of both species would preserve their product of signed Vandermondes. Refresh one of N binary records uniformly with positive probability (1+F)/2. This models an exchange update, without deriving the scheduler.

At b=2i/N-1 the up and down probabilities are (1-b)(1+F)/4 and (1+b)(1-F)/4. Stationary weights obey w[i+1]/w[i]=up[i]/down[i+1]. This is detailed balance with exact reflection symmetry. In the large N limit the log weight per record relative to the center is

    g integral_0^b atanh C(x) dx - ((1+b)log(1+b)+(1-b)log(1-b))/2

for b positive. This follows by integrating half the log transition ratio. Minimizing the entropy cost divided by the integral gives a numerical coexistence gain about 14.3184 at b about 0.5004. The limit field records two mesh estimates. This threshold depends on the probe and refresh law.

Finite rows contain nonnegative stationary mode, log10 stationary weight ratio at the grid point nearest .484 versus zero, and log10 mean number of updates from that point to first hit zero. The last quantity uses the exact sum over i above center through the start of sum_{j>=i} w[j] / (w[i] down[i]). At 8192 sites gain 14 gives a central mode but nearly 10^24 updates to return from the metastable branch. Gain 15 gives two dominant modes and about 10^52.4 updates. One update can leave the state unchanged. These are dimensionless counts. The stationary entropy production and ensemble odd mean are both zero. Long memory alone cannot explain a cosmological arrow.

## Sixth check added after parallel commit 5011d5aaa

[The four-volume comparator](../reciprocal_volume_witness_20270101/volumecode.md) gives a further exact consequence. Take any four labeled slots of our frozen-L singlet branch. On R use its oriented volume V_R, the alternating sum over omitted slots of 2i(C-C inverse) on the remaining ordered triple. On F use exactly the same permutation expression V_F on qutrits. The latter is a family observable, without assuming qutrits are spacetime spinors.

For each permutation of those slots, P_R P_F fixes the full state by boson symmetry. Thus P_R acting on the ket equals inverse P_F on it. Inverting every three-cycle changes the sign, giving

    (V_R + V_F)|psi> = 0.

Each term individually has zero mean by a simultaneous odd permutation. Although individually slot-dependent, their product is invariant under reordering the four slots. Its average over all quadruples is a physical permutation-invariant operator. The two observables commute, so the joint measurement on resolved slots has perfect opposite outcomes including coincident zeros.

The reduced R state commutes with every permutation and is supported on total spin zero. It is therefore maximally mixed on the irreducible (m,m) Specht space of dimension Cat_m. For four spins to be singlets the remaining spins must also be singlets. With V_R squared equal to 192 times the four-spin singlet projector, we obtain

    Prob(nonzero) = 2 Cat_(m-2) / Cat_m
    <V_R V_F> = -384 Cat_(m-2) / Cat_m  ->  -24.

The positive and negative nonzero outcomes have equal probability. This holds for every vector of the branch and so gives no logical readout or preferred cosmic handedness. At six carriers the nonzero probability is 2/5. The dense independent orientation.py test constructs both six-carrier wavefunctions and applies the two four-slot matrices on separate tensor factors. The orientation table lists analytic cross moments, with N=6 checked directly. The negative sign is fixed by using the same ordered permutation convention on both factors. A physical protocol for addressing identical carriers needs extra labels or an averaged measurement.
