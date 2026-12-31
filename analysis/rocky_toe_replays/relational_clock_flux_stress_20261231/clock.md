# Static positive-exchange preparation and microscopic relative-clock spectroscopy

Baseline master a5ac720863ffea80e5bb86b083eb1a8dca666042 (parallel Pass 13160 reservation), previous protected six-qutrit ternary clock and screened qubit entangler. The previous stationary two-clock reference was supplied. This pass constructs an actual positive pair-exchange Hamiltonian whose ground state selects that reference through virtual excitations, proves a nonzero finite-coupling gap, and derives microscopic phase-shifted spectroscopic filters. It also separates exact conserved clock phase energy from bare excitation energy borrowed in preparation.

## 1. Four positive cross-swaps select the maximally correlated ternary history

Each clock's parent is H_C=C_total+P_sym01 as before, with rank-three global-singlet ground P_C and gap one. The residual four constituents act as the real sign-standard S4 module (Young shape 2,1,1). Form two blocks A,B, retain their parents H0=H_A+H_B throughout, and add

    H(g)=H0+gV,  V=Σ_(i=2..5) S_(Ai,Bi)−(4/3)I, g≥0.

There are four positive physical matching exchanges; the scalar can be dropped physically. Pair antisymmetry of 01 in each block is preserved exactly. Let P=P_A⊗P_B, rank nine. Because each local site compresses to maximally mixed in each block, PVP=0. The Fierz identity gives V=2Σ_(i,a) T_Ai^a T_Bi^a. Each traceless fundamental generator on a residual site maps its block singlet to a global adjoint at exact cost three, and commutes with its pair-01 symmetry selector. It follows that H0VP=6VP. Every leading virtual intermediate in this coupling thus has the same physical energy denominator.

The projected bilinear within a singlet obeys

    P_C T_i^a T_k^b P_C=(δ_ab/8) M_ik,
    M_ii=(4/3)I, M_ik=(S_ik−I/3)/2 if i≠k.

Therefore H_eff^(2)=−P V²P/6=−Σ_(i,k) M_Aik⊗M_Bik/12. The six residual swaps sum to −2I on the sign-standard module. Simplifying gives the exact result

    H_eff^(2)=−73 I/108 − (1/24) T,
    T=Σ_(2≤i<j≤5) S_Aij S_Bij.

The latter is the transposition class sum for the diagonal S4 action. The tensor product of the two real sign-standard modules decomposes as 1+2+3+3', and the class sum has eigenvalues 6,0,2,−2 on those four irreps respectively. Thus the second-order energies/multiplicities are −25/27 (1), −41/54 (3), −73/108 (2), −16/27 (3). The unique lowest vector is the normalized invariant |Φ>=Σ_n |n,n>/sqrt(3) in any common real basis, and the splitting to its nearest branch is g²/6+O(g³).

This is not a supplied logical entangler: all four links are actual pairwise physical qutrit exchanges.

## 2. Exact finite-coupling selection, spectral gap and ground-state herald

The full 12-qutrit SU(3) singlet space (Young shape 4,4,4) has dimension 462. Exact symmetry reduction to the two fixed anti-pair selectors leaves 98 states. There are nine bare code states and all other states in this invariant sector cost at least six. We construct the entire physical swap representation (Coxeter checks included) using Young's orthogonal form. The theoretical second-order coefficients, class-sum eigenvalues and virtual-gap identity above all pass.

For finite g the full Hamiltonian commutes with the diagonal S4 action; hence any nondegenerate ground state connected to the lowest branch is invariant, and its projection into the bare code must be exactly proportional to Φ (unique diagonal trivial subrepresentation). This implication is exact, not a fidelity approximation; only the probability of occupying the bare code depends on g.

For a rigorous finite-g certificate let b=16/3 bound ||V|| and v=||QVP||, whose exact square is 50/9 from the second-order spectrum; Q=I−P in the conserved sector. The nine lowest energies are ≤0 by the trial subspace P. The reduced complement has QH(g)Q≥6−gb, and for any low energy λ its Feshbach equation implies |λ|≤g²v²/(6−gb). The second-order Feshbach matrix differs from its actual energy-dependent value in operator norm at most g²r, with

    r=v² [gb+g²v²/(6−gb)]/[6(6−gb)].

The low levels are pinned to the ordered second-order eigenvalues within this error by Schur-complement inertia/minmax, because the complement block is positive for λ≤0 and the Feshbach eigenvalue equation is monotone after subtracting λ. If 1/6−2r>0, the lowest eigenvalue is isolated by at least g²(1/6−2r). Outside the exact nine-state isolated band across the full physical Hilbert space, Weyl/minmax also gives a separation ≥1−gb. The latter protects against other global SU(3) irreps and anti-pair sectors, not only the computational symmetry reduction.

At g=.05 the rigorous ground splitting lower bound is .0001993789, directly calculated splitting .0004197925, bare-code weight .99961309659 and exact conditional Φ fidelity. Other-sector separation ≥.7333333. At g=.01 the computed gap is .00001669389, lower bound .00001500290; bare-code weight .9999845568. The formula does not certify the internal splitting at .1 or .15, although numerical spectra retain unique lowest branches and the full nine-band bounds remain positive. All eight tested ground projections are Φ to floating precision.

Thus passive cooling of the supplied stationary H(g) selects the correlated history without a timed entangling pulse, assuming a bath capable of equilibration. A measurement of both original block Casimirs heralds the exact bare history with the quoted probability. Alternatively a symmetry-preserving slow removal of g follows the unique diagonal-trivial branch; its protected gap against other diagonal-trivial states does not close when the different irreps become degenerate at g=0. Cooling/bath dynamics, projective measurement implementation and actual coupling-removal duration are not supplied or experimentally tested.

