# Actual toroidal gluing as a reversible quantum process and harmonic Fourier duality

This extends the native Császár/Szilassi `torus_hodge` and `discriminant` packets in research commit [be27c3e3](https://github.com/wilcompute/W33-Theory/commit/be27c3e32468c9d5500d1640bf164fd77505a741). Rather than merely multiply Gauss-sum phases, construct the coherent gluing state, give a finite routed preparation circuit on the genuine incidence geometry, extract its tripartite quantum resources, and calculate an interference/erasure experiment. Separately the weighted Hodge metric gives an exact Fourier transformation of periodic harmonic wavefunctions.

Mathematical context: [Bacher–de la Harpe–Nagnibeda, The lattice of integral flows and the lattice of integral cuts on a finite graph](https://www.numdam.org/item/BSMF_1997__125_2_167_0/) for graph discriminant lattices; [Kapustin–Saulina, Topological boundary conditions in abelian Chern–Simons theory](https://arxiv.org/abs/1008.0654) for Lagrangian gluing data (we do not assert a physical Chern–Simons realization); [Looi–Griffiths, Tripartite entanglement in qudit stabilizer states](https://arxiv.org/abs/1107.1761) for EPR/GHZ normal form; [Kenyon, Spanning forests and the vector bundle Laplacian](https://arxiv.org/abs/1001.4028) for surface matrix-tree context.

## 1. Finite actual gluing group and reversible preparation

Use the same ordered arrangement of 21 primal edges, signed incidence B, 14 face boundaries F, and integer harmonic basis W. Set Z=(B^T_0,F_0,W), G=Z^T Z, where subscript 0 deletes one redundant column. The 21-dimensional cut, dual-cut and harmonic blocks have ranks 6,13,2. The prior exact orthogonal integral index is I=352947. The finite discriminant group D=Z^21/G Z^21 has |D|=I²=124571584809 and bilinear character b(q,q')=q^T G^-1 q' mod1. Its Lagrangian L is image of Z^T modulo G.

The common exponent is 21. Encode discriminant charge as residue r=21G^-1 q mod21. Let M=21G^-1 and A=21Z^-1=M Z^T, integral matrices. Then D=image M, and L=image A, in residue representation. The exact ambient identity (Z^-1)^T G Z^-1=I implies L isotropic. CRT reduction modulo 7 and 3 separates D into vector-space dimensions 12 and 2, L into dimensions 6 and 1. Primal, dual and harmonic coordinate ranks respectively (5,5,2) at prime 7 and (0,1,1) at prime 3.

The executable constructs actual independent charge-generator bases in each block from columns of M mod p, and an image basis for L from actual independent edge columns of A mod p. In these compressed coordinates write Λ_p as the resulting n×r gluing matrix, with n=2r. Let B_p denote the induced nondegenerate discriminant bilinear form mod p: using residue idempotents c7=15,c3=7, the pairing of selected charge-generator columns j,k is (c_p/(21/p)) M_jk mod p. All rank and isotropy checks are exact: Λ_p^T B_p Λ_p=0.

Prepare r input qupits in |+>, n output qupits in |0>. Controlled modular SUMs compute

    |t>|0> -> |t>|Λ_p t>.

A left inverse J_p Λ_p=I erases the input coherently by output-controlled subtract operations:

    |t>|Λ_p t> -> |0>|Λ_p t>.

Each step is a reversible permutation on the full input/output configuration space; the result is the pure uniform subgroup state |L_p>. Their CRT tensor product is the full |L> with 352947 equal amplitudes. No partial trace, measurement or postselection is needed. We verify injectivity, uncomputation and phase consistency of all 117649 + 3 prime-sector input words (their Cartesian product yields every full gluing word), not a dense simulation of the |D|-dimensional Hilbert space.

For an explicit locality model, place one p-level wire at every actual 21 edge, 7 vertex and 14 face node of the incidence graph; adjacency links each edge to its two primal endpoints and its two dual endpoints. Include two extra harmonic registers anchored at edges (0,1) and (0,2), which specify an address frame; these anchors are supplied and are not an intrinsic locally selected reference. Charge output basis generators are assigned to their own vertex/face/harmonic node; source controls to the actual pivot edges. Route each controlled SUM along a shortest incidence path by nearest-neighbor SWAPs to the target neighbor, perform the SUM and reverse the SWAPs. Choose the left-inverse row set minimizing this routing cost over all independent row sets of the compressed output matrix. Computation and reverse routing restore even arbitrary dirty scratch wires. The entire routed linear map is verified on all 44 hardware generator words per prime; this verifies the unitary permutation, not just the zero-ancilla subspace.

    prime 7: 74 nearest-neighbor weighted SUM +220 SWAP (294 operations)
    prime 3: 3 nearest-neighbor weighted SUM +0 SWAP (3 operations)

Seven additional single-qupit Fourier preparations produce the input |+> states. SWAPs are counted as primitive gates rather than decomposed into elementary SUM plus sign operations, and the routing is a finite serial certificate, not optimized depth nor a fault-tolerant physical compilation. No geometrically uniform locality/depth claim under refinement is implied. The raw face/vertex charge transfer Z^T is sparse and local on these incidence edges, but conversion to a compressed discriminant register involves the inverse Laplacian and is not a local single-step operation.

## 2. Three Bell_7 pairs, TWO GHZ_7 states and one Bell_3 on the genuine torus

The actual gluing state is much more strongly structured than a single generic entangled pair. For each prime the local projection of L_p onto every one of its three blocks is surjective, and no nonzero gluing coordinate is supported on only one block (all six statements verified by rank). The reduced density matrix of each block is therefore exactly maximally mixed: tracing the other two blocks kills all off-diagonal words, while equal projection fibres give equal diagonal probabilities. This by itself constrains tripartite entanglement but does not distinguish GHZ from pairwise resources.

At prime 7, the three subspaces of L_7 supported away from one block have respective dimensions (1,1,4). Their sum has dimension 5, leaving one additional full-support gluing direction. Because both shift and phase stabilizers use L_7 (isotropic and half the dimension), the co-local stabilizer union has rank 10 out of 12, predicting two GHZ_7 resources under the tripartite stabilizer decomposition. We do not rely only on this count: the executable constructs explicit local block GL basis transformations and input basis change whose matrix identity yields the following normal form. Let x1,x2,x3,a,b,g be independent field coordinates. The three output blocks become

    primal:   (x1,x2,x3,a,g)
    dual:     (x1,x2,x3,b,g)
    harmonic: (a+b,g).

This is verified as an exact modular matrix identity and independently against every 117649 support word. In detail take the nonzero A–H and B–H gluing directions, rescale their identical one-dimensional H images to match, and subtract them to obtain the distinguished A–B line. Choose a three-dimensional complement in A–B; finally choose one input direction outside the entire co-local span. The resulting per-block bases are invertible; their recorded inverses implement the displayed normal form.

The three x variables are independent maximally entangled Bell pairs between primal and dual. The g variable is an ordinary three-party GHZ state. The a,b plane, uniform on (a,b,a+b), is a Fourier-dual GHZ: apply the finite Fourier transform to each of its three coordinates to yield uniform (-z,-z,z), then negate one appropriate local coordinate or equivalently both others. Thus exactly

    |L_7> locally equivalent to Bell_7(A,B)^⊗3 ⊗ GHZ_7(A,B,H)^⊗2.

For prime 3 the primal block is empty, and rescaling each remaining single coordinate gives |L_3>=Bell_3(B,H). The prime-three gate geometry is particularly direct: the source is actual edge (0,1), and both the first triangular face and first harmonic anchor are adjacent to it. Apply three SUMs, edge→face (+1), edge→harmonic (+1), face→edge (−1), to create the Bell_3 and restore the edge source. In these actual coordinates the prime-three bilinear form is diag(1,2), so the two local quadratic phases are 2x² and x² mod3 and cancel on |x,x>. This supplies a literal three-operation qutrit face–winding interface. The complete gluing state has two genuine, independent tripartite seven-level GHZ resources and four bipartite Bell resources, one of which is a qutrit directly joining the face/dual and harmonic sectors. These are resource decompositions in the explicitly supplied coherent subgroup state, not a spontaneous identification with physical fermion families, photon polarization or particle species.

If the harmonic block is lost, exactly three Bell_7 pairs between primal and dual survive; each GHZ becomes a separable classical correlation, and the remaining dual qutrit becomes mixed. The primal-dual marginal consequently has distillable entanglement and logarithmic negativity both 3 log(7) (in consistent natural-log units), not its full untraced entanglement. No additional bipartite resource can be distilled from separable factors. This provides an operational distinction between face/vertex exchange and a joint genuinely tripartite circulation sector.

## 3. Coherent gluing, arithmetic phase cancellation and wave-particle experiment

The bilinear Fourier transform F_b is finite-dimensional unitary with kernel exp(2πi b(d,d'))/sqrt(|D|). Since L=L^perp, it fixes |L> exactly. This gives two experimentally distinct readout bases:
* charge basis, every measured classical word lies in L;
* Fourier basis, a coherent |L> again has support L, while the incoherent uniform mixture of those same charge words has probability |L|/|D|=1/352947 to pass the L-membership check.

This is an interference witness for coherent gluing which cannot be obtained from the charge count alone. Measuring harmonic information and forgetting it dephases between H labels. The resulting Fourier-L acceptance probability is exactly 1/147: each definite H label is a coset of ker(proj_H), of size |L|/147. Its Fourier support has cardinality |D|/(|L|/147), so the fraction in L is 1/147. The same statement holds for the individual other blocks, inverse respective block order. Mixing identity and complete harmonic dephasing with probabilities λ and 1−λ gives acceptance λ+(1−λ)/147.

Each quadratic block phase is an explicit diagonal Clifford gate at each odd prime, with q_p(x)=x^T B_p x/2. It can be implemented by single-coordinate quadratic phases and two-coordinate controlled phases from the nonzero entries of the recorded B_p matrix. The full primal+dual+harmonic phase operation is the identity on |L>, since every L word is isotropic. This is now an actual coherent cancellation test, not just a product of Gauss-sum phases.

If the harmonic phase operation is omitted, on every L word q_A+q_B=−q_H. Since projection to H is surjective with equal-size fibres,

    <L|U_A U_B|L> = (1/|D_H|) Σ_h exp(−2πi q_H(h)) = −i/√147.
    Return probability = 1/147.

Thus supplying the harmonic phase restores the return probability from 1/147 to 1. The individual block mean phase amplitudes are −i/√16807, +1/√50421, +i/√147. The executable reconstructs the exact cyclotomic polynomials from prime support histograms, verifies each squared amplitude exactly by reduction modulo Φ_21, and checks all prime gluing words have total q=0. The same return probabilities are obtained by Fourier-L projection: the full-L Fourier amplitudes are the constant mean coefficient. Purely primal and dual quadratic data cannot be glued to a Lagrangian subgroup without additional degrees of freedom: their combined order 3·7^10 is not even a perfect square.

An important obstruction: after H is traced out, the U_A U_B phase acts as a scalar on every coherent fixed-H block, so that unitary is **indistinguishable from identity in the entire primal-dual reduced density matrix**. Arithmetic cancellation cannot be tested by only two-sector observables. One can repair the visibility by a coherent harmonic eraser: measure H in its bilinear Fourier basis, retain the outcome, and correct its known character phase on A,B. Since projection L→A⊕B is injective, H label is a linear function of their gluing word. The required character correction exists because the A⊕B bilinear form is nondegenerate and all linear characters on the gluing subspace extend. In coordinates if L_AB=ab, L_H=hh, solve (B_AB ab)^T C=hh^T B_H. This exact right-inverse calculation is implemented and verified for all 7² and 3 Fourier outcomes. Each outcome is uniform by the H marginal. Conditioned on its correction the A,B output is the pure uniform projected gluing state, which exhibits the same phase-return loss 1/147 when q_H was omitted before erasure. No outcome-dependent postselection is required. A recorded harmonic phase or its coherent erasure is thus a testable quantum-resource ingredient in this finite model. It is not a prediction of a new deviation from ordinary single-photon quantum mechanics.

One can also use commuting projector parent H=Σ_j(I−P_X(j))+(I−P_Z(j)), where P_X/P_Z average over powers of the shift by and bilinear phase of each independent gluing generator. They commute by isotropy, their common eigenspace is the one-dimensional |L>, and excitation gaps are integer projector units. This is an exact stabilizer parent in the discriminant registers, not a derived microscopic local Hamiltonian. Shift and phase expressions are not simultaneously guaranteed sparse in the charge labels: inverse Laplacian (and topological register) support matters. The routed preparation above avoids claiming a natural constant-depth realization.

## 4. Orientation obstruction: chiral combinatorial embedding does not select physical sign

Exhaustive enumeration of all 5040 vertex permutations preserving the 14 triangular face sets yields 42 automorphisms, all preserving the supplied oriented triangles; there are zero orientation-reversing automorphisms of this particular triangulation. Nevertheless the mirror convention F→−F corresponds to a sign change in the dual block coordinate, G unchanged; the discriminant quadratic phases are invariant under that sign. The same is true of simultaneous reorientation of edge basis signs, and changing harmonic basis by an integral unimodular matrix is only a congruence consistently mapped on labels. The gluing state, interference witness and resource decomposition do not by themselves distinguish mirror orientations. This is a useful warning: a chiral combinatorial map can support a reflection-blind quadratic quantum process. A physical orientation-selection mechanism would require a separate signed observable or interaction. Arithmetic Gauss phase cancellation (both orientations) is not spontaneous CP violation.

## 5. Genuine weighted Hodge wave transformation, distinct from finite discriminant gluing

The previous Hodge packet derives H*=Q^T H^-1 Q for the two-dimensional primitive winding sectors under **every positive diagonal edge metric**, with Q the integral unimodular intersection matrix (in this basis [[0,1],[1,0]]). This reciprocity is now enacted by an actual finite Fourier unitary on periodic winding wavefunctions. For any positive integer N, define the unnormalized periodic Gaussian amplitude on (Z/N)^2 by

    g_H(x)=Σ_{k∈Z²} exp[-π (x+Nk)^T H (x+Nk)/N].

Define the signed Fourier transform using Q:
    
    (F_Q f)(y)=N^-1 Σ_{x mod N} exp[-2πi x^T Q y/N] f(x).

Poisson summation on Z² gives exactly, because Q maps Z² bijectively,

    F_Q g_H = (det H)^(-1/2) g_(H*).

Proof: sum the periodic Gaussian over all integer z=x+Nk and apply ordinary Gaussian Fourier integration; the Fourier transform of exp(-π z^T H z/N) is N(det H)^(-1/2) exp(-πN k^T H^-1 k). Reindex frequencies k=m+Qy/N using unimodular Q. The prefactor N cancels the finite unitary normalization. Normalized states are paired by the exact finite Fourier transform, no approximation required. This is a concrete weighted wave/circulation duality on the actual Hodge metrics, unlike a mere spectral coincidence. It remains a supplied family of periodic Gaussian states, not derived physical oscillator dynamics. Note also that arbitrary positive edge weights need not define the integral discriminant forms of sections 1–4; the Gaussian identity and the unweighted arithmetic gluing are distinct constructions.

The independent `hodge_gaussian.py` reconstructs actual integral cycle bases and primitive quotient extensions, checks 25 exact rational edge metrics, and evaluates finite Fourier matrices at N=3,7,21,49 (100 cases total). Each image sum is truncated with an explicit positive tail bound: for ||k||_∞=r>K each term is at most exp[-π N λ (r−1/2)²], where λ=det(H)/(2 tr H) is a conservative positive lower eigenvalue bound. There are 8r shell terms and the ratio is bounded by ((r+1)/r)exp(-2πNλr), giving a geometric tail bound. All componentwise Fourier comparisons are within numerical precision (max 1.12e−15, norm residual1.78e−15, maximum estimated truncation bound1.28e−15), and all exact reciprocal metric identities verified. The code additionally checks total position/Fourier Shannon entropy ≥2 log N for all cases. No physical photon preparation or measured uncertainty experiment claimed.

## Replay and boundaries

Run:
    OPENBLAS_NUM_THREADS=1 python glue.py
    OPENBLAS_NUM_THREADS=1 python hodge_gaussian.py

Requires Python, NumPy and SymPy only. `glue.json` includes the exact modular matrices, full finite routed gate lists, normal-form transforms, phase polynomials/histograms and harmonic correction maps. `hodge_gaussian.json` includes all rational metrics and numerical/analytic-tail diagnostics. The gluing finite resource is supplied via Clifford/Fourier operations, not dynamically generated from the underlying torus. The graph's explicit embedding, modular charge registers, anchors, gate model, quadratic phase gates and Gaussian family are modeling inputs. No intrinsic physical wave-particle duality, complete topological phase, new quantum statistic, measurable deviation from QED, or experimentally established TOE claimed.
