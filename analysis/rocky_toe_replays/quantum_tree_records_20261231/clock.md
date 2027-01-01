# Tree transducer: coherent shape, volume-sensitive activity and calibration no-go

Starting from the weighted tetrahedral tree state of a8bc8fff and ADM tree polynomial of d2a78136a, this module removes the supplied abstract sampling distribution and gives a finite incidence-local microscopic **transfer experiment**, distinct from the previous static tree ground-state preparation. It is a comparator with deliberately chosen vertex-edge hopping and an initially filled centered vertex sector, not a physical cosmology.

## 1. Exact coherent local tree generation at all times

Let C be twice the oriented vertex-edge incidence matrix of K4 (4×6), Q the matrix of tetrahedral vertex coordinates divided by two (4×3), so Q^T Q=I and Q Q^T=I-11^T/4. Then D=Q^T C is precisely the 3×6 matrix of tetrahedron edge vectors of the earlier tree calculation. Set B=C sqrt(Z), A=Q^T BB^T Q=D Z D^T. Supply the fixed real one-body hopping Hamiltonian

    h = [[0,B],[B^T,0]].

There are ten fermion modes: four vertex modes and six edge modes. Only incident vertex-edge pairs hop. Fill the three orthonormal centered vertex orbitals Q (the uniform vertex mode is empty and dark), leaving the six edge modes empty. Fock evolution preserves number exactly. The occupied-orbital matrix on edges at time t is

    X=-i B^T Q A^(-1/2) sin(t sqrt(A)).

This follows directly from the odd terms in exp(-ith). Project onto the outcome that all three fermions are now on edges. By the Slater determinant rule, the amplitude of an edge triple S is

    det X_S = (-i)^3 det[(B^T Q)_S] det[sin(t sqrt(A))/sqrt(A)].

The entire time-dependent factor is common to every triple. With z_e>0 the total transfer probability and conditional record distribution are therefore exactly

    P(z,t)=prod_(i=1..3) sin²(t sqrt(lambda_i(A))),
    Pr(S|full transfer)=prod_(e in S) z_e / T(z) if S is a tree, zero otherwise.