## 3. Exact aligned energy selection, and the remaining bare-energy obstruction

Define J_A=S_A23+2S_A45, J_B=S_B23+2S_B45. In each clock these have levels −3,−1,+1. Use reversed energy orientation on B:

    H_run,A=H_A+ε J_A+3εI,
    H_run,B=H_B−ε J_B+εI.

The B energies in the *same* energy label basis are 4ε,2ε,0. All microscopic swap coefficients remain strictly positive on both blocks for ε<1/2 (and a common conservative isolation condition ε<1/6); the sign of the small perturbation does not reverse the total positive exchange. Hence Φ is the desired stationary correlated state of the two physical clocks at total run energy 4ε. With B's ascending-energy labels this is precisely Σ_n|n,2−n>/sqrt(3) from the previous pass.

The actual matching V commutes with both aligned-pair parity operators

    G1=S_A23 S_B23, G2=S_A45 S_B45.

In their simultaneous +1 sector S_A23=S_B23 and S_A45=S_B45 as operator restrictions. Consequently D=J_A−J_B annihilates that entire aligned sector, including all virtual states. This is stronger than conservation only within a logical projection. The 98-dimensional physical invariant sector includes 26 such aligned states, and the unique diagonal-invariant ground lives there. A freely chosen running energy term εD is exactly inert throughout this preparation sector. This is a microscopic conservation of the clock energy-offset resource, not just agreement of final labels.

However H0 itself is not conserved by V: the virtual gap six excitation is precisely the mechanism of the entangling energy. H(g)+εD is the conserved total interacting Hamiltonian. For strict conservation of the *uncoupled full* H0+εD on this aligned sector, any interaction must preserve the zero-H0 subspace, and every bare interblock two-body interaction is scalar there by one-site erasure protection. Thus no such direct two-local interaction can both strictly conserve the full uncoupled energy and prepare entanglement with both blocks held in their ground codes. A compensating auxiliary battery, higher-body terms or virtual dressing is necessary. We use virtual dressing and a bath (or coupling preparation), not claim a closed unitary can cool an arbitrary unknown state into the unique ground.

## 4. Phase-resolved native energy spectroscopy, without assuming a logical measurement gate

On the bare aligned three-dimensional sector, the exact effective matching detector has spectrum −25/27,−41/54,−73/108, all distinct. Its ground projector is precisely the relative phase zero projector, obtainable directly from the physical diagonal S4 class sum:

    P_Φ = P (T−2I)T(T+2I)/192.

The expression is a physical permutation polynomial and P is the bare block-ground spectral projector. It is rank one on the full physical space and commutes with the free matched clock Hamiltonian because Φ is a total energy eigenstate. Translate it by the native B energy evolution at each of three clock offsets. The resulting three exact rank-one projectors resolve the relative phase states on the fixed-energy bare sector. They commute with the total free Hamiltonian, and their sum is exactly the aligned energy resource projector. This defines an energy-invariant joint observable in terms of native exchange permutations rather than an unknown abstract projector; the many-body polynomial measurement circuit is not assumed physically implemented.

We also derive actual phase-shifted *spectroscopic Hamiltonians* rather than stop at the projector. Conjugate H(g) by the native B partial exchanges exp(−i kπ S_B23/3) and exp(−2i kπ S_B45/3). These commute with H0 and the matched parities, so no code or energy-offset sector is changed, and the rotated ground probes have identical gaps. For a cross swap S_AB and its B partner B', the microscopic changed term is exactly

    exp(iθ S_BB') S_AB exp(−iθ S_BB')
      = cos²θ S_AB + sin²θ S_AB'
        + i sinθ cosθ [S_BB',S_AB].

Use θ with its appropriate sign to match the chosen phase offset. Every pair coefficient is nonnegative; the extra oriented three-site term is an explicitly constructed difference of two ordered cycles, not a supplied logical coupling. Six full physical 27-dimensional conjugations check this identity. Thus a static phase-shifted probe can be expressed as two- and three-body microscopic permutation terms. Alternatively one can use native pair-exchange conjugation pulses before and after the unshifted detector; an actual bath/meter is still required for spectroscopy.

The three rotated ground-state filters are not mutually orthogonal on the dressed full space in general; each is a separately selected hypothesis test. On the exact bare aligned history input Φ_j they are unambiguous by the exact conditional projection theorem: filter k accepts iff j=k, with probability p_bare of the correctly matched probe. At g=.05 the physical 98D calculation yields detection matrix with diagonal .99961309659 and off-diagonal <3.8e-24 (numerical zero). An ideal ground-energy readout of the selected static Hamiltonian implements that test. Rejected states need not be nondestructive, so three sequential tests are not claimed equivalent to a single exact three-outcome PVM. The separate polynomial projectors above give the exact abstract simultaneous observable within the conserved resource.

The unshifted real detector cannot distinguish opposite ± phase offsets by expectation: their conjugate states give identical energies −.71759259 at second order. The oriented three-site exchange term above resolves this direction with a microscopic phase setting; a fixed real two-local code-preserving measurement cannot accomplish that. The sign selection, preparation bath and spectroscopy meter remain physical resources; an autonomous strictly two-local meter and clock-generated selection of offsets are not yet derived.

Primary context: SU(N) exchange ladders https://arxiv.org/abs/1803.06326, dissipative entangled-state preparation https://arxiv.org/abs/1011.1441, finite autonomous clocks https://arxiv.org/abs/1607.04591. Standalone verifier passed with NumPy/SciPy. No full physical TOE, closed-system irreversible cooling or clock-origin claim.
