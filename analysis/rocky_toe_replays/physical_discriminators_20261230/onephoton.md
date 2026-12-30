# A calibrated all-lag common-qutrit collision discriminator

## Intake and scope

The original Part DXVII archive suggests a single photon underlying all local
photon events. That is a physical hypothesis, not a consequence of a finite
incidence geometry. The corrected Forty Points section 3 distinguishes ordinary
intraparticle modes, input/output Choi representations and operational temporal
memory; it provides a SWAP-break-SWAP example and the qutrit Bell witness.
The Dec 15 recursive-history work further showed that exogenous classical
noise can produce perfect echoes with completely depolarized proper marginals.
The Dec 29 recursive temporal theorem requires increasing persistent quantum
memory for protected sequential emission. This note responds to Ilya's question
with a candidate exchange law whose *actual* intervention probabilities are
overdetermined. It does not claim to derive the law or observe a violation of QED.

Read repo paths: papers/forty_points/sec03_selfentangle.tex,
archive/root_docs/W33_Part_DXVII_Universal_Computer.md,
analysis/TOE_20261215_COHERENT_COMB_STREAMING_GAUGE.md,
analysis/TOE_20261215_RECURSIVE_HISTORY_CROSSOVER.md,
analysis/rocky_toe_replays/reciprocal_frames_20261229/temporal.md and
retained_dynamics_controller_20261229/temporal_controller.md.
Targeted repo searches found existing partial-SWAP, commutator and lag notes,
not the exact calibrated all-lag combination below.

## 1. A candidate, not an identity of all photons

Each independently prepared signal register S has dimension d. One retained
memory M of dimension d starts maximally mixed. The same collision acts
at each slot:
    U = sqrt(1-t) I + i sqrt(t) SWAP, 0<=t<=1.
The old S can be absorbed or discarded after each interaction; a fresh
register follows. The unitary is supplied. Denote r=1-t.
For product states A of S and B of M,

    S' = r A + t B + i sqrt(rt)[B,A],
    M' = t A + r B - i sqrt(rt)[B,A].

Proof: expand U(A tensor B)U^dag and use the partial traces of the SWAP
cross terms. Single-slot calibration with M=I/d gives exactly the
depolarizing contraction r, independently of A. Thus calibrating r fixes t
without using any lag data.

## 2. A closed all-delay transfer budget

Write an arbitrary A into M by the first collision and discard A.
Now independently prepare m maximally mixed spacer photons, collide each
with M and discard it. Lastly collide fresh B=I/d with M and read B.
The reset prepares no entanglement with the reference R used to certify A.
The memory contracts by r on every spacer, and the final signal receives
fraction t of the memory.

Here the whole A->B channel is exactly depolarizing with
    lambda_m = t^2 r^m.
This holds for an arbitrary input entangled with R by linearity.
The independently calibrated product-channel null has lambda_m=0,
though it has that same one-shot contraction r.

For reference and input prepared in normalized d-dimensional Bell state
Omega_d, the recovered state is
    J_m = lambda_m |Omega_d><Omega_d| + (1-lambda_m) I/d^2,
    F_m = [1+(d^2-1)lambda_m]/d^2,
    N_m = max(0,(d-1)[(d+1)lambda_m-1]/(2d)).
The negativity expression follows by the symmetric/antisymmetric
spectrum of the partially transposed Bell projector. A classical-only
mediating memory (no quantum bypass or shared entangled resource) cannot
exceed F=1/d. Independent reset gives F=1/d^2. Immediate readback of the
first signal has contraction r, and the remaining individual channels
obey the exact budget
    r + sum_(m=0 to L-1) lambda_m = 1-t r^L.
The infinite sum equals one for t>0 (also t=0 by direct evaluation).
This concerns separate choices of readout lag and marginal channels,
not additive quantum capacities or cloning.

