# Clock alternatives, spin, gravity and matter

This pass follows 93021c8f1 and the parallel Pass 13198 (e35197da2, figure correction 867ec1d90).

* [Support theorem](ranklaw.md) gives a proof of the zero-neutrino observation, including an obstruction for extra doublets.
* [Six clocks](duality.md) constructs duality in two ways. A common-speed test rejects the direct transfer map.
* Below are the local scattering argument, deformation test, ring screen and metric experiments. The clock and compactification hypotheses are distinct.

## Deriving cancellation from symmetry

For m≥3 assume a unitary mixer with no repeats and all other entries nonzero. Require any simultaneous port permutation to preserve the mixer up to independent input and output phases. This is stronger than imposing equal transition probabilities. For two distinct rows i,j, their overlap vector on the other m−2 columns has entries C_ia conjugate(C_ja). Any permutation fixing i,j acts on this vector by a common phase because column phases cancel. If there are three or more spectator columns, a transposition fixes a nonzero entry. Its phase is one. All spectator entries must then agree, contradicting zero row overlap. One spectator cannot cancel either. Hence exactly two remain, m=4, with opposite overlap terms. The deterministic m=2 swap is excluded by requiring branching.

This replaces the earlier pairwise cancellation assumption by relabeling symmetry. Full symmetry also gives equal magnitudes. The four-port example exists by [port factorization](../exchange_connection_20270101/spacetime.md). As a control clocks.py constructs a flat six-channel conference matrix. Only 120 of 720 permutations pass its rephasing tests. Without the hollow assumption the Grover reflection 2·11ᵀ/m−I is a counterexample for arbitrary m.

## From port swaps to spin matrices

Let A be the real signed four-port matrix in spin.py. At equal weights C=iA/√3. The three ways of exchanging two disjoint pairs form the nonidentity elements of a Klein four group. Their signed lifts

    B_i = (diag(X_i) A + A diag(X_i))/2

square to −I, anticommute, and generate a quaternion group. The lifts preserving A form a group of order 24, a quaternion subgroup extended by a cyclic group of order three. Changing each lift by an overall phase cannot remove the pairwise anticommutation. This projective sign has a direct propagation interpretation.

With G_i=i B_i and D=diag(exp(−ik·X/2)), the exact exchange Hamiltonian in units of one tick satisfies

    (U†−U)/(2i) = D [sum_i sqrt(p_i) sin(k_i) G_i] D†.

