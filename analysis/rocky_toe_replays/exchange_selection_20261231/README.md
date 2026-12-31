# Four labels, six exchanges and five shape modes

Run `python -B verify.py` with Python 3.11+, NumPy, SciPy and SymPy. The JSON files are replay snapshots. Each program can be run separately. See Life, “What do four exchangeable labels generate?”, for proofs and physical qualifications.

* exchange.py uses a rational basis of the centered six-edge representation. Its matrices are self-adjoint in the inherited metric. Complexified bracket ranks give compact real dimensions. All 64 switch sets are tested. The center uses traceless representatives.
* lift.py checks the affine direction action in L1555–L1556 against orientation and antisymmetry, then the orbital Hessian of L1542 against the class sum. Coherent control of a whole relabeling is an input.
* flavor.py keeps the four-spin shape multiplicity of L1410 separate from the triplet of edges. It tests signed mixing and three parameter loci with zero invariant. No experimental data are fitted.
* shear.py checks the six directions on trace-free tensors, compares transverse polarizations and tests the weighted angular rule on all even-degree monomials through ten. Treat axes as antipodal pairs. SciPy supplies the rotational icosahedral group.
* networks.py enumerates all 32,768 labeled simple graphs on six vertices. Larger graph comparisons use the same six neighbors per site, three system sizes and eight deterministic sequences of degree-preserving switches per size.
* feedback.py uses the exact probability laws of L1511–L1514 as reference weights for a supplied strain-dependent free energy. The full five-mode local Hessian and divergence spectrum are analytic. The finite-strain coexistence estimates are numerical along one ray.

Theory context includes https://arxiv.org/abs/math/0502119 and https://arxiv.org/abs/1407.1350 . The infinitesimal transposition algebra and tetrahedral splitting of quadrupoles have prior literature. The tests concern their specific relation to these memories, with no priority claim.