For m>=1 the maximum over all fixed collision angles is reached at
t=2/(m+2), with lambda_m<=4 m^m/(m+2)^(m+2).
The first-spacer maximum 4/27 is below 1/4. Hence in the homogeneous
qutrit version a single *unobserved* mixed spacer makes the individual
late channel entanglement-breaking for every t. All later delays obey
the same result. This is a stringent narrow-model negative prediction,
not a bound on joint observation of the spacers or other memory laws.
For general d, the first dimension allowing a non-EB single-lag
retrieval at m is floor[(m+2)^(m+2)/(4 m^m)]. For m=1,2,3 it is
6,16,28. Asymptotically the largest feasible discarded-spacer lag is
of order 2 sqrt(d)/e.

## 3. Coherent versus stochastic exchange, with identical passive data

As a control use the random channel r X+t SWAP X SWAP. It shares every
calibrated single-slot and late depolarizing channel above. It can still
carry quantum information via M, so it is not a classical-only memory.
Let v interpolate between coherent U and this stochastic control by a
convex mixture (v=1 fully coherent, v=0 stochastic); all such passive
marginals remain exactly unchanged.

For the alternate readout actively prepare the first signal A as
|0><0| or |1><1|, equally at random. The memory after m spacers is
I/d+t r^m(A-I/d). Use final readout preparation
B=(|0>+|1>)(<0|+<1|)/2 and measure
Y_01=-i|0><1|+i|1><0| (remaining dimensions yield zero).
The half-difference of expectations for the two first preparations is
    W_m = -v t sqrt(t r) r^m
for the stated U sign. Reversing the collision's complex sign reverses W
but not lambda. This follows directly from i[A,B] expectation.
Thus except at the endpoints or lambda=0, the phase-to-transfer ratio
    W_m/lambda_m = -v sqrt((1-t)/t)
is exactly lag independent. Pure coherent exchange predicts v=1 and
the sign without a new lag fit; independent channels and the specified
stochastic routing comparator predict W=0. Conversely a nonzero odd
contrast is NOT a universal witness against arbitrary classical adaptive
memories or uncharacterized ordinary material interactions.

At t=.75 the qutrit immediate F=11/18=.611111, negativity=5/12,
W=-3 sqrt(3)/16=-.3247595. One spacer gives F=.236111 (separable)
but W=-.0811899: the active phase signature persists even after
individual quantum retrieval is impossible. The phase contrast
maximizer at lag m is t=3/(2m+4). Ideal independent outcomes bounded
in [-1,1] need at most ceil[8 log(2/.01)/W^2]=402 total random-input
trials at t=.75 and m=0 to resolve the half-contrast threshold under
the two simple hypotheses by a conservative 99% Hoeffding bound.
This is not a detector-loss/error budget or an experimental result.

## 4. Verification, causal and physical limits

The executable onephoton.py reconstructs actual density-matrix collisions
including Bell reference, trace-out operations and stochastic controls.
315 Bell-density tests, 84 local calibration tests, 630 phase contrasts,
315 future-choice causal checks across d=2,3,4,6 passed. Maximum residual
1.12e-15 over trace, positivity, exact state, negativity and phase
checks. Future preparations cannot change earlier outgoing marginal,
because all later maps are CPTP on the complement. It excludes retro-
signalling, but a directed hidden exchange across spacelike separation
would generally signal and is NOT licensed by this model. Only causal
exchange is assumed. An experiment must count all trials and independently
characterize optical, material and environmental channels; ordinary
quantum mechanics allows the entire supplied process. No evidence of a
physical universal photon or QED deviation is asserted. The law predicts
specific lag and phase data after single-slot calibration; a mismatch
rules out this restricted homogeneous architecture, not an unconstrained
global process. The companion onephoton_hankel packet gives a separate
operator-dimension witness that does not presume the partial-SWAP law.

Primary context: [Ziman et al., Diluting quantum information](https://doi.org/10.1103/PhysRevA.65.042105)
and [Comparing coherent and incoherent models for quantum homogenization](https://doi.org/10.1103/PhysRevA.110.012464).
Partial-swap homogenization, contrast with stochastic swaps and causal
memory tests are known; this note's specific progress is the all-delay
test battery and exact dimension-dependent loss boundary in this
particular proposed comparator. [Pollock et al.](https://arxiv.org/abs/1801.09811)
and [Giarmatzi and Costa](https://doi.org/10.22331/q-2021-04-26-440)
give general process-memory frameworks.
