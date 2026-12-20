# Which central sign is spin?

December 19, 2026. Based on fcdeab8c3 and Passes 13005–13006. These are finite mathematical results and model tests. No identification with observed particles or spacetime is assumed.

## A faithful exceptional action

The character-2 central cover in signed_branch.py has 64 elements. Use the table numbering of export_cover.py, with identity 0 and original sign 32. Induce real signed permutation matrices from cosets paired by 32. The five characters have Gram matrix 64 I and squared dimensions summing to 32, exhausting the negative sector of the regular representation. In these bases the four-dimensional representation covers all 16 real two-qubit Pauli labels up to sign. Each doublet covers the four one-qubit labels. This gives Pauli actions, without universality.

Write O = H + H with the multiplication in exceptional_actions.py. Given the four-dimensional action g, set p(b) = conjugate(g(1)) g(b) and act by (p(a),g(b)). All 4096 ordered basis-product checks and the group law pass. Its kernel is {0,35}. For each doublet R, set U = diag(R,det R). Apply the octonion automorphism entrywise to H3(O), then conjugate by U. Real coefficients commute and associate with every entry. The operations commute with one another and preserve the Jordan product. The combined action is faithful in each of the four cases. jordan_verify.py checks all 4 × 64 × 27² products, the group law and distinctness. Its signed permutations are row images with one-based signed output indices.

