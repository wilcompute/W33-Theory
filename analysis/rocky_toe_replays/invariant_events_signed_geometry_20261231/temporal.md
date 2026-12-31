# Intrinsic charge events and a frame-free causal quantum-memory witness

The previous headless router used a first-output color-zero condition and an already polarized nonzero order-three clock. This pass eliminates BOTH choices. A number-conserving detector automatically heralds the nonzero clock sector without identifying its orientation. A fresh invariant singlet-pair probe, together with an invariant singlet-phase decoder, then certifies three coherent data-memory levels with no aligned internal color reference, no color-selective first event and no phase/basis selection at the final Bell measurement.

The key operational distinction is between **a charge-transfer event**, which has an invariant physical meaning, and **an absolute color measurement**, which cannot be selected by symmetric dynamics without an additional reference.

## 1. A symmetry obstruction identifies the allowed detector events

Model a vacant or singly occupied optical port by the four-dimensional module H=1_vac ⊕ 3. The occupied triplet is an abstract internal SU(3) label, not an assertion that observed photons carry physical color. Particle occupancy N is zero on the vacuum and one on the triplet. Under global internal SU(3), this is a multiplicity-free representation.

Suppose a detector apparatus starts invariant, its coupling conserves the total internal symmetry, and its pointer effects are themselves invariant. The induced effect E on the incident port must commute with every symmetry transformation: conjugate the trace defining E by the symmetry, use the invariant apparatus state, invariant pointer and intertwining coupling. Schur's lemma then gives

    E = α P_vac + β P_occ,   0≤α,β≤1.

