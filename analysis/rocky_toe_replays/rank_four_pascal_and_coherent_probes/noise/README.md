# Pascal-torus CSS codes at matched noise budgets

Replay from this directory: `python3 leading_noise.py | cmp - results.json`.
It reconstructs the oriented face and vertex matrices for the 7-vertex
Császár torus and the 26-vertex split Pascal square torus, verifies commutation
and the two encoded qutrits, and counts low-weight error cosets exactly.
No external dependencies; no random samples.

## Noise and decoder

Perfect syndrome readings. On each edge independently, an X-sector event
occurs with probability p_X, applying X or X² equally; likewise for an
independent Z sector with p_Z. This is a phenomenological X/Z channel,
not a depolarizing channel or faulty syndrome circuitry. Decode each
sector by **maximum posterior stabilizer coset** (degenerate MAP), not
minimum weight of a single representative. With independent sector noise
and measurements the overall success probabilities multiply.

For each enumerated error, bin by its exact syndrome and its quotient
modulo the appropriate stabilizer row space over F3. Within one syndrome the
best class is the lexicographically largest multiplicity list in increasing
weight for sufficiently small p: the relative pattern weight is
[p/(2(1-p))]^w. Equal lists at the terminal weight may split at higher
weights, which cannot affect the reported leading term. The number of
rejected patterns is a probability-mass count after maximization, not a
list of predetermined failed errors if the decoder has ties.

## Exact leading result

| Code | Sector | Distance | First bad weight | Rejected patterns | Leading coefficient in p | Coefficient in λ=np |
|---|---|---:|---:|---:|---:|---:|
| Császár (21 edges) | Z | 3 | 2 | 378 | 189/2 | 3/14 |
| Császár (21 edges) | X | 6 | 3 | 364 | 91/2 | 13/2646 |
| Split square (52 edges) | Z | 4 | 2 | 104 | 26 | 1/104 |
| Split square (52 edges) | X | 4 | 2 | 104 | 26 | 1/104 |

Here λ is the **expected number of component faults** across the block
in that sector, not a fixed error weight. When p_X=p_Z=p, the respective
logical failure coefficients are 94.5p² and 52p². At matched total
errors, λ_X=λ_Z=λ, they are (3/14)λ² and λ²/52. Thus square reduces the
leading balanced error by factors 189/104≈1.817 and 156/7≈22.286,
respectively. The block sizes differ, but the encoded logical capacity
is the same. If only X faults occur, Császár instead wins asymptotically.
At a fixed positive Z/X bias ratio the square wins to leading order iff
p_Z/p_X>sqrt(52/137)≈0.616 at matched per-edge rates; at matched totals the
criterion is λ_Z/λ_X>sqrt(7/149)≈0.217. Equality and vanishing ratios
require comparing higher terms. These criteria use the rates entering each
code (the same rates under the chosen comparison convention).

For a second budget convention, condition on *exactly two* Z events and
tell the decoder that fact. Weight-oracle MAP loses 378/840=45% for
Császár and 104/5304=1/51≈1.96% for square. With exactly two X events it
instead loses 0 for Császár and 1/51 for square. At the leading shell,
giving the decoder the weight does not change rejected counts, as
reported separately in the replay.

## Rigorous finite-rate check

If enumeration ends at weight w with exact truncated MAP risk L, then
full MAP risk lies in [L,L+Pr(Bin(n,p)>w)]: all decoders fail at least
L on the truncated set, and the truncated MAP decoder loses no more
than the whole omitted mass. The replay bounds the range where the
truncated winner ordering holds and evaluates intervals with exact
rational arithmetic (decimals in the JSON are only display). It
combines X/Z intervals by product of successes. For balanced per-edge
p=0.001, the square interval is [4.9462e−5,9.2067e−5], below Császár
[9.2765e−5,9.4083e−5]. At p=0.01 the bounds overlap and do not decide.
At matched λ=0.05 per sector the square has [4.5819e−5,8.3748e−5],
below Császár [5.1258e−4,5.3015e−4]. Neither code is claimed to have a
hardware threshold; noisy checks, hooks, and channel correlations are
outside this comparison.
