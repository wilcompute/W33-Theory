# Exact tagged mediator erasure protection and complementary logical orientation gates

Continuation of dimension_protected_exchange_20270101/orientationcode.py and orientationgates.py (fc453cdf). The former's four-step carrier ring had exact protection against any one family erasure but lost phase if the entire mediator was erased. The latter established logical ternary phases and entangling controlled phase, but no complementary nonmonomial gate within the transversal number-conserving group. Here both problems receive concrete repairs, with different cost and protection models.

## 1. A still-two-site autonomous ring protects the mediator too

Give each family site a binary auxiliary marker tag *inside* the local site (qutrit × bit = dimension six). Replace the mediator by six-state flag × qutrit carrier (dimension 18). The following itinerary over one closed six-edge clock ring acts on one family site per edge:

| clock edge | carrier action | tag action |
|---|---|---|
|0→1|swap F1|flip tag1|
|1→2|swap F2|flip tag2|
|2→3|swap F3|flip tag3|
|3→4|swap F1|flip tag1|
|4→5|identity|flip tag2|
|5→0|identity|flip tag3|

Starting with all tags zero, the successive words are
000,100,110,111,011,001, then 000 again. They are distinct at every clock stage and reset at the end. The closed carrier route still returns carrier unchanged and cyclically permutes the three family data symbols. Clock hopping is -t times the corresponding clock step and combined local action plus its adjoint; each term touches only mediator+one family site. No synchronized external controller is used after initialization. Clock itinerary, local marker degrees and count/penalty terms are supplied.

Add positive mismatch penalties between mediator flag and each family tag (two-site diagonal): required tag equals that flag's stated word. All hops preserve mismatches relative to the required word. Add previous positive label-count penalty for total (N0,N1,N2)=(2,1,1) over four data qutrits (sum of onsite and two-site terms) and penalize nonzero carrier at home. The nonhome flags cost Delta>0. Data particle number (two in the selected sector) is conserved. Tag bits are separate neutral internal labels. Full Hilbert dimension 18*6³=3888, decomposed into eight tag-mismatch blocks of dimension 486, exactly energy-shifted copies of the consistent sector. This follows from flipping a fixed choice of mismatch bits in each family's tag.

As before, partial-swap history-frame conjugation removes all hopping permutations except the closing cyclic holonomy. Perron-Frobenius/diamagnetic comparison then selects the untwisted positive clock ground, counts matched, carrier home zero, and family C=1. The two orientation cats are its logical doublet for arbitrary positive t, penalties, Delta. This is the same exact ground argument as the original four-step code, not merely effective perturbation theory. The complete low consistent block was diagonalized, and the parent eigenvector identities tested. The leading twist-sector splitting loses two powers of t/Delta:

    gap ~ 3 t^6 / Delta^5.

The path through the five nonhome flags is the shortest coherent loop contribution, giving effective -t^6/Delta^5 (C+C†). At Delta=1,t=.05 the actual gap is 4.59505e-8 versus 4.6875e-8 leading; at t=.5 the exact gap is .0105691. Positive mismatch sectors shift by the supplied consistency penalty; the count and carrier penalty gaps likewise matter. This is a finite-dimensional two-local parent with the mediator's flag+carrier and each family data+tag counted as a single site. If their registers are physically split, the locality count changes.

## 2. Exact protection of every single site, including the whole mediator

For arbitrary coherent clock amplitudes c_f, the isometric code is

    sum_f c_f |f>_clock |tagword(f)> U_f (|0>_carrier |j_L>), j=1,2.

All flag-tag correlations are independent of logical state. Erase any family site (qutrit and tag together): the surviving mediator clock kills cross-flag terms, and at each flag the erased data is either the independent initialized carrier symbol or one correctable original family share. Thus every local compression is scalar, exactly as in the four-step parent.

Erase the entire 18-dimensional mediator: the three surviving tags now distinguish every flag, so cross-flag terms in an arbitrary local mediator matrix unit vanish. Within a flag the carrier is again just an original correctable share or independent initialized vacuum. Therefore the explicit mediator off-diagonal error of the untagged ring is repaired, without weakening the family protection. This is an exact Knill-Laflamme certificate for any one of the four sites. Note that *erasing mediator and a family simultaneously* is not addressed.

Recovery is constructive: diagonalize the scalar KL Gram matrix of local erasure Kraus maps, divide each nonzero orthogonal syndrome map by its norm, and decode in the resulting orthogonal isometries on surviving sites. Actual phase-sensitive input (1,i)/sqrt2 recovered exactly from all four erasure locations in all six tested ground states. Syndrome ranks 12,4,6,6 for mediator,F1,F2,F3 in the tested positive ground. Another 20 arbitrary coherent clock amplitudes give 8640 matrix-unit checks. For the invariant clock⊗logical subsystem the full coherent Hamiltonian acts as H_clock⊗I_logical, so this storage protection persists during arbitrary undamaged clock evolution. Actual flagged erasure requires recovery (or halt and recover); continuing the damaged physical Hamiltonian without intervention is not certified error-transparent. The tag construction increases the auxiliary dimensions and reduces the weak-coupling protective gap, rather than providing cost-free fault tolerance.

## 3. A complementary gate with transversal Bell columns (heralded)

