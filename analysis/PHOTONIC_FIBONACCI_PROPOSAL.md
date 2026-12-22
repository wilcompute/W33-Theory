# Proposal: one-photon demonstrations of Fibonacci braiding, the Jones polynomial at the fifth root of unity, and a qutrit modular group

Draft, 22 December 2026. Audience: groups working with single photons in polarisation × orbital-angular-momentum (OAM) or path encodings. Numbers come from `analysis/toe_pass13077.py`–`toe_pass13079.py` (data `data/toe_pass1307[7-9]*.json`).

## What is demonstrated, and what is not

- **Demonstrated:**
  - the unitary representation of the braid group carried by Fibonacci anyons (the Temperley–Lieb path representation at level 3, δ = golden ratio);
  - its use to evaluate the Kauffman bracket (equivalently the Jones polynomial) of four-strand knots at A = e^{2πi/5};
  - in a second experiment, the modular data of the SU(3)₁ / ℤ₃ torus code on an OAM qutrit.
- **Not demonstrated:**
  - topological protection, since there is no anyonic medium;
  - a computational advantage, since one photon in d modes is linear optics and classically simulable;
  - scalability beyond a few strands.

The interest is a clean, small, fully specified test of quantum-group representations with present hardware, and a calibration target for multi-photon versions.

## Experiment 1: four-strand Fibonacci register in one photon

**Encoding.** The fusion space of four strands has dimension 5 (paths 0→½→{0,1}→… truncated at spin 3/2). Map it into polarisation ⊗ OAM{−1, 0, +1} (6 modes, one spare):

| path (j₁ j₂ j₃ j₄) | mode |
|---|---|
| ½ 1 3/2 1 | H, ℓ = −1 |
| ½ 1 ½ 1 | H, ℓ = 0 |
| ½ 1 ½ 0 | H, ℓ = +1 |
| ½ 0 ½ 1 | V, ℓ = −1 |
| ½ 0 ½ 0 | V, ℓ = 0 |

The exact assignment is free, but the layout below assumes adjacent modes in this order after an OAM-to-path sorter.

**Gates.** σ₁, σ₂, σ₃ are 5 × 5 unitaries, decomposed exactly into adjacent-mode Mach–Zehnder cells:

| generator | cells | non-trivial splitting angles |
|---|---|---|
| σ₁ | phases only (diagonal) | none |
| σ₂ | 7 | 90°, 51.8°, 51.8°, 90° |
| σ₃ | 5 | 51.8° |

The angle 51.8° is arccos(1/φ): the golden ratio appears directly as a beam-splitter angle. A braid word is a cascade of these blocks, which can be programmed on a universal linear-optical processor (Reck/Clements mesh, 6 modes).

**Readout.** The bracket is the weighted trace Σ_j [2j+1]_q ⟨p|B|p⟩ / δ over basis paths p, with weights [1] = 1, [3] = φ, … Each diagonal element is measured with a Hadamard test: split the photon into a reference arm and a braid arm and record the two quadratures of the interference. Five inputs × two quadratures = ten settings per knot.

**Targets (exact values).**

| knot (braid word) | ⟨K⟩ at A = e^{2πi/5} |
|---|---|
| trefoil σ₁³ (3 strands) | −1.618 − 1.902i |
| figure-eight (σ₁σ₂⁻¹)² | −1.236 |
| (σ₁σ₂σ₃)²σ₁ | 0.118 + 0.363i |
| σ₁³σ₂⁻¹σ₃σ₂⁻¹σ₃ | 1.236 + 1.453i |

These agree with the untruncated Temperley–Lieb calculation. Controls at generic A reproduce −A³ (kink), δ² (three circles) and A⁻⁷ − A⁻³ − A⁵ (trefoil).

**Error budget** (random phase and splitting errors per cell, knot (σ₁σ₂σ₃)²σ₁, 300 trials):

| per-cell error (rad) | 0.001 | 0.005 | 0.01 | 0.03 |
|---|---|---|---|---|
| relative bracket error | 1.0% | 5.1% | 10.4% | 29.9% |

Typical integrated meshes reach about 10 mrad, which gives about 10%. A percent-level result needs per-cell calibration to about 1 mrad. Photon statistics are not limiting: about 10⁴ detected photons per setting give a shot-noise error below 1%.

## Experiment 2: modular group of the ℤ₃ torus code on an OAM qutrit

