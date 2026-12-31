# Native whole-payload charged exchange from a quadratic electric/charge revival

## Context and main distinction

Jan01m derived both signs of actual physical charge as particle-number defects of the native affine fermion code. Its projected bare hopping transported the orthogonal hole/interstitial syndrome tag but left the original four-dimensional affine logical direction at its fixed memory node. Jan01l instead transported a protected logical label with a separately supplied mobile carrier and supplied conditional logical SWAP. This pass eliminates that supplied carrier **and** supplied logical SWAP: a physical gauge-covariant orbital rotation followed by an elementary quadratic occupation/electric phase revival implements the full physical site interchange coherently. It exchanges the actual native defect, its syndrome and its complete four-dimensional affine logical state.

Fermionic orbital rotations and the graded SWAP are established linear-optical operations; a related general parity/beam-splitter SWAP identity is described in [Phys. Rev. A 108, 042602](https://link.aps.org/doi/10.1103/PhysRevA.108.042602). Standard split-step Dirac walks are established in [Mallick and Chandrashekar](https://arxiv.org/abs/1509.08851), and gauge-invariant discrete spacetime QED constructions in [Quantum 7, 1179](https://quantum-journal.org/papers/q-2023-11-08-1179/). Our new result is the exact native charged-sector gate and its construction from the existing positive quadratic charge cost (or isolated-link electric revival), not a claim to invent fermionic SWAP or Dirac walks.

## 1. Exact whole-site exchange from physical gauge-dressed orbitals

Two neighboring affine memories A,B each have nine fermion flavors. Use the existing compact link U lowering the oriented E from A to B. Define

    T = Σ_i c_(B,i)† U c_(A,i),
    R = exp[(pi/4)(T−T†)].

The actual hopping preserves local Gauss because each transferred positive microscopic fermion lowers the link electric field. In a Gauss-resolved occupation basis, with external links fixed, this is exactly the second quantization of the common real two-site single-particle rotation exp(−i pi sigma_y/4) for each flavor. This statement extends to coherent superpositions of external electric configurations because each sector has the same resolved matrix. The full link is integer and its shift unitary, not a projected finite shift.

Write P_B=(-1)^N_B, whose one-particle matrix is sigma_z on A,B. The one-particle rotation transforms sigma_z into sigma_x. Its exact second-quantized identity is therefore

    R P_B R† = S_g,

where S_g is the full physical site permutation including the compensating Gauss electric-link shift. In an occupation basis,

    S_g |occupations A,B; E>
      = (-1)^(N_A N_B) |occupations B,A; E+N_B−N_A>.

The sign is the physical CAR reordering sign. S_g is Hermitian and squares to I. On a native neutral/defect pair (N=3 and N=2 or4 for q=3), one particle count is odd and one even, giving sign +1. Thus the full affine logical state and defect syndrome both move with the actual physical charge under this permutation. This is true for arbitrary superpositions of the four logical directions and defect tags, not just computational basis states.

## 2. Deriving a coherent square-root physical SWAP from the existing native charge energy

The prior native charged parent includes the positive local defect cost μ(N_B−q)^2. A calibrated evolution under that addressed one-site term alone, with action pi/2, has an exact integer phase revival:

    exp[−i(pi/2)(N_B−q)^2] = 1 if N_B−q even, −i otherwise.

For q=3 odd this is exp(−i pi/4) exp(−i pi P_B/4). Conjugating by R therefore yields, up to the known global phase,

    G = exp(−i pi S_g/4) = (I−i S_g)/sqrt(2).

This is a coherent half-transfer of the actual charged defect and *the complete affine logical payload*. Twice the exchange angle gives the full physical SWAP. The operations are genuine gauge-dressed one-body motion and the positive quadratic charge cost, which is at most two-body in matter densities. No supplied logical SWAP matrix, high-body local Fourier control, or independent carrier is inserted.

For a two-site bond with fixed exterior link flux, local Gauss identifies E with q−N_B plus a fixed exterior-flux constant. A standard positive E² hold at pi/2 gives exactly the same parity revival, with the conjugation sign fixed by the exterior parity. But in a general lattice, the bare link E² pulse can be dressed by the incoming/outgoing exterior flux parity; empty bonds can acquire string-dependent relative phases. One must not silently discard this. The addressed local defect cost (N_B−q)^2 equals (div E_B)^2 on the Gauss subspace with the corresponding background, so it is a positive local electric divergence-square repair independent of reference flux. It uses an existing native number cost, or equivalently a local positive quadratic in the adjacent electric fields including cross terms. Holding the same quadratic simultaneously on *both* bond endpoints would instead give a scalar in a one-defect sector, so the asymmetric addressed endpoint matters.

The physical orbital rotation R is reversible by changing the hopping phase or, on the closed integer link sector, repeating the same rotation seven times to implement the inverse. The ideal quadratic hold and the rotation are supplied switched controls. The native high-body parent penalties are turned off or exactly compensated during the rotation. There is no proof that the full always-on parent plus hopping spontaneously generates this gate.

## 3. Arbitrary charge hopping angle from fixed quadratic revivals only

The parity revival supplies a fixed square-root exchange, yet arbitrary hopping angles can be constructed without supplying an arbitrary parity interaction. Define the local charge-square phase Z_phi=exp[−i phi (N_B−q)^2]. On a one-defect bond, label the two states of its physical charge position A,B. With the full local state and defect label moved by S_g, this two-dimensional orbit has S_g=X, and Z_phi=exp(−i phi/2) exp(+i phi Z/2).

Then the exact sequence

    U_theta = exp[+i theta ((N_A−q)^2+(N_B−q)^2)]
              Z_(pi/2) G Z_(2 theta) G† Z_(−pi/2)

acts on each one-defect orbit as exp(−i theta X). The scalar compensation in front removes the extra phase from the intermediate charge-square phase. On zero-defect and two-defect bonds (each node in the native q,q±1 sectors), Z_phi is scalar on the entire orbit of S_g and G G† cancels; the remaining scalar is canceled by the same compensation. Thus U_theta acts as identity on those sectors, and as the intended arbitrary partial charge-and-payload exchange when exactly one endpoint carries a unit defect.

All phases use local quadratic number costs; negative durations or signs can be replaced by positive modulo-2pi phases on their integer eigenvalues. The only non-diagonal controls are the elementary gauge-dressed orbital rotations implementing G and G†. This is a native constructive exact hard-core hopping update, carrying the full four-dimensional memory label and nine-component syndrome with the charge. It preserves the multiset of local native occupation counts and does not create additional charge pairs at the macro endpoint, even though the physical rotations transiently leave the low-energy parent manifold. This differs from the previous *bare projected hopping*, which also allows opposite-charge pair creation and leaves the protected logical direction stationary.

## 4. Exact integer whole-Fock certificate and physical propagation

For each 18-mode total-particle sector N=4,...,8 (covering every local native q,q±1 combination), the orbital rotation R has a particularly direct exact expansion. For a determinant, doubly occupied and empty flavor pairs stay fixed, with determinant-one transformation on the double occupancy. A singly occupied flavor either stays or crosses with amplitude 1/sqrt(2) and the appropriate real sign. If there are k singly occupied flavors, multiply the column by 2^(k/2) to obtain an exact signed integer expansion, with CAR inversion signs calculated explicitly.

Every expanded coefficient verifies S_g R=R P_B exactly by sign comparison. The rotation is orthogonal by its explicit exterior-power construction, so this proves the conjugation on the entire five occupation sectors, not just sampled memory states. Gauss electric shift signs are checked alongside the expansion. The verifier independently propagates physical CAR matrices with sparse exponentials on coherent native code/defect inputs, including all four direction labels on each endpoint and representative tags plus a complex superposition.

The output records exact final whole-SWAP and arbitrary-hopping residuals and final projection norms in each of the five native total-count sectors. It also explicitly records how little of the initial stationary native manifold can remain after a splitter. The endpoint exactness is not evidence of a persistent protection gap throughout the pulse.

## 5. Error correction versus charged logical transport

A single native hole E_i or interstitial A_i already stores the original C logical direction in an exactly isometric error sector. The local d label carried by U_theta can be extracted or coherently decoded at the destination without filling/removing the defect if a neutral logical ancilla is available. Restoring the memory to its physically neutral code instead requires actual charge transfer, so it would remove the charged defect itself.

Uniform coherent transfer to a retained same-charge reservoir can be made compatible with these pulses: include both data and reservoir colors in the identical gauge-dressed orbital hopping and in total local charge-square holds. Then the global scalar transfer F_i=Σ_x r_(x,i)† c_(x,i) commutes with every elementary generator (orbital rotation is color-independent, and local total charge is preserved). This is a restricted loss mechanism, not arbitrary site-resolved environmental loss. A single independently tagged transfer does not in general commute with the orbital splitter.

More fundamentally, the native charged manifold is not guaranteed to correct *another* arbitrary physical loss. For fixed hole syndrome i and logical direction d, a further loss at j!=i has probability one if i,j lie on a line of direction d and zero otherwise. For a fixed interstitial syndrome i, a further loss at j!=i has probability zero if i,j lie on the same d-line, and 1/(q−1) if they do not: the interstitial code sums only lines not containing i. These state-dependent probabilities violate KL for the extra loss. The present result transports the entire original recoverable internal state with its charge, but does not grant a second arbitrary loss correction theorem or a continuously protected intermediate gap. The loss reservoir, if used, must remain a participating physical charge source. Freely escaped charge is not corrected by this gate.

## 6. Charged Dirac-type propagation at macro boundaries

Arrange two affine blocks A_j,B_j in each one-dimensional cell. Apply exact arbitrary-angle U_theta1 on all intra-cell bonds, then U_theta2 on all neighboring inter-cell bonds. Charge and complete d,i payload travel together. Because the arbitrary-angle construction includes its local scalar compensation, empty bonds act as identity, and there is no uncontrolled Floquet chemical-potential offset relative to the neutral vacuum. The uncorrected square-root site exchange alone would instead attach a scalar phase to occupied bonds relative to empty odd-parity bonds.

For a single charge in the free comparator (electric dynamical phase turned off or a gauge-fixed trivial background), the Bloch unitary is exactly

    U(k) = exp[−i theta2 (cos k sigma_x+sin k sigma_y)] exp[−i theta1 sigma_x],

so cos epsilon=cos(theta1)cos(theta2)−sin(theta1)sin(theta2)cos k. For positive angles below pi/2 the quasienergy gap at k=pi is |theta1−theta2| and the maximum group speed is min(sin theta1,sin theta2) in cells per macro (the exact bound from Jan01k applies). This is now the dispersion of a *genuine native charged* excitation with the whole affine payload, not a neutral logical label.

For theta1,2=theta±M delta t/2, k=pi+p delta t and lattice spacing delta t in chosen units, the controlled continuum generator is

    H_D = M sigma_x + p(sin²theta sigma_z−sin theta cos theta sigma_y).

The two components anticommute, yielding E²=M²+sin²theta p². The verifier repeats the Bloch and continuum checks at refinements8..128. A fixed classical gauge-link phase enters the usual charged hopping phase; an actual quantum electric field creates reciprocal dynamics and need not preserve a free Bloch spectrum. The compiled macro gives the **same** hopping amplitude and free dispersion for either native charge sign, whereas bare projected hopping in Jan01m gave different hole/interstitial amplitudes 1/3 and 2/3. The charge-even supplied rest term can give equal static defect costs as well. This arises without alternating the background fillings, but it is an engineered charge-symmetric macro and does not establish full microscopic or continuum charge-conjugation symmetry. The free comparator's gap is a controlled quasienergy scale, not a derived physical mass; physical continuum limit also needs rescaling of microscopic gate durations/control strengths. A concrete physical-time cost follows if the orbital hopping rate is h and the addressed quadratic defect coefficient is μ: each G requires two quarter-rotation pulses (total pi/(2h)) and one hold pi/(2μ), even allowing sign reversals. The arbitrary-angle macro uses G and G† plus extra local phases; two alternating layers therefore cost at least 2pi/h+2pi/μ on this particular schedule. Positive-only inverse implementations can cost more. Consequently the physical wave speed is bounded by cell spacing divided by this finite macro time and cannot remain fixed under a->0 at bounded h and μ merely by declaring a mathematical continuum limit. The same supplied defect energy controls the phase-revival time, but no unique fundamental mass/time scale has yet been selected. No universal speed, three-dimensional relativistic charged field, or observed constant is thereby established.

## 7. Two actual native opposite charges and reciprocal electric phase

In an open one-dimensional compact-Gauss sector with one native positive and one native negative defect, an isolated charge-preserving hopping macro leaves both species counts fixed. Neighbor exchange carries both full affine payloads as demonstrated above; the hard-core macro does not exchange two occupied adjacent defects or create further pairs. Every charge movement changes the actual crossed electric link by the proper unit. In this sector the link strings are fixed by Gauss, with sum E_l²=|x_+−x_-|. Between hopping macros apply the real electric-energy phase exp[−i sigma Σ E_l²]; this is a reciprocal field phase, not an independently supplied position potential.

The verifier evolves the full 24-site, two-distinguishable-charge hard-core basis for 30 steps, checking all oriented bond Gauss updates and all 16 pairs of four-direction payload labels. It compares several electric phases by measuring separation, adjacency, and center spreading. This is a specified Floquet model, not a proof of a bound band at all coupling strengths. Strong coupling can be phase-periodic in a discrete-time simulator, so finite-time results need not be monotonic. The earlier Jan01l continuous confined relative-coordinate model remains a distinct comparator; the current advance is exact native microscopic gate synthesis for actual charge transport with full d and syndrome.

## Replay and limits

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python exchange.py > replay.json. NumPy/SciPy only. Exact integer expansion and independent full physical CAR exponentials, native payload basis reconstruction, dispersion and reciprocal Gauss dynamics are replayed. All derivations concern the stipulated ideal switched local controls. The native parent, charge-compensating background, electric coefficient and timing are supplied. This does not establish extra arbitrary loss correction on a charged defect, continuous parent protection, autonomous scheduling, a physically derived mass or coupling spectrum, continuum interacting QED or a validated TOE.

Completed certificate summary: 105,774 full-Fock determinants and 3,869,574 exact integer coefficient identities; 437 independently propagated native input columns with square-root SWAP residual <=6.06e-16, arbitrary-angle residual <=8.35e-16, final native-subspace norm discrepancy <=2.23e-15. The minimum transient stationary-manifold weights in N=4,5,6,7,8 were .375,.180556,.125,.138889,.078125 respectively. The two-charge walk checks 1,012 oriented Gauss updates and 16,192 complete logical payload exchanges. At string phase 0 versus1.1 after 30 steps, mean separation is 8.43638 versus1.37122, adjacent probability .0975444 versus .753852, and center variance15.2979 versus26.2066. The continuum energy error reduces to9.9644e-6 at refinement128. These are the actual replayed numerical diagnostics, not blanket physical protection claims.