Let full polynomial three-qutrit encoding be V3(j)=sum_a |a,a+j,a+2j>/sqrt3 including j=0, and V its j=1,2 orientation subcode. Prepare offline the known encoded twisted Bell resource (I⊗H)|Phi_2>, where H is ordinary qubit Hadamard on the orientation basis. Thus the matrix of physical resource amplitudes with measured block A and output block B is R=V H^T V^T/sqrt2. The resource preparation is supplied/verified ideally; no physical prep-fault model is assumed.

Bell-measure input and resource A on corresponding physical qutrit columns. For each site d=y-x mod3 is the Bell shift and k the Fourier phase index. On the code, only affine d_i=d0+i*d and sum_i k_i=0 can have nonzero probability. The logical phase b=sum_i i*k_i and shift d are therefore determined by ANY TWO columns: d affine fills its missing value, sum k=0 fills the missing Fourier label. If a full measured column is erased before measurement its partial trace is equivalent to summing over all complete Bell outcomes of that column, of which at most one is compatible with two surviving outcomes. The remaining labeled quantum channel is exactly the same conditional logical Kraus map, not only equal outcome statistics.

Direct contraction of all 729 physical Bell-outcome triples gives exactly 81 nonzero operators. Accept d=0,b=0: 9 physical outcomes, each Kraus H/sqrt54, total success probability 1/6 independent of the input (including input entangled with a reference). This implements H exactly with flagged whole-column erasure and no output correction in successful branches. The other outcomes are failures; some are rank-one and can destroy the unknown input, so it is NOT repeat-until-success without further protection. Logical d=0,b≠0 includes known nontrivial byproduct; we reject it rather than asserting easy correction. This is a strict heralded, single-known-column-erasure result, not an unconditional deterministic universal gate. Gate teleportation and encoded measurement context https://arxiv.org/abs/quant-ph/9908010 and https://arxiv.org/abs/quant-ph/9901025 .

## 4. Deterministic adaptive alternative for flagged erasure

When the missing column is known before choosing a Bell measurement, recover the input and resource-A logical qubits from any two intact columns (or different pairs if their missing share locations differ) by a partial permutation isometry D:

    (x,y) → (erased-symbol z, logical j), j=(y-x)/(l-k) mod3,
    z=x+(i-k)j mod3.

Given z, pair occupation is 2-I(z≠0) independent of j. On the code the decoder factors as a maximally entangled erased-site/syndrome pair times the logical qubit. Thus discarding/measuring syndrome loses no logical phase. Logical qubit Bell measurement after decoding yields I,X,Z,XZ outcomes; the encoded output is H P times the input (transpose convention retained). The correction H P† H is another Pauli, which may be tracked as a classical frame, avoiding physical logical Z at this step. If a final physically corrected state is required, the available two-share reconstructed Pauli can be applied at cost of losing transversal gate-fault protection until reencoded. Output erasure recovery uses the same original V decoder.

Direct tensor contractions of actual physical surviving-pair decoders, twisted resource and four Bell bras tested 108 branches (3 erasure locations ×9 independent syndrome choices ×4 Bell outcomes). Per branch corrected logical Kraus H/6; summed channel exactly unitary without postselection. This is deterministic with known erasures and ideal pair/Bell processing, but NOT a transversal gadget tolerating arbitrary new errors during decoding or Bell measurement. An unflagged or late correlated fault can corrupt the recovered Bell frame; offline resource verification, measurement fault model and timing protection remain to be built. It is distinct from the stricter transversal heralded scheme above.

## 5. Charge-preserving matter implementation and resource caveat

The original symbols 0,1,2 were vacuum and two occupied internal states; physical qutrit Fourier and SUM on these alone are not number conserving. Use instead three local rails with exactly ONE particle per site, the first being a reference marker (symbol0), the other two signal rails. All three alternatives carry the same U(1) charge; signal occupancy in the orientation code is still two, but total physical particles three per block. Any qutrit unitary or two-site Bell operation acting within fixed-one rail subspaces commutes with each local charge exactly. More generally encode rails in a multiplicity factor independent of a non-Abelian charge representation, and act as identity on the gauge factor. A local neutral particle-antiparticle singlet can supply this multiplicity for genuine gauge-neutral landings; the gauge action and singlet constraint then commute with these same rail operations. The replay verifies sample non-Abelian SU(2) generator commutators of a rail Fourier. This is an explicit representation-level gauge-compatible comparator, not physical chiral E6 matter or an identified photon field. A coherent physical switch from the original variable local charge vacuum symbols into charge-fixed rails is not shown: a gauge-invariant charge transfer from a reservoir could leave relational field records. The fixed-charge code can instead be initialized directly in the rail architecture.

For offline resource preparation at the ideal circuit level, start with known logical twisted Bell pair and two auxiliary offsets a,b in equal qutrit superpositions, encode each block via the polynomial map (a,j,0)→(a,a+j,a+2j). It is an isometry on the supplied initial subspace and can be extended to a finite permutation/SUM circuit; in the marker architecture each local qutrit gate acts in fixed charge. A rank-one verifier can invert preparation, coherently flag only initial product state and restore, but it requires additional multi-site control and no noisy verification theorem is claimed. In particular this result does not eliminate the unresolved cost of protected complementary operation preparation: it provides a concrete erasure-correctable processor/teleportation protocol conditional on that resource.

Replay python mediatorprotect.py. Six consistent 486D parent spectra with exact mismatch block argument; arbitrary-clock KL, explicit erasure inverse maps, all physical qutrit Bell operators and actual surviving-pair deterministic decoding checks. All passed. New hardware, native gauge link couplings, fault tolerance against finite gate error and universal physical dynamics are not derived.
