# Selecting a correlated clock vacuum with exact readiness

This follows the exchange-selected star and half-filled Dicke obstruction in `analysis/rocky_toe_replays/exchange_selected_clock_memory_20270102/clock`. The repo also contains the older even-qutrit pair parent in `analysis/w33_pass11615_11619_parent_pairs_constraints.py` (its fixed-pair ground likewise retains a global symmetric occupation multiplet). The issue is not merely fixing a filling sector as an input: can a local Hamiltonian actually select a suitable clock ground, and retain the readiness while correlating the two clocks?

## 1. Exact frustrated two-body Dicke parent classification

Let G be a connected graph of allowed two-qubit interactions and 2 <= k <= n-2. A two-local Hamiltonian on G, not required to be positive or frustration-free, can have the exact unphased Dicke vector D(n,k) as its unique ground state **if and only if the complement graph has an unbalanced bipartite connected component**. Here a singleton is a bipartite component of imbalance one. This is a graph-constrained result, not a no-go for many-body terms, ancilla-entangled ground states, or asymptotic approximations.

Proof: if any H has a unique gapped finite-volume ground D(n,k), then averaging H under global occupation phases preserves uniqueness, because H-E >= gap (I-|D><D|) is preserved by conjugation and averaging. Averaging also with complex conjugation similarly preserves uniqueness and graph locality. Thus suffice to investigate real number-conserving H. Write its diagonal terms as constant + sum_i mu_i n_i + sum_ij V_ij n_i n_j and real off-diagonal terms t_ij (sigma_i^+ sigma_j^- + h.c.). The row sum on a k-subset S is

    f(S) = constant + sum_{i in S} a_i + sum_{i<j in S} b_ij,
    a_i=mu_i+sum_j t_ij, b_ij=V_ij-2t_ij.

The uniform Dicke eigenvector requires f(S) be constant on the k-slice. Comparing S={i}+T and {j}+T with T any k-1 subset outside i,j gives a_i-a_j+sum_{t in T}(b_it-b_jt)=0. Since 1<=k-1<=n-3, replace each element of T in turn. Hence b_it-b_jt is independent of t outside i,j. The resulting four-index identities imply

    b_ij=u_i+u_j,      a_i+(k-1)u_i=c.

For example solve u_1=(b_12+b_13-b_23)/2 and u_i=b_1i-u_1; the four-index identities ensure every remaining off-diagonal equation. The graph forbids b on nonedges, so u_i=-u_j on every complement edge. The solution is identically zero on each nonbipartite component and a free alternating constant on each bipartite component. The complete row-sum nullity is one plus the number of bipartite complement components.

On a Dicke vector of any occupation l, the expected energy is consequently

    E_l = constant + c*l + (l-k)*l*mean(u).

If every bipartite complement component is balanced, mean(u)=0 necessarily. An affine function of l cannot have a strict minimum at interior k. Indeed in the special connected-nonbipartite complement case every Dicke vector is itself an eigenvector of the symmetrized Hamiltonian, with affine energy. For graphs of maximum degree d and n>=2d+3 the complement is connected (if a pair is not complement-adjacent they have a common complement-neighbor), with a triangle (choose a complement edge and a common complement-neighbor). Thus any growing bounded-degree graph with fixed d rules out an exact unique half-Dicke ground even for frustrated two-local terms.

Conversely, if an unbalanced complement bipartite component exists, choose alternating u on it with mean(u)>0, zero elsewhere, and c=-k*mean(u). Form diagonal W with row function f(S)=c*l+(l-k)*sum_{i in S} u_i for occupations l; by the b identity it is supported on allowed edges. In the k-sector W is exactly a scalar. Its Dicke expectation difference at l versus k is mean(u)*(l-k)^2. Take the connected positive exchange Laplacian L=sum_{ij in G}(I-SWAP_ij), with exactly one zero eigenvector per fixed-count sector (the uniform Dicke vector), and a strictly positive finite minimum sector gap g. Then L+delta W has D(n,k) as exact eigenvector. Let w=||W||. For delta*w <= g/4 the complementary block has gap at least g/2 above the Dicke expectation; the two-block variational bound gives E_min(l)>=delta<E_l>-2delta^2*w^2/g. Choosing delta < g*mean(u)/(4w^2) proves uniqueness. For polarized one-dimensional sectors the correction is zero. This is a finite-volume existence proof, not a volume-uniform spectral-gap assertion. In particular a graph with a dominating vertex can select an interior Dicke ground, at the cost of unbounded degree.

The verifier independently computes 747 modular slice ranks (including all labelled graphs on four sites at the tested interior occupations, sparse/complete/random larger graphs through n=14) and verifies the nullity formula. It also constructs and diagonalizes actual non-frustration-free parents using the alternating-complement certificate. This strictly strengthens our previous local-positive frustration-free support theorem in the two-body case.