The latter follows from Cauchy-Binet and sixteen nonzero minors of absolute determinant 16 before weighting. This equality is valid at all times with P>0, including far outside the short-time expansion. Thus a local exchange Hamiltonian dynamically produces *exactly* the previous static weighted tree distribution, with no hand-assigned tree choice and no conditional phase depending on pulse duration. This is related to the standard Slater determinantal measurement construction (Lyons, https://rdlyons.pages.iu.edu/pdf/bases.pdf) but the incidence-local time-dependent realization and factorization are the present finite-model bridge. At equal z=1, A=16I, so P=sin^6(4t), and at t=pi/8 full transfer is certain.

The three-particle initial state is unique once the entire centered three-dimensional vertex subspace is filled, up to a global phase. It can be selected by a supplied negative projector on that subspace. Neither its preparation nor an autonomous pulse boundary follows from the hopping law alone.

## 2. Shape and volume information separated, with an exact limit on calibration

At small t,

    P=t^6 det A [1 - t² tr(A)/3 + O(t^4)]
     =256 t^6 T(z) [1 - t² tr(A)/3 + O(t^4)].

For all t sqrt(lambda_max)<=1 the rigorous bound is

    1 - t² tr(A)/3 <= P/(t^6 det A) <= 1.

Indeed sin²x/x² lies between 1-x²/3 and 1 in this range; products of nonnegative lower factors exceed one minus their sum of deficits. The binary success flag, independently of which tree is recorded, accesses the determinant missing from the normalized tree state. Under the previous convention g=A^-1, this determinant is **inverse squared spatial volume density**, not directly spatial volume; if instead A represents the metric it is squared volume density. It would be incorrect to identify raw success count with volume without fixing that convention and the clock calibration.

The normalized distribution recovers all six z ratios: for any edge pair e,f there is a common two-edge forest F such that both F+e and F+f are trees, yielding p(F+e)/p(F+f)=z_e/z_f. For incident edges 01,02 choose F={12,23}; for opposite edges 01,23 choose F={02,13}; permutation covariance completes all pairs. Thus full-transfer conditional outcomes determine the shape. With a supplied independent pulse duration and the scale restricted to 0<t sqrt(lambda_max)<pi/2, P is strictly monotone under a global rescaling and determines the remaining common scale. Outside that interval aliases occur.

Without such a timing reference, the *entire* evolving Fock state is invariant under z→s z, t→t/sqrt(s), not merely the success probabilities. H scales by sqrt(s). No exchange-only observation of this isolated cell can break the joint scale-time degeneracy. The success-flag Fisher information for u=log(s) at fixed t is

    d_u P = P sum_i [t sqrt(lambda_i) cot(t sqrt(lambda_i))],
    F_uu=(d_u P)^2/[P(1-P)].

For t→0, F_uu/P→9, but P=O(t^6); hence determinant readout via rare events is statistically costly. For unknown log-duration v one has d_v P=2 d_u P and the joint Fisher matrix is rank one, proportional to [[1,2],[2,4]]. Conditional tree labels contribute neither scale nor duration information. A reference family of clocks that itself changes under s also cannot fix this degeneracy. Thus the absolute activity observable repairs the normalized-state information deficit, not the need to derive a dimensionful scale or lapse. This is consistent with relational clock approaches (Page and Wootters, https://doi.org/10.1103/PhysRevD.27.2885). A spacetime causal order plus cardinality is independently discussed in causal sets (Bombelli et al., https://doi.org/10.1103/PhysRevLett.59.521); our positive determinant count supplies neither causal order nor Lorentzian signature.

## 3. Reversible record count, and an optional depth extension

On a finite cyclic pointer add one modulo M if the cell has three edge fermions, controlled by its exactly conserved measurement predicate at the reading instant. This is a unitary permutation and has a precise inverse when the original probe state is retained. For n independently prepared probe cells, M>n and a blank pointer, its distribution is binomial(n,P), or Poisson-binomial for unequal cells. A numerical coherent two-probe counter with M=3 reproduces all binomial probabilities and exactly inverts. The production of fresh independent cells is a resource, and an accumulating record cannot be obtained merely by allowing the isolated Hamiltonian to continue indefinitely (finite-dimensional unitary recurrence). Counting coherent outcomes does not yield objective irreversibility. Forward and reversed pulse durations give identical occupation probabilities; the real bipartite transfer has only a common phase among fully transferred tree records. CP asymmetry, clock direction, causal sign and the Newton normalization therefore do not follow from this experiment.

The new transducer also adds a distinction to the earlier flavor collision proposal. Conditional-on-success tree agreement between two independent successful probes has probability C(z)=T(z²)/T(z)^2 ≥1/16. But if each comparison uses two prepared probes and requires both to transfer fully and their tree labels to match, *unconditional* comparison success is P² C(z). Requiring two independent such comparisons for a reset-clock advance, followed by the already proposed square-root age rule, gives q=P² C(z), not C(z). This can go below 1/16; the earlier conditional bound remains valid. At equal z and t=pi/8, P=1 and q=1/16 exactly. At arbitrary t, q=sin^12(4t)/16, so the route is not a derived numerical flavor attenuation without an independently selected pulse. It exposes a new physical dependency of hierarchy on absolute microscopic exchange timing and geometric shape; no CP or masses are derived.

## Verification

Run OPENBLAS_NUM_THREADS=1 python clock.py. Full fermionic ED uses all binomial(10,3)=120 states with signed CAR hopping, independently compared to exterior amplitudes. Sixteen deterministic positive weight sets, 80 time/weight combinations, exact conditional support factorization, scale-time invariance, analytic/numerical log-scale derivative and small-t determinant bound tested. Largest full ED amplitude residual 4.86e-17; scale-time probability residual 5.56e-17. The controlled reversible count is checked directly. All assertions pass; frozen result in clock.json. No interacting gravity, autonomous pulse selection, physical clock calibration or infinite-volume limit proved.
