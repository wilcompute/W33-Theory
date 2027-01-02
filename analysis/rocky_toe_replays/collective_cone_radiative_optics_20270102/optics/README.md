# An event-ready optical realization of the four-slot joint memory witness

The earlier `outside/four_slot_witness.py` certificate establishes an operational memory-capacity bound. This packet translates that witness into switched linear optics, gives a passive encoding obstruction, implements a local measurement estimator, and models optical loss without postselection. It does not test photon ontology against QED: standard optical quantum mechanics predicts all of these effects.

## Source, slots and trust boundary

At slot 1 a referee prepares a maximally entangled path- or time-bin qutrit pair, |Φ₃> = Σ_i |i>|i>/√3, and keeps reference R. Supply one member A to the test device. The output O1 is fixed |0>. At slot 2 independently draw a *fresh secret* uniformly from α=0,1,2 and present its orthogonal one-photon flag F. The output O2 is fixed |0>. At slot 3 the device returns A as O3; at slot 4 it returns F as O4. Inputs I3/I4 can be independent dummy states. This is the operationally classical flag version of the earlier dephasing-channel construction. The reference and the source randomizer remain outside the device.

The memory cut is just after slot 2, before the slot-3 challenge. Count *all* degrees of freedom available to communicate across this cut (including control electronics, stray optical modes, environment retained by the device and shared pre-existing memory); external apparatus must not feed the secret back to the device. In particular, no classical electronics may record α in a test of the bare single-qutrit hypothesis. Slots 3 and 4 receive no further information about α, and the memory device receives neither analyzer settings nor outcomes before committing both outputs. Keep source heralds, randomized acceptance windows and time-tagging independent of settings and outcomes. A pre-input, event-ready source herald is needed if excluding empty preparations; an ordinary twofold SPDC coincidence involving the *returned* signal is NOT such a herald. One can instead count every predeclared pump trial and model source failures as zero score. A trusted Bell pair source and trusted output characterization are required: not device-independent Bell certification.

At the cut, qutrit quantum dimension d and f classical labels satisfy the inherited dimension bound
B = [min(3,f floor(d/3)) + (d mod 3)/3 × min(f,max(0,3−f floor(d/3)))]/3.
Particular upper bounds are B(3,1)=1/3, B(3,2)=2/3, B(5,2)=8/9, B(3,3)=B(9,1)=1. If the purported bare optical qutrit can deliberately use vacuum as a fourth distinguishable memory state, the three-level null does not apply: a conservative bound is B(4,1)=4/9, or B(4,2)=7/9 with two independently stored classical labels. Other photon-number sectors, auxiliary ports and timing distinguishability must likewise be counted, or excluded by trusted monitoring. Ordinary stochastic loss in the specified fixed-carrier model is a failure, but a controlled use of the vacuum is a memory resource. The score is joint, not the product of independently measured marginals. The ideal independent-source, independently heralded three-photon challenge is distinct from a fully coherent multi-time Choi tomography. Other memory degrees of freedom are permitted only when counted.

## Switchable optical architecture

At the cut store A and F in separate 3-rail delay memories. The optical states are a_i† f_α† |vac>, i,α=0,1,2. Because the mode spaces are disjoint, these nine *bosonic* states are orthonormal without labeling identical photons. Identical rail-independent delay and insertion/extraction switches preserve superpositions exactly in the ideal lossless model. Delay A two slot spacings (slot 1→3), and F two spacings (slot 2→4). Send fixed photons from auxiliary sources for outputs O1,O2; these carry no information from the memory. Spatial rails, time bins, or a mix can implement each 3-mode qutrit; the slot clock synchronizes all switching. Each rail output can be analyzed by a programmed three-mode unitary mesh (3 pairwise tunable beam splitters plus phases suffice by Reck decomposition).

The stored resources are two excitations and six optical modes in this disjoint-rail construction. The challenge has three photons including the referee's Bell partner, plus two fixed-output photons if required and any source herald ancillas. The abstract cut Hilbert space can also be represented by one photon in nine orthogonal modes indexed (i,α). These are minimum dimensions for *perfect* transmission in the indicated tensor-product / single-excitation encodings; no unrestricted minimum for arbitrary Fock encodings is established. A classically controlled router can write α into the path of a nine-mode photon, but this requires receiving α in classical form; if an electronic flag survives the cut it is additional memory. Reading the label and returning an independent still-coherent qutrit also requires a nondestructive label extraction or another information carrier. Destructive path readout combined with the Bell analyzer is not a symmetric replacement for the stated slot-3/slot-4 process.