## 2. Autonomous five-branch selector: no fixed-one-token projection

Take the actual five binary registers of the central-plus-four-address star. Use the *whole* 32-dimensional Hilbert space, with

    H_sel=J sum_edges (I-SWAP) + U sum_edges n_i n_j - mu sum_i n_i,
    J,U>0.

The chemical potential can equivalently be written as positive local empty-record cost plus an irrelevant scalar. Unlike the previous one-token sector restriction, the selected ground is now the one-token uniform W state on an open parameter interval.

To see this, before the chemical term the fixed-k ground is unique by Perron-Frobenius: the negative exchange edges connect the configuration space. The ground is invariant under leaf permutations, so for 1<=k<=4 it is determined by a two-dimensional positive matrix with center empty/occupied, respectively,

    H_k=[[kJ, -J sqrt(k(5-k))],
         [-J sqrt(k(5-k)), (5-k)J+U(k-1)]].

Its trace is 5J+U(k-1), determinant kJU(k-1). For k=1 the lower root is zero with uniform ground and center probability 1/5. Let e_k be the lower root for k=2,3,4; e_5=4U and e_0=0. The exact condition for a unique global one-token ground is

    0<mu<min{e_2, e_3/2, e_4/3,U}.

A simpler sufficient bound follows by e_k>=det/trace:

    mu<min{2JU/(5J+U),4JU/(5J+3U),U}.

At J=U=1 the exact threshold is 3-sqrt(7); mu=1/4 yields selector ground gap 3-sqrt(7)-1/4=0.104248688936, and exact central amplitude probability 1/5. All 28 test cases use full sector ED, not a projection. A common lower bound on J,U extends the sufficient condition to weighted stars with uniform one-token ground. The branch number is supplied and the occupation repulsion plus chemical term are additional local rules. Pure signed SU(2)-invariant swaps alone cannot uniquely select a five-spin state at all, since five spin halves have only half-integer total spin and every ground multiplet is at least a doublet.

## 3. Correlated half-filled clocks without tuning the baseline

The earlier acoustic antialigned bilayer used two *parallel* observables with opposite polarities. Rung correlation necessarily contributes to the product gate and destroys the exact 2/5 baseline. A new escape is to read two mutually anticommuting Pauli analyzer axes on adjacent opposite-sublattice spins of the same cubic antiferromagnet.

Use periodic all-even simple cubic spin-half antiferromagnet H=sum_edges J_ij S_i.S_j, all J>0, and pair each even-z site A with its odd-z neighbor B to create two addressable clock records per cell. Define eta=(-1)^(x+y+z_A) and

    R_x=(I+eta Z_A)(I-eta X_B)/4,
    F_x=Q_x+(I-Q_x) R_x,

where Q is the central selector projector on the independent local star. Z and X are Pauli observables on distinct spins, so R and F are projectors. The bipartite graph has equal sublattice size. The Marshall-Lieb-Mattis finite spin ordering theorem guarantees a unique spin singlet; in particular the total physical occupancy is exactly n/2 in a fixed spin-axis basis, without supplying the independent clock counts. Global SU(2) invariance implies exact one-spin zero means and two-point tensor <sigma_i^a sigma_j^b> = delta_ab C_ij. Thus <Z_A X_B>=0 despite arbitrary correlated spin vacuum. Therefore

    <R_x>=1/4,   <F_x>=1/5+4/5*1/4=2/5,

exactly at every finite size and every positive exchange profile in this balanced bipartite class. More generally two analyzer directions a,b give <R>=1/4-cos(angle(a,b))*<S_A.S_B>/3. For nonzero bond correlation orthogonality is necessary and sufficient for the unchanged readiness. The parallel axis case has <F>>2/5 on our antiferromagnetic controls. This uses the actual anticommuting Pauli directions of a single SU(2) spin algebra, rather than continuously tuning a coefficient. Relative axis selection/readout, the paired cell structure, the conditional payload gate, and the selector occupation costs remain supplied. Total half filling is selected; two independently fixed layer counts are not preserved or asserted.

Nine exact finite spin controls (full space through 16 spins; sector ground solved with sparse ED and total-spin raising annihilation checked) retain orthogonal readout 0.4, while parallel readout ranges 0.4200005359 to 0.5850482534. The selector itself has a proven independent local occupation gap from section 2. A source proportional to F still perturbs both selector and correlated clocks; the exact readiness is an unperturbed-vacuum identity, not a proof of the previous independent-Dicke nonlinear-response coefficient.

