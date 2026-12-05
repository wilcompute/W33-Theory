# H27-covariant neutral readout, source refresh and fault audit

The [preceding reference result](https://github.com/wilcompute/W33-Theory/blob/f1ca66f12360e1a60555bd9dea3840c584a99819/analysis/rocky_toe_replays/magnetic_ladders_and_h27_erasure/reference/README.md) identifies the minimal H27 reference with the standard [three-qutrit erasure code](https://arxiv.org/abs/quant-ph/9901025). Its two-SUM decoder changes the representation basis on the surviving pair; those elementary gates do not preserve the original physical checks. Here we use fixed symmetry throughout at the macro-gate level, taking the logical qutrit out into a neutral output without treating the syndrome as a new independent physical representation by fiat.

Use ordered shares `|x,x+s,x+2s>` and suppose the share at position 2 is erased. The other erasures follow by permuting the shares, with invertible relabeling of the logical coordinate if needed. On the survivors label `a,b`, set `s=b-a, y=-a-b`, and add a physically neutral source/output qutrit `o` prepared in 0. All arithmetic is in F3. Apply

    A: o <- o+b-a
    B: (a,b) <- (a-o,b+o)
    A: o <- o+b-a.

These are three reversible three-qutrit primitives. They preserve the sums of the charged labels and commute with common shifts of the two survivors; hence each commutes exactly with both physical H27 Weyls and their center, not just their endpoint product. If the erased share is present but idle, they commute with both ordinary full stabilizers `XXX, ZZZ` as well. On the decoded coordinates the sequence is `(s,o,y) -> (-o,s,y)`. It extracts arbitrary logical states including entangled inputs without recording s in a classical flag. For true erasure the residual charged pair is the input-independent mixture `Σ_y |y,y><y,y|/3`.

A supplied fresh stationary triple `|0_L>=Σ_x|x,x,x>/sqrt(3)` can refresh the source. Swap each retained source constituent with its corresponding fresh share, and designate the third fresh share as the replacement. Each physical SWAP acts on two identical charged representations, so it commutes with their joint H27 action. The refreshed source triple is now exactly `|0_L>`; the old frame entropy has gone into the two discarded shares, not disappeared. This uses three spare charged qutrits already prepared in a stationary triple. It is not preparation from independent invariant pure qutrits or an entropy-free reset.

## Why neutral extraction needs a bigger primitive

A joint gate on one irreducible charged qutrit U and one neutral qutrit that commutes with the fixed H27 action is identity on U tensored with a gate on the neutral qutrit, by Schur's lemma. Thus arbitrary two-body gates among charged rails can move a charged encoding, but if every allowed gate is separately covariant and every charged rail is individually irreducible, the neutral rail cannot ever become correlated with them by one-charged plus one-neutral gates. The above three-body primitives avoid this obstruction directly. Factoring A into two ordinary SUMs does not preserve the fixed symmetry after the first gate. This obstruction does not cover charged mediators with a local multiplicity, moving checks, or deeper circuits with designed gauge degrees of freedom.

## Single-gate Pauli fault audit

In the controlled reference experiment with the third original share **kept idle**, inject each nonidentity 3-qutrit output Pauli after each one of the three macro-gates. Exact Pauli propagation uses the linear permutation matrix on shift exponents and its inverse transpose on phase exponents. The final readout of the original two stabilizers is ideal; the additional reset check is Z on the old logical coordinate `b-a`, known to be zero in the ideal circuit. The faults counted are locations and Pauli assignments, not independent hardware probability predictions.

At each gate, of 728 faults, 648 give a nonidentity Pauli on the extracted output. Original checks flag 648 assignments in total, leaving 72 silent harmful assignments. Adding the reset check flags 702, still leaving 24 silent harmful faults. In particular any nonidentity output-only Pauli after the last gate is invisible to old-share checks; the neutral output is bare. The identical count at the three locations follows from the later maps preserving the local Pauli support of the whole macro. A post-extraction fresh-share SWAP does not act on the neutral output, although its own faults could corrupt the refreshed source.

The ideal intact-share check readout is stronger than what can be done on the true erased branch: the two charged generators on the survivor pair alone are noncommuting gauge actions, not commuting stabilizers. This study does not certify fault-tolerant extraction, protection against arbitrary unlocated single-share faults, matching physical gate errors, or a physical H27 clock. It separates fixed-check symmetry, reference refresh, and error detection rather than assuming any implies the others.

Replay: `python decoder/replay.py` regenerates `results.json`.
