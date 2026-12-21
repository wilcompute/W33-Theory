# Mixed transport, the twelve-dimensional subspace and coherent routing

21 December 2026. Companion to [gravity response](GRAVITY_RESPONSE.md).

## When a clock can issue different instructions

Keep the hypotheses of [the guard theorem](GUARD_DERIVATION.md) for n at least seven but replace mixed motion by these requirements.

* A periodic isolated history moves right with constant active sign and actually travels.
* At least two different normalized four-color contexts fire on this history. This is necessary for that context alone to issue two different instructions.

Then **the guard is 194 and mixed motion follows**. No claim that the bare exchange needs to issue instructions is being made.

[context_selection.py](context_selection.py) searches the previously derived compatibility components with each allowed set of hop lengths. A two-context traveling component must have a repeated hit. Three consecutive hits return the full word, which would trap that bond forever. The earlier double-hit certificate thus applies and leaves only 66 and 194. If all three distances occur, the previous theorem suffices. Here is why the other possibilities fail. Invert all colors if needed to set the active difference to one.

* Without a stay, no component remains.
* With stays and hops of two, events alternate between 112 and 010, with a stay between these. In differences a double hit sends 112 to 211. The window before every double is 2111212. On the macro time slices zeros are unchanged, but the centers move by two and the triples cover the ring, so there are no zeros. No run of twos has length two or larger, since its ending 221 would itself enable the negative sign. Exactly one run of ones has length at least two by uniqueness of 112, and the certified window fixes its length at three. Thus there are two more ones than twos. The difference sum cannot be zero mod three.
* With stays and unit hops, 66 has no suitable double-hit window. For 194 combine each double into 112 to 211 and keep the singles 110 to 011. In either case a traveling 11 pair moves one step right across a symbol 0 or 2. Every other symbol must eventually cross the pair, so the background consists solely of zeros and twos. A background 2 must occur by the sum constraint. If both symbols occur, rotate the background by the motion until the end of a run of twos is followed by zero with its preceding background symbol visible. This gives 010 or 110 after sign normalization, an extra event. If the background is all twos the trailing 221 also fires. All cases contradict uniqueness.

Ordinary irreducibility is too weak. A primitive cyclic site word separates phases by products of translated site projectors, and with the cyclic shift generates all matrix units. Yet [primitive_history.py](primitive_history.py) finds such full-site histories for mask 128 of lengths 36 and 54 at twelve sites. They use just one normalized context and no stays.

## A magnetic representation on the history

On each legal 72-cycle choose an origin with q=0 and label the successive states by t. The map

    V |j> = sum_{r=0..5} |j+12r> / sqrt(6)

is an isometry with F V = V X, where X advances j modulo twelve. For Z diagonal with entries exp(2 pi i j/12), the intrinsic phase exp(2 pi i q/3) restricts to Z^4. This realizes the twelve-dimensional fixed space of F^12. This construction identifies phases of a **history**, not individual spatial sites.

[time_flux.py](time_flux.py) uses the conventions of [Pass 13037](../../analysis/PASS13037_ROUND.md) and tests the parity result of [Pass 13038](../../analysis/PASS13038_ROUND.md). Put z=exp(i pi/12) and U_ab=z^(2ab+b²)/sqrt(12). Conjugation sends X to z^(-1) X^(-1) Z and Z to X^(-1). Form K from the sum of -X^6, -Z^6 and their product. For P=(K+I)/4, average by summing the three U conjugates of X^3 and take the Hermitian odd part O=(D-D†)/(2i).

The matrix T=OP/sqrt(3) satisfies T†T=P, KT=-T and intertwines U,X^4,Z^4 to numerical precision. This gives a discrete implementation of the odd link in the history basis. It does not derive the spatial Landau-level wavefunctions or an SO(10) mass. In particular the intrinsic phase fixes j only modulo three. Shifting the origin by three preserves q but sends the rank-three projector to an orthogonal one. The clock by itself cannot select the partner triplet without another phase reference.

## What one exchange can do quantum mechanically

[history_unitary.py](history_unitary.py) permits every forward unequal-pair Hurwitz move that ends in the legal set, including moves outside the original guard. There are 3672 directed edges. The largest common output set for two distinct inputs has size one. Consequently any unitary supported there is monomial. Two columns sharing a nonzero output would have exactly one uncancelled term in their inner product. Square unitarity then forces exactly one entry of modulus one per row and column.

There is a constructive extension. Relabel outputs by the inverse standard successor, obtaining a graph with every self loop present. Its nonsingleton strongly connected components consist of 24 cycles of size 18 after discarding loops. Choosing every such cycle instead of its loops gives another permutation G differing on 432 inputs. With R the inverse history move and C=I+qJ the equal-pair block from the earlier quantum braid (q=-1/2+i sqrt(3)/6 here), use

    U_joint = diag(F,G,R) (C tensor I).

This is a 6480-dimensional unitary. Every history route changes one adjacent pair and stays legal. The coin has a separate cost. The inverse history move is one oppositely oriented crossing or two applications if only the forward primitive is allowed. G uses global preprocessing, so this is not yet a four-site autonomous implementation. The extension abandons strict monotonicity of the old mod-three reading. The same script counts permitted two-way and three-way blocks relative to the canonical endpoint after multiple forward traversals. Endpoint support alone does not establish an interference protocol.

Run each companion Python file from this directory and compare its JSON output. The primitive history scan is the slowest. See the linked gravity analysis for the limits on backreaction.