All four actions fix E33. The fixed algebra has dimension two, spanned by E33 and I−E33, so this is the unique invariant rank-one idempotent. Its stabilizer in compact F4 is Spin(9) [background](https://arxiv.org/abs/1806.09450). The traceless upper two-by-two block has dimension 9. The two octonion entries incident on the last coordinate form the 16-dimensional tangent space. Twice Jordan multiplication by the nine unit vector generators on this tangent space gives nine real Clifford matrices. The script verifies all anticommutators and equivariance for every element.

| Space | Signed multiplicities in order 4,2a,2b,2c,2d |
|---|---|
| Vector 9 | 1,0,0,0,0 |
| Spinor 16 | 0,1,1,1,1 |
| Two invariant scalars | 0,0,0,0,0 |

The vector kernel is {0,35}. Element 35 is −I on the spinor, whose kernel is trivial. Thus the full group is the spin preimage of its order-32 vector image. The original sign 32 has Jordan trace 3, hence a 12-dimensional negative space. It is distinct from the spin sign. Both quotients have center order two and 20 elements squaring to identity. The third quotient by 3 has center order eight and 24 such elements. These counts alone are insufficient to identify a preferred physical quotient.

An independent test using three distinct U matrices in cyclic left-right actions on X,Y,Z preserves det X + det Y + det Z − tr XYZ by orthogonality, determinant one and cyclicity. All four triples have kernel {0,3}, three fixed coordinates in a suitable basis and zero copies of the signed quartet. This rules out equivalence to the faithful Albert action on the same cover.

## A mass-only and CKM test of the shared inverse tensor

Center the two signed inverse spectra U,D after normalizing their first entries to +1. Express D in the U frame using V. Mixed moments tr(U^p D^q) are sums of u_i^p d_j^q |V_ij|². Let A,B,C be tr U², tr UD, tr D² and f,g,h,k the cubic moments in descending U degree. For independent centered matrices the inverse Gram matrix gives the sum of squares of an orthonormal frame as Z/(AC−B²), with Z = C U² − B(UD+DU) + A D². Contract with U and D to obtain R = C f − 2B g + A h and S = C g − 2B h + A k. The perpendicular pencil member is proportional to S U − R D. Its zero determinant test is

    F = S³ f − 3 S² R g + 3 S R² h − R³ k = 0.

This follows from tr M³ = 3 det M for traceless three by three matrices. A zero contraction gives the automatic zero case. The test is blind to the sign of CP. At fixed sines it has degree at most seven in cos δ. We evaluate with 60 decimal digits before Chebyshev interpolation and check against the direct matrix construction. In the lightest-only limit both matrices are centered rank-one projectors, f=k and g=h, so R=S and the constraint vanishes identically. Subleading masses matter.

Using target(0), signs (+,+,−,+) in c,t,s,b order give cos δ about 0.42543 versus 0.41765 central. The target metric uses log ratios with the exported errors and the supplied four-dimensional whitening matrix. The smallest squared pull costs found across 16 sign patterns are 0.00816 for F alone, 4.533 adding |Vus|=sqrt(md/ms), 1.977 adding alpha=90 degrees alone, and 27.819 imposing all three. The last optimum switches to (+,−,−,−). The right-angle condition is cos δ = c12 c23 s13/(s12 s23). These are bounded local SLSQP searches with each pull in [−10,10]. Null records mean no converged feasible point in that run. No global exclusion, evidence ratio or independent data prediction follows. Root scans in s12 detect sign changes only.

## A sparse lepton alternative

Use three independent diagonal entries and two off-diagonal links in the shared tensor eigenbasis. This changes the ansatz, retaining five real coefficients. For charged input index 2 and missing 02 in the inverse texture one solution gives delta 193.488 degrees, sum 72.332 meV, effective Majorana mass 2.574 meV. Its term norm sum divided by total norm is 1.931. The row norms of the log Jacobian for the three fitted mixing probabilities and splitting ratio are 0.634, 2.504, 1.461, 3.213. They measure local response to independent fractional coefficient perturbations at fixed charged input. The cancellation statistic depends on basis. Multiple solutions survive, and the fitted angles are inputs. A diagonal sign symmetry allowing both links also allows their product, which bridges the missing link. Radiative protection remains open.

## What closes on the lattice

For periodic centered difference D, shifts diag(u)D generate exactly the space S D with S symmetric. The bracket has symmetric coefficient S D T − T D S. Bracketing singleton diagonals produces every symmetric edge of the connected difference graph. Bracketing a symmetric pair ij with diagonal k gives the ik pair times D_jk plus the jk pair times D_ik. Along a shortest path of length at least two the second term vanishes. Induction generates every pair. The kernel consists of symmetric matrices supported on ker D. Thus the dimension is n(n+1)/2 − k(k+1)/2, with k=1 for odd n and 2 for even n. Modular ranks match for n=3 through 15. Exact closure introduces long-range shifts.

Separately, at nonzero momentum in gauge_wave.py use q=(DᵀD)⁻¹Dᵀh and p=Dᵀπ for its rank-three gauge map D. They are canonical and commute with the scalar constraint A·h. Replace p_i by p·(e_i + q cross e_i + q_i q). Differentiation gives the su(2) bracket with coefficient −2 in the standard canonical convention. The frame determinant (1+q²)² preserves the constraint surface and gauge distribution, hence the same two tensor polarizations. This is a change of gauge coordinates. The nonlocal frame and growing shift algebra do not solve nonlinear gravitational dynamics or the lapse bracket. Compare [discrete hypersurface deformations](https://arxiv.org/abs/1304.5983).

## Encoded photonic budget

Start with six ideal incident photons, adaptive Tao source, 100 rounds, detection 0.95, storage 0.998 and odd parity readout error 0.01. Encode each surviving qutrit in the [three-share code](https://arxiv.org/abs/quant-ph/9901025) by uniformly summing (x,x+i,x+2i) modulo three. The script checks every single-share erasure condition and recovery permutation. Transversal inverse CZ gives logical CZ since the sum of pair products is −ik modulo three. Conjugating the echo phases implements the inverse in the symmetric model.

Assume fresh ancillary photons, ideal encoders and decoders, independent balanced filtered interactions, loss flags and discarding both shares of any failed pair. The accepted gate is scalar times the target, so the complementary failure effect is also scalar. Tracing a flagged pair then leaves precisely an erasure. For pair survival p, success is 3p²−2p³, better than p exactly for 1/2 < p < 1. At C=100, eta=0.995, width 0.02 and zero extra passes the good source probability is 0.199904, herald probability 0.206748, p=0.784635 and encoded success 0.880832. Good yields per six-photon input are 0.156852 raw and 0.176082 encoded. Combined additional encoder/decoder efficiency must exceed 0.89079. At C=20 and eta=0.98 the code loses. These comparisons charge no cost for extra photons or parallel hardware. False source events are bounded pessimistically by accepting all of them. The offset diagnostic is a single physical gate. Unflagged loss, correlated noise and mode mismatch need channel measurements.

## Reproduction

Run in this directory. export_cover.py uses the signed_branch environment with mmgroup. race_inputs.py reads Pass 13006. Both write fixtures directly. With Python, NumPy and SciPy run signed_matrices.py, exceptional_actions.py, jordan_verify.py, mass_pencil.py, center_audit.py, link_texture.py, shift_closure.py and encoded_route.py in that order, redirecting each stdout to the same stem with .json extension. Use UTF-8 redirection. All eight calculations were also exercised on the server with the exported inputs and relevant lepton rows.
