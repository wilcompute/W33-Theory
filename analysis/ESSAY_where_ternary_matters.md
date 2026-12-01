# Where ternary structure genuinely matters, in physics and computing

*An essay distilled from the Claude track's Passes 12741–12763. Each claim points to a script and test in the repository. Written for technically literate readers outside any one field.*

The number 3 has a reputation: e ≈ 2.718 is the "most economical" radix, and 3 is the nearest integer. Most of that reputation is folklore. After many rounds of testing, here is what survived.

## Where ternary does *not* win
- **Classical logic and arithmetic.** A balanced-ternary adder takes about 3.3 times as many gates as binary for the same range. Its carry advantage disappears once binary uses carry-free signed digits.
- **Classical links and memory.** Three levels beat two and four only inside a narrow signal-to-noise window: 2.7 dB uncoded, 3.5–7.5 dB coded.
  - Ternary model weights (BitNet) win ×2.5 in energy, but only because 1.6-bit storage moves fewer bits. The multiplier-free arithmetic is 0.4% of the energy.
- **Quantum hardware today.** Two-qutrit gates are 6–23 times worse per encoded bit than qubit gates; the error rate grows roughly as d^5.4. Qutrits would win only below about 0.5% two-qutrit error.
- **Black holes.** The famous "ln 3" in Schwarzschild black-hole ringing is real (we reproduced it to 0.28%). But it becomes ln 5 with a little charge and mΩ_H with rotation, and loop-quantum-gravity state counting is bit-like. Black holes are not made of trits.

## Where ternary *does* matter
1. **Holography's smallest building block is ternary.** A 4-leg "perfect tensor", the minimal tile of a holographic code, exists for qutrits and provably not for qubits.
   - Qutrit codes reproduce exactly the Ryu–Takayanagi formula and its quantum corrections, the entanglement first law, a discrete black-hole entropy (horizon bonds × log 3), Page curves and island-like decoding.
   - Their measured central charge, 6.60 ± 0.18 per log χ, matches the analytic HaPPY value of 6.83.
2. **Holographic radix economy.** The same code built from qubits, qutrits or ququints gives the same central charge in its own units, so the information content scales as ln d. Charge each leg its dimension d, and information per unit cost is ln d / d, which peaks at e. **The radix-economy argument reappears inside holography, with d = 3 optimal.**
3. **Perfect codes.** The ternary Golay code is one of only two non-trivial perfect classical codes. As a quantum memory, [[11,1,5]]₃, it tolerates more noise than the binary Golay code [[23,1,7]] with fewer physical levels. The advantage is ×1.3 with perfect syndrome measurement and ×2.9 with noisy measurement, because it needs fewer syndrome digits. It also admits the full transversal single-qutrit Clifford group.
4. **The Standard Model itself.** Remove the right-handed neutrino from one generation of quarks and leptons and what is left is a triorthogonal qutrit code [[15,1,3]]₃ (Prakash–Ramya 2026), because anomaly cancellation *is* triorthogonality.
   - We rebuilt it from the SO(10) charges: Z-distance 3, 50 logical error patterns of weight 3 on 25 supports, output error exactly 6.25ε³ and threshold 0.230.
   - As a magic-state distiller it beats the famous qubit 15-to-1 protocol (35ε³) by 1.6–20× in raw resources per bit.
   - Seven of its 25 minimal logical errors read as gauge-invariant, B- and L-conserving four-fermion operators.
5. **Oscillator memories.** At 10 dB of squeezing, which is today's frontier, the largest single-mode qudit memory with 1% logical error is exactly d = 3.
6. **Molecules and wires.** Forbid repeated bases in DNA and the capacity is exactly log₂3: one trit per base, which is why Goldman et al. used a ternary code.
   - On a wire, forbid the *jumps* instead: a "no-jump" three-level code halves the switching energy per bit relative to GDDR7-style PAM3.
   - It also widens the eye on channels with intersymbol interference, by ×1.5 to ×4, and opens a closed eye at strong ISI.
   - A 4-bit encoder synthesises to 26 gates.

## The pattern
Ternary wins where the *structure* is ternary, not where the *arithmetic* is:
- perfect tensors and perfect codes;
- the cubic (three-body) condition behind anomaly cancellation;
- one-step constraints on symbol sequences.

As a universal radix it loses. As a symmetry it keeps turning up.
