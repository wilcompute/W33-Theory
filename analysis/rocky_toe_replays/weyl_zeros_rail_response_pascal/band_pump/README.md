# Half-filled Wilson disks: reciprocal flux, preparation controls, and a work-identity obstruction

The earlier `weyl_alignment_unpinned_relays_and_temporal_guards/chiral` packet used a **single fermion** on an open 2D Wilson square disk. This packet fills the lower band in the free comparator and solves the genuinely coupled many-fermion problem in the same 2D disk family. "Filled" in the reciprocal problem means the exact half-filled interacting ground state at zero probe, not independent occupation of dressed one-particle orbitals.

## Physical Hilbert space

Two fermion orbitals per vertex; Wilson onsite mass \(mZ\); forward hop \((Z+iX)/2\) or \((Z+iY)/2\) in the two directions. Occupancy is fixed to \(V\) particles for \(V\) vertices. The positive charge background is one unit at every vertex. Each hop carries an oriented `Z3` link phase, with the CAR sign from all occupied orbitals between the source and destination. The gauge energy is `J * number_of_nonzero_plaquette_fluxes + g * sum(E_link^2)`, where `E_link^2=(2I-T-T†)/3` in angle variables. The coupling used here is \(J=2,g=.6\); \(g=0\) is a no-electric-dynamics control.

Choose a spanning tree (bottom horizontal links and all vertical links), leaving one flux trit per elementary square. Each electric shift retains its matter phase when the resulting angle representative is restored to this tree gauge: the exponent counts the occupancy minus the background on the child component of the shifted tree edge. The physical dimension, accounting for half filling, is `choose(2V,V)*3^P`, where \(P\) is the number of plaquettes. Dimensions are 210 on \(2\times2\) and 8316 on \(2\times3\). On the smaller grid, independently reconstruct all link-angle and occupation states (5670 dimensions). Explicit gauge-orbit averaging gives an isometry; the full-to-reduced Hamiltonian intertwining residual at probe angle .17 is \(6.84\times10^{-17}\).

## Controls and observables

- Prepare (i) the free Slater determinant (complete negative-energy band for the finite free disk); (ii) the reciprocal Hamiltonian's half-filled ground state; (iii) the free Slater determinant in the single flat-flux representative, then quench on reciprocal dynamics. Confirm free Slater expectation against the sum of occupied one-particle eigenvalues. Do not compare an excited free edge eigenstate to a dressed many-body ground state.
- Ramp the phase on the bottom horizontal rim bond from zero to \(2\pi\); repeat at zero ramp and half timestep. This injects flux into the adjacent *physical plaquette*: it is not a noncontractible boundary twist. The bottom-row number change is independently integrated from \(i[H,N_{\rm row}]\), including every crossing bond. The horizontal probe bond itself does not cross this cut.
- On the momentum torus the lower free band has \(|C|=1\) for \(m=1\), \(C=0\) for \(m=3\). The calculation uses the discrete plaquette phase of occupied Bloch eigenspaces. The finite open disk and interacting gauge dynamics do not themselves carry that free Bloch-band integer.
- Measure the connected spectral response to the first plaquette's oriented sine of flux, separately from the even total number of magnetic defects. Exact full diagonalization for \(2\times2\); 64-step fully reorthogonalized Lanczos with zeroth- and first-moment checks for \(2\times3\). The latter reports finite Ritz values, not proven lines.

### Why the driven-bond integral is not a Hall measurement

Set a constant angular velocity over a full cycle and \(J_\phi=\partial_\phi H\) (current conjugate to the prescribed angle; sign fixed by the hopping convention). Unitary evolution yields
\[
\frac{d}{dt}\langle H\rangle=\dot\phi\,\langle J_\phi\rangle,
\qquad
\int_0^T\langle J_\phi\rangle\,dt=\frac{T}{2\pi}\big(\langle H(T)\rangle-\langle H(0)\rangle\big).
\]
This is exact for continuous linear ramps, with no assumptions about the state, filling, interaction, or efficiency of gauge dressing. Since \(H(T)=H(0)\), the right hand side is proportional to cyclic-drive absorbed work. It is nonnegative for a ground-state start under this convention. Therefore the driven-bond signal alone is not independent evidence for transverse or quantized transport. The finite timestepped experiments check this identity to their quadrature accuracy.

For a unique, everywhere-gapped finite-system ground state, sufficiently slow evolution of this closed Hamiltonian cycle returns that state up to phase. The expectation difference of **any fixed number region**, and hence its integrated net cut current, tends to zero. This does not forbid currents around closed cycles, nor a Hall pump on a cylinder with spectral flow; it rules out reading a nonzero adiabatic net bottom-row transfer from a unique gapped closed loop in the present small disk. To control off-grid crossings, each phase derivative is a flux-diagonal second quantization of a one-body bond matrix with single nonzero eigenvalue pair \(\pm1\) (the orbital hop has rank one and singular value one). The many-body derivative norm stays at most one. Thus the finite-volume ground gap is 2-Lipschitz and its infimum is bounded below by the minimum evaluated gap minus \(2\pi/16\) on the 17-point grid. This interpolation bound is exact assuming exact grid eigenvalues; numerical eigensolves here are not formally interval-enclosed.

References: [Laughlin's flux-threading argument](https://doi.org/10.1103/PhysRevB.23.5632) and [Hastings–Michalakis interacting torus quantization](https://arxiv.org/abs/1306.1258) motivate a separate two-twist transverse response rather than interpreting absorbed work as transported charge. The current disk is distinct from the reciprocal one-particle magnetic configuration-space holonomy on master at `b8e662e`: that commit calculates a static vacuum-energy ordering, not a filled-band drive.

## Finite-size observations

At (T=6), the bare, dressed, and flat-quench bottom-row charge changes are +.035354, +.000141, -.018505 on the 2×2 disk; -.041541, -.026633, -.029945 on 2×3. The dressed comparison holds stationary with no drive. At (T=12) the dressed changes are -.024750 and +.081899, respectively. These changes are sensitive to preparation, ramp time and size, not approximately an integer. At (T=6) the trivial (m=3) dressed control has transfer .002406 and ground-state return probability .999179; this alone does not establish any topological invariant. The (g=0) calculation reproduces the free evolution with exact flat link support.

At the longest tested period T=48, the dressed return probabilities are .998611 on 2×2 and .999031 on 2×3; bottom-row charge changes are +.001261 and +.004532. The respective gap interpolation lower estimates are .510370 and .219498. The free 2×3 run is still appreciably nonadiabatic at that same time (return .913451, charge change -.101455), so matched physical time is not automatically matched adiabaticity. Maximum continuity residual across the replay is 7.01e-5; maximum work-identity residual is 9.10e-4.

At zero probe, the dressed local oriented magnetic variance is .152631 on 2×2 and .124960 on 2×3; lowest numerically bright energies are 1.683438 (full diagonalization) and .699766 (Ritz), respectively. There is no resolved local oriented spectral weight below .5 for these examples; small finite rectangles do not determine the infrared continuum.

## Replay

```sh
OPENBLAS_NUM_THREADS=1 python replay.py > replayed.json
```

Requires NumPy and SciPy. Use tolerance when comparing numeric fields. No claim of thermodynamic quantization, confinement or deconfinement, anomaly inflow, 3+1D chirality, or a photon pole.
