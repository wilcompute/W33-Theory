# Coherent erasure, lower-check memories, and an Abelian rishon limit

Based on [the parallel holonomy, G2 recoupling and facial vacuum pass](https://github.com/wilcompute/W33-Theory/commit/d0eb252478ecc79d588fd8f7771b8927eb35e405). This packet supplies constructions and falsifiers for the chosen finite models; it does not establish native W33 dynamics, a fault-tolerance threshold, real hardware, or a TOE.

- [Latch erasure](latch/README.md): coherently collect the emitted modes so the output detection cannot identify the record. Exact recovery by feed-forward in the detuning-only model; three discrete outputs suffice for an equally spaced qutrit. Bare click timing still leaks.
- [Rail boundary injection](rail/README.md): physical preparation and decoding expose invisible faults. Gauge-preserving, already-encoded transfer with spent-source checks avoids accepted harmful events in its tested boundary model, not unrestricted phase faults or a bare-input encoder.
- [Two-star compensation](diamond/README.md): exact local gate compilation for all 60,032 equal-relaxation pairs. One neutral data digit to the adjacent endpoint, two for disjoint stars, within the architecture stated.
- [Lower-cost balanced code](encoding/README.md): 3552 qutrits at exact (28,28) and max (14,22) check weights. The savings are 694, with a matching lower bound in the boundary-isometric independent disk design class.
- [Abelian-locked matter](matter/README.md): a nonzero plaquette ring survives explicitly locking opposite endpoint fluxes. Generic finite locking loses the scalar second-order return; strict spin one is an exception, not a native selection rule.
- [Binary torus edge packing](extra/README.md): cyclic partitions into nontrivial triangles in dimensions 3 through 8; exact Császár series-subdivision optimum for each residue class of target distance.
- [Virtual loop denominators](ring/README.md): an all-size Catalan proof and an inhomogeneous interval recursion for the distinct-edge term in the latest exceptional recoupling model.
