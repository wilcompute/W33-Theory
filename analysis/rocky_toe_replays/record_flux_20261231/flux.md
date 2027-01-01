# From transported returns to a memory channel

## Counting the missing resource

Using [the earlier mesh implementation](../exchange_volume_20261231/growth.py), flux.py starts from the Csaszar surface times a three-edge circle and repeats blocks with two and three flips. The columns in ranks are tetrahedra, dimension of graph connections modulo gauge, rank of the triangular curl and dimension remaining when all curls vanish, over F3. They go from (126,127,124,3) to (148,149,146,3). The last column never changes. All 22 additional variables can carry local curvature. None of them is a new topological period. A flat gauge constraint would remove all this capacity.

## An exact finite return action

Take the positive graph operator M=I+L with unitary link phases, where L is the combinatorial connection Laplacian. Add one star of l spokes with unit phases u_i. The old principal block A is the previous M with a unit diagonal increment at each neighbor. Write G for the restriction of A inverse to those neighbors. The Schur formula gives

    det M_new = det A D(u),     D(u) = 1+l - u* G u = u* K u
    K = (1+1/l) I - G > 0.

Here M>=I, so G<=I. This also follows from the closed-return expansion of log det after extracting the diagonal degrees. The resulting normalized adjacency is a strict contraction in spectral radius because of the unit mass. Background on connection determinants: [Kenyon](https://arxiv.org/abs/1001.4028). This is gauge curvature on a graph. No identification with the Ricci scalar, Einstein equations, physical mass scale or Newton constant has been made.

For the untwisted previous graph, the entries of G are positive. With u_i=omega^x_i the result reduces to an exact three-state ferromagnetic cost

    D(x) = D(0)+3 sum_{i<j} G_ij [x_i != x_j].

It depends on equality of the phases, not their common sign. For the last seven-spoke block, clearing denominators in the rational Green matrix gives exactly 365 different values on 729 assignments. This saturates the conjugation orbit bound (729+1)/2. This injectivity up to conjugation is specific to this asymmetric background. The minimum separation in D is about 1.096e-6. A binary trial with success probability D(0)/D(x) under uniform inputs gives only 0.00294 bits of mutual information. Algebraic distinguishability does not guarantee accessible precision.

## A specific physical assumption that leads to the error model

Choose a factor F with F*F=K. On a uniform coherent superposition of gauge-fixed x, multiply a Fourier codeword by the environment vector

    F u(x) / sqrt(tr K).

Each component is a linear combination of the l phase multipliers in the theorem. Its squared norm produces the direct determinant weight D(x)/(3^(l-1) tr K) for any single Fourier word. On the code, because all distinct shifts have orthogonal images, this mapping is an isometry. In the Fourier basis the decoder sends the shifted word labeled c+e_i-e_0 to the logical label c and syndrome i. The remaining syndrome-environment ket is sum_i |i> F|i>/sqrt(tr K), independent of c. Thus one can discard the entire transport environment without learning the logical state. For a control test star.py also checks generic complex matrices. On the actual torus the off-diagonal complementary-channel residual is below 1e-14.

The multiplier is not a deterministic isometry on arbitrary inputs. It can be implemented as an isometry on the code by first preparing the syndrome-environment state and applying the inverse decoder. A filter on unrestricted inputs requires a normalization and a success flag. The determinant alone does not force this amplitude, the encoding, physical preparation or a unique environment. For a succession of blocks the proof conditions on a fixed old gauge background. Coherent dependence on past logical data through G can leak that data to later environments. A global protected history still needs a construction controlling this backreaction.

## Changing the determinant sign

The reciprocal weight p proportional to 1/D is another possible vacuum choice. It favors aligned phases and no longer has the finite Fourier support of D. The measured entropy is 5.99969 trits for the last star, slightly below the six-trit maximum. For pointer states sqrt(p) times opposite Fourier phases, a single-coordinate choice gives overlap 0.004065. A six-coordinate sum gives 6.30e-7. In the direct weight that latter overlap vanishes exactly. To bound the reciprocal case expand around the midpoint of the extrema of D. With relative half-range rho, the j-th power has Fourier support on at most 2j coordinates. A weight-six term starts no earlier than order three and the normalized coefficient is bounded by (1+rho)rho^3/(1-rho). This checks an overlap only, not full recovery. Diagonal probabilities alone cannot distinguish the two phase records. Repeated independent pure record overlaps multiply, while a coherent global observer can still reverse the process.

## A reversible growth law and its boundary condition

On the direct sum of histories let S|h> = sum_x a(h,x)|h,x> with normalized amplitudes. Distinct parents have disjoint children. This retains the order of moves, even if two histories describe the same final slice. S* S=I, and S S* is a proper projection. A single forward step on a one-ended tree is not unitary. However H=S+S* is bounded and self-adjoint. On states S^n|root> it is exactly the half-line hopping Hamiltonian for arbitrary history-dependent normalized branch amplitudes. The probability distribution of depth is independent of how many distinct histories each depth can store.

The sine transform gives root spectral weight (2/pi)sin^2 k and outward asymptotic speed 2 sin k. Equivalently the squared amplitude at n is ((n+1)/t)^2 J_(n+1)(2t)^2 by the reflected infinite-line kernel. The mean depth divided by |t| tends to the integral of speed against the spectral weight, 16/(3 pi). arrow.py checks the radial reduction on a 1093-node tree and forward-inverse evolution on a long path. At t=160 mean depth is 270.625. The Hamiltonian parameter t is external. Depth counts net forward symbols or blocks according to the chosen alphabet. A block is several exchanges. The construction works in both time directions away from the special root and has no fundamental entropy production. It relocates the blank-memory assumption to a low-depth initial condition and a space of possible extensions. Capacity alone writes no facts.
