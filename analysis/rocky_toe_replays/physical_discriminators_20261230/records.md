# Non-Abelian Heawood curvature from active temporal records

**Status.** Exact finite-graph identifiability plus a simulated coherent-hopping experiment. No claim of Yang–Mills dynamics, autonomous phase references, or a relativistic non-Abelian Wilson nondemolition measurement.

## Context

Prior Rocky packet response_signs_20261230/extra.md showed that 28 Heawood hexagons span the complete Abelian cycle lattice integrally, and that phase-cycled population readout recovers oriented U(1) flux. Parallel Pass 13151 (136acf3f) develops local size and shape relaxation, curved blocks on a supplied de Sitter background, and entanglement area calibration. The present result is a distinct operator-level statement for supplied matrix-valued transport: ordinary scalar local curvature or area cannot determine noncommuting holonomy.

Established context: Loll, [Independent SU(2)-loop variables and the reduced configuration space](https://doi.org/10.1016/0550-3213(92)90200-U); Watson, [Solution of the SU(2) Mandelstam Constraints](https://arxiv.org/abs/hep-th/9311126); Chen et al., [Non-Abelian gauge field optics](https://doi.org/10.1038/s41467-019-10974-8) experimentally extract matrix holonomies by interference; Beckman et al., [Measurability of Wilson loop operators](https://doi.org/10.1103/PhysRevD.65.065022) identify relativistic obstructions to spacelike non-Abelian nondemolition measurements. Our finite, sequential probe concerns neither destructive field measurement nor that spacelike nondemolition problem. The general Wilson trace reconstruction methods, quaternion invariant theory, and phase cycling are established; the exact native free basis and explicit short-time population-only tests are the project-specific content.

## 1. Eight native hexagons generate the actual free fundamental group

Use Heawood edges sorted (i,7+(i+d)%7), d=0,1,3, with i=0,...,6. Lexicographic Kruskal's tree leaves chords with zero-based edge indices 7,10,13,14,16,17,19,20. Name their forward oriented transport X1,...,X8 and let tree transport be the identity after a rooted gauge transformation. Enumerate 28 unoriented simple hexagons by the deterministic DFS in records.py. The following eight cycles, rooted by tree stems from vertex zero, are a free-group basis, not merely an integral homology basis:

    cycle index   chord word in traversal order
         8             1
         9            -2
         0             3
         2             4,1
        12             5
        11             6
         4             7
         6             8

Proof: collapsing the tree reduces every cycle to its free word in the eight chords. Write the measured rooted transports as W1,...,W8 in the listed order. With path product convention (later step multiplies on the left), W2=X2^{-1}, W4=X1 X4, and Wi=Xi otherwise. Thus X2=W2^{-1}, X4=W1^{-1}W4. These substitutions are elementary Nielsen moves and their explicit inverses, proving that the eight hexagons freely generate pi_1 of the GRAPH, of rank 8. This is stronger than an 8x8 unimodular pencil in abelianization, which alone would not prove free generation. Exactly 7 of 8 chosen cycle bases are already at vertex zero and the remaining base is vertex 1 reached along tree 0,8,1. For arbitrary compact gauge group, these eight rooted matrix holonomies reconstruct all link transports up to local gauge, residual common root conjugation. Every other hexagon is then an ordered product of these same matrices and inverses. This supplies 20 redundant consistency checks. They are not a 3-cell Bianchi identity: Heawood as a graph has no 3-cells, and assigning faces changes its fundamental group.

## 2. Matrix phase-tag tomography

On the 14-vertex graph, each site supports d internal modes. Assume Hermitian block hopping H[j,i]=h_ij G_ji, G_ji unitary, h>0, H[i,j]=H[j,i]^dagger, no on-site term. U=exp(-itH), V=exp(-2itH). Prepare internal density rho at vertex i. Two site phase tags e^(i alpha), e^(i beta) at k,l between the two propagation intervals, with no internal measurement, followed by total position readout j, give

    A_m=V[j,m]U[m,i],
    C(rho)=(1/9) sum_{a,b=0..2} p(2pi a/3,2pi b/3) exp(2pi i(b-a)/3)
           = Tr(rho A_l^dagger A_k).

The ordering is essential: C is the coherent Fourier coefficient of a real population probability. It is not a traced product of commuting scalars. On a hexagon (i,k,a,j,b,l), opposite vertex paths are three edges, and girth six makes each remaining two-hop branch unique. Thus

    A_k=2 i t^3 P_A+O(t^5), A_l=2 i t^3 P_B+O(t^5),
    C/(4 t^6 product_cycle h_e) -> Tr(rho W_i),

where W_i=P_B^dagger P_A after stripping link magnitudes. For a tree path root→i, obtain a consistent preparation frame by conditioning position at successive short-time hops (without spin collapse). The successful Kraus product is scalar t^length times the tree unitary T_i plus relative O(t^2), so the normalized prepared state tends to T_i rho_root T_i^dagger. Hence phase cross reads Tr(rho_root T_i^dagger W_i T_i). The experiment uses one trusted root internal frame, not independently calibrated spin bases on all vertices. Site gauge changes transform preparation at root and endpoint together and cancel exactly even at finite time. Tree postselection must count losses; its probability scales t^(2 length). For the one required stem of length two this adds t^4 overhead atop the final hexagon t^6 signal. No arbitrary hidden time calibration is inferred.

A spanning family of d^2 density preparations determines every matrix entry of a general complex Wilson matrix by linear inversion of the complex expectation. For d=2, use rho_(±z),rho_(+x),rho_(+y); if the resulting complex expectations are q0,q1,qx,qy then W=aI+(qx-a)sigma_x+(qy-a)sigma_y+((q0-q1)/2)sigma_z with a=(q0+q1)/2. Eight chosen cycles require 8*4*9=288 conditional population settings per time, plus magnitude and preparation calibration. Full intermediate position dephasing with probability delta multiplies C by 1-delta. The same even-power Taylor structure gives Richardson [4f(t/2)-f(t)]/3 = W+O(t^4); polar projection restores unitarity before chord inversion. Neither this projection nor the leading asymptotic formula makes finite-t measurements exact.

## 3. Spin-frame-free SU(2) reconstruction via at most 27 scalar traces

Unlike a U(1) phase, one SU(2) trace cannot determine a matrix in a common root frame. Let Wi=a_i I-i v_i.sigma be unit quaternions. The half trace of Wi gives a_i and the length |v_i|=(1-a_i^2)^(1/2). The half trace of WiWj gives dot product d_ij=a_i a_j-tr(WiWj)/2. The half trace of WiWjWk gives

    a_i a_j a_k - a_i d_jk - a_j d_ik - a_k d_ij
      - (v_i cross v_j).v_k.

Choose a nonzero anchor i; measure all r-1 pairs with i. If all v_j parallel no other probes required and their signs are determined. Otherwise choose j with maximum nonzero residual perpendicular length. The two anchors define an oriented canonical frame: v_i along +x, v_j with positive y component in xy plane. For every k not i,j, measure pair (j,k) and triple (i,j,k). These determine its x,y,z components uniquely: x=d_ik/|v_i|, y=(d_jk-v_jx x)/v_jy, and z=oriented volume/(|v_i|v_jy). All scalar words are thus known up to proper SO(3) rotation, exactly SU(2) conjugation. Singular rank zero and rank one cases reduce naturally without dividing by zero. The full-rank count is r+(r-1)+(r-2)+(r-2)=4r-5, which is 27 for r=8. The 21 single/pair quantities for r=8 are continuous coordinates for the generic dimension 3r-3=21; the 6 triple queries select the otherwise undetermined signs of perpendicular components. This is a sufficient adaptive query budget, not a proof of optimality or uniform robustness near collinear anchors.

Even ALL single and pair traces fail to determine a rank-three tuple up to simultaneous conjugation. Example Wi=-i sigma_i for i=1,2,3, versus W'i=+i sigma_i. Each single and pair trace agrees, yet half trace W1W2W3 equals -1 and its reflected family's +1. Reflection of all three quaternion vectors has determinant -1 and cannot be attained by one SU(2) rotation. This gives a sharp orientation-sensitive higher-order record beyond any pairwise scalar diagnostic. In rank <=2, reflection across the orthogonal complement can repair orientation, so that particular ambiguity need not exist.

To read scalar trace words without a spin basis, one may send a maximally mixed internal qubit through a supplied coherent control rail which applies the concatenated based loops in one branch and the identity in another. The final balanced control population is [1+Re tr(W)/2]/2 (SU(2) traces are real). This is a sequential interferometer, not a claim of control-free or instantaneous measurement. The native phase-tag experiment establishes individual BASED matrix holonomies with a trusted root preparation frame; the ideal controlled-loop rail for scalar multiword tomography is an additional supplied control, and concatenated words were checked algebraically, not simulated as a complete new optical circuit.

## 4. Actual executable checks

Run OPENBLAS_NUM_THREADS=1 python records.py. Four random independent SU(2) connection and positive hopping fields (all 21 links random, not artificially set to tree gauge), actual 28x28 Hermitian evolution at t=.12,.06,.03. Each of all 28 hexagon holonomies verified against its collapsed word. Each of eight basis cycles undergoes four state preparations and nine population settings, independently repeated for original, gauge-rephased, and partially dephased dynamics, 10368 calculated probability settings. Exact gauge residual under jointly covariant root preparations is <3.07e-15 including exact loop words (finite-t Fourier invariance separately asserted); dephasing cross-term residual <1.30e-20. At t=.03 worst raw Frobenius Wilson matrix error .01079521; extrapolation improves to .0001499694. Worst raw chord error .00303653, extrapolated .0000615165. Scalar reconstruction tests generic, central, collinear and planar controls, reproducing 2000 randomly selected ordered products including inverses through length 12, max half-trace residual 7.22e-15. Generic query count 27. Explicit reflected quaternion triads give exactly -1 and +1 triple traces.

The central insight is that coherent operational records can reconstruct **noncommuting** orientation, not just scalar flux. The primitive exchange must still supply its internal representation, gauge-invariant measurements, orientation reference, and autonomous controls. A physical geometry cannot be inferred solely from the observed scalar areas or second-order correlators; deciding whether the underlying interaction predicts these Wilson-word relations independently is the next task.


## 5. Separate true cubical 3-cell Bianchi witness

To distinguish the Heawood graph consistency from a genuine supplied 3-cell, consider one cube (vertices integer bit labels 0..7, edges single-bit flips). Tree parent clears the highest set bit; its five collapsed chords in order are (2,3),(4,5),(4,6),(5,7),(6,7). Root each of six square plaquettes via that tree. Face traversal words (axes 0,1,2; each lower then upper plane) are [-3],[-4],[-2],[1,-5],[-1],[2,4,-5,-3]. The inward-oriented based boundary traversal order is (1,-6,-3,-2,5,4), where minus means inverse. Concatenating these exact words freely reduces to empty. Thus for any group, in our later-on-left product convention,
    
    W4 W5 W2^{-1} W3^{-1} W6^{-1} W1 = I.

This is a discrete non-Abelian Bianchi identity, including tree parallel transport to one frame and order; it is a kinematic identity on a supplied cell, not field equations. It is not valid in general for arbitrary permutations or plaquette matrices in independent gauges. The verifier tests 20 random SU(2), SU(3), SU(4) connections in tree gauge per family, largest Frobenius closure residual 4.34e-15. Conjugating only the first rooted plaquette by an independently sampled matrix leaves all six Wilson traces unchanged (max discrepancy 1.73e-15) yet violates Bianchi; minimum resulting closure error .6505 across the 60 comparisons. This altered tuple cannot come from a consistent cell connection in the declared root frame. Hence a collection of scalar Wilson areas cannot even certify the local Bianchi identity, while matrix temporal tomography can test it. For lattice spacetime curvature one must still supply the local cell complex, group transport and continuum convergence; this does not derive curvature from records alone.
