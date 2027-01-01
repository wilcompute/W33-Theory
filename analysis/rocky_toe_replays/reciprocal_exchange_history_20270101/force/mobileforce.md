# Coherent correction force with mobile matter: a tree-count recoil theorem

The preceding `recordforce` packet constructed a finite integer link Hamiltonian whose low spectrum converges, on a fixed graph in a strong-mixer scaling limit, to an exact Coulomb source energy plus a source-independent transverse oscillator. It classified residual compact twists by graph Jacobians (16 for the tetrahedron, 50,421 for the native Heawood graph). This continuation makes the charge position genuinely quantum and couples each hop reciprocally to the same integer records. The main new result is a precise relationship between spanning-tree combinatorics, electrostatic correction work and the transverse energy left by a charge displacement. Supplied gauge-dressed hopping is established in Hamiltonian lattice QED (Kogut and Susskind, [1975](https://inspirehep.net/literature/1336)); the project-specific step is deriving its finite-record scaling, radiative recoil and force/mobility relations here.

## 1. One exact Gauss-preserving local hop

Use the notation of the preceding packet: signed incidence B, cycle basis C, A=C^T C, real longitudinal projector P_L=B^T(BB^T)^+B and P_T=I-P_L. Let a fixed positive source sit at vertex o and an equal negative source have quantum position v. Their integer charge is Q(δ_o−δ_v). Each position sector has finite integer links e∈[-R,R]^E satisfying Be=Q(δ_o−δ_v), with Hamiltonian

    H_field = U/(2S) ||e||² + KS Σ_p [I−(T_p+T_p†)/2].

For the oriented edge l=(v,w), the matter-field hop is

    |v,e> -> |w,e+Q u_l>,

where u_l is the unit oriented link vector. A transition is blocked if its endpoint leaves the finite electric cutoff; include the inverse with negative displacement. The integer Gauss constraint is exact, since B Q u_l = Q(δ_v−δ_w). Sum these directed contractions and their Hermitian conjugates with real coefficient −h. The complete finite Hamiltonian is time independent, local in the address graph, energy conserving, and reciprocal: the same hop moves a charge and shifts the link record. In particular, [e_l,T_hop]=Q T_hop and [n_v,T_hop]=−T_hop at its source; their Heisenberg equations enforce the charge-current/electric-response relation exactly. Plaquette terms supply the divergence-free part of the electric-current equation.

When Q scales with sqrt(S), this whole-charge transition shifts a growing number of microscopic unit records. It is spatially local but is **not** a proof of a fixed-arity elementary exchange or its physical duration. One may implement it by successive unit shifts if intermediate partial charge transfer states are admitted, a separate autonomous compilation problem.

## 2. From finite records to a reciprocal noncompact quantum Hamiltonian

On the fixed finite connected graph, write e=e_v+C n with e_v an integer tree flow and n an integer cycle coordinate. As previously proved,

    H_field,v = U/(2S) Q² (δ_o−δ_v)^T (BB^T)^+ (δ_o−δ_v) + H_perp(eta_v),
    eta_v=A^(-1) C^T e_v.

The integer hop changes n by m where C m = Q u_l + e_v − e_w. Fourier transform n to the cycle angle theta. Undoing each source twist locally multiplies by exp(i eta_v·theta); the exact hopping phase becomes

    exp[i theta·(m+eta_w−eta_v)]
       = exp[i Q theta·A^(-1)C^T u_l].

For Q/sqrt(S)->q and scaled angle y=sqrt(S) theta, define physical transverse angle a=C A^(-1)y, with conjugate momentum E_T in the Euclidean cycle subspace. The hopping factor then becomes exp(i q a_l). This is the ordinary gauge-fixed photon Peierls factor, derived from the exact integer reciprocal hop rather than independently attached. The effective Hamiltonian on matter positions times transverse oscillator is

    H = (U/2)||E_T||² + (K/2) a^T FF^T a
        + (Uq²/2) Σ_v R_(o,v) |v><v|
        − h Σ_l ( |w><v| exp(iq a_l) + h.c.),

where F is the edge/loop incidence and R_(o,v) is the effective resistance. The oscillator term and the position-diagonal electrostatic energy have the same origin as in the preceding static theorem. The supplied h is a new matter kinetic coefficient.

The fixed-graph low-spectrum convergence of the entire joint operator follows by the same single-well localization/min-max proof: assume the loop coordinates generate all integer cycles, so the angle potential has a unique nondegenerate torus minimum. The hopping matrices are bounded by h times the maximum graph degree uniformly in S, and converge in the scaled local angle chart to the displayed multiplication phases. Compactness and the harmonic form lower bound apply to every matter component, giving convergence of all fixed low eigenvalues and their spectral subspaces separated by a limiting gap. Finite hard link range suffices if R/sqrt(S)->infinity: in the low-energy subspace ||e||² has expectation O(S), so an interior cutoff discards O(S/R²) probability. A charge hop changes e by O(sqrt(S)); its cutoff gradient squared is O(S/R²), matching the plaquette cutoff form error. Since its coefficient h is bounded, min-max compression gives the same limit as the infinite integer rotor. This is fixed-graph, not a joint graph-volume/fixed finite-coupling construction; winding directions on nontrivial topology need separate treatment.

## 3. The exact recoil identity: uniform spanning trees govern the correction energy released to the field

Suppose a charge initially has a transverse oscillator vacuum and is suddenly moved across an edge by the reciprocal shift. In the harmonic limit this produces a coherent electric displacement q P_T u_l, with no displacement of a. Its overlap with the target transverse vacuum is derived below. The expectation of its field energy **above the target-position vacuum and its source Coulomb energy** is exactly

    ΔE_perp = (Uq²/2)||P_T u_l||²
            = (g/2)[1−R_eff(v,w)],    g=Uq².

The second equality follows from u_l^T P_L u_l=R_eff(v,w) on an unweighted graph. The bridge to the prior tetrahedral spanning-tree calculation is the standard transfer-current identity

    R_eff(v,w)=Pr(l belongs to uniform spanning tree)

for unit conductance. Thus

    ΔE_perp = (g/2) Pr(l absent from a uniform spanning tree).

It is not just a numerical spectrum similarity. It measures what fraction of the local electric-shift norm cannot be explained by the minimum longitudinal restoration for the changed syndrome. 

**Exact finite-compactness strengthening.** Suppose Q annihilates the graph Jacobian (for example the graph-wide charge multiples 4 on K4, 24 on the cube, and 21 on the Heawood graph). The preceding twist theorem ensures that every optimal longitudinal flow E_v=B^T L^+ Q(δ_o−δ_v) is an integer edge vector. In the infinite integer rotor each source vacuum is therefore a translated copy of one neutral transverse ground state φ_0, because E_v is orthogonal to every cycle. Choose φ_0 reflection-even under e_T->−e_T (the Hamiltonian commutes with this reflection; a unique ground state is automatically symmetric, or use a reflection-invariant ground density matrix). Then its mean transverse electric field vanishes exactly. The source-changing shift, after subtracting the new integer longitudinal flow, acts as translation by Q P_T u_l, itself an integer cycle. This translation commutes with every loop shift and changes only the quadratic electric energy. The cross term has zero mean, hence the exact expectation excess is U Q²/(2S)||P_T u_l||² at *all* U,K,S, not just the noncompact harmonic limit. For topological graphs this statement includes any changed harmonic winding energy among transverse records; only actual loop oscillators can supply propagating radiation. The hard finite link cutoff spoils translation symmetry and can introduce errors, which vanish with increasing range under the stated scaling. This is an exact operational use of the discrete Jacobian exponent as a charge multiplier, not an observed quantization of physical charge. For a bridge P_T u_l=0, there is no transverse recoil. For each equivalent edge of an edge-transitive connected graph, the spanning-tree inclusion probability is (|V|−1)/|E|. This supplies exact recoil energies g/8 for the square, g/4 for the tetrahedron, 5g/24 for the cube, and 4g/21 for the Heawood graph. For the Heawood graph these are complementary-cycle energy statements provided all transverse electric directions are included; a locally supplied face oscillator need not represent the two harmonic windings. The transfer-current identity is established mathematics; its connection to physically reciprocal record recoil is the new result.

More generally, for an integer path flow j from v to w, the excess transverse energy is g/2*(||j||²−R_eff(v,w)). Every simple path of length ell produces g(ell−R_eff)/2 in the sudden protocol. Alternative paths may have the same Coulomb change but different excess field energy.

This is a sudden coherent displacement protocol. Its energy is supplied by the charge-moving operation (or redistributed from matter when it is part of closed joint evolution). It is not a demonstration of spontaneous on-shell radiation from a freely propagating charge, nor a Newtonian gravitational interaction.

## 4. Measurable quantum records: loss of vacuum overlap and path interference

Diagonalize FF^T on the cycle subspace, with nonzero eigenvalues λ_j and real unit eigenvectors f_j. Each independently displaced oscillator is a coherent state, with mean occupation

    N_j = (g/(2c)) |f_j(l)|² / sqrt(λ_j),    c=sqrt(UK).

The excitation distribution is a product of Poisson distributions, and ∑_j c sqrt(λ_j) N_j is exactly the recoil energy above. The probability of measuring zero transverse quanta immediately after the shift is exp(−N), where

    N = (g/(2c)) [(FF^T)^(-1/2)]_(l,l)

(the inverse is zero on the orthogonal complement of the cycle subspace). Its **amplitude** in the target oscillator vacuum is exp(−N/2). Thus the dynamical, vacuum-projected hopping strength is

    h_eff(l) = h exp{ −g/(4c) [(FF^T)^(-1/2)]_(l,l) }.

This links two independent physical probes: Coulomb correction determines g, while free photon propagation determines c. Given both and the geometry, the recoil occupation and hopping factor are fixed in this linear oscillator comparator; static Coulomb energy alone cannot determine the dynamical field overlap. Different (U,K,q) realizing the same g and c have exactly the same rescaled field/matter overlap, despite different normalization of the individual electric and magnetic variables.

A second direct probe is two coherent alternative paths j and j' with the same endpoints and equal source Coulomb cost. Their shifted field states have relative overlap exp[−g/(4c)(j−j')^T(FF^T)^(-1/2)(j−j')]. The difference is a closed cycle. One may distinguish routes by inspecting the field even though their final corrected syndrome is identical. No unconditional physical decoherence occurs if the field record is retained; tracing it out reduces matter interference by this overlap. This is an exact relation between error-recovery geometry and a measurable reciprocal quantum record.

## 5. Weak matter coupling and finite-size limitation

Project onto the source-position field ground vectors, span P. At finite S,R the matrix PHP has exact diagonal static source-sector ground energies and off-diagonal −h times the explicitly computed gauge-shift overlaps; this does not require the Gaussian approximation. If the static gap between this entire n-position band and all field excited states is Δ>0, the full hopping norm is ≤h d_max. For Δ>2h d_max the lowest n levels stay isolated. Feshbach's Schur complement bounds the energy error of the projected band, relative to PHP, by

    (h d_max)^2/(Δ−2h d_max).

The complement spectral bound follows from min-max and its resolvent norm; applying Schur complement and the monotonic eigenvalue ordering across the isolated band gives the bound on all n levels. All finite cases satisfying this sufficient condition are checked by executable full sparse diagonalization. Full coupled unitary evolution preserves the total energy and the exact mean Gauss equation simultaneously.

For larger volume the photon gap closes; this Feshbach argument cannot establish isolated-band matter propagation uniformly at fixed h. An independent infrared result of the Gaussian comparator is nevertheless useful: for the periodic L³ cubic lattice, the **nonzero-momentum radiative** component of the diagonal inverse square root is

    Z_l = (2/3) L^(-3) Σ_(k≠0) [4Σ_i sin²(k_i/2)]^(-1/2).

Using centered integer indices m and sin(pi |m_i|/L)≥2 |m_i|/L, group the sum by r=||m||_∞. The number of points in each shell is no larger than 24r²+2. For n=floor(L/2),

    Z_l ≤ (2/3)/(4L²) [12 n(n+1)+2 Σ_(r≤n)1/r]
        ≤ (2/3)(3/4+7/(4L)) ≤13/12.

Thus the nonzero-momentum radiative vacuum hopping amplitude is at least exp(−13g/(48c)), volume uniformly for L≥2. This prevents a one-link transverse overlap catastrophe in the specified quadratic comparator, but is not a uniform matter-band gap or a fixed finite-S compact photon pole. Harmonic winding records are explicitly excluded from this radiation bound: a local charge shift can change their harmonic electric value. An exact fixed-winding projection can then have zero overlap even when the nonzero-momentum radiative residue is nonzero. It is essential to retain or coherently transfer those separate winding records.

## 6. Executable checks

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python mobileforce.py > mobileforce.json. NumPy/SciPy. The code constructs all gauge-allowed source-position electric bases on square, ladder and cube, checks every plaquette and charge shift, computes each actual source-sector vacuum, measures the source-changing overlaps and recoil, and tests full coupled spectra and time evolution for square/ladder. Two competing square paths are compared directly in the same source sector. It independently computes the curl spectral data and periodic Fourier result; no Gaussian approximation is used in the small finite record Hamiltonians.

The actual replay includes 908,648 exact Gauss-compatible states, 1,275,192 forward source-changing link shifts, and 4,275,845 forward plaquette exchanges. Representative square results at g=c=1:

| S | Q | maximum recoil energy error | maximum vacuum overlap error | two-route field overlap |
|---:|---:|---:|---:|---:|
|1|1|.073927|.050733|.417999|
|4|2|2.71024e-6|.00214966|.587394|
|16|4|1.01e-14|.000485236|.602088|
|64|8|1.69e-14|.000118573|.605439|

Its harmonic two-route overlap is .606531. For the ladder at S=64, Q=8, max recoil error is 5.08e-14 and max hopping amplitude error .000166234; path overlap .607872 vs .608953. For the rank-five cube, S=2 Q=1, errors are 9.86e-5 recoil and .00346809 overlap. The fixed-g,c comparison ladder S=16 (U,K,Q)=(1,4,4) and (.25,16,8), both g=1,c=2, has the same predicted path overlap .780354, measured .778897 and .779918 respectively (the second finite cutoff has probability loss up to 3.18e-5, so its recoil is not exactly source-invariant). This is a normalization consistency check, not a claim of universal finite-cutoff spectra.

Eighteen independent full-unitary evolutions on square and ladder preserve Gauss expectation to 4.45e-16 and energy to 3.06e-13; the largest full-versus-projected band error in the tested sufficient-bound regime is .00917166. In the S=16 ladder at h=.1, the maximum actual isolated low-band energy error .00153190 is below the rigorous conservative bound .222344, and maximum excited-field weight is .000914802. By L=128 the quadratic periodic radiative exponent coefficient Z_l=.3035443271 gives zero-quanta probability .859184012 and vacuum amplitude .926921794 for g=c=1.

No fixed-coupling compact Coulomb phase, interacting relativistic continuum matter, derived h, observed coupling constant, universal gravitational force or TOE is claimed. The mechanism provides a controlled dynamical bridge from exact Gauss/syndrome correction geometry to a quantum matter/field coupling, with an additional radiative recoil law governed by the graph's spanning trees.

Cross-platform spectral replay note: the initial coupled Lanczos start used a fully symmetric vector. On a Windows replay this missed a low state in one non-isolated band, changing the reported strong-hop projection discrepancy (no Feshbach certificate applied there). The final implementation uses a reproducible generic start for the coupled eigensolver, sorts eigenpairs, and explicitly checks each eigenpair residual. The maximum residual on the corrected server replay is 3.89e-11; energy conservation remains below 3.1e-13. The wrapper compares all physical recoil/overlap observables and isolated-band energy errors, checks energy/Gauss and eigenpair residuals, and does not equate basis-dependent leakage values inside a degenerate eigenspace. No theory or physical claims depend on the unstable non-isolated discrepancy.
