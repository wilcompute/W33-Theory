# A time-independent nearest-neighbor Heawood rotor probe

Builds on the [endpoint-only neutral probe](https://github.com/wilcompute/W33-Theory/tree/20a60882a80f5c1a63e752d07543846073f9f4e3/analysis/rocky_toe_replays/rank_four_pascal_and_coherent_probes/route). This construction removes the externally sequenced turn and swap pulses. It uses a graph-local single-carrier Hamiltonian with supplied static position modes, weights, a marked root, and an initialized inlet. It does not select the root or supply an irreversible latch.

## A reversible first return without a per-tick record

The internal tag $z$ is initially zero (mobile); positive $z$ records the capture tick. One forward tick $t$, $1\le t\le 30$, comprises three permutation layers:
1. At the carrier's vertex, rotate its port by that vertex's orientation bit if $z=0$.
2. Move across the selected edge to the opposite dart if $z=0$.
3. At the marked root, exchange tag values $0$ and $t$ without changing the port, leaving the other tag values alone.

Each layer is invertible on all states, including states not reached from an initialized probe. The first positive-time arrival at the root changes $z$ to its arrival tick. Later capture switches cannot touch that previously set tag, and the other two operations do nothing on positive tags. Since every first return is at most 30 hops, after 90 layers the carrier is at the root holding the returned port. Add that port to a separate local qutrit mod 3, then perform the inverses in reverse order. The final layer returns the carrier to its original site, port and zero tag; only the output qutrit and time layer change. No link flux is accessed. No intermediate projective measurement or classical feedback is needed.

The three rooted segments of a cubic rotation network have disjoint directed darts. For this Heawood graph, their total length is at most 42, and each is at least six by girth and interior nonbacktracking; hence the universal maximum of 30. The replay independently exhausts all 16,384 masks, 14 roots and three initial ports (688,128 cases), including coherent-probe witnesses where the two nearby-identical masks 5 and 21 return different ports. One such copy suffices under the transposition promise; a general return-permutation query can concatenate two copies with an on-site inlet change, separate result qutrits, and a final reset of the inlet (extra layers).

## Static Hamiltonian and perfect transfer

Put the time layer $l$ in an onboard carrier mode, not a distant register shared across the graph. Let $Q_l$ be the layer map from above for transition $l$ to $l+1$, with $D=181$ transitions for the one-port query. For $N=D$ or $N>D$ and identity padding, use the [Feynman propagation construction](https://doi.org/10.1007/BF01886518),
$$
H=\sum_{l=0}^{N-1}J\sqrt{(l+1)(N-l)}
\left(|l+1\rangle\langle l|\otimes Q_l+\mathrm{h.c.}\right).
$$
This notation describes the physical direct sum of local carrier modes. A turn term preserves vertex and reads only that vertex's bit. An edge term transfers the carrier between neighboring sites, controlled by its own tag (the inactive part advances the time layer on-site). Capture, copy, and inactive or padded propagation are on-site, with only the marked root having capture/copy terms. The time label therefore does not create interactions between distant vertices. No fixed-dimensional microscopic implementation of the carrier modes is asserted: without padding one may use 182 layers, 42 darts and 31 tags, totaling 236,964 single-carrier modes before the output qutrit and orientation registers. This is not a translationally homogeneous Hamiltonian on the unadorned Heawood graph.

For any initial data (even entangled geometry or an external reference), the history-frame change in layer $l$ by $Q_{l-1}\cdots Q_0$ removes every map exactly. In this frame the clock is $2J S_x$ in spin-$N/2$, the [perfect-transfer chain](https://doi.org/10.1103/PhysRevLett.92.187902). At $T=\pi/(2J)$ it occupies the final layer with unit probability and common phase $(-i)^N$; the output and all restored data are therefore coherent. If individual interlayer coupling strengths may not exceed $g$, $J=2g/(N+1)$ suffices with $T=\pi(N+1)/(4g)$. No other noncommuting data term acts during the calculation.

## An analytic read window and a no-latch control

For 60 identity transitions appended ($N=241$), any clock level $l\ge D$ holds the exact cleaned output. At general time $s$, measurement of the layer has the binomial law $\text{Binomial}(N,\sin^2(Js))$. Tracing the clock gives a classical mixture of the history channels, with error in diamond norm bounded by $2\Pr(l<D)$. The Chernoff bound for an early level is $\exp[-N\mathrm{KL}((D-1)/N\parallel p)]$, where $p=\sin^2(Js)\ge0.9$. The replay gives the exact finite binomial tail for the edge of this window. This guarantees a time interval of clean readout up to the small tail, not just a finely tuned instant.

No exact permanent halt at a finite time is possible for this closed finite-dimensional model: if the probability to leave a purported final subspace vanished throughout a nonempty time interval, real analyticity would make it vanish at every time, including the orthogonal start. In fact the output computation simply reverses after the mirror time and the history recurs. A persistent autonomous latch would require a different architecture (for example, an engineered irreversible sink or a continuing clock outside the finite chain).

**Replay:** `python replay_clock.py` uses the standard library; add `--numerical` (NumPy) to reproduce the diagonalization check for both chain lengths and the padded binomial distribution. Floating eigenvector diagnostics are controls for the analytic result, not the proof.
