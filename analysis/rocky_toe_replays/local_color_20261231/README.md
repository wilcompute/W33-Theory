# Can a gauge link read a protected qubit?

Run `python -B verify.py` with Python 3.11+, NumPy, SciPy and SymPy. Keep the adjacent exchange_capacity_20261231 directory. Each program prints its JSON table on stdout. The full proofs and interpretation appear in Life, “Which gauge links can forget a qubit?” (L1481–L1491).

* colors.py uses a spin-half representation of the color permutation multiplicity with its sign reversed. Numerical checks use one core and spectators through eight colors. The tiling and minimum parent proofs in Life also use the adjacent singlet and parent certificates.
* cuts.py sums independent color and weak permutation conjugations within components left by removing links. Input labels run from zero to five. This is a test for the specified two-hub Haar isometry. No continuum limit is assumed.
* bridge.py lists triple, octet probability, high-spin probability, joint probability on logical zero and joint eigenvalue gap. The bare tree is required for identifying the entire reduced link with these classical sectors plus a fixed rail distribution.
* tensor.py independently checks all forty effects on the full 46,656 amplitudes with physical antisymmetrizers and symmetrizers.
* trine.py computes the squared purification overlap optimum for a maximally entangled reference and all balanced three-route sets. The decoder has the route register. A classical leaked route flag defeats the repair.
* response.py evaluates electric variance, conditional nonlinear shell mass and the reduced charge measurement. All stiffnesses and the shell prescription are inputs. A compressed eigenvalue gap measures a difference of expectations, not necessarily eigenenergies of an invariant subspace.
* higgs.py tests the rank of the response to doublet orientations and varies the lepton weight in the coupling ansatz. Changing what is measured does not remove the discarded fields.

For gauging see https://arxiv.org/abs/2108.11402 and for environment-based recovery bounds see https://arxiv.org/abs/0907.5391 . The family trace result uses the conventional weak hypercharge normalization, see https://pdg.lbl.gov/2024/reviews/rpp2024-rev-guts.pdf .