Indeed on a transition j to l only one sign is retained, so (X_j+X_l)/2 is a signed coordinate vector. Factoring the difference of exponentials gives that sine and the indicated half phases. The formula was checked on 500 momenta and anisotropies. Thus the three kinetic matrices ARE the signed double swaps times i. G1 G2 G3=iI gives two equal local Clifford orientations. At the opposite corner (π,π,π) all sine derivatives reverse, so a mirror cone survives on the full lattice symbol. This does not solve chiral selection. The half phases implement channel-dependent offsets and can change boundary conventions. See [isotropic quantum walks](https://arxiv.org/abs/1708.00826) for related two-component classifications.

## Arbitrary local lapses on a fixed exchange background

Smear the probe by H_N=(HN+NH)/2. For commuting lapse multipliers direct expansion gives the exact identity

    [H_N,H_M] = (N H² M − M H² N)/2 + [[H,N],[H,M]]/4.

For constant exchange probabilities H² is scalar at all momenta. The first term acts componentwise. In the smooth limit it is minus the half-density Lie derivative for v_i=p_i(N ∂i M−M ∂i N). The second gives a spin rotation proportional to the antisymmetrized lapse gradients. In Fourier variables the scalar coefficient for lapse modes a,b on momentum k tends to sum p_i(b_i−a_i)(k_i+(a_i+b_i)/2). The inverse spatial metric is the same p appearing in the exchange dispersion.

bracket.py checks both terms on 120 Fourier triples at six spacings. RMS scalar error falls from 0.156 to 0.000165. In the original placement the spin error is first order. Smearing in the midpoint basis removes the linear error, since the sine symbol differs from its linearization by O(h²). spin.py checks second order on a separate sample. Keeping the lapse diagonal after the channel shift changes its physical placement at finite spacing.

An obstruction remains. Localized lapse pairs isolate skew edges wherever H² connects two distinct sites. The commutator of edges ij,jk gives ik. On any connected component these generate the entire real skew algebra. For a 19-site odd ring, two-site steps connect all sites and generate dimension 171. A fixed two-step shift ansatz cannot close. This is the probe transport algebra, not the full gravitational phase space or a proof against dynamical geometry. Compare [discrete deformation algebras](https://arxiv.org/abs/1304.5983).

## Histories and compactification

Even with the same four scattering channels, histories need not collapse to ordinary counts. clocks.py adds a central register counting the number of ordered 0-before-1 pairs. At 16 ticks with the final label retained there are 1776 count records, 7250 with the register mod five, and 16812 with no wrap. Fourier transforming the central register turns a swap into a phase. A count-only geometry thus needs an operational argument about accessible order information.

Adding a blank gives five slots. Assume a projective hypersurface in five complex amplitudes, invariant residue measure (degree five by scaling), and a nontrivial cyclic diagonal action free on the hypersurface. For every nonidentity element the eigenvalues must all be distinct, otherwise a projective fixed line intersects the hypersurface. The hypersurface misses all coordinate points, so all pure fifth powers must appear. Relative eigenvalues are therefore fifth roots, forcing order five. This recovers the diagonal clock only under these assumptions.

One assignment of weights 0,1,2,3,4 admits 26 invariant quintic monomials. Requiring all 24 permutations of nonblank weights on the same coordinates leaves just the five pure powers and their full product term s x1 x2 x3 x4. Indeed transpositions force all four nonblank exponents congruent modulo five. After nonzero rescalings this is the Dwork pencil.

The same universality fails for the matter maps with fixed component labels. On s=0, x_i f_i and f0 must have equal character for every assignment in the linearization of the previous model. Comparing a quartic to a cubic forces exponent differences to be permutations of (4,−1,−1,−1). Thus x_i f_i could only be x_i^4, which the syzygy sum x_i f_i=0 forbids. clocks.py checks this exhaustively. Two inequivalent assignments alone still allow independent cubics in the support test. A choice of clock, a non-diagonal bundle action, or a different matter construction is required.

## Curvature and CP controls

branch.py keeps seed 2 and changes one skew quadratic A12 by i x4² with the opposite change to A21. It solves the single Higgs condition for the first pure-power coefficient. This is a deliberately supplied phase, not dynamical CP breaking. complex_check.py checks the base locus, the two stability ranks and both sets of nine quartic differences and lift ambiguities over Gaussian rationals, as in the [real construction](../exchange_connection_20270101/README.md). All four multiplication matrices retain full rank. This branch differs from the neutrino-zero theorem above.

vacuum.py uses the Kähler potential log((sum |z|²)²+α sum |z|⁴)/2 on Fermat coordinates. Minimize relative RMS volume error against residue measure. Then vary five independent diagonal middle-bundle log weights in the quotient metric. In an orthonormal frame, project the contracted ambient curvature minus the outgoing second fundamental form square plus the incoming one. The derivatives use the original line metrics with the new base inverse for contraction. Minimize the RMS Frobenius norm against residue measure, a restricted HYM residual. No masses enter either loss. See [numerical HYM methods](https://arxiv.org/abs/1004.4399). This is a small variational family, not a converged bundle solver.

On the real example held-out volume error changes from 0.515 to 0.066. The bundle residual goes from 5.89 to 6.31 after changing the base alone and then to 3.26 after fiber optimization. The largest paired run still gives up ratios (0.122,0.291,1) and down (0.075,0.366,1). Improving these losses has not generated a strong hierarchy.

For complex tables sample points are paired with their conjugates. The quark invariant uses Im(V11 V22 conjugate(V12 V21)). The largest run gives +3.26e−5, while the unfitted metric gives −4.26e−5. Six additional independent scramble pairs at power 11 give mean −1.76e−6 and sample standard deviation 4.18e−5. Both signs occur. The reverse entry conjugates matrices and metrics algebraically and is a convention check only. There is no resolved CP prediction. Discarding records alone supplies no sign preference.

## Replay

Run python -B verify.py for saved results, or python -B verify.py --full to regenerate with Python, NumPy, SciPy and SymPy in this checkout. The metric runs reuse the adjacent sampling code. Numerical optimizers and quadrature may differ slightly across installations.
