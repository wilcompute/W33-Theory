# Native optical exchange clock: exact parent locality, protected coherent history, and coupled cooldown dynamics

## Prior substrate and scope

This extends `exchange_cayley_20270101/outside/{optical_codes.py,parity_clock.py,README.md}` and `exchange_cayley_20270101/clock/{cooldown_parent.py,reciprocal_braid.py}` on master. The previous all-order uniform parity-field theorem required a flat outer projector. Its 49 ordinary minimum-support check parents split at fourth order. Here we replace that projector by **ordinary independent check penalties selected for a different exact symmetry**, show their minimum possible maximum support in a strong variational sense, and realize the check constraints by autonomous pair-gate propagation through an ancillary clock. We then protect an *arbitrary* coherent clock state as the gauge factor of a subsystem code, and explicitly couple that clock to the weighted cooldown/Fibonacci clock with a dynamical rate. The physical Cayley cell construction and the 21 edge / 28 optical theta omission codes are prior results, recomputed with the copied unchanged `optical_codes.py`.

Targeted repository search on the Windows remote master included `git grep -in -e 'parity-field' -e 'parity field' -e 'signed flip' -e 'stoquastic' origin/master -- '*.py' '*.tex' '*.md'`. It located notably the preceding flat field obstruction, December Golay subsystem PF ground construction, code convolution translation symmetry, and history-law clock constructions. Their methods are credited. General antecedents include [Knill–Laflamme, QEC](https://arxiv.org/abs/quant-ph/9604034), [Kribs–Laflamme–Poulin, operator QEC](https://arxiv.org/abs/quant-ph/0412076), [Bravyi–DiVincenzo–Oliveira–Terhal, stoquastic local Hamiltonians](https://arxiv.org/abs/quant-ph/0606140), [Bravyi–Terhal, stoquastic frustration-free Hamiltonians](https://arxiv.org/abs/0806.1746), and the standard history-state Hamiltonian technique [Aharonov et al.](https://arxiv.org/abs/quant-ph/0405098). The general QEC and spectral arguments are established methods; the new results are the native flip-translation groups, minimum-support parents, concrete fault-audited loop compilations and rate-coupled architecture. No exhaustive novelty audit is claimed.

## 1. Parity-flip label translations repair the nonflat Hamiltonian

In each of the eight physical Cayley blocks, the rank-two spectator vacuum admits effective Majoranas zeta_i, eta_i and local even parity Z_i = i zeta_i eta_i. Use total parity minus one, as before. A signed stabilizer monomial c in R = Ann(W), with W an allowed edge or optical theta omission, flips parity-basis bits in the subset

    f(c) = c_zeta XOR c_eta.

The larger stabilizer space is C_A direct sum C_B, where the two [8,4,4] binary codes intersect in {0,255}. Thus the kernel of this flip map restricted to R is exactly {identity,total parity}. In the fixed odd sector every flip has precisely two signed stabilizer representatives whose actions coincide (they differ by the +1 signed total parity stabilizer). Let F=f(R), dimension 7-r, r=dim W. Then F acts freely by translations on parity configurations. The 128 odd configurations partition into 2^r orbits of equal size 2^(7-r).

The omitted syndromes have representative free parity quartets M_j, j=1,...,r, independent modulo the fixed total parity. Assign to chart site i its membership vector L_i in those quartets. Each of the 2^r labels occurs 8/2^r times, and an odd bit configuration z has logical parity-sector label

    l(z) = XOR_(occupied i) L_i .

Explicitly F = {f: parity(f)=0 and l(f)=0}. Thus for each a in F2^r any permutation pi_a of chart sites taking label b to b+a gives

    l(pi_a z)=l(z)+a     for odd z.

Choose shared within-label slot orderings so that these pi_a form a genuine translation group. This is an algebraic symmetry of the parity flip supports, not an assumed new automorphism of the underlying Heawood point-plane geometry.

Given any independent signed check generating set modulo total parity, the stabilizer signs are a flat phase connection on each free flip orbit. For z=z0+f define |z>_g by acting on |z0> with the unique signed stabilizer representative of f, modulo total parity. Then signed checks act as pure permutations X_f in this gauge. This is exact; no numerically guessed phases are used.

For each of all 49 codes we search over the within-label slot orderings and complete orbits of nonzero flips whose minimal physical-cell representative has weight at most five. Dynamic programming over generated binary subspaces minimizes summed cell support within those constraints. We find:

    r=1, 21 edge codes: 6 independent checks, cell weights 4,4,4,4,5,5; total 26;
    r=2, 28 theta codes: 5 independent checks, cell weights 4,5,5,5,5; total 24.

Total odd parity is separately fixed. The 5-cell checks have eight effective Majorana factors; the 4-cell checks have four. For r=2 the four pair flips act within the four two-site labels; the transversal flips one site of each label. In the r=1 case there are three two-element flip orbits. Equal unit check strengths give

    H(h) = sum_j (I-S_j)/2 - h sum_i Z_i.

After the exact orbit gauge, the off-diagonal transitions are -1/2 times these independent flip moves. The diagonal field depends only on Hamming weight. Each pi_a therefore gives an **exact entire-matrix intertwiner between all 2^r logical sectors at every real h**, even though the signed physical checks themselves need not be chart-permutation symmetric. Each sector has a connected hypercube transition graph. Perron–Frobenius then gives a unique ground within each sector for every finite h. The full odd-sector ground has precisely multiplicity 2^r and all sector spectra coincide. No flat spectrum of check violations is imposed.

The all-49 certificate independently constructs the signed 128-dimensional Majorana matrices, gauges the signs away by exact Gaussian-integer propagation, and verifies every intertwiner. 392 field cases at h=0,.01,.05,.1,.5,1,4,-4 confirm the whole replicated spectrum. At h=.05 the edge gap ranges .95066494 to .95096622; the theta gap is .90451149. Here the ordinary h=0 penalty gap is one. We do not assert equality with the earlier four-dimensional flat-projector cyclic oscillator; these nonflat blocks are 64 or 32 dimensional.

## 2. A sharp obstruction to lower-degree data-only parents

The support reduction is optimal in a stronger sense than a minimum stabilizer-check search. Let R_k be the span of total parity and all stabilizer monomials of the chosen R with support on at most k cells. The exact ranks for all cases are:

    k                  0..3     4       5
    edge rank            1      6       7
    theta rank           1      4       6

Let rho_R and rho_Rk be the normalized projectors associated with R and R_k. Their expectation on every monomial supported on at most k effective cells is identical: it is the stabilizer sign if that monomial belongs to R (in which case it is in R_k by construction), zero otherwise. Hence all their k-cell marginals agree. If *any* Hermitian Hamiltonian which is a sum of terms of at most k-cell support has precisely R as its ground space, its ground energy expectation in rho_Rk is the same. Since the Hamiltonian minus ground energy is positive, every state in the support of rho_Rk must then also be a ground state.

At k=4 the required larger ground dimension is 4 instead of 2 for edge codes; 16 instead of 4 for theta codes. At k<=3 it is the entire 128-dimensional odd sector. Therefore no data-only Hamiltonian with maximum interaction support four cells can select precisely these codes, even allowing noncommuting terms, arbitrary signs and no frustration-free assumption. This extends to original physical Cayley cells by compressing each term into the fixed product spectator vacuum; its effective support cannot grow. A mediator fixed in a common product state with the code cannot evade the same variational argument. An entangled history mediator can.

## 3. Spectral protection is not full quantum error correction under the field

The preceding exact replicated energy spectrum does not imply a dressed code still corrects all one-cell errors. For any independent-penalty parent here, let n_i be the positive violation energy incurred by Z_i on a code state. At first order in uniform h, the perturbed ground isometry can be chosen

    psi -> psi + h sum_i Z_i psi/n_i + O(h^2).

This follows from the ordinary gapped spectral-projector perturbation formula: a single Z_i changes syndrome and the violated-check count is independent of the logical state. Every native edge and theta code has a weight-four effective Majorana logical monomial on three cells, necessarily consisting of a parity Z_i at one cell and two single Majoranas on separate other cells. Write it as E Z_i (up to phase), where E is the product of two correctable one-cell errors. Both are even Hermitian up to phase and commute. Exactly one j can have E Z_j in the normalizer: if two did, their product would put the two-cell Z_i Z_j into the normalizer, impossible by original correction and absence of support-two stabilizers. Thus the first-order nonscalar compression of E in the dressed code is

    (2h/n_i) P E Z_i P + O(h^2).

It is nonzero. The argument applies also to a flat parent with the same finite positive single-error excitation energies. The new exact certificates find n_i=1 for an explicit witness in every one of our symmetric parents, hence a leading KL deviation of 2|h|. Direct ED at h=.01 gives max deviation (operator norm after subtracting scalar trace) .0199933--.0199964 for edge codes and .02000699 for theta codes. This is a rigorous small-field obstruction and a numerical finite-field diagnostic, not a general bound on logical fidelity or a proof every nonzero field fails for every possible Hamiltonian.

## 4. Two-cell pair gates plus a physical clock evade the parent-locality obstruction

For each of the independent signed checks S_j, decompose its Majorana monomial into four pair-gate operations U_{j,1}...U_{j,4}, padding with identity as needed. Every nontrivial gate is i times two effective Majoranas, hence an even unitary supported on at most two physical cells. A final global sign makes its ordered product exactly S_j. The actual monomial identities are verified in the sparse Clifford algebra. Let a single clock token move on joined four-edge loops, all sharing anchor zero. For each edge a -> b with gate U_{ba} use the positive propagation term

    h_ab = |a><a| + |b><b|
           - |b><a| U_ba - |a><b| U_ba^dagger .

The graph has 19 vertices / 24 edges for edge codes and 16 /20 for theta codes. Each term moves the clock token conditional on a two-cell even gate (whole-cell zeta/eta operators, not elementary individual physical Majoranas). In a single-excitation clock register one can view the clock token move itself as a number-conserving hopping operation. Its graph and conditional gates remain supplied.

Along each loop define W_x as the ordered prefix product from the anchor. A controlled frame change |x> psi -> |x> W_x psi turns all but the closing edge into identity-clock hopping. Each closing edge has the exact S_j holonomy. Thus on the original code P, all holonomies are +1 and the propagation Hamiltonian reduces exactly to the unweighted clock graph Laplacian. On any other simultaneous signed stabilizer eigenspace in the odd parity sector, at least one loop has holonomy -1. The signed graph Laplacian is positive and has strictly positive ground energy because a zero-energy state would have constant transported values on every edge, inconsistent with that holonomy. The complete ground space is the entangled history

    |Psi(psi)> = 1/sqrt(K) sum_x |x> W_x |psi>,   psi in code.

No bare five- or eight-cell outer penalty appears. The full selected physical spectators can be retained because the effective Majorana pair gates commute with the prior physical spectator Hamiltonians.

For any real diagonal potential u_x on clock vertices, the clock graph with all + signs has a unique positive ground amplitude vector. A signed sector with a - loop has strictly higher energy: replacing a vector by its entrywise modulus cannot increase any edge energy or change diagonal potentials, and equality in the resulting variational inequality requires phases parallel on all edges. The strictly positive unfrustrated ground cannot meet a nontrivial holonomy. The exact selected history thus generalizes to arbitrary clock-only onsite potentials and weighted positive amplitudes. They change the distribution of exchange records without forcing logical state selection.

### Elementary gap certificate

For a connected unweighted graph of n vertices, any mean-zero v satisfies

    n sum_i |v_i|^2 = sum_(i<j) |v_i-v_j|^2
                   <= n(n-1)^2/2 * sum_edges |v_u-v_v|^2,

by choosing paths of length at most n-1. Thus its gap is at least 2/(n-1)^2. The signed graph with a negative loop is the odd sector of an ordinary signed double cover with 2K vertices, which is connected. This gives the uniform lower bound 2/(2K-1)^2 >= 2/37^2 for our actual loop clocks, without fitting spectra. Exact double-cover intertwiners and connectivity checks for every number of negative loop signs verify the construction. At zero field, exact full-sector numerical gaps are .05542032013 (19 vertices) and .06658268861 (16 vertices).

## 5. The full clock Hilbert space is a correctable subsystem

The history state need not be frozen in its ground distribution. Consider the isometry

    W: |x> tensor |psi> -> |x> tensor W_x |psi>,   psi in code.

It maps the entire K-dimensional clock tensor logical subsystem into the joint physical Hilbert space. We optimize the pair grouping and pair ordering in each check so that the subsystem Knill–Laflamme conditions hold simultaneously for the following error *union*: arbitrary errors on the clock register, or arbitrary errors on a single unknown physical Cayley cell. This is stronger than proving clock-only faults and data-only faults separately, but does NOT include an arbitrary simultaneous clock fault and a data-cell fault.

For products of two data errors, the clock identity forces the same x on both sides. Each W_x is an even effective Majorana monomial and conjugates effective errors to their signed selves. The original one-cell-error KL identity therefore applies. Arbitrary physical operators reduce to these effective monomials on compression into the fixed spectator vacuum; the same-cell product and different-cell products obey the original prior physical-to-effective KL factorization.

For two clock errors it is enough to test all matrix units |x><y|, whose compression contains P W_x^dagger W_y P. For one clock error and one single-cell error it is enough to test P W_x^dagger E_i W_y P for the identity and eight local even parities. Single odd effective errors have zero compression by total parity, since all prefixes are even. Scalar compression occurs iff the resulting monomial is outside the normalizer or is a stabilizer, not a nontrivial logical monomial. The finite exhaustive tests check this exact binary criterion, independent of matrix floating precision.

**All 49 compiled clock-conditioned parents passed**: zero malignant clock-clock and mixed clock/data matrix-element products among 14,749 and 132,741 checks respectively, in addition to every original data-only error pair. Hence

    W^dagger E_a^dagger E_b W = M_ab^(clock) tensor I_logical .

It is an exact operator/subsystem error-correction certificate with clock as gauge factor. This means arbitrary initial clock superpositions, even correlated with an external reference, and arbitrary coherent evolution on the clock factor are compatible with ideal logical recovery for the specified error union. It is not a fault-tolerant noisy circuit or protection against multiple independent faults.

On this subsystem the propagation dynamics are exactly H_loop tensor I_logical; any diagonal clock work potential also acts exclusively on the gauge factor. A clock signal can therefore oscillate without leaking logical information via its ideal joint dynamics, unlike the bare data parity field of section 3. The selected clock graph, effective pair gates, and postfault recovery remain supplied.

## 6. Restoring the uniform data field in the mediator

Use the physical clock-conditioned parity field sum_x |x><x| W_x V W_x^dagger, V=sum_i Z_i. The conjugated field differs only by individual signs on local parity terms, because W_x is a Majorana monomial. Hence each field coupling is still a local cell parity conditioned on one clock location. In the prefix gauge it is the same undressed V at every vertex. The exact flip translations of section 1 permute loops and sites, intertwining the entire physical odd-sector spectra for all h. Connected stoquastic graphs in this gauge give unique sector grounds. Exact sparse matrix permutation comparisons pass for all 49; five fields per code are diagonalized in a representative sector without using a symmetry-restricted Krylov starting vector. At h=0 the spectra reproduce those just above. Field-dressed logical QEC is not claimed for h != 0.

A stronger bare-field version dispenses with this clock-conditioned field entirely. Compile each check by pairing the doubly occupied Majorana indices onsite, and pairing the remaining singly occupied indices between cells. The parity-mask prefixes of these loops transform covariantly under affine site translations if each distinct transported prefix pattern gets its own loop. An invariant transversal flip needs two loops in theta codes, one for each complementary pair-split prefix. Thus all 49 use exactly **six four-edge loops, 19 vertices and 24 edges**, with complete exact orbit covariance of prefix parity masks. Since the bare uniform V in the prefix gauge is the diagonal field V evaluated on z XOR f(W_x), the combined clock/site permutations identify all sectors at arbitrary h without any extra sign controls. Six separate full representative-sector spectra verify this.

The bare-field compilation has a clear fault cost. Every case supports clock-only and data-only error correction separately at h=0, but within this restricted pair-order search only four of the 21 edge codes satisfied the combined error union, none of the 28 theta codes. The other 45 exhibited explicit mixed clock/data fault witnesses. This is not an exhaustive no-go for all choices of mediator geometry or gate decompositions. The conditioned-field design satisfies the stronger combined certificate for all49. Both systems have exact energy degeneracy at arbitrary h, not arbitrary-h exact QEC.

## 7. A reciprocal coupling between cooldown exchange and the protected gate clock

The prior weighted cooldown RK Hamiltonian on ideal legal bit strings f=(f_1,...,f_M), no adjacent ones, uses local conditional heat-bath moves and ground amplitudes

    psi_f proportional to q^(sum m f_m / 2),       0<q<=1.

Its proved gap is at least 1/12 uniformly in M. The physical repetition-rail implementation and finite-penalty limitations remain as in the preceding pass. Combine it with the operator-protected history clock of section 5, without a prescribed time-dependent switching program:

    H_joint = H_RK tensor I + diag(1+f_M) tensor H_loop.

A last-stage occupancy bit controls the rate of the very same gate-clock exchanges. This is a nonproduct time-independent interaction: the cooldown register can change, so the gate-clock speed changes coherently. It is not a passive external clock. Prefix products are independent of the cooldown label; all previous exact clock/data error-union tests therefore lift immediately, even when the entire enlarged two-clock register is treated as an arbitrary faulty gauge subsystem. Within the protected logical subsystem H_joint acts only on the two clock factors.

Because 1+f_M >= 1 and both parents are positive,

    H_joint >= H_RK tensor I + I tensor H_loop.

They have the same common kernel: weighted cooldown ground state, uniform untwisted loop clock and arbitrary protected data. Therefore the full ideal-stage joint gap is bounded below by min(1/12,2/37^2)=2/1369, uniformly in the number of legal cooldown stages, including wrong stabilizer-holonomy sectors. This avoids attaching a finite number of loops only at a rare blank-clock configuration, which by a trial state supported on legal cooldown vertices could introduce a gap suppressed by the blank probability.

The verifier computes the actual signed loop Laplacians and coupled matrices for all numbers of negative loop signs, up to 10 stages and 144 legal configurations (2736-clock-dimensional gauge factor at 19 vertices). At q=1, ten stages, joint gap is .07545515006. At q=.8 it is .06003926345. Starting from a superposition of blank and occupied final-stage labels and the gate token at the anchor, the time-independent coupled dynamics entangle the two clocks: at t=.5 the loop reduced purity is .9746157855 in the q=1 ten-stage example, versus one initially. Norm remains one numerically. This is genuine coherent reciprocal clock evolution but no derivation of physical time, Lorentzian clock work, autonomous stage scheduling, or physical repetition-rail implementation.

## Replay and interpretation

Run, with NumPy and SciPy:

    python symmetry_parent.py
    python kl_derivative.py
    python clock_mediator.py
    python bare_field_mediator.py
    python coupled_cooldown.py

All write same-name frozen JSON. The unchanged local `optical_codes.py` dependency reestablishes the actual Heawood chart coordinates and stabilizer signs. The tests use exact finite monomial/subspace facts for the symmetry and error-correction certificates; numerical spectra, evolution and approximate KL norms are marked as such.

The main synthesis is not that an arbitrary force is quantum error correction. Instead, the same supplied exchange gates can produce a positive clock Hamiltonian, distinguish allowed holonomies, and carry logical data in an error-correctable subsystem; the clock may have nontrivial reciprocal dynamics without requiring its logical data to fluctuate. The native parity field has a separate exact energy degeneracy theorem but can fail the quantum correction property at first order. Low support is possible only by actually including a correlated mediator. This gives several mathematically explicit constraints on, and a constructive finite mechanism for, the proposed exchange-information dynamics. It establishes neither universal forces nor a complete physical TOE.