**Encoding.** A qutrit in OAM ℓ ∈ {−1, 0, +1}.

**Gates.**
- S = the three-point discrete Fourier transform (a three-port multiport, or a "tritter").
- T = diag(1, e^{2πi/3}, e^{2πi/3}) × e^{−2πi/12}, set by phase plates; these are the topological spins of SU(3)₁.
- X = cyclic OAM shift.
- Z = diag(1, ω, ω²).

**Checks.**
- S and T generate a group of 24 elements up to phase (the SL(2, ℤ₃) image).
- With X and Z the group has 216 elements: the full qutrit Clifford group modulo phases.
- The family rotation R = S T⁻² has order 3. Test R³ = 1 and R ≠ 1 by process tomography, with nine input states and nine projections.

This tests the identity "120° family rotation = modular transformation S T^∓2" (Pass 13071) as a statement about a physical qutrit.

## Scaling note

In the path ("golden-chain") encoding each label is one qubit, and each braid generator is a three-qubit gate controlled by its two neighbours. Across n photonic qubits with entangling gates the fusion space grows as Fibonacci numbers, while the qubit count grows linearly. Approximate T-gate cost per generator (Toffolis plus synthesized rotations): about 160 at ε = 10⁻³ and about 510 at ε = 10⁻¹⁰.

The golden-chain ground state has stabiliser Rényi entropy M₂ of 0.11–0.16 per qubit for 6–12 strands. That is clearly non-stabiliser, yet below the Haar value (about 0.8). Topological protection would require preparing a Fibonacci string-net phase, whose stabilisers are not Pauli operators; this is outside the present proposal.

## Relation to the theory programme (context only)

In the W(3,3) programme the hidden F4 gauge group at level 1, together with G2₁, gives the Fibonacci theory inside E8₁, and the SU(3)₁ modular data describe the three-family qutrit. These experiments test the mathematics, not the physical claims of that programme.

## Addendum (Pass 13081): seven strands on two photons

- Two photons, each in polarisation x OAM{-1, 0, +1}, host the seven-strand register (dimension 21) with a prefix/suffix split (Pass 13080). Eight strands need one photon with eight modes (four OAM values).
- For the middle cut, only two braid generators act across the photons. Each crossing gate is a postselected two-photon gate succeeding with probability about 1/9.
- Expected rates, assuming a pair source of 1e6 pairs/s, detection efficiency 0.5 per photon, and 1e4 events per setting:

| crossing gates in the word | detected rate (/s) | time per setting |
|---|---|---|
| 0 | 2.5e5 | 0.04 s |
| 1 | 2.8e4 | 0.36 s |
| 2 | 3.1e3 | 3.2 s |
| 4 | 38 | 4.4 min |

- Words with up to about four crossing gates are practical. Seven-strand knots whose braid words keep crossings between the halves rare are the natural first targets.

## Addendum (Passes 13086-13088): one-photon tests of emergent supersymmetry and the Potts modular group

**Experiment 3: emergent supersymmetry in a 6-site golden-chain ring (36 modes).**

- The ring of six SU(2)_3 labels with H = -sum e_i is the tricritical Ising model at finite size.
- Prepare the eigenstates for the levels eps and eps' with a 36-mode mesh and measure their energies (each e_i in its eigenbasis).
- Targets at L = 6: scaling dimensions x(eps) = 0.203 and x(eps') = 1.102, ratio **5.42**. The supersymmetric limit is 6 (eps' = G_{-1/2} eps). Larger rings give 5.65, 5.77, 5.83, 5.87 at L = 8, 10, 12, 14.
- From the 13085 budget, mesh errors <~3 mrad per cell keep energies at the 1e-3 level, adequate for the ratio at about 1%.

**Experiment 4: the Potts modular group on one photon (6 modes).**

- S = S_Fib (polarisation, 2 x 2) tensor DFT3 (OAM, 3 x 3); T = diag(1, e^{4 pi i/5}) tensor diag(1, e^{4 pi i/3}, e^{4 pi i/3}).
- The group generated has projective order 1440, and T has order 15.
- Checks:
  - (ST)^3 proportional to S^2 on the full 6 modes;
  - the Fibonacci factor's R^5 structure;
  - the family rotation R = S T^-2 of order 3 on the OAM factor.
- This merges Experiments 1 and 2 into one device. It tests the identity Potts = Fib x Z3 (the family modular data), which the theory programme places inside its hidden sector.
