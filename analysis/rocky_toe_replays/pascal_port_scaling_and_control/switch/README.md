# Moving a two-port logical by supplied check deformation

The source and its one-step Singer translate define independent logical qutrits in the same code: the two supports overlap on eight sites yet their mutual cross-pairing vanishes. Each signed weight-64 support induces a connected contact graph. A spanning-tree sequence of 161 nearest-contact ternary SUMs extracts both logical Paulis of that port to a single root. Conjugate all checks for the intermediate code. The two roots are one Grassmann contact apart.

Extract the source, SWAP it to a fresh mobile qutrit, undo extraction, transport the fresh register one contact, extract the target, SWAP, and undo target extraction. The exact Pauli map cycles source → target → carrier → source and preserves all 1,302 listed ambient check rows. Starting carrier in zero resets the source and preserves displaced target information in the carrier. No cloning. Logical spectators commuting with both extracted pairs are fixed.

This route bypasses the order-64 **fixed-check perturbation** by changing the instantaneous controls and checks. Four extractions/un-extractions use 644 SUMs, plus two SWAPs and one supplied carrier move. The X and Z check supports peak at 48 and 42 during extraction. Intermediate conjugated check Hamiltonians are isospectral as algebraic controls, but distance drops to one at extraction: a gap alone does not protect that free logical root. Neither bounded-support native switching nor fault tolerance has been achieved.

Replay: `PYTHONPATH=../../two_port_pascal_interface python -B replay.py ../../two_port_pascal_interface/min_weights.txt | cmp - results.json`.
