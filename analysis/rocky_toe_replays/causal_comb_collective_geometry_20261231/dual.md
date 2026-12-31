# Opposite color charge from native exchanges; exact Pascal erasure law

The preceding temporal result distinguishes input/output from two physical qutrits. Here use the actual conjugate SU(d) representation, rather than relabeling a second fundamental. Encode an opposite charge in the (d−1)-fold exterior power of d-level fundamental registers via the epsilon tensor. This is a dimension-d isometry, intertwining the ordinary diagonal SU(d) action with its complex conjugate. In particular a qutrit anti-charge uses just two ordinary qutrits. The wedge isometry and the block permutation symmetry are supplied. Related primary literature on fundamental/conjugate valence-bond representations: https://arxiv.org/abs/1103.3994 and https://arxiv.org/abs/1408.1716.

## Exact interaction from the same pair SWAP

A uniform sum of swaps between a fundamental and each of the d−1 constituents of the anti-charge preserves the wedge block exactly. On the encoded fundamental × antifundamental pair, it equals I−d P_Φ, where Φ is the normalized invariant maximally entangled singlet in fundamental × conjugate. This follows from the SU(d) generator identity SWAP=I/d+2 Σ T^a⊗T^a (tr T^a T^b=δ_ab/2), summing the generators over the exterior block and applying the fundamental/conjugate Fierz identity. Similarly the sum between all constituents of two anti-charge blocks equals (d−2)I+SWAP on the encoded pair. Explicit sparse physical swap calculations through d=5 (fundamental/dual) and d=4 (dual/dual) verify all coefficients and no code leakage. At d=3 the first spectrum is −2 (singlet), +1 (multiplicity eight). Opposite charge and the singlet/octet contrast can therefore arise through the same microscopic pair interaction. Equal-strength simultaneous constituent exchange is supplied; a sequential unprotected gate schedule is not claimed equivalent. The exact alternating fundamental/conjugate chain is a familiar lattice representation, not realistic exceptional matter.

## Pascal geometry gives the exact optimal erasure and recovery law

Split the d−1 antisymmetric constituents into k arbitrary surviving shares and l=d−1−k erased shares. The output support is the exterior power of dimension D=C(d,k), and the environment support dimension is R=C(d,k+1). The normalized channel Choi state is the maximally mixed state of the (k+1)-fold antisymmetric representation after including the dual-reference fundamental (by tracing the full d-particle singlet). Thus its nonzero eigenvalues are all 1/R. Equivalently its R Kraus operators A_i are mutually Hilbert-Schmidt orthogonal with squared norm d/R, and the channel maps maximally mixed input to I_D/D.

For an arbitrary trace-preserving recovery with Kraus B_j, the entanglement fidelity of recovery after erasure is

    F_e = d^-2 Σ_(i,j)|Tr B_j A_i|².

Bessel's inequality in the Kraus span bounds the i-sum by (d/R)||B_j||². Trace preservation of recovery implies Σ_j||B_j||²=D. Therefore F_e ≤D/(dR). The Petz adjoint recovery with Kraus sqrt(D/d) A_i† is trace preserving and saturates the Bessel bound exactly. Hence

    F_opt = C(d,k)/(d C(d,k+1)) = (k+1)/(d(d−k)).

The calculation works for every retained subset of k of the d−1 physical constituents by antisymmetric permutation equivalence. A qutrit anti-charge with just one surviving share has optimal entanglement fidelity 1/3; no better correction is possible even with arbitrary quantum recovery, distinct from the H27 three-share secret-sharing memory.

For k=1, direct calculation of the channel in the epsilon basis gives (I−ρ^T)/(d−1), the Werner-Holevo contravariant channel: the depolarized transpose at the most negative completely-positive transpose coefficient. Thus the same physical orientation reversal that gives the antifundamental also produces a concrete CP form of transpose, not an antiunitary deterministic state evolution.

Exact integer Kraus Gram and completeness checks plus all matrix-unit contravariant identities cover 36 (d,k) cases d=2..9. Sparse mapped pair-exchange tests give residual <4e−15. This is an explicit Pascal/exterior geometry relation between the opposite gauge charge, the retained channel rank and the maximum coherent recovery fidelity. No topological error-correction threshold, unique geometry or experimentally observed particle family is derived. Run python dual.py.
