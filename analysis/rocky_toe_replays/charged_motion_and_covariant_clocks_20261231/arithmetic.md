# Exceptional law choice by coherent matter repair, and why hypercharge remains free

## Parallel and literature context

Pass 13166 (6e29d574f7) compares 40 A2³, 36 A5A1 and 27 D5
exceptional laws with the same ten pentagram reflections and finds
that ordinary majority copying selects the tetrahedron within
A2³, but loses to other families in the supplied finite
simulation. Its three-edge path reproduces the Standard Model
color/weak algebra and, after extra neutrality assumptions, the
usual hypercharge. Correction c39ae243800d specifies the quartic
polynomial for the actual fading factor; we independently verify
that factor rather than replacing it by sqrt(2/3).
Life 0.139 (84f93d8299) has meanwhile strengthened frame selection
and the clock, but does not derive this law selection.

We reconstruct the ten actual doubled E7-coordinate pentagram
roots from the published incidence dictionary in
[record_gluing_20261231/incidence.py](https://github.com/wilcompute/W33-Theory/blob/master/analysis/rocky_toe_replays/record_gluing_20261231/incidence.py),
their minuscule matter labels from
[entropy_constraint_20261231/clock.py](https://github.com/wilcompute/W33-Theory/blob/master/analysis/rocky_toe_replays/entropy_constraint_20261231/clock.py),
and the 6/8 branch weights from the parallel pass. The replay
uses exact integer root arithmetic and rational Cartan projections,
not a supplied list of the 103 candidates. The usual E6
trinification and SO10 decompositions are established; see for
example Boujakhrout and Saidi,
[arXiv:2204.12424](https://arxiv.org/abs/2204.12424).
The entanglement fidelity used below is the ordinary Bell-return
test of Schumacher,
[Sending quantum entanglement through noisy channels](https://arxiv.org/abs/quant-ph/9604023).

## 1. Reconstruct all laws and their matter exchange response

The ten roots close to 72 E6 roots in the actual six-dimensional
subspace of the eight-coordinate root system; the 27 complementary
E7 roots are selected by an exact rational orthogonal projection.
From the 72:
- group three mutually orthogonal A2 root planes: 40 laws;
- centralize the direction of each of the 36 unoriented roots,
  adjoining that root pair: 36 A5A1 laws;
- take the orthogonal roots to each of the 27 matter weights:
  27 D5 laws.

All 103 candidates are actual root sets. The ten reflections
permute them exactly. Under short branch weight 2/16 and long
branch weight 1/16, the mutation minima are

| Candidate family | Minimum | Number attaining minimum |
|---|---:|---:|
| A2³ | 4/16 | 1 |
| A5A1 | 4/16 | 6 |
| D5 | 6/16 | 12 |

The unique A2³ minimum is precisely the short K4 tetrahedron
(closure of the six short roots). The six A5A1 rivals tie its
one-step retention; copying alone does not separate them.

Independently construct the 40-state weighted mutation matrix T
and verify that the exact characteristic polynomial of 16T
is divisible by

    x⁴−20x³+44x²+800x−2496.

Its second largest normalized eigenvalue is
0.8164965072166239, agreeing with c39ae243800d and differing
from sqrt(2/3). We do not use an approximate equality to
derive a new threshold.

### Matter response from actual exchanges

For each positive root r of a law, let X_r Hermitian-exchange
the minuscule weights paired by its reflection, vanishing on
weights fixed by it. Each root moves exactly 12 of the 27
weights (six pairs). X_r² is the indicator of those states.
The exchange-phase convention within each pair cannot affect
this square. Hence the law determines a positive response

    K_S = sum_{positive roots r in S} X_r².

Its exact spectrum on the actual 27 weights is computed for
every one of the 103 laws:

| Law | K_S eigenvalues (multiplicities) |
|---|---|
| A2³ | 4 (27) |
| A5A1 | 8 (15), 6 (12) |
| D5 | 10 (16), 8 (10), 0 (1) |

The same primitive exchange interaction per active root already
gives complete common-mode response on A2³ and differential
response on the rivals.

If include the orthonormal Cartan generators, the full quadratic
Casimir adds the squared length of each weight's projection
into the subgroup root span. This is calculated by exact rational
projection in the actual root representation with long roots
normalized to length squared 2. Normalize both K_S and the
full Casimir by their respective mean so the overall response
budget is comparable (a modeling choice):

| Law | Normalized root response | Normalized Casimir |
|---|---|---|
| A2³ | 1 (27) | 1 (27) |
| A5A1 | 9/8 (15), 27/32 (12) | 21/19 (15), 33/38 (12) |
| D5 | 9/8 (16), 9/10 (10), 0 (1) | same |

Thus the E6 branching differences are *actual quantum response
differences*, not just different numbers of gauge generators.

### A rigorous thermal falsifier

At common mean one, the partition function of uniform
A2³ is 27 exp(−beta). Every rival is nonconstant, and strict
convexity gives Tr exp(−beta H_rival)>27 exp(−beta) for every
positive beta. Reversing the supplied Hamiltonian sign gives
the same Jensen conclusion at common mean. If law selection
is simply by low free energy, the nonuniform rivals beat the
uniform trinification state. The desired selection cannot
be inferred from the static matter vacuum alone.

## 2. A finite microscopic reservoir generating the response

Rather than prescribe a macroscopic Casimir phase, introduce
one common vacuum address and a distinct auxiliary address per
available positive root. The matter coupling to each active
address is the same primitive h X_r, with auxiliary gap Delta.
In the law's active reservoir, the supplied Hamiltonian is

    H = [[0,V†],
         [V,Delta I]],     V = vertical_stack_r (h X_r).

Its squared transition block is exactly h² K_S, evaluated
without any additional exchange scale. For each matter-weight
eigenvalue k of K_S, the lower dressed energy is

    E(k) = (Delta − sqrt(Delta²+4 h² k))/2.

Every A2³ matter state has identical lower energy, while the
A5A1 and D5 dressed energies differ for any h>0 and Delta>0.
The actual 270-, 459-, and 567-dimensional matrices were
independently constructed and diagonalized at h=0.13, Delta=1.
The largest discrepancy from the exact formula is below 1.6e−15.
No perturbative small-h assumption is needed for the energy
response formula. Distinct root addresses make relative
root-pair phase conventions irrelevant to V†V.

This is a microscopic comparator: the root-address degrees,
their common energy gap, and their coherent loading/unloading
are supplied. Selection below uses the lower *dressed* band,
not a bare state whose leakage into the reservoir has been
ignored. A finite-time bare-vacuum-return protocol can have
different acceptance probabilities, and is not claimed to
obey the same selection theorem.

## 3. Coherent law inheritance using the actual correlated clock

A new operational fitness test can distinguish the tied families
without fitting the relative quantum coupling. Prepare a spare
27-dimensional Bell pair as a reciprocal coherence probe. Transport
the conjugate reference by the same root mirror (or coherently undo
that mirror on the test data before erasing its history), so
the acknowledged gauge transport does not itself count as
an error. Let matter accrue the law's common-response phase
during the 6- or 8-tick branch, while the reference is kept
out of that differential phase exposure. Correct the known
six-tick phase and accept an offspring only if the law is retained
and the Bell-return test passes.

Crucially the clock duration and law mutation are *not independent*.
The exact joint counts are:

| Law | Retained short branch mass | Retained long branch mass |
|---|---:|---:|
| Unique short tetrahedron | 12/16 | 0 |
| Each of six tied A5A1 rivals | 10/16 | 2/16 |

The conditional residual evolution on a long branch is
exp(-2ig H_S), for tick coupling g; the short branch has been
corrected to identity. Bell acceptance probability is

    F_S(g)=|Tr exp(-2ig H_S)|² / 27²,
    score_S = p_retained_short + p_retained_long F_S.

For the tetrahedron the response is scalar, hence its joint
score is exactly 3/4 at every g. All other laws with larger
mutation rate have strictly smaller score regardless of
phase response. For each of the six tied A5A1 laws, the
root response has two energies separated by 9/32, so

    F_A5(g)=1−(80/81) sin²(9g/32).

Consequently the tetrahedron is the unique maximum for
*every* g except discrete revival values g in (32pi/9)Z.
Using the independently calculated full Casimir merely changes
the revival period to (38pi/9)Z. For the microscopic dressed
reservoir, replace the energy gap by E(8)−E(6); this is
nonzero whenever h>0, again giving strict discrimination
except discrete duration revivals. The equal-rate normalization
is not necessary for this common-mode vs differential-phase
distinction.

For the root-only comparator, the exact score bound is
illustrated by the following numerical evaluations over all
103 actual candidates:

| g | Tetrahedron | Best rival |
|---:|---:|---:|
| 0.1 | .75 | .74990237 |
| 1 | .75 | .74048917 |
| 2 | .75 | .71488744 |
| 4 | .75 | .64949546 |
| 8 | .75 | .67525952 |

Thus the geometry that failed ordinary inheritance can win
when the law must preserve actual quantum matter coherence.
This is a supplied *operational* repair/offspring criterion,
not a derivation of autonomous vacuum law selection. It
requires the identified differential timing phase and
a sacrificial Bell probe or equivalent coherence criterion.
If the clock branch is retained and its phase corrected
exactly, there is no dephasing advantage; if the reference
accrues a cancelling phase, there is no such advantage either.
The probe policy and phase coupling are explicit falsifiable
model assumptions. No tuning of their relative rates is
needed for strict generic ordering, but the rate of practical
selection can be arbitrarily slow near a revival or zero coupling.

## 4. Continuously protected charges on the actual three-edge paths

Enumerate all 120 triples of ten mirrors. Exactly 60 generate
an eight-root A2+A1 subsystem and they are precisely the
unoriented Hamiltonian paths through a K4 inside K5, as in
the parallel pass. For each path identify the three matter
weights fixed by all its mirror generators. Either of two
nonpath diagonal mirror choices, followed by zero charge on
the singlet pair it exchanges and unit charge on the remaining
singlet, gives the corresponding parallel hypercharge.
All 120 choices are separately reconstructed.

- The 120 resulting rational charge vectors are distinct.
- Each has tr Y²=5 and tr T3²=3, so the common-normalization
  embedding value is sin²=3/8.
- Across all 120, 7,200 actual minuscule raising transitions
  of the closed selected root system preserve the specified
  charge exactly, not just the discrete reflections.
- Each charge is neutral on precisely ten of the 72 roots:
  the color A2 and weak A1 together supply eight, leaving
  two additional neutral roots. This is why a charge by
  itself does not remove every unwanted gauge direction.

Since a Cartan charge that is blind to root reflection is
orthogonal to that root, its commutator with the corresponding
continuous raising/lowering operator vanishes. This is an
actual continuous protection certificate. It applies to
the chosen subgroup generators, not to additional broken
E6 directions, physical defect transitions, or general
nonperturbative gauge theory.

## 5. Why coherent response does not select hypercharge itself

Before adding the extra mirror and singlet conditions, the
Cartan charge space blind to the three path roots has dimension
three, not one. In one actual path convention let its
coordinates be (x,y,z) in the stored rational Cartan basis.
From all 27 matter charges we calculate exact polynomials:

    M2 = tr Q² = 3(3x²+4y²+4yz+4z²),
    tr Q = tr Q³ = 0,
    M4 = tr Q⁴ = M2²/12.

These identities hold on the entire three-dimensional
space for each of the 60 paths. The mixed traces with the
squared color/weak simple-root Cartans also vanish identically;
by subgroup covariance they supply the corresponding mixed
perturbative anomaly tests. Anomaly cancellation, common
quadratic normalization and the quartic matter response
therefore cannot select a unique hypercharge line. The
stored polynomial for M5 is generally nonzero but does not
appear linearly in an even dephasing fidelity until higher order.

Consider the same Bell coherence objective applied to an
unobserved charge phase exp(-itQ), with fixed M2. Its small-t
expansion depends only on M2 and M4 through order t^4.
At order t^6 its direction-dependent term is
−M6/(360*27), where M6=tr Q^6. Thus maximization of weak
phase-coherence at fixed M2 asks for a stationary minimum
of M6.

The physical hypercharge in the parallel convention is
(x,y,z)=(1/3,1/3,−2/3). At M2=5, its M6=1775/1296 and

    grad M2 = (6,0,−12),
    grad M6 = (451/72,0,−331/36).

The direction (2,0,1) is tangent to the constant-M2 sphere,
but its derivative of M6 is exactly 10/3, nonzero.
Every one of the 120 standard-charge choices fails this
stationarity test. Consequently even the new generic
coherence selection principle that distinguishes exceptional
law families **does not select standard hypercharge**
within the path centralizer. Additional neutrality/
normalization constraints or a different mechanism are
necessary. The known hypercharge line can be enforced by
the supplied extra root and singlet constraints, as the
parallel pass does, but cannot be inferred from anomaly
cancellation or these scalar information costs alone.

## Conclusion

We advanced a precise quantum matter criterion for the
103-law competition. Actual microscopic root exchanges
give uniform common-mode energy only for A2³; the real
correlated 6/8 exchange history and a supplied Bell-coherence
repair rule then select the unique tetrahedron generically.
The same mechanism has a sharp limitation at finer gauge
selection: standard hypercharge remains a nonstationary
direction under the corresponding leading anisotropic
coherence cost. Thermal vacuum selection alone even
prefers the rival laws. These independent positive and
negative results are not a complete physical TOE.

Replay with OPENBLAS_NUM_THREADS=1 python arithmetic.py >
replay.json; compare to arithmetic.json. NumPy and SymPy
are required. Exact integer/rational calculations supply
the structural and charge certificates; numerical
diagonalization and finite-g scores are supplementary
illustrations of the proved formulas.