Established comparison: [Lieb and Mattis, Ordering energy levels of interacting spin systems, 1962](https://doi.org/10.1063/1.1724276). [Kennedy, Lieb and Shastry, Existence of Néel order in some spin-1/2 Heisenberg antiferromagnets, 1988](https://collaborate.princeton.edu/en/publications/existence-of-n%C3%A9el-order-in-some-spin-12-heisenberg-antiferromagne/) proves ground-state Néel order for the uniform three-dimensional cubic spin-half antiferromagnet. We use that established theorem rather than extrapolating small-cluster spin-wave calculations into proof of finite-spin order.

## 4. Exact infrared weight of the orthogonal readout at fixed microscopic exchange

On the uniform cubic antiferromagnet with N spins and M=N/2 paired cells, define staggered M_z=sum_i eta_i Z_i, M_x analogously, and

    L=sum_cells eta_A (Z_A-X_B),
    T=sum_cells Z_A X_B,
    D=sum_cells eta_A (Z_A+Z_B-X_A-X_B).

Then L=(M_z+M_x+D)/2. The exact one-step z translation flips M_z,M_x but preserves D (eta_A=(-1)^(x+y)); their spectral cross terms vanish in the translation-invariant ground. Spin rotational symmetry makes M_z and M_x orthogonal with equal norm. Also L is odd under time reversal while T is even; the real cross spectral measure vanishes by antiunitary time reversal for real functions of H. Hence the selector-ground compressed, normalized fluctuating gate sum

    w=(L-T)|ground>/(5 sqrt(M))

has variance at least <M_z^2>/(50 M). The rigorous cubic spin-half Néel-order result gives <M_z^2> proportional to N^2 asymptotically for even cubic boxes. Thus ||w||^2=Omega(N). By locality the energy-weighted sum <w|(H-E_0)|w> is O(1), using the double-commutator sum rule for a normalized sum of bounded local observables and bounded-degree interactions. The actual dynamic selector adds a bounded O(1) connected weight because each local selector ground is independent and has positive gap; this cannot cancel the compressed clock contribution.

Consequently **the native clock readiness channel has an infrared mean excitation energy O(1/N) at fixed microscopic spin-half exchange**, with susceptibility at least of order N^2 for this normalized staggered zero-momentum observable. Explicitly for its spectral measure each fixed epsilon>0 has relative spectral weight above epsilon at most O(1/(N epsilon)), and the inverse-energy sum obeys

    chi=2 sum_r weight_r / gap_r >= 2*(sum weight_r)^2 /(sum gap_r*weight_r).

The nine finite ED tests check the decomposition, time-reversal real cross terms, and f-sum versus static inverse-energy inequality by a projected conjugate-gradient solution. For example, 2x2x4 (length-two periodic bonds counted twice) gives order-square 0.3209195440, compressed weight mean energy 2.3492621, susceptibility 0.4360561 versus Cauchy lower 0.2791258 in the finite model's units. The numerical values are finite-size controls; the asymptotic global infrared statement is based on the known Néel-order theorem. This is a rigorous low-energy tower with extensive order-parameter weight, NOT a finite-momentum linear pole, graviton, common light/matter cone, or fixed-volume propagating massless field. Momentum-resolved spin-wave residues and interacting clock response still need to be established.

## 5. Nonlinear classical response remains a falsifier

For classical antialigned spin directions n_A=n, n_B=-n, let the analyzer angle be phi, the rest direction perpendicular to their span, and the source rotate along their equal-weight bisector. Both record values become p=(1+u sin theta)/2, u=cos(phi/2). In the continuum pure-angle sector with harmonic theta and our selector normalization,

    N=1+u sin theta+(u^2/2)sin^2 theta.

Rescale Phi=u theta to fix the far-field linear coefficient. Then N=1+Phi+Phi^2/2-Phi^3/(6u^2)+... . The orthogonal analyzer yields cubic -1/3, while the isotropic Schwarzschild comparison has +1/4 in the same conditional convention. Hence the readiness repair recovers the same conditional weak beta but cannot fix the third coefficient for *any* analyzer angle with nonzero coupling. No identification of the quantum AF response with this classical angle formula is made.

Replay `python autonomous.py` (Python, NumPy and SciPy). Frozen JSON adjacent. All numerical quantities are model diagnostics, not physical values of Newton's constant or a solved gravitational action.

## 6. Nonzero-momentum Ward bound in a rigorously ordered quantum clock

The finite singlet result does not select a macroscopic orientation. Select the thermodynamic AF phase by an infinitesimal staggered field `-h sum eta_i S_i^y`, taking volume first and then h to zero. [Koma and Tasaki, PRL 70, 93 (1993)](https://doi.org/10.1103/PhysRevLett.70.93) establishes that this quasi-average has nonzero spontaneous staggered magnetization given the known long-range order. The field is an orientation selector, not a new interaction retained in the limiting Hamiltonian.

The remaining spin rotation symmetry about y makes both transverse means zero. A global spin rotation to z-pinning (as in the verifier) makes the Hamiltonian real; its unique finite ground can be real, and the commuting distinct-site product X_A Y_B is purely imaginary. Its mean is therefore zero, and the **exact baseline 2/5 survives even in the symmetry-selected ordered branch**, not just the finite singlet. All six extra field/momentum finite ED tests verify this.

Let Fbar=1/5+(4/5)R be the selector-ground compressed gate (exact on the input ground). Define A_k=M^(-1/2) sum_cells exp(i k.r_A) Fbar_x, and B_k=N^(-1/2) sum_i exp(i k.r_i) S_i^x for y-order and analyzer pair Z_A, X_B. B is the generator about x; its commutator with the first linear term gives Y_A. The other linear term commutes and the mixed longitudinal-transverse product has zero expectation by residual U(1). Hence the exact finite identity is

    C=<[A_k,B_-k]>=i m_A/(5 sqrt(2)),
    m_A=M^(-1) sum_cells eta_A <Y_A>,

independent of k; the staggered field and uniform host identify m_A with the nonzero staggered order. Normalized positive spectral first moment f_B is half the double commutator <[B_-k,[H_h,B_k]]>. Because each exchange bond commutes with S_i^x+S_j^x, its double commutator contains the exact phase-difference squared |exp(ik.r_i)-exp(ik.r_j)|^2 times [S_i^x,[h_ij,S_i^x]]/N. The latter operator norm before the normalization is <=3J/4. The field contribution is bounded by h/4 after the half-factor. Thus

    f_B <= 3J lambda(k)/8+h/4,  lambda(k)=2 sum_a (1-cos k_a).

For symmetrized f_A (averaging k and -k), each local term overlaps at most two gate cells, so the bounded-local commutator estimate gives f_A <=36J+2h on the 3D cubic graph. The norm bound is deliberately conservative. Define chi_A as twice the symmetrized inverse-energy moment of the connected A spectral measure. The spectral Cauchy inequality on the two terms of the commutator gives |C| <=2 sqrt((chi_A/2) f_B), equivalently

    chi_A >= |C|^2/(2 f_B).

If the entire connected A spectral measure is supported at energies >=delta, then chi_A/2 <= f_A/delta^2 and so

    delta <= 2 sqrt(f_A f_B)/|C|.

These finite-volume identities and inequalities do not assume linear spin waves. In the ordered thermodynamic-then-h-to-zero limit they provide an inverse-k^2 lower static-response bound and force nonzero-momentum spectral weight at or below an O(|k|) scale (under the usual ordered momentum-response limit, or a wavepacket formulation). For k fixed nonzero, the estimates persist uniformly in box size as h tends to zero; they alone do not give a lower bound linear in |k| or a quasiparticle pole. Six finite momentum/field controls through 16 spins verify the commutator to 2.8e-17 and check both energy-weight and inverse-energy inequalities. For the 2x2x4, h=.1, k_z=pi/2 case, m_A=.3906823390, chi_A=.1292235640 versus conservative lower .0090355711.

An independent rigorous acoustic comparison is [Koma, Dispersion Relations of Nambu-Goldstone Modes, arXiv:2105.04970, Theorem 2.1 and Section 6](https://arxiv.org/abs/2105.04970), for precisely the cubic Heisenberg antiferromagnet under nonzero spontaneous staggered magnetization. It gives positive lower/upper velocities multiplying |p| for the *mean energy of energy-filtered transverse-spin wavepackets* near zero and the antiferromagnetic wavevector; it does not claim every spectral contribution is a sharp particle pole.

The present gate has an exact connection to those transverse spin operators, not merely a similar host spectrum. In z-pinned notation R=(I+eta X_A)(I-eta Y_B)/4, the linear transverse part is odd under a pi rotation about z, and the two-spin transverse product term is even; their spectral overlap vanishes. For real cosine momentum wavepackets the X and Y linear terms have real and imaginary matrix entries respectively in the real Hamiltonian representation, so their real spectral cross contribution vanishes. The X_A partial-lattice staggered Fourier sum decomposes into half the full staggered X wavepacket plus half its doubled-cell alias (opposite z translation character under the exact combined translation and pi spin rotation about X). For wavepackets supported sufficiently close to zero reduced momentum, including their opposite momenta, these symmetry characters distinguish staggered and alias terms. The corresponding filtered transverse staggered contribution therefore cannot be cancelled by the other gate terms. This supplies a rigorous fixed-finite-spin host with acoustic-scale readout weight and exact baseline; the selected axis relation, nonlinear metric law, and actual common propagation cone still remain open. In particular neither the Goldstone wavepacket statement nor our response inequality identifies this scalar readout with a transverse spin-two graviton.