In particular on a singly occupied irreducible triplet every effect is a scalar. No exact absolute color-zero event (or any other rank-one color effect) is available from these resources alone. This is a direct finite representation-theoretic form of the known symmetry restriction on quantum measurement; see [Loveridge, Miyadera and Busch](https://link.springer.com/article/10.1007/s10701-018-0138-3). A color-selective apparatus must carry an additional reference resource. Conversely, occupation transfer is a natural invariant event. Its sectors are fixed by the physical number representation, not an arbitrary basis inside the occupied qutrit.

Similarly, the compound module 3⊗3bar=1⊕8 has precisely two invariant spectral sectors. Its singlet projector P=|Bell_3><Bell_3| is invariant, even though the individual color components of Bell depend on labels. Using fundamental generators normalized tr(T_a T_b)=δ_ab/2, their total action on 3⊗3bar is T_a⊗I−I⊗T_a*, and its total quadratic Casimir is exactly

    C_2=3(I−P).

Thus an invariant final singlet test is a measurement of total Casimir zero versus the adjoint value three. The code builds all eight actual Gell-Mann generators and verifies this operator identity and conservation. This uses a common transported/global internal frame for both conjugate factors; for fully independent local gauge transformations a suitable connecting gauge transport must be supplied.

## 2. A fixed order-three detector automatically heralds the nonzero clock

Extend the same primitive to two full four-level port/detector registers:

    U_s = P_sym + ω^s P_anti,   ω=exp(2πi/3), s=0,1,2.

Here the clock Fourier label s controls the branch; s=0 gives identity, 1 and 2 give mutually inverse order-three exchanges. In an occupied color |ψ> and a vacant detector D,

    U_s |ψ,vac> = a_s |ψ,vac> + b_s |vac,ψ>,
    a_s=(1+ω^s)/2, b_s=(1−ω^s)/2.

This interaction commutes with total occupancy N_port+N_D and every total internal SU(3) generator, because the two four-level representations are identical and swap intertwines their simultaneous action. One local detector click means N_D=1. Its Kraus transfer amplitude is b_s times the identity on the incident triplet, so it carries no color selection, neither for pure nor entangled incident data. Its success probability is zero in the s=0 branch and 3/4 in either other branch.

Hence detector occupancy automatically heralds the useful nonzero clock sector without measuring which sign, even if the clock initially has all three Fourier branches populated. This removes the earlier requirement for an independent externally supplied nonzero-sector herald. The sign weights within the heralded pair are unchanged; a coherent superposition stays coherent until any later tracing or recording.

For n fresh vacant detector ports arranged along the outgoing rail, apply the same fixed exchange at each. In either nonzero branch the remaining unabsorbed probability is |a_s|^(2n)=4^(−n), and detector occupancies with one absorbed packet live in orthogonal sectors. In the zero branch no absorption occurs. If p_0 denotes initial clock-zero population,

    p_click=(1−p_0)(1−4^(-n)).

Exactly one detector carries the excitation on click, and total occupied packet number across all detector plus incident registers is conserved. After capture, the detector bank is not coupled back to the station. Its charge-transfer record defines the released output and leaves the travelling region vacant.

A neutral ternary pointer can record the charge without reference to color: apply I if N_D=0 and X if N_D=1 to a pointer initialized |0>. Since the pointer transforms trivially under the conserved symmetry, this commutes with both SU(3) and occupancy charges. Its orthogonal record supports are an exact projective charge instrument. There is still an initialization cost: a pointer with initial rank r on D_p levels can record two perfectly distinguishable alternatives by conditional unitaries only if 2r≤D_p, since unitaries preserve ranks and perfect distinguishability requires orthogonal supports. The neutral trit must thus be pure in this particular reversible record mechanism. Neither conservation nor the unitary interaction by itself produces an initially blank record, objective collapse, or an irreversible global arrow of time.

This detector bank can be placed downstream of the right-moving output of the previous headless router. It is an actual local sequence of order-three contacts with fresh occupied-color-neutral detector vacua, not an instruction to measure a chosen color basis. The final detector states are retained as records/sinks; no covert memory is erased for free.

## 3. A completely orientation-free qutrit memory protocol

The earlier color-conditioned result prepared memory and fresh replacement in the same pure color. We avoid that shared color resource entirely. Take the data memory initially I/3, with a singlet purification in an inaccessible spectator if the experiment is closed. The incident A is maximally entangled with an independent reference R in the invariant fundamental/conjugate singlet. The capture U_s between A and memory transfers to M the depolarizing channel

    E_in(X) = (3/4) X+(1/4) tr(X)I/3.

Conditioning on the color-independent detector charge click does not change this normalized channel, and removes the zero clock branch. The captured A's detector color is never read or returned. Across a vacant interval only the station data memory and its separate neutral clock interact with the future engine; the old reference remains independent.

At readout inject B as one half of a newly and independently prepared invariant singlet on B,C (C is conjugate). Its half B follows the left-moving path of the headless router and undergoes two identical U_s contacts, giving U_(-s). Retain its fresh partner C for a joint invariant decoder. Neither B nor C is correlated with the previous input, station memory, or clock initially. This is a supplied extra fresh invariant ancilla pair, explicitly counted; C is not an old photon or an uncounted continuing memory.

For the retrieval exchange with coefficients a,b of sign −s, the isometry on memory input |ψ> is

    V|ψ>=a |ψ>_M |Bell>_(BC) + b |Bell>_(MC)|ψ>_B.

On B,C apply the invariant singlet phase D_z=I+(z−1)P. Since P_(BC)|Bell>_(MC)|ψ>_B=(1/d)|ψ>_M|Bell>_(BC), the coefficients after this phase are

    a'=z(a+b/d)−b/d,    b'=b.

Tracing M,C leaves an SU(d)-covariant channel from old memory to decoded B. Its Bell entanglement fidelity is

    F_ret(z)=|b+a'/d|²
            = |b(1−1/d²)+z(a+b/d)/d|².

The unit phase maximizing this expression is z=exp[i(arg b−arg(a+b/d))]. For the qutrit order-three branch, this is exactly z=−ω^(-s) (the inverse-exchange sign), and

    F_ret=25/27.

This decoder has no color-basis preference: P is exactly the invariant total-singlet projector, so it can be written as a phase of the total quadratic Casimir. A neutral clock can select z_s coherently according to its retained orientation; the sign need not be measured or chosen. The extra singlet phase is a supplied invariant spectral interaction, not derived by repeating the swap alone. Its implementation can equivalently be approximated using the preceding dense paired native-control theorem, with separate target phases on the two retained signs, but that finite synthesis is not executed here. The fixed Casimir-phase comparator itself is exact.

For an SU(d)-covariant depolarizing channel the Bell fidelity is linear in the depolarization factor. Consequently capture followed by the optimal decoder gives

    F_RB = (3/4)(25/27)+(1/4)(1/9)=13/18.

Without the additional decoder the fidelity is only 11/18, which fails the full-qutrit memory witness. With the decoder, the completely color-insensitive event-ready protocol satisfies

    Pr(click and singlet) = (13/18) p_click.

Any competing realization using D≤2 coherent levels across the vacuum gap, with unlimited classical side information, satisfies ≤(2/3)p_click because Schmidt number cannot increase under the local future decoding and independent-ancilla preparation. No selection on the final Bell result is allowed. Our model beats this by exactly p_click/18 and therefore certifies full three-level coherent data memory. For example with a truly unpolarized three-branch clock and one detector port, p_click=1/2, joint singlet probability13/36, two-level bound1/3, violation1/36. With two detector ports and same clock, p_click=5/8 and violation5/144. The neutral clock controller remains an additional explicitly counted resource, not itself shown compressible into the three-level data memory.

Both preparable/reference singlets and measured final singlet are internal-frame-invariant. They can be specified by the unique Casimir-zero subspace (an invariant preparation/cooling resource is still required). In particular all photon data selection at capture is now internal-basis-free instead of the previous supplied color-zero projection.

## 4. The optimal retrieval bound and multi-pair improvement

The above decoder is globally optimal for a single fresh singlet pair, not just optimal among our one-parameter phases. The memory marginal after the retrieval is the depolarizing channel with contraction r=1/4. Its normalized Choi state is ρ_RM=rP+(1−r)I/d². For any recovery on the complementary output B,C, Stinespring dilation and Uhlmann's theorem bound the entanglement fidelity by

    max_σ [F_root(ρ_RM, I_R/d ⊗ σ)]².

The expression is attainable by the Uhlmann isometry (arbitrary output recovery). Symmetry and concavity permit twirling σ to I/d, which is therefore optimal. This is a state-fidelity specialization of the complementary-channel recovery duality [Bény and Oreshkov](https://arxiv.org/abs/0907.5391). Explicitly,

    F_opt(r) = [sqrt(1+(d²−1)r)+(d²−1)sqrt(1−r)]²/d⁴.

At d=3,r=1/4 this equals 25/27, attained by the invariant phase in Section 3. The retained memory is not accessed by this decoder. If n fresh singlet pairs are sequentially scattered and all complementary outputs are kept, residual memory contraction becomes r^n. The same argument gives an attainable optimal recovery fidelity (allowing a larger general recovery on all outgoing pairs), replacing r by r^n. One may choose an invariant covariant recovery by group averaging without lowering its linear entanglement fidelity. We do not provide the full multi-pair circuit decomposition. The qutrit numbers are:

| fresh retrieval pairs | optimal retrieval F | capture-to-recovered Bell F |
|---:|---:|---:|
|1|25/27=.92592593|13/18=.72222222|
|2|.99350205|.77290431|
|3|.99953652|.77743017|
|∞|1|7/9=.77777778|

The residual Choi states and their eigenvalues were explicitly evaluated for d=2,3,5,7, up to three pairs where manageable. The one-pair phase realizes the Uhlmann formula in every tested dimension. This provides a resource-counted route to more robust readout using extra fresh local entanglement rather than arbitrary initial orientation.

If the old data memory depolarizes by λ during the empty interval, the one-pair qutrit decoder has effective retrieval contraction 11/12. The capture/retrieval total contraction is 11λ/16, giving the exact model fidelity

    F(λ)=(2+11λ)/18.

This certifies full qutrit data memory for λ>10/11 and nonclassical memory for λ>4/11. The threshold is less tolerant than the previous color-selective protocol, but requires no individually aligned color preparation/readout and includes the zero-clock herald.

## 5. Photon relevance, resource boundaries, and executed verifier

The proposed causal-gap experiment now requires only charge events and relational singlet checks, not identification of a preferred color at the old output. If a one-photon proposal claims that destruction of the old mobile carrier leaves no continuing coherent memory, then after vacuum absorption and independent fresh singlet preparation the Bell fidelity cannot exceed 1/3 absent another quantum channel across the gap. A successful reference correlation forces the theory to identify that additional persistent resource. Our supplied stationary memory supplies it explicitly. The fresh singlet partner is a new accessible ancilla and must not be misdescribed as a single-photon-only experiment (it is an extra invariant information carrier); neither it nor the detector record is allowed to secretly persist from the earlier data input. Ordinary quantum mechanics with a memory can produce this result, so it is a discriminant of a restricted memory-free ontology, not a new QED prediction. The internal SU(3) here is an abstract qutrit symmetry, not physical electromagnetic charge representation.

Repo search for “singlet phase recovery partial swap”, “neutral multiplicity clock detector” and “Wigner Araki Yanase detector” located related [exceptional Casimir/channel work](https://github.com/wilcompute/W33-Theory/blob/bbf464b3bc53a5b4d7d937c48056ba8222fd5bd1/analysis/2026-12-11_affine_exceptional_casimir_chiral_qca.md) and [singlet erasure codes](https://github.com/wilcompute/W33-Theory/blob/bbf464b3bc53a5b4d7d937c48056ba8222fd5bd1/analysis/TOE_20261213_EXTERIOR_GRAVITY_MAGNETIC_CLIFFORD.md). The immediate antecedent is the previous headless router and its supplied nonzero-sector clock/color-zero detector. The new project-specific contributions are the physical occupation herald of nonzero clock, the SU(3)-invariant decoder of the actual native collision's complementary channel, the exact event-ready orientation-free memory witness, and its intrinsic invariant effect characterization. The known WAY restriction and Uhlmann recovery theorem are explicitly credited.

Replay OPENBLAS_NUM_THREADS=1 python temporal.py. Constructs actual closed state amplitudes, including an initially invariant mixed memory purified into an inaccessible conjugate spectator; initial and fresh independent singlets; complete four-level rail/detector exchanges; coherent three-branch clock; one or two empty detector banks and neutral record registers; final invariant decoder and a separate invariant singlet pointer record. Eight closed cases (dimension 34,992 and 419,904 before final endpoint pointer) were checked across four initial clock distributions. Conservation checked against all eight exact generators, with zero numerical commutator residual at recorded precision. The full number-click, 13/18 Bell conditional, and event-ready two-level bounds match exactly to floating precision. Both optimal single-pair decoder and general n-pair residual Choi were separately verified in the specified 11 dimension/pair configurations. No physical implementation, irreversible collapse, autonomous detector-bank resetting, color charge of physical light, or completed TOE is asserted.
