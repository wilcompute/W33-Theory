# What can an exchange determine?

This extends [the count reconstruction](../record_space_20270101/README.md) and [static heat tests](../record_space_20270101/spectral.md). Three extra physical choices are visible below.

## Local scattering and a gauge field

Suppose a lossless complex mixer has zero diagonal and all other transitions open. Require at least two alternatives for distinct ports i,j, and require every pair of common alternatives a,b to cancel in the overlap of the two rows,

    C_ia conj(C_ja) = - C_ib conj(C_jb).

This is a testable restriction stronger than unitarity. Three nonzero numbers cannot each be negatives of each other. Hence m-2=2 and m=4. Conversely unitarity then forces the rule. Before imposing it, ordinary unitarity allows larger mixers (for example a real conference matrix of order six). Row overlap here compares a forward and an adjoint step. Interpreting it as two forward steps already needs reciprocity.

Even without equal transition probabilities, all such four-port mixers have the form L C R with L,R diagonal unitary and C the reflection from cone.py. Dephase row and column zero to positive reals off the diagonal. Write the first row as 0,a,b,c. Orthogonality gives remaining lower-block magnitude pairs proportional to (c,b),(c,a),(b,a), respectively. Orthogonality between each pair of nonzero-index columns forces each proportionality factor squared to be one. Row norms fix the first column. Within the lower block each row and column contains two entries with opposite phases. These six entries form one cycle, so one common phase suffices. Rephasing the block removes it. The resulting signs agree with the similarly dephased quaternion coin. Uniform scattering fixes a=b=c by normalization. A change of sign convention for the two quaternion sides can also be absorbed in independent port phases. A physical chirality needs an additional identification of ports.

For an additive record of labels with no relations, time is the total count and three independent contrasts remain. The rows (1,X_i) form a Hadamard matrix. The image is an index-16 sublattice of the integer four-grid. Forward words access only a subset. Commutativity, absence of further memory relations, coherent summation at equal records and the choice of temporal orientation are inputs. This argument eliminates a tomography assumption for selecting four ports, at the cost of the cancellation postulate.

Changing the incoming basis at each event x by R(x) leaves a single link factor R_ii(x+e_i)L_ii(x) on each outgoing channel i. A common site phase changes its angle by a forward difference. In a smooth patch the four angles split uniquely as A0+X_i dot A, with coefficients given by the transposed Hadamard matrix divided by four. This is a compact Abelian connection. For two paths ijk and jik with the same incoming l and k,l outside {i,j}, the ratio divided by its bare scattering ratio measures exp(i F_ij), where

    F_ij = delta_i A_j(link) - delta_j A_i(link).

The last common channel is essential for interference. The six faces obey the cube identity by commuting differences. Integer flux and global holonomy require boundary data. Calibrated, equal-arm destructive-port probability is (1-cos F)/2. Summing such costs would supply a Wilson action with chosen weights. Neither an action principle nor Lorentzian signs follow from measuring the fringe. Compare [discrete gauge invariance in quantum walks](https://arxiv.org/abs/1508.00038).

## Which records destroy the loop?

Give each tick a fresh pointer with mutual overlap g between distinct labels. The exchanged words differ in two slots. Their pointer overlap is g², hence visibility g² after balancing, pure-state trace distance sqrt(1-g^4), and equal-prior average record entropy H2((1+g²)/2). Recording just final counts preserves the fringe. A reversible compressor cannot make two orthogonal word states identical without storing the distinction elsewhere. Tracing out fresh pointers implements a unital dephasing channel, so joint position and coin entropy cannot decrease on a finite walk. The fresh environment and loss of access set the arrow. Reversing the order of the two paths conjugates the loop but leaves this entropy unchanged.

exchange.py checks 200 mixers, all loop orientations up to reversal and a periodic field. A second calculation propagates the velocity observable starting at diag(X[:,0]) by conjugating with U(k) and multiplying off-diagonals by g. For an initially localized mixed coin, the stationary velocity correlation is the normalized trace against the initial observable, averaged over k. Summing it with weights 2(N-j) plus the N diagonal terms gives the second moment. The 12³ momentum grid is quadrature, not an exact large-N limit. At g=0 the exact correlation is (-1/3)^j. At g=1 the variance per tick grows roughly linearly in N in this test. Sign of a CP phase is not selected by visibility loss.

## Time-dependent gravitational test

Use continuous periodic Euclidean time of length 2π as a comparison, spatial lattice spacing h, and H=(U†−U)/(2ih). This introduces a time operator and a doubling. With P=−i∂τ take

    D = σ1 P + σ2 H,    D² = P² + H² + i σ3 [P,H].

Let n_i=sqrt(p_i)>0 and perturb by ε u cos(ωτ), u perpendicular to n. Normalizing n at second order does not affect the dynamic minus frozen coefficient. At spatial momentum k put z_i=sin²(k_i)/h². Then H²=λ I with λ=sum n_i² z_i, λ'=2 sum n_i u_i z_i and H'²=sum u_i² z_i by linearity. Compare the heat trace to the average of constant instantaneous backgrounds, divide the difference by the unperturbed trace, ε² t ω², and take ε to zero.

The two Fourier sidebands each carry half of the vertex λ' + i σ3 (m'−m) H'. The spin trace kills the cross term. Direct second variations cancel against the frozen trace. The ordered Duhamel integral gives

    t/4 [(R−1) <λ'²>/ω² + R <H'²>],
    R = integral_0^1 sum_m exp(−t[(1−a)m²+a(m+ω)²]) da / sum_m exp(−t m²).

Spatial averages use exp(−tλ). First remove the lattice cutoff, then take short heat time. Each valley yields the same moments. With r_i=u_i/n_i, B=sum r_i², d=sum r_i, Gaussian moments give t²<λ'²> → d²+2B, t<H'²> → B/2 and R=1−tω²/6+o(t). Thus the coefficient is

    −(d²+2B)/24 + B/8 = (B−d²)/24.

For ds²=dτ²+sum n_i^(-2) dx_i² the integrated Ricci scalar after integration by parts is the integral of (sum b_i)²−sum b_i² against volume, b_i=−∂τ log n_i. Its quadratic average is (d²−B) ε² ω²/2 per background volume. This matches the Dirac heat term −R_scalar/12, including the relative trace coefficient. See [heat kernel review](https://arxiv.org/abs/hep-th/0306138). The match has a structural reason. At small wave number the shift anticommutator gives constant Clifford matrices multiplying n_i k_i. For a diagonal time-only metric, conjugating the continuum Dirac operator to flat measure removes the volume derivative. The doubled operator thus encodes the expected homogeneous spin connection in that representation.

kinetic.py checks a truncated dense temporal spectrum independently of the integral and evaluates three lattice sequences. Rows give heat time, scalar, commutator and total. At equal weights the scalar part alone tends to −1/4 and the full result to +1/8. The anisotropic case (.98,.01,.01) tests the opposite sign. The script uses a finite quadrature with h=t/10. The analytic limit above is independent of that choice.

This is a kinetic coefficient for constrained diagonal homogeneous metrics. The heat trace as action, independent lapse, spatially varying frames, universal matter coupling, removal of unwanted valleys and a Lorentzian constraint algebra remain unproved. No Einstein equation follows from this comparison alone.