A deterministic *fixed passive interferometer* cannot compress the two independent input photons into a nine-mode one-photon memory while disposing of a photon that is independent of i. Proof: passive interference maps orthonormal input creation vectors to six orthonormal one-particle vectors u_i,v_α, giving two-photon output u_i†v_α†|vac>. The one-particle reduced support is span(u_i,v_α). If there is a fixed dump photon w, that vector must lie in all nine 2-planes; their intersection is zero. If the dump can depend on α but not on i (so that coherence of the Bell input is preserved), the intersection over i is exactly span(v_α). Thus the remaining photon is u_i independent of α, and the flag was never compressed. The code checks these intersection ranks. The argument applies to number-preserving passive optics with vacuum ancillas and deterministic one-photon dump; measurement/feedforward, auxiliary photons, nonlinearities, selective successes or an explicit classical interface are not ruled out. This is an encoding obstruction, not a fundamental prohibition on a single photon representing nine modes.

## Four tritters, no entangled Bell measurement

Use the computational basis and three quadratic Fourier bases
U_r[x,a]=3^(-1/2) ω^(r x²+a x), r=0,1,2, ω=e^(2πi/3).
For basis j let C_j=Σ_a |u_{ja}><u_{ja}|⊗|u*_{ja}><u*_{ja}|. Their exact identity is
Σ_j C_j = I + 3 |Φ₃><Φ₃|.
This follows from the complete set of Weyl commuting-class projectors: the nine stabilizer operators of Φ₃ partition into identity and four order-three subgroups. Equivalently, the complete qutrit MUB is a projective 2-design. The verifier constructs all four matrices and checks the identity numerically and on 100 random mixed states.

Draw one of four bases uniformly *after* committing output mode and independently of α. Measure R in that basis and O3 in its conjugate basis, one photon each; measure O4 in the computational basis. Let M=matched labels on R,O3, D=both detectors return an accepted single-particle event, T=flag equals α and valid one-particle event. Define the score on every heralded attempt:
Y = [4 1(M ∧ D ∧ T) − 1(D ∧ T)]/3.
Y=1 on a match and correct flag, −1/3 on mismatch and correct flag, and zero for wrong flag, missing detection, invalid number or discarded timing window. Under ideal trusted analyzers E[Y] equals the joint Bell-projection and flag-correctness probability J, for *arbitrary* joint output state, including correlations with the flag and erasures. Thus the earlier memory bound applies without a complete entangled Bell analyzer.

Contrast: product |00> has Bell fidelity 1/3, and match probabilities (1,1/3,1/3,1/3). Keep only computational basis clicks and a naive conditional calculation gives fidelity one. Counting every scheduled attempt instead yields score 1/4. This control explains why ordinary coincidence postselection or heralding on final detections cannot be used.

## Trusted analyzer calibration and statistical decision

If a populated single-photon accepted mode is measured with mode-independent analyzer efficiencies (including trusted flag detector), let η_j be their product for each of the four randomized settings. Then E[Y/η_j] = J, setting-dependent η_j allowed. This corrects only *trusted measurement apparatus* loss; transmission, delay, memory leakage and invalid input preparation are still failures. No-click scores remain zero and no renormalization by observed clicks is performed. The weighted score range is [−1/(3 η_min),1/η_min]. For actual outcome-resolved calibrated POVMs, assemble the effective witness from the same weighted effects:
Ŵ_α = (1/3) Σ_j Ĉ_{j,α}/η_j − (1/12) Σ_j D̂_{j,α}/η_j,
where Ĉ incorporates matching and flag effects and D̂ includes every valid outcome of both Bell analyzers and matching flag. Extend the ideal effect W_α by zero on true vacuum/erasure. If tomography/calibration establishes max_α ||Ŵ_α−W_α|| ≤ δ, the memory null has mean ≤B+δ. The proof is the trace bound for arbitrary density matrices. Calibration must cover dark events, time windows, basis and port imbalance; an uncertified single-photon sector or unresolved multiphoton pulses cannot be treated as valid. If their attempt fraction is independently bounded by ε, the mean upper bound is conservatively B+δ+ε/η_min (or more tightly (1−ε)(B+δ)+ε/η_min). If even the contamination fraction cannot be bounded, do not claim a dimension witness. Calibration uncertainty itself needs an independent confidence budget. An alternative avoids inverse corrections using uniformly attenuated trusted analyzers, but retaining full attempt denominator is still necessary.

