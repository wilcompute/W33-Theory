# Native affine charged defects: positive parent, pair creation, Gauss transport and recovery limits

## Motivation and context

The Jan01l packet attached a protected affine information payload to supplied mobile charged carriers. This follow-up removes the separate carrier: an actual particle-number defect of the original affine fermion memory is the charge. Both signs arise from the same local creation/annihilation algebra. A simple normal-ordered affine parent energetically selects the neutral, hole and interstitial sectors, and ordinary physical hopping generates their motion and pair creation in the projected low-energy space. The remaining distinction is important: bare hopping transports the charged syndrome, not automatically the stationary protected logical direction.

The affine signed-line memory and stationary one-loss syndrome lift were developed in the repository's Jan01d and later matter packets. This work builds on Jan01l's genuine compact-Gauss link model but does not supply its independent mobile species. Constrained projected fermions are established in Hubbard-operator theory, e.g. [functional integrals for Hubbard operators and projection methods](https://arxiv.org/abs/cond-mat/9412092). For controlled strong-coupling reductions see [Bravyi, DiVincenzo and Loss, arXiv:1105.0675](https://arxiv.org/abs/1105.0675). The specific affine parent spectrum, charge-syndrome isometries, and numerical Gauss-resolved propagation below are new calculations in this architecture, not a claim to discover the established lattice-gauge or projection techniques.

## 1. Both unit charges are native affine-code error sectors

Use the full q+1 direction memory of AG(2,q) on q² microscopic fermion modes, each logical state a signed uniform line superposition with q actual particles. Let C be its isometry and define nu=1/q. A local compensating background charge −q means the neutral occupation is q. Microscopic fermions here have charge +1; a vacancy relative to this background has charge −1.

As in the prior affine loss result,

    C† c_i† c_j C = nu delta_ij I,
    C† c_i c_j† C = (1−nu) delta_ij I.

The second identity follows immediately by CAR and also establishes a gain-error syndrome. Define normalized charged isometries

    E_i = c_i C / sqrt(nu),       N=q−1, physical charge −1,
    A_i = c_i† C / sqrt(1−nu),    N=q+1, physical charge +1.

Each charge sector has q² mutually orthogonal error-mode tags i and dimension q²(q+1), retaining all original logical directions. Sectors of different particle number are orthogonal. Thus the neutral memory obeys exact KL for the combined set {I, c_i, c_i†}. Gain and loss are not independent phenomenological particles, but two complementary defects of the same actual fermionic code.

For q=3 the hole sector is particularly strong: q²(q+1)=36 equals the entire two-particle sector binom(9,2)=36. The local interstitial sector likewise has dimension36 but sits inside the 126-dimensional four-particle sector. We reconstruct full signed CAR matrices for both, and verify their exact integer orthogonality numerators and normalized transition amplitudes.

## 2. A positive native parent selects three charge sectors

Let H3=I−CC† in the three-particle sector, and interpret its matrix as a normal-ordered three-body fermionic operator on the full nine-mode Fock space. Its action on higher occupation N is the usual lift over all triples (equivalently sum over removed spectators); for N<3 it vanishes. On N=3 the neutral code is its zero eigenspace with gap1. On N=2 the complete hole sector has zero energy.

At N=4 the lift has a simple exact identity

    H3^(4) = 4 I_4 − Σ_i c_i† C C† c_i
            = 4 I_4 − (2/3) P_+,

where P_+ projects onto the full positive native interstitial syndrome. Thus the same three-body affine parent selects the 36-dimensional interstitial band at energy10/3, separated by gap2/3 from the remaining 90 four-particle states. This is a native spectral selection mechanism, not a supplied extra mobile charge register.

We enumerate the entire local Fock space and verify the full spectrum of 3H3 by integer minimal-polynomial identities in each particle-count sector. At counts N=0..9 the distinct integer eigenvalue sets are respectively

    {0}, {0}, {0}, {0,3}, {10,12}, {28,30}, {57,60}, {100}, {160}, {240}.

The multiplicities are calculated from exact traces. No full-spectrum numerical eigenvalue fitting is required.

To bring the three desired charge sectors into the same protected low-energy manifold and penalize others, add the following number-only polynomial:

    f(N) = −(5/3)(N−2)(N−3) + 2(N−2)(N−3)(N−4)^2.

It is zero at N=2,3 and equals −10/3 at N=4, exactly offsetting the desired interstitial band. Outside those three counts, it is strictly positive on the integer spectrum N=0..9. Therefore H0=H3+f(N) is positive, has exactly 76 zero states (4 neutral +36 negative +36 positive), and has exact gap2/3 to the complement. The number polynomial has body order four; the affine parent itself has body order three. A further positive chemical/rest term μ(N−3)^2 assigns equal energy μ to both unit defects while leaving the neutral memory energy unchanged. Here μ and the overall protection strength Δ are supplied, not predicted constants.

There is an exact restricted no-go for using only a cubic number polynomial to achieve this same three-sector degeneracy with positivity and the fixed H3. Required degeneracies f(2)=f(3)=0,f(4)=−10/3 force the cubic family

    f(N) = −(5/3)(N−2)(N−3) + g(N−2)(N−3)(N−4).

At N=1 positivity requires g<=−5/9, while the exact N=5 ground energy28/3 gives H3+f=−2/3+6g, requiring g>=1/9. Impossible. This rules out cubic *number-only* shifts, not arbitrary three-body parent redesigns.

## 3. Exact projected charged matter algebra and Gauss shifts

Use the local low-energy basis with a neutral state O, a negative defect tag M_i, a positive defect tag P_i, and a separate stationary affine logical direction d. Let the even projection onto all these states be Pi. Direct matrix elements give

    ctilde_i = Pi c_i Pi
             = [sqrt(nu)|M_i><O| + sqrt(1−nu)|O><P_i|] tensor I_logical.

Everything else leaves the selected manifold. The corresponding local anticommutator is

    {ctilde_i,ctilde_j†} = delta_ij |O><O|
      + nu |M_i><M_j| + (1−nu)|P_j><P_i|,

tensor the logical identity. It is canonical on the neutral subspace but not on arbitrary charged states. The physical local occupancy constraint allows at most one defect per site in this low-energy description. Because every Pi preserves fermion parity, projected fermions at distinct sites still anticommute. Both charged defects reverse the local physical fermion parity relative to the neutral q-particle state, so this is not a neutral logical hard-core excitation simply assigned a charge name. It also is not an unconstrained free canonical Dirac field at finite defect density.

Put an oriented compact integer link E_xy on each edge, with Gauss outgoing minus incoming E equal to the actual charge N_x−q plus any explicitly supplied static compensator. Let U_xy lower E_xy by one. The native physical particle hopping is

    T_xy = Σ_i c_(y,i)† U_xy c_(x,i).

Its projection onto the selected local sectors has definite exact processes:

* Unit hole M_i moves in the opposite direction to the fermion, with amplitude magnitude nu=1/q.
* Unit interstitial P_i moves in the same direction as the fermion, amplitude 1−nu.
* From two neutral sites, a unit positive/negative pair is created with amplitude sqrt[nu(1−nu)] per matched tag i.
* Adjacent opposite charges annihilate back to vacuum only when the tags match, with conjugate amplitude.

The physical fermion ordering gives the appropriate signs; the amplitude statements are magnitudes. Every hop changes *one actual link* by the correct unit, so Gauss is exact in the full and projected models. There is no additional mobile fermion Hilbert space. The projected terms preserve each original logical direction because all ctilde transition matrices are tensor identity on it. Thus the propagating charged internal coordinate is the syndrome tag i, not the stationary memory direction d.

## 4. Native creation of entangled opposite-charge pairs

Starting with both blocks exactly neutral, the unprojected physical exchange already lies completely in the selected opposite-charge pair sector: every creation c_i†C and annihilation c_i C is exactly a native syndrome vector. The created pair has a coherent sum over all q² matching tags, a maximally entangled tag state in a fixed orientation. If both hopping directions are included, the two opposite charge orientations combine into a signed bright pair. The aggregate vacuum-to-bright coupling magnitude is

    sqrt(2 q²) sqrt[nu(1−nu)] t = sqrt[2(q−1)] t.

For q=3 it is exactly 2t. Other pair combinations are dark with respect to the vacuum on a single bond. With one bond electric energy coefficient sigma and rest cost μ per charge, the bright pair has energy 2μ+sigma and the vacuum energy is zero. In the projected model their exact Rabi system is a two-state Hamiltonian with detuning (2μ+sigma) and hopping 2t. The first creation event requires no supplied pair carrier, and no projection leakage at the initial derivative. Subsequent physical hops can leave the protected manifold, so the full finite-strength Hamiltonian must still be tested.

## 5. Strong-coupling control and actual charge motion in the full Fock space

The low-energy projected native Hamiltonian can be taken literally as local projected hopping, or obtained at strong protection from Δ Σ_x H0_x plus bare fermionic hopping, rest cost and electric energy. Standard finite-dimensional isolated-subspace perturbation theory yields projected dynamics for fixed times as Δ→infinity; finite-strength leakage is real and no size-uniform estimate is asserted. The local parent gap is 2/3 and the number-conserving outside sectors are explicitly present.

There is an exact bare-hopping obstruction: a hole on x and neutral neighbor y has outward bare hopping squared norm q−1+1/q, whereas its desired projected hole hop has norm²1/q². The reverse physical hop goes entirely to unwanted number sectors and has squared norm (q−1)^2/q. Summing orthogonal occupation sectors gives total leakage-generator norm squared

    2q−3+2/q−1/q².

At q=3 this is exactly 32/9. Thus bare hopping is not itself an exact finite-gap protected transport mechanism; its first-order effective amplitude is smaller than its leakage generator. The protection is a nontrivial energetic constraint, not an omitted error channel.

The actual two-site full CAR time evolution uses all 18 physical modes and compact electric flux determined by Gauss. At total occupation5 (one native hole), a static opposite compensating charge is supplied at A, so the electric energy distinguishes hole positions: zero for a hole at A and sigma for B. The full basis has 8,568 states and the isolated good manifold has 288 states. The exact projected hopping matrix squares to I/9, and the full bare hopping second moment on the good manifold is (11/3) I, verifying the leakage expression directly for all 288 basis states.

At t=1, sigma=.4 and evolution time4.040840, projected ideal transfer probability is .735294. Increasing parent strength Δ from10 to80 changes full-state fidelity against projected target .950684→.998857, leakage .043183→.001142, and actual destination-number probability .693099→.734453. The latter includes any state of that number count, not only good-code states.

At total occupation6, no static charge compensator is necessary. The complete two-site physical basis has18,564 states, including all allowed occupation counts. The projected good subspace has2,608 states. Starting with two neutral code states, projected pair probability at time .741305 (μ=.5,sigma=.4) is .890869. Increasing Δ10→80 gives full-state projected-target fidelity .971578→.999542 and leakage .016743→.000290. The full pair-number probability approaches .897596 at Δ80. Both simulations use fully reorthogonalized Krylov time propagation of the actual full-basis Hamiltonian, checked by nested Krylov dimensions. These are single-input real-time benchmarks plus exact full good-subspace generator checks, not a complete low-energy spectral diagonalization for all Δ. Numerical fidelity need not be monotone in Δ at a particular observation time.

## 6. More than one mobile defect: pair creation remains present

In a three-site open chain use the exact projected charge-tag basis, local actual fermion parity and the compact Gauss electric string. With total charge zero the basis has487 states (neutral vacuum and opposite charge pairs); with total charge−1 it has2,214 states (one hole and configurations of two holes with one interstitial), including all allowed extra pair creation. The one-hole sector alone is therefore not generically invariant on extended lattices. We verify all 720/684 nonzero oriented mode-hopping amplitudes and exact Gauss shifts under the projected model's graded operators.

At finite time3, for deficit charge−1 initially at site0 and compensating background at site0, choosing μ=8,sigma=.4 gives extra-pair probability .006802 and hole density [.523112,.356249,.127440]. This demonstrates real native charge propagation with small additional pair creation, not an externally supplied charge label. At μ=.5 extra pair coupling instead strongly retains the original hole near the origin at this observation time. Neutral initial states create real charge pairs with parameter-dependent time-dependent amplitudes. This is a finite chain comparator, not a monotonic statement about pair creation rates at every time nor a thermodynamic deconfinement claim.

Ignoring additional pair creation is a separate large-rest-energy approximation. With electric energy removed and isolated defects, the projected free dispersions have bandwidths4t/q for holes and4t(1−1/q) for interstitials, i.e. ordinary nearest-neighbor tight-binding cosine branches up to an occupation-order-dependent staggered phase convention. Nonzero electric energy in 1D produces strings and changes these plane-wave interpretations. The defect mass cost μ is supplied and these are not relativistic observed particle masses.

## 7. Creative symmetry repair: alternating complementary fillings

The native code's filling fraction ν=1/q is asymmetric, so positive and negative single-defect hopping magnitudes differ by q−1. Rather than fit independent mobilities, use on the alternate sublattice the physical particle-hole complement of the same affine memory: occupations q²−q, neutralized by its own complementary static background. Under complement ν changes to 1−ν, exchanging the local hole/interstitial weights.

For a mixed native/complement bond the two hopping amplitudes now both equal sqrt[ν(1−ν)]=sqrt(q−1)/q. The opposite-orientation pair creation coefficients are ν and1−ν, respectively, and exchange under simultaneous charge conjugation and sublattice exchange. For an even periodic alternating lattice, choose the complementary parent by particle-hole conjugating the native parent and identical rest costs relative to the two backgrounds. The staggered fermionic transformation c_x -> (−1)^x c_x† reverses charge and exchanges forward/backward hopping; reverse E and U, then translate by one sublattice site. The supplied alternating Hamiltonian is invariant under this combined microscopic transformation. Its opposite total-charge sectors consequently have equivalent spectra if the boundary/compensator choice also respects the transformation.

The equal particle/hole mobility coefficients are exact (verified at q=3,5,7). The equiprobable physical selection of complementary backgrounds is not derived, and no pure chiral gauge theory follows from this charge symmetry. The transformation is presented as a potential microscopic charge-conjugation architecture, not a claim that the native uniform-filling memory alone possesses it.

## 8. Recovery while retaining nonzero physical charge: distinction and limit

The neutral affine memory's gain/loss KL theorem gives a coherent isometry in each charged sector, separating the stationary logical direction from the charged tag i. One can extract the protected logical state into a neutral ancillary register by a unitary on that sector without changing the total physical charge; a charge-restoring decoder is not required to read d. If actual recovery to the neutral physical code is desired, it must physically fill a hole (or remove an interstitial) using a charged reservoir or compensator, with appropriate link shift for a non-co-located source. Total charge is conserved in that enlarged system. Such restoration eliminates the defect from the memory; it is not the same as keeping the unit charged matter excitation.

Because native hopping transports the syndrome tag and leaves the local logical direction factor stationary, a conventional decoder that discards syndrome information would erase any independent quantum payload encoded into the moving tag. Coherent syndrome transfer/decoding retains it, but this is not a second independent physical-error correction theorem for the tag. An additional loss on a hole generally violates KL; the original protected memory did not promise protection of arbitrary gain/loss combinations of two events. Transporting the protected d label *with* the native charge requires an additional charge-controlled logical swap or carefully designed interaction, not the projected bare hopping alone. This is the crucial separation from the previous supplied-carrier architecture: the native charged carrier is now derived as a physical code defect, its full logical-payload protection and autonomous selection remain open.

## Reproduction and scope

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python exchange.py > replay.json. NumPy/SciPy only. The certificate includes integer minimal-polynomial spectra of the three-body local parent in every particle sector, exact code/gain/loss basis checks, Gauss-resolved full-Fock two-site real-time propagation with Krylov replay, exact projected charge algebra and three-site pair-creation propagation, and the complementary-filling mobility arithmetic. The number polynomial and protection/rest/electric coefficients are supplied local Hamiltonian choices; the derived charges are actual native particle-number defects under that parent. No additional mobile carrier was assumed. No complete relativistic chiral matter, experimental mass spectrum, arbitrary multi-loss decoder, physically selected coupling constants, or fully autonomous exchange law is claimed.
