# Minimal H27 stationary reference as a three-qutrit erasure code

The [parallel variational bridge](https://github.com/wilcompute/W33-Theory/blob/0ee74c2a295c8b18be130fc146c06414491f2619/analysis/TOE_20261205_NATIVE_VARIATIONAL_BRIDGE.md) supplies a nine-dimensional representation reference and finds complete decoherence when both reference labels are discarded. We show this **same minimal representation** admits a tensor factorization in which any single known erasure is exactly correctable, including loss of the original memory constituent. The code itself is the established three-qutrit threshold scheme of [Cleve, Gottesman, and Lo](https://arxiv.org/abs/quant-ph/9901025). The contribution here is the explicit intertwiner to the parallel H27 register, its operation when shares are lost, and the exact reuse of the minimal dimension, not a new secret-sharing code.

Let ω be a primitive cube root, U(a,b,c)=ω^c X^a Z^b. The prior representation is R(a,b,c)|d,e>=ω^(-c-bd)|d+a,e+b>, all labels mod 3. Use the unitary
    C|d,e> = (1/√3) Σ_t ω^(-e t) |2t+d,d>.
The map is a Fourier transform in e and a linear permutation. Applying U to each output sends d to d+a and multiplies each summand by ω^(2c+2bt+2bd)=ω^(-c-bd-bt). Thus C R = (U⊗U) C exactly. The central phase is not discarded: two factors carry the inverse of the memory's central character.

For the prior isometry V|s>=(1/3)Σ_(d,e)|d,e>|s+d> ω^(e s), apply C to the reference and put memory first. The e sum imposes t=s, giving
    V'|s> = (1/√3) Σ_x |x,x+s,x+2s>.
This expands the same stationary logical qutrit rather than embedding an extra copy. U⊗U⊗U fixes it pointwise; the joint +1 space of X⊗3 and Z⊗3 has dimension 27/9=3. Nine remains minimal because the invariant dimension of a fixed irreducible memory U tensored with any unitary reference equals the multiplicity of U* in that reference, and three invariant dimensions require three copies of dimension three.

## Any-two, covariant recovery

Let i,j be kept, k erased in {0,1,2}. Given kept computational labels x_i,x_j, perform the two-qutrit permutation
    s = (x_j−x_i)/(j−i),    y = x_i+(k−i)s.
It maps the encoded state to the logical qutrit times an entangled auxiliary pair between y and the erased constituent. Tracing out the erased part gives ρ_logical ⊗ I_aux/3, with exact coherences preserved for arbitrary input including an outside reference. The decoder has a further intertwining property: on the two surviving shares a common U⊗U becomes I_logical⊗U* on the syndrome y, since x_i+x_j=−y mod 3. Logical recovery needs no external choice of H27 frame in this ideal model; address labels are fixed. Individual surviving shares are fully mixed; two erasures still erase the entire logical state. The code corrects a single known erasure, not every unlocated single-site Pauli fault or noisy decoding. The representation change determines which physical tensor constituents count as shares, so this does not contradict losing one or both *classical frame labels* in the old realization. No implementation or native clock dynamics is implied.

Replay: python reference/replay.py; all identities are checked via exact mod-three arithmetic.

## Exact distinguishability budget under correlated loss

This gives a controlled information/entropy comparison to the parallel relative-entropy calculation, not a source for gravity. Let the availability of three shares be a random classical flagged mask, independent of the input. Conditioned on at least two shares, the decoding channel is a logical state tensored with input-independent junk, so its quantum relative entropy between any two logical inputs is exactly the original D(ρ||σ). For zero or one surviving share the two accessible states are identical. Since the flag weights match for both inputs, relative entropy of the entire flagged output is precisely P(at least two shares) D(ρ||σ), from the direct-sum logarithm identity. This holds for finite D and has no small-perturbation assumption.

If each share survives independently with probability p, the multiplier is 3p²−2p³. If failures are fully correlated the multiplier is p despite identical individual survival rates. For all correlated masks with the same survival p for each share, the sharp lower and upper multipliers are max(0,(3p−1)/2) and min(1,3p/2). Indeed the expected live count is 3p, with unsuccessful masks containing at most one share and successful ones at most three; each success also consumes at least two. Symmetric mixtures of uniformly random masks of fixed sizes achieve both bounds. At p=.9 the independent coefficient is .972, all-or-none .9, and the complete allowable range is [.85,1]. Loss correlations, not just resource counts, must be specified for a finite entropy readout. Discarding the flag can only reduce distinguishability.

Replay: python reference/loss.py for exact rational examples.

## Optimal two-SUM decoder for the stated permutation

With output order (y,s), the decoder is just SUM^−1 (b←b−a), local scale b←(j−i)^−1 b, and SUM^(k−i) (a←a+(k−i)b), each nonzero SUM power a single qutrit gate in this gate set. Two entangling gates are necessary for this exact ancilla-free permutation, even allowing arbitrary single-qutrit unitaries: all four coefficients of its 2×2 linear label map are nonzero. Viewing its unitary as a matrix with row (output-first,input-first) and column (output-second,input-second), each row and column has exactly one nonzero entry. So its operator Schmidt rank is nine, whereas a single SUM has rank three and local unitaries preserve rank. The lower bound is for implementing this full reversible decoder, not every possible recovery channel with measurements or extra ancillas.
