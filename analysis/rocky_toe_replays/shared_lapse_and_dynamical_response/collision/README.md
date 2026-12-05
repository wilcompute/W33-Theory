# Recoil and inelastic energy transfer in an exactly Gauss-preserving collision

This is a solvable scattering control, not a fundamental update, photon-emission model or continuum limit. It improves the preceding prescribed equal-speed reflection benchmark by making both particles mobile, measuring their momenta separately, and adding a reversible energy-storing channel. Translation invariance and a time-independent Hamiltonian give exact total crystal-momentum (modulo 2π) and energy conservation. By contrast, energy conservation does not follow from Gauss preservation or a free-speed match alone.

## Hamiltonian and Gauss law

Take distinguishable charges A (+1) and B (−1) on an infinite Z3 gauge line with vanishing electric flux at either infinity. B carries a neutral two-level register s with excited-state energy Δ. Use nearest-neighbor charged hoppings with the usual Wilson factors and amplitudes t_A,t_B. On contact x_A=x_B, apply a real symmetric two-by-two internal Hamiltonian V. Explicitly, in the physical-sector basis each state |a,b,s> carries the unique string E_{j,j+1}=Σ_{i≤j}(δ_{ia}−δ_{ib}) mod 3. A hop of either charge changes the electric label on just the crossed link and maps physical states to physical states. The contact mixing changes no charge. Thus Gauss's law is exactly preserved, not imposed by energetic suppression; the replay checks all 224 nontrivial endpoint-hop cases on an 8-site open line. For Hamiltonian gauge-link background see [Kogut and Susskind, 1975](https://doi.org/10.1103/PhysRevD.11.395).

The gauge electric energy is **zero** in this scattering control, so that there are asymptotically free charges. The changing Wilson string is a constraint witness, not an independent energy channel. A positive elementary electric-flux penalty would produce energy proportional to separation on this line and invalidate this asymptotic scattering protocol; extending to plaquette radiation or neutral meson scattering is a genuinely different experiment. Continuous Hamiltonian evolution is quasi-local, not a strictly support-bounded finite-time tick.

## Exact on-shell multichannel solution

Use wavefunction exp(iP x_B) times the relative wave in r=x_A−x_B, and write t_A+t_B exp(iP)=J exp(iφ). Remove the phase by multiplying the untwisted relative wave by exp(iφ r). In channel s the energy is −2J cos(q_s)+sΔ, the open positive-speed root has v_s=2J sin(q_s), and the individual outgoing momenta are k_A=φ±q_s and k_B=P−k_A. Signs label transmission and reflection. Individual channel energies E_A=−2t_A cos k_A and E_B=−2t_B cos k_B+sΔ sum to the incident E on every branch. Standard lattice relative-coordinate context: [Valiente and Petrosyan](https://doi.org/10.1088/0953-4075/41/16/161002).

For incidence in s=0, continuity at the contact is t=e_0+r (here r is the reflected amplitude vector, distinct from relative position). Matching the difference equation at contact gives (i diag(v)−V)t=i diag(v)e_0; the reflected and transmitted probabilities in channel s are |r_s|²v_s/v_0 and |t_s|²v_s/v_0. Hermiticity of V implies conservation of flux by taking the imaginary part after contracting with t†. The replay tests parameters t_A=1, t_B=.43, Δ=.55 and V=[[.35,.70],[.70,−.2]]; both channels are open over the effectively populated incident wavevector range.

At central P=q_0=1:
* elastic reflection: probability .037388, Δk_A=−2, ΔE_A=−.948250;
* excited reflection: probability .100878, Δk_A=−1.716029, ΔE_A=−1.254855;
* elastic transmission: probability .760855, neither particle exchanges energy or momentum;
* excited transmission: probability .100878, Δk_A=−.283971, ΔE_A=−.515167.

In both excited branches B stores +.55 internally, with remaining energy assigned to kinetic recoil. Each branch obeys total E=−1.38787666 and total P=1. Individual energies and momenta are asymptotic dressed hopping observables, not undressed local charged operators.

## Localized packet replay

A wavepacket with initial relative separation −62, rms relative width 13 and central relative wavevector 1, together with a center-of-mass momentum envelope of rms .2 near P=1, evolves to t=54 in each Bloch fiber. The calculation uses open relative windows [−230,230] and 61 sampled P values, not a full finite-volume many-body simulation. The packet can be constructed coherently over P; the branch observables used here are translation-invariant and are computed fiberwise. Separating outgoing regions by |r|>10 leaves .001500 unresolved weight. Packet probabilities [.038478,.102124] reflected and [.755775,.102124] transmitted differ from independently integrating plane-wave on-shell probabilities by at most .000861. Energy drift is below 1.7e−13. Branch Fourier transforms estimate the corresponding recoil distributions; measured conditional means are in results.json. Numerical errors are not interval-certified. Run OPENBLAS_NUM_THREADS=1 python replay.py.