Let n scheduled trials have average corrected score \bar Y_c. Under the conditional null bound B+δ+ε/η_min on every trial (no i.i.d. assumption), bounded-difference Hoeffding yields
Pr(null gives average ≥ \bar Y_c) ≤ exp[−2 n (\bar Y_c−B−δ−ε/η_min)^2/(4/(3η_min))²]
if the difference is positive. Fixed sample size or separate anytime-valid test is required. For raw scores replace η_min with 1 in the range; under uniform trusted analyzer loss the ideal bound B remains conservative. No p-value is claimed for an unperformed experiment. Shared adversarial trial-to-trial memory must be included in the cut dimension, not ignored merely because trials are heralded.

## Optical budget, calibrated physical noise and failure thresholds

For a diagonal storage Kraus K with complex amplitudes sqrt(τ_i)e^(iθ_i), the *unnormalized* Bell fidelity (no-click erasures counted) is |Σ_i sqrt(τ_i)e^(iθ_i)|²/9. If independent zero-mean phase fluctuations each have Gaussian variance σ², replace each offdiagonal coherence by e^(−σ²); expectation is [Σ_i τ_i + 2 e^(−σ²) Σ_{i<j} sqrt(τ_iτ_j)]/9. Two unequal-rail controls and 20,000 fixed-seed phase draws per control verify these formulas. This gives a practical calibration using separate rail transmission and differential phase-noise measurements, without requiring a phenomenological common visibility parameter.

Illustrative planning scenarios assume equal delay interval transmission ℓ, switch transmission s, two delays and two switches on both device memory rails, two delay intervals on referee reference, isotropic Bell visibility v (F=v+(1−v)/9) and independent correct flag probability c. The score before analyzer loss is
J=(ℓ²s²)² ℓ² F c.
For equal per-detector efficiency η, raw score expectation is η³J. All values are chosen hypotheses, not specifications or measured hardware data.

| Components | Raw J | Detector-corrected J | Expected-count example (vs B=2/3, p≤10^-6, δ=ε=0) |
|---|---:|---:|---:|
| ℓ=s=.98, η=.95, v=.98, c=.99 | .681203 | .794522 | 58,118 raw / 1,022 corrected |
| ℓ=s=.95, η=.90, v=.95, c=.98 | .408739 | .560684 | neither exceeds null |
| ℓ=s=.995, η=.98, v=.995, c=.995 | .886743 | .942149 | 254 raw / 183 corrected |

The last case exceeds the stronger (d=5,f=2) bound 8/9 only after trusted detector correction, at the illustrative expected corrected mean requiring 4,888 attempts. The raw score remains slightly below 8/9. The table is a conservative fixed-n significance calculation at the expected mean, not a power calculation. True performance depends on calibration, herald quality, stable mode definitions and basis-independent transmission. Raw target margin over 2/3 is only .01454, so calibration and phase drift matter.

## Primary experimental/mathematical precedents

- C. Spengler et al., *Entanglement detection via mutually unbiased bases*, Phys. Rev. A **86**, 022311 (2012), https://doi.org/10.1103/PhysRevA.86.022311 ; MUB entanglement-detection context. The joint secret-flag estimator and memory null are developed here from the previous project certificate.
- M. Reck et al., *Experimental realization of any discrete unitary operator*, Phys. Rev. Lett. **73**, 58 (1994), https://doi.org/10.1103/PhysRevLett.73.58 ; programmable linear optical mesh decomposition.
- T. B. Pittman and J. D. Franson, *Cyclical quantum memory for photonic qubits*, Phys. Rev. A **66**, 062302 (2002), https://doi.org/10.1103/PhysRevA.66.062302 ; switched coherent storage loops for photons, demonstrated for qubits rather than the qutrit challenge here.
- *Programmable Photonic Quantum Circuits with Ultrafast Time-bin Encoding*, https://arxiv.org/abs/2404.17657 ; time-bin circuit component precedent (do not infer the efficiency figures above from it).

Replay: `python optical_witness.py` writes a complete JSON certificate. No hardware or source fabrication was performed. This proposal falsifies specific operational resource-limited models, not indistinguishability or conventional QED, and certainly not the ontological claim that all photons have a common underlying identity unless that claim separately supplies a concrete memory constraint.
