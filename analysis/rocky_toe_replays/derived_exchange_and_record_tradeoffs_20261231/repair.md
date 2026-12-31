# The quantum instrument behind neighbor interference, and the price of heralding

Late parallel Pass13167 (2458d2e6898a96241fe77c813a6cf5274da905dc)
proposes the normalized copying weight (1−g)n+g n² for n
neighboring hands carrying the same law, arguing that
indistinguishable paths interfere before squaring. It finds
that cooled worlds favor supplied atom-supporting mirror sets,
and that an isolated wrong site reproduces at rate
6/(6+20g) in its normalized-update comparator.
We derive a concrete unitary-plus-measurement instrument
giving exactly those conditional odds, and quantify the missing
acceptance/resource accounting. This distinction matters for
time-as-exchange: a heralded attempt and a completed correction
are not interchangeable clocks.

Prior repo searches "amplitude square majority repair postselection",
"neighbor interference repair Fourier erase", "majority vote coherent
path weights" and "record-erased neighbor copying" found related
record-interference and conditional control work. Quantum erasers
and complementary measurements are established
(e.g. [Ma et al., Quantum erasure with causally disconnected choice](https://arxiv.org/abs/1206.6578)).
The present instrument/actual law dynamics comparison is project
specific; no claim of general quantum probability novelty.

## 1. A complete six-path instrument

Let six neighbors carry classical orthogonal law labels a_i.
Prepare a path superposition (1/sqrt6) Σ_i |i>.
Controlled copying produces |i>|a_i>|e_i>, where a supplied
partial which-neighbor marker is
|e_i>=sqrt(g)|0>+sqrt(1−g)|i> (orthogonal i and common 0).
This is a physical isometry on the path register, extendible
unitarily using fresh local work space. The input laws are
classical basis values; no copying of an unknown quantum
state is claimed. Fourier-transform the six path labels and
measure the transformed path, heralding only the zero mode.
The joint probability of zero outcome and a particular law a
is exactly

    p(0,a)=[(1−g)n_a+g n_a²]/36.

The success probability is the sum of these weights divided
by 36. Thus the parallel normalized weights are **exact
conditional probabilities**, not deterministic output odds
of the unconditioned linear quantum channel.
If one ignores all path outcomes, unitarity gives precisely
p(a)=n_a/6 independently of g. Every rejected Fourier outcome
matters. A repeat-until-success instrument is possible with
known stable neighbors and fresh resources, but it has a
state-dependent duration and attempts cost. It is not one
unconditional local clock tick.

All 203 partitions of six labeled neighbors into unordered
law classes and four g values were independently evaluated
by the complex Fourier transform and partial trace (812
checks, maximum residual 8.89e−16). On fully distinct laws
acceptance is 1/6 for every g; on identical laws it is
(1+5g)/6. The expected attempts until a successful herald
range from one to six and depend on the local counts.

A deterministic rule that maps orthogonal histories to an
identical final history with no retained information cannot
be implemented unitarily: orthogonal states must remain
orthogonal. A dissipative reset, conditional repeat or
retained ancilla can implement selected outcomes, but this
requires specific resources and dynamics. This is not a
no-signaling objection to ordinary conditional interference.

## 2. Different time variables give different isolated-defect ratios

With one wrong hand and five right, the conditional wrong
probability is exactly 1/(6+20g), as in the parallel result.
For an attempt at unit rate whose failed herald leaves
the classical current law unchanged, a wrong copy has
unconditional probability 1/36 for each neighboring site.
An isolated wrong site's six hands are all right, giving
death/repair probability (1+5g)/6 per physical attempt.
The dilute isolated-defect birth/death ratio is therefore

    [6/36]/[(1+5g)/6] = 1/(1+5g),

rather than 6/(6+20g) for the normalized completion update.
Both are one at g=0; at g=1 the ratios are 1/6 and 3/13.
This is a local branching comparator, NOT a spatial
critical threshold: defect collisions, correlations,
mutation timing and asynchronous versus checkerboard update
can change the nonlinear dynamics.

## 3. Actual exceptional-law dynamics

Reconstruct the actual 40 A2³ subgroup laws, ten native
mirror permutations and faithful tetrahedron using the
previous arithmetic packet's doubled E7 root construction.
Run two versions of the same checkerboard cubic world:
(a) the parallel normalized-copy update, (b) one heralded
instrument attempt per repair step, leaving the current law
unchanged on failure. Both have the same supplied mirror
mutation odds and chance per nominal step; no rate rescaling
to equal completed repairs is assumed. Twenty-four controls
on 10³ sites, 120 sweeps, two seeds, g=0,.3,1, eps=.05,.2,
start faithful. At g=.3, eps=.2 seed17 normalized mean
faithful share .851667 but heralding .210717: acceptance
about .218968. At g=1 eps=.2 the means are .91725 and
.89620, acceptance .84132. At g=0 there is no coherent
repair advantage; heralding slows dynamics and may retain
initial state transiently, not prove long-term order.
This is a physically relevant counterexample to counting
conditional cycles and physical primitive attempts as
the same time parameter. The results do not derive
autonomous unitary neighbor control or a gauge force.

## Independent larger Windows execution

On the user's authorized local computer we separately ran
the full instrument and four larger 24³, 180-sweep controls
with seed17 and g=1. The instrument residual was again
8.89e−16. For eps=.05 normalized mean faithful .982680,
heralded .982141 (acceptance .970854); at eps=.2 normalized
.918587, heralded .899489 (acceptance .845116).
The isolated temporary script and simulation did not touch
the user's modified repository working tree. These larger
runs are finite numerical controls, not hardware experiments
or an inferred thermodynamic-limit phase transition.

Replay OPENBLAS_NUM_THREADS=1 python repair.py.
