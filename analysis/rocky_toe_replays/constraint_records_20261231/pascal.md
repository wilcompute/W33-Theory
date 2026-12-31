# Exact coherent generalized Pascal communication law

Baseline master e9f6437 and the previous dynamical_comparison_20261230 communication.md/multiboson.md. Those occupation-dephased the spatial arms. We now treat coherence *between* their number patterns, including partial erasure by an inaccessible phase environment. The result uses accepted quantum-information operations, not a photon ontology or an instance of the TOE. Primary context: Bennett–Wiesner dense coding (https://doi.org/10.1103/PhysRevLett.69.2881), Bennett et al. teleportation (https://doi.org/10.1103/PhysRevLett.70.1895), Bartlett–Rudolph–Spekkens on phase references and superselection (https://arxiv.org/abs/quant-ph/0610030), Schumacher entanglement fidelity (https://arxiv.org/abs/quant-ph/9604023).

## 1. Exact sector Gram law

Let the fresh inputs be n independent halves of maximally entangled pairs of dimensions d_i, with inaccessible references and D=product d_i. Assume arbitrary initial sender/receiver entangled resources independent of these inputs. Each isolated recipient gets only its local finite signal Hilbert space, a direct sum of mutually orthogonal occupation sectors with dimensions M_i(r_i). The transmitted joint state is restricted to a nonempty feasible set F of sector patterns r=(r_1,...,r_n); the block dimension is m_r=product_i M_i(r_i). No input-dependent side transmission, no communication between recipients. Each recipient can perform arbitrary local decoding on signal and its initial resources, including coherent mixing of number sectors (thus a non-number-conserving operation requires a suitable phase and excitation reference). The measured success is all independent Bell tests, not postselected.

A specified independent phase-decoherence channel acts on number blocks as rho_rs -> G_rs rho_rs, for a positive semidefinite Hermitian Gram G with G_rr=1, e.g. the overlaps of inaccessible environment labels. It is identity within a block. The environment and its records are not accessible to recipients. For real entrywise nonnegative G, under the local no-saturation condition

    T_i := sum over allowed local numbers a of M_i(a) <= d_i,

the exact sharp maximum is

    Fmax = D^(-2) sum_{r,s in F} G_rs m_r m_s.

No downward-closure requirement remains. This permits exact fixed total number, arbitrary conflicts and all finite allowed number sectors. For complex G, the modulus sum is still an upper bound (capped at one); positive-phase or rephasable G gives sharpness, whereas arbitrary frustrated phases need a separate optimization. The no-saturation assumption involves the SUM of sector dimensions, not the sum of their squares. Without it the bound still holds capped at one but this construction may not saturate it. Occupied boson dimensions are M_i(r)=binom(m_i+r-1,r) for m_i modes.

### Upper bound

Let rho be the joint state of references, receiver reservoirs and transmitted signal, before decoherence. This includes arbitrary sender encoders and initial entanglement with any remote laboratories. Write Q_r for the sector projectors and M for the positive all-Bell effect pulled through the product of local decoders. Define C_rs=Tr(M Q_r rho Q_s); as a matrix it is positive semidefinite, since it is the Gram (up to conjugation convention) of Hilbert-Schmidt vectors M^(1/2) Q_r rho^(1/2). In particular |C_rs|<=sqrt(C_rr C_ss).

For each subnormalized positive diagonal block rho_rr, use the elementary dimension inequality rho_AB <= m_r I_A tensor Tr_A rho_AB (from Cauchy-Schwarz on the components of a rank-one decomposition). Replacing the actual transmitted block by independently maximally mixed signals in exactly that pattern costs at most m_r^2 in any positive-test expectation. Its remaining marginal tau_r on references and remote resources is bounded as a positive operator by the complete no-signaling marginal I_R/D tensor sigma_remote, because the sum over r is exactly that marginal. With pattern and modes fixed independent of references, the decoder output is independent of the maximally mixed references. Partial trace of the all-Bell projector gives 1/D^2 probability, even for initially entangled receiving labs. Thus

    C_rr <= m_r^2/D^2,
    |C_rs| <= m_r m_s/D^2.

The full dephased/fractionally coherent fidelity is the sum of G_rs C_rs (with a consistent Hermitian index convention). The claimed upper bound follows. This proof uses no assumption of independently preparing the different signal arms.

### Achieving every nonnegative coherence weight at once

Supply one teleportation pair of target dimension d_i and an independent dense-coding pair of dimension T_i per arm. Teleportation creates independently uniform correction labels w_i (d_i^2 choices). Choose T_i^2 of these labels, including identity, and assign each a distinct dimension-T_i Weyl dense-code basis vector. If any correction label is not on the selected list, send an arbitrary fixed allowed signal state: its local decoder always reports a selected label, so joint success is then zero.

For selected labels, prepare the full product dense-code state |B_w>, maximally entangled across the total T=product T_i transmitted basis and remote dense-code halves. On the sender's halves project onto the direct sum of allowed sectors F, retaining coherence between them. Send them if projection succeeds. On failure discard these halves and send a fixed allowed basis signal |y0>. Failure cannot match the original product Bell codeword: the forbidden transmitted row x (traced or measured incoherently on failure) leaves remote row vector orthogonal to row y0 of the Weyl unitary. This holds regardless of w, including F lacking vacuum. The outcome is not separately signaled. All permitted outgoing transmissions obey F.

On the projection-success branch, <B_w|Q_r|B_w>=m_r/T exactly. Applying the prescribed inaccessible environment multiplies these cross terms by G_rs. The unconditional probability of correct local dense-code readouts is thus sum G_rs m_r m_s/T^2. The selected labels occur with probability T^2/D^2, yielding the claimed fidelity. The receivers' local dense-decoding readouts apply the teleportation corrections, which equals the all-Bell test since all other correction words are orthogonal. This includes failure events and does not postselect on the projection or number readout.

For arbitrary complex G an adjustable phase of each allowed block also gives constructive lower bounds max_{|z_r|=1} sum G_rs m_r m_s z_r z_s^*/D^2; if all phases can be gauged positive this saturates modulus bound.

## 2. A second-replica Pascal geometry

Complete phase erasure G=I yields sum m_r^2/D^2, the previous occupation-dephased law in the common no-saturation regime. Perfect coherence G=11^T gives (sum m_r)^2/D^2. It squared the Hilbert-space dimension polynomial rather than substituting squared local dimensions. For example, two qubits, one occupied mode per arm, at most one excitation: allowed patterns 00,10,01. Independent local phase overlaps eta give

    Fmax=(3+4 eta+2 eta^2)/16.

At eta=0 it is 3/16, eta=1/2 it is 11/32, eta=1 it is 9/16. For two qutrits with two occupied modes each and the same total number cap the exact interpolation is (9+8 eta+8 eta^2)/81, from 1/9 to 25/81. A fixed total one excitation with no vacuum pattern gives instead 8(1+eta^2)/81 (two qutrit arms, two internal modes each). At eta=2/3 this is 104/729. Thus a single total excitation can outperform the dephased limit without restoring perfect arbitrary simultaneous channels. A local coherent reference is a concrete extra resource, not an innocuous change of coordinates.

A controlled model of independent local clock/phase uncertainty has G_rs=product_i eta_i^{|r_i-s_i|} for 0<=eta_i<=1 (each local kernel is a positive Gram, e.g. wrapped-Cauchy phase averaging with characteristic coefficient eta^|n|). For equal single-occupation dimensions M, eta, n receivers and total cap k, numerator is the sum of coefficients with both powers j,l<=k of

    (1 + M eta x + M eta y + M^2 x y)^n.

The two powers count allowed occupation patterns of the two density-matrix indices. At perfect coherence this factors into two ordinary Pascal polynomials; at complete erasure x and y are locked and the earlier single-replica weighted Pascal law emerges.

## 3. Continuous interpolation of Fibonacci/phi growth

For a path conflict graph (nearest-neighbor occupations forbidden in each replica), let M=1. At every site there are four pair-of-replica occupations 00,10,01,11 with weights 1,eta,eta,1. The transition requires no overlap with the previous site within either replica. The symmetry-reduced 3x3 matrix (acting on equal amplitudes for 10 and 01) is

    Q(eta) = [[1,2eta,1],[1,eta,0],[1,0,0]].

Its characteristic polynomial is exactly lambda^3-(1+eta)lambda^2-(1+eta)lambda+eta. The growth root of the two-replica numerator is the Perron root, continuously interpolating from phi at complete erasure to phi^2 at perfect coherence. For eta=0,1/4,1/2,3/4,1 the roots are 1.618034,1.852045,2.100736,2.357389,2.618034. The Bell-success denominator for n identical qubit targets is 4^n; the numerator's growth alone is not a communication probability. At n=10 the incoherent numerator is 144 and the coherent numerator is 20,736. An operational golden-ratio geometry therefore has a calculable phase-coherence crossover, without any fit to a physical constant.

## 4. Executable checks and limits

OPENBLAS_NUM_THREADS=1 python pascal.py reproduces pascal.json. Exact rational sector-weight arithmetic and 7,047 projected generalized Weyl codeword/forbidden-row checks across 19 heterogeneous cases (max numerical residual below 2e-12); 50 exact pair-of-path enumeration/transfer recurrence checks and symbolic characteristic polynomial; 64 arbitrary initial shared sender/receiver pure states, coherent global sender isometries and local unitary decoders in the two-qubit F={00,01,10} comparator. All obeyed the diagonal and full channel bounds (Gram positivity residual below 7e-19). The simulation uses dimensionally explicit states, not just a rank estimate.

This theorem requires calibrated finite Hilbert mode dimensions and specified coherence loss, isolated recipient decoders, arbitrary supplied entanglement, ideal coherent projection and dense coding. Local phase operations can require reservoirs and may fail under actual energy/charge conservation. Independent phase noise is explicit, not dynamically derived. It does not establish a single-photon ontology, forbid multiple photons in ordinary QFT, implement a passive linear-optical protocol or characterize adaptive multi-stage networks. Without local number references the coherent construction is not available. The useful new direction is a finite-resource phase-reference implementation and measurement of the *two-replica* Pascal communication polynomial, as a direct discriminator of coherent occupation versus merely correlated sequential histories.
