# Exact polar-fibre low-cut spectrum, improved soft-defect gas bound

Continuation of [finite mixed Coulomb](../finite_mixed_coulomb_20261222/FINITE_MIXED_COULOMB.md).
That packet derived a soft mixed-monopole penalty comparator whose
free-energy bound overcounted all graph integer gradients using a spanning
tree. Here we retain the actual polar incidence geometry. This report
addresses the relatively unrestricted external integer branches (still
with hard internal flatness and closed mixed one-cochain b as before),
complementing the separate conditional finite-fugacity perimeter proof
in compact.md.

## Exact fibre cut spectrum

Construct the actual augmented E8 polar graph Y with 27,360 vertices
and 85,050 edges as in augmented_hodge.py. Its degree census is
4^23625, 14^2025, 18^1575, 140^135. Each degree-4 flag has one frame,
one cell and two triangle-center neighbors. Each degree-4 triangle center
has one cell and three flag neighbors. The low-degree induced graph is
(2,3)-biregular with 28,350 edges, and no 4-cycles: the replay checks
that every pair of flag neighbors of a triangle center occurs once
among all 9450 triangle centers.

Use the preceding analytic spectral lower bound lambda_0 >= 3/20.
For a cut S with k=|S|<=N/2,

    |boundary S| >= (3/20) k(1-k/N).

Thus a cut of size <=8 has k<=53. The degree-140 point vertices cannot
lie on this small side (one alone would have at least 88 crossing edges).
A frame contributes seven point edges, a cell contributes three; having
one of each is already too expensive. If there are frames but no cells,
the sum of the seven point edges and seven edge-disjoint frame-flag-cell
paths for any included frame requires >=14 crossings. If there are cells
but no frames, the three point edges and nine cell-flag-frame paths
require >=12 crossings. Hence S consists ONLY of low-degree vertices.

Let F,T denote flag and triangle counts. Its cut size is 4(F+T)-2e,
where e <= min(2F,3T,F*T), with no complete K2,2 subgraph. The small
possibilities give:
- size 4 iff S is one vertex;
- size 6 iff S is an adjacent pair;
- size 8 iff S is a nonadjacent pair or a three-vertex path.

For k>=6, e<=6k/5, hence boundary>=8k/5>8; k=4,5 checked
using absence of a 4-cycle. No odd cut sizes: all degrees even.
There are M=23625 low vertices, E=28350 low edges, P=42525 length-two
paths. Counting oriented cuts (both sides), the exact multiplicities are

    C4=2M=47,250
    C6=2E=56,700
    C8=2[binom(M,2)-E+P]=558,145,350.

Consequently mincut(Y)=4, and the first three nonzero cut weights and counts
are certified without an exhaustive 2^27360 subset search.

## Integer defect energy, not just cut energy

For integer m modulo constants, define J(m)=||d_Y m||^2. Fix the minimum
of m to zero, so all such classes have one nested sequence of nontrivial
superlevel sets S_j. The discrete coarea identity and x²>=|x| for integer x
give J(m)>=sum_j |boundary S_j|. Thus J=4,6 arise exactly from the
one-level cuts of those sizes. For J=8 we may also have two nested
minimum cuts: singleton {u} within complement of {v}, u!=v,
and J=8 exactly when u and v are nonadjacent (disjoint boundary gradients).
This adds 2[binom(M,2)-E] classes. The exact low-energy series is

    Z_Y(eta)=1+47250 exp(-2eta)+56700 exp(-3eta)
             +1116205650 exp(-4eta)+O(exp(-5eta))

at fixed N. Each energy is even, since J modulo 2 equals sum_v deg(v)m_v.
These coefficients count integer-gradient classes before the additional
positive relative Gaussian action; they are NOT exact coefficients of the
entire interacting compact gauge partition function.

## All-cut tail bound by random contraction

For cut size <=2k, Karger's contraction argument on the multigraph gives
a survival probability >= product_{r=k+1}^N (1-k/r)=1/binom(N,k),
as each contraction leaves mincut >=4 and >=2r edges. After contraction
to k vertices there are fewer than 2^k oriented cuts. Linearity of
expectation bounds the number of original oriented cuts of size 2k
by 2^k binom(N,k) for 2<=k<=N. For k>N use trivial 2^N.
Reference: D. Karger, Random Sampling in Cut, Flow, and Network Design
Problems, https://www.cs.cmu.edu/~avrim/Randalgs11/handouts/karger-random-sampling-mor-paper.pdf .
This is a counting proof; no probabilistic mincut estimate is relied on.

For x=exp(-eta), z=2Nx, the nontrivial cut sum obeys

    A <= C4 x² + C6 x³ + C8 x⁴ + exp(z) z⁵/5!
         + 2^N x^(N+1)/(1-x).

By coarea, dropping nesting from the sum over superlevel sets yields

    Z_Y(eta) <= 1/(1-A), when A<1.

Using the previous shifted-theta inequality and dropping positive
relative action, the softer compact gauge model therefore obeys

    0 <= [log Z_eta - log Z_infty]/P_base <= -log(1-A),

and P(any mixed violation) <= 1-exp[P_base log(1-A)].
No assumption of synchronizing external monopoles is needed for
this partition estimate, beyond the previous model's hard internal flat
and closed b conditions. It does not establish a Wilson-loop perimeter
law uniformly in volume at fixed eta.

Numbers (arithmetic evaluated with 65 decimal digits, not interval
certified; formulas are inequalities):

eta=15: free-energy correction/plaquette <=4.433e-9 (previous 30.247);
on 16^4 torus P(any violation)<=.00174146.

eta=20: correction <=2.008e-13 (previous 2.48408);
on 16^4 torus P(any violation)<=7.894e-8.

The new bound reduces the finite-volume no-defect penalty requirement
from roughly 60 to 15 for the same order of error. This is a geometric
result: minimum cuts, NOT a supplied fit, determine the leading
defect activation exponent. It bridges local incidence, perturbative
suppression and global compact gauge consistency.

The uniform thermodynamic free-energy estimate can also bound defect
density by convexity as in the preceding packet. It cannot by itself
exclude dilute unsynchronized monopoles destroying the Coulomb phase.
See compact.md for a conditional exact finite-fugacity perimeter theorem
allowing mixed currents with synchronized external monopoles.

Replay: relative_cut_gas.py reconstructs actual Y (NumPy/SciPy), and
evaluates bounds (mpmath). This is a report of mathematical model
properties, not a physical measurement or fundamental TOE.

For the density estimate choose s=1/2 in the previous convexity
inequality. Thus <sum_p ||d_Y n_p||²>/P_base <= -4 log(1-A(eta-.5)).
The replay records these tighter uniform density bounds as well.
