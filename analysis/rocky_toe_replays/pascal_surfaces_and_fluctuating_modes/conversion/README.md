# A local geometry flip coherently converts a face-flux pair

The [static anharmonic split](https://github.com/wilcompute/W33-Theory/blob/92f881b576c36fc094d6768162f0ae2d45d9e08b/analysis/rocky_toe_replays/flagged_transport_and_local_modes/anharmonic/README.md) compares an untwisted eighteen-dart face with three hexagons carrying twists 0,+1,−1. These are not merely separately prepared isospectral sectors. A single orientation-bit reversal connects them at **fixed microscopic link angles**, with a nonzero matrix element of the bare bit-flip Hamiltonian.

## Exact selection rule and complete single-link census

Use the directed Heawood darts and let P(r) turn each incoming dart before or after its reverse according to the orientation bit at its head. The permutation cycles are oriented faces. Face flux is the oriented sum of the link labels a∈F₃²¹ along a face. Every single-vertex reversal from a flat rotation mask merges three disjoint 6-cycles into an 18-cycle and leaves the other four cycles unchanged. The new oriented cycle uses the same eighteen darts, so its flux is exactly the sum of the three old fluxes, with no sign convention chosen per configuration. In general a fixed-link flip can finish face-flat if and only if every untouched face was already flat and the three merged fluxes sum to zero. For the cheapest two opposite fluxes this requires that both lie among the merged faces.

The replay exhausts all 16 flat masks, their 224 one-bit up-flips and all 4,704 positive single-link impulses. Exactly 672 convert (three per up-flip, precisely the flipped vertex's incident edges); negative impulses give the conjugate cases. A concrete witness is mask 0→1 flipping vertex 0 with a_(0,7)=1 and all other links zero. The microscopic link vector never changes. The gauge-invariant number of faces carrying nonzero flux changes from two to zero; the new face boundary sees their sum. This is coherent conversion of a *face-defined excitation*, not motion or destruction of a conserved microscopic flux, and not a logical SUM gate.

## Leading real-time conversion and nonlinear detuning

Let one orientation bit be dynamical and fix the other 13 to the witness values. The block Hamiltonian has one oscillator Hamiltonian per orientation, coupled by −t X₀⊗I. The harmonic precision matrices are P=sqrt(K_flat), Q=sqrt(K_handle), with K=I−epsilon(U+U†) on 42 complex coordinates. The two spectra match exactly because the three twisted hexagons together are the root-of-unity spectrum of the untwisted 18-cycle before applying K and its square root. Their normalized ground-state overlap is
[
S=2^{42}\frac{\sqrt{\det P\det Q}}{\det(P+Q)} > 0.
]
This follows by a real 84-dimensional Gaussian integral, using det(realification P)=(det P)^2. At epsilon=.45 the replay gives S=.8269403088629824. Equal eigenvalues alone do not imply S=1; the real-space Gaussian wavefunctions differ.

Set ℏ=1. If delta is the flat-sector ground energy minus the handle-sector ground energy (including any scalar bit bias), the ground-doublet projected probability of being in the face-flat handle at time u is
[
P_{F\to G}(u)
=\frac{4t^2 S^2}{\delta^2+4t^2 S^2}
\sin^2\!\left(\tfrac u2\sqrt{\delta^2+4t^2 S^2}\right).
]
The projected expectation of the nonzero-face count is exactly 2(1−P). For the harmonic full oscillator Hamiltonian, each isolated ground state has excitation gap at least omega=sqrt(1−2 epsilon), and the hopping has norm |t|. At resonance and |t|<omega/2 the low doublet's Feshbach self-energy has norm ≤t²/(omega−2|t|), by bounding the excited-block resolvent. The low-subspace projectors differ by O(|t|/omega) for |t|≪omega. The projected resonant law is therefore the leading weak-hopping limit on times O(1/|t|), rather than an exact law at finite t. On resonance the first leading full-transfer time is π/(2|t|S).

For an onsite quartic interaction lambda sum |z_j|⁴, the flat-minus-handle energy detuning at small positive lambda is lambda·32[x−y]²+O(lambda²), where x and y are the variance of an untwisted and twisted hexagon. The coefficient is .0322587236180875 at epsilon=.45. The static Temple estimate supplies the local O(lambda²) bound. In an exact ground-state projection at nonzero lambda, replace S with the overlap of the two anharmonic vacua, which is strictly positive by positivity of the confining real oscillator ground wavefunctions. A supplied scalar orientation bias cancels the exact detuning without changing these vacua. Without a bias, at sufficiently weak hopping relative to a nonzero detuning the projected transfer is suppressed. The resonance requires |delta|≲2|t|S. One could test the static epsilon^12 onset by observing the shift of the bias that maximizes coherent conversion, rather than trying to resolve a tiny difference of total zero-point energies.

**Scope.** The other orientation bits are held fixed; the optional retuning bias and Hamiltonian are supplied, not derived. No claim of autonomous all-bit evolution, independent mobile gauge bosons, continuum dynamics, or fault-tolerant logical transfer follows. The replay computes the harmonic spectra, Gaussian overlaps and quartic slopes, not converged anharmonic real-time wavefunctions.

Replay: `OPENBLAS_NUM_THREADS=1 python verify.py` (NumPy).
