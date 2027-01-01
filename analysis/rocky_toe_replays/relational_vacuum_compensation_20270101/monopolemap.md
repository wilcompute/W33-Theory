# Global E6 circle/height homotopy: the first monopoles are not eliminated by the second connected breaking

This is an independent exact application of the prior order-three alignment census (toruscensus.py) to the specific 20 aligned twists in the user's two-height model. Grand-unified monopole topology is established physics; see [Lazarides and Shafi, Monopoles, strings, and necklaces in SO(10) and E6](https://link.springer.com/article/10.1007/JHEP10%282019%29193), [Triply Charged Monopole and Magnetic Quarks](https://arxiv.org/abs/2101.01412), and [Tong, Line Operators in the Standard Model](https://arxiv.org/abs/1705.01853). We do not claim novelty for the abstract GUT defect classification. The project-specific result is the exact embedding-induced homotopy map for all selected twists, which directly constrains the parallel circle-vacuum cosmology.

Take simply connected compact E6, the circle order-three trinification subgroup G1, and the connected final subgroup H selected by two mutually nonmerging fundamental weights. Use the actual integer 27 weights and 72 roots (metric dot/9), recover six simple coroots, and enumerate all 729 torus 3-torsion points; retain the same 20 winning light histograms as toruscensus.

For each, the phase-neutral root system splits into three A2 blocks. The 27 weights evaluated on the three A2 center generators give an exact order-three central kernel, so the connected image is G1=(SU3^3)/Z3 (the sign of individual center coordinates depends on root convention). The final neutral roots orthogonal to both heights split into A2 and A1. Hypercharge is the primitive integral E6 coroot direction orthogonal to both heights and all surviving roots. As before H=(SU3×SU2×U1)/Z6.

## The map between the covering groups

A minimal loop generating pi1(H)=Z lifts to SU3×SU2×R and terminates at the generator (a,b,1) of the central kernel with U1 coordinate 1/6 of a full turn. Its literal endpoint cocharacter in the E6 torus is

    v = a (alpha1+2 alpha2)/3 + b alpha_weak/2 + Y6_coroot/6.

Here the two color simple coroots define the triality convention and a,b are the exact center coordinates found by enumerating all 27 phases. Every weight pairing with v is integral, proving it closes in E6. Express the same vector in the six simple coroots of G1. For the first aligned twist the coefficients are

    (1/3,-1/3,-2/3,-1/3,1/3,2/3).

Its image modulo the coroot lattice is nontrivial of order three, so this loop gives a generator of pi1(G1)=Z3. The entire exact root-weight calculation passes for all 20 alignment cases, with either sign convention. In particular the inclusion map pi1(H)→pi1(G1) is **reduction modulo three**, up to orientation.

## Connected vacuum topology

For compact Lie groups pi2=0. With simply connected E6 the first and full symmetry-breaking cosets obey pi2(E6/G1)=Z3 and pi2(E6/H)=Z. The long exact sequence for H→G1→G1/H contains

    0 → pi2(G1/H) → Z → Z3 → pi1(G1/H) → 0.

The exact embedding above therefore gives pi2(G1/H)=3Z as a subgroup of final charge Z (abstractly Z), and pi1(G1/H)=0. In a connected symmetry-breaking interpretation:

* first-stage monopoles carry Z3 topology and survive in the final integer-charge sector modulo three;
* second-stage monopoles carry three units of the final minimal topological charge;
* no topologically forced stable strings arise from this connected second quotient to confine away all the first-stage topological charge.

This agrees with established E6 monopole analyses and is a project-specific check of the actual alignment. It does not infer monopole production rates, masses, inflation, confinement dynamics or observed magnetic charge. The Wilson-line stage on a physical compact circle can have additional configuration-space and boundary conditions not modeled by the simple homogeneous coset. Disconnected residual components and later electroweak transitions are not included. In particular the resulting monopole issue is a constraint on the parallel cosmology, not proof of primordial overabundance.

Replay python monopolemap.py. All cocharacter and center-lattice tests are exact.
