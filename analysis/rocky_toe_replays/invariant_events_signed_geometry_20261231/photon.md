# Exact harmonic quotient and oriented-component expansion in pure compact Villain

## Eliminate redundant plaquette coefficients exactly

Work on the periodic four-dimensional cubic torus of side L, with the Poisson dual representation q in P Z^plaquettes, P the projector onto ker d1*. The weight is exp(-2 pi² beta ||q||²). Let m=d2 q. Then m=d2 z for any integer representative z of q: m is a closed exact integer three-cochain, or equivalently an oriented divergence-free dual-link current with total zero homology. Conversely all such m admit an integer primitive z_m (integral torus cohomology has no torsion).

Hodge decomposition yields a UNIQUE coexact component q0=d2* Delta3^+ m, with ||q0||²=<m,Delta3^+m>. Normalize each of six harmonic two-forms as constant 1/L² on its plaquette orientation, zero elsewhere. Its coefficient for z_m is alpha_i=sum_x z_m,i(x)/L². All other integer primitives differ by an integral closed two-form, whose normalized harmonic coefficient is an INTEGER (it is the 2D coordinate-plane period; there are L² translates of that plane). Every integer harmonic shift is realizable via the cohomology generator z_ij(x)=1_{x_i=x_j=0}. In particular the fiber's harmonic coefficients equal alpha+Z^6, with alpha defined modulo one.

Consequently the exact gauge-quotiented current weight, summing the six harmonic degrees once, is

    W(m) = exp(-2 pi² beta <m,Delta3^+m>) * product_i Theta_beta(alpha_i(m)),
    Theta_beta(a)=sum_h exp(-2 pi² beta (h+a)^2).

The proof removes the extensive redundant-coefficient multiplicity from the preceding packet. The harmonic factor is uniformly bounded above and below by positive constants at fixed beta independent of L, as Theta is positive periodic continuous. Thus it shifts the extensive free energy by O_beta(1); this does NOT identify the normalized infrared susceptibility, which is itself an O(1) probe.

The verifier checks this coexact/harmonic decomposition directly with Fourier incidence at L=3,4,6,8 for integer random representatives, including invariance of m under adding exact integer forms and the integer shift from one explicit cohomology generator. It constructs integer loop fillings separately by word sorting, described next.

## Constructive local component lift and harmonic source bound

Each connected support component of m is a balanced directed multigraph (edges repeated according to current magnitude), with unique component current even if its decomposition into shorter simple loops is nonunique. Its homology is computed by net winding. If its winding vanishes, take an Euler walk, lift to the universal cover, and view it as a word of N signed unit axis steps with zero endpoint. Sorting the word by axis through adjacent commutations adds exactly one signed elementary plaquette per swap. Once sorted its edge chain is zero by cancellation on each axis. This gives an integer filling of area (sum of absolute coefficients) <=N(N-1)/2, without a choice of physical Dirac-string degree of freedom. The verifier checks twenty shuffled closed walks of lengths 12,24,48,96 by actual integer boundary computations, including possible periodic wrapping; all final fillings have the given boundary.

The prior exact subGaussian dual magnetic-set tail implies that for beta>8 log(28)/pi², the probability of a connected support component with nonzero winding is bounded by 4V*2 exp(-pi² beta/8)*(28 exp(-pi² beta/8))^(L-2): a nonzero homology current contains a winding simple directed cycle of length >=L, hence a simple occupied edge path of length >=L-1. Thus the probability tends exponentially to zero at fixed sufficiently large beta (times a volume prefactor), making individual contractible component lifts available with high probability. This does not make them independent.

For an individual contractible component of total current length N, the sum of absolute harmonic offset coefficients of the above lift is <=N(N-1)/(2L²). Flipping its orientation shifts total alpha by twice that amount. If D_beta=max_a |(log Theta_beta)'(a)|, finite at fixed beta by smooth positive periodicity, the log harmonic-weight change is <=D_beta N(N-1)/L². For a fixed local loop this tends to zero despite the global six-sector constraint. The verifier evaluates the actual maximal single-coordinate elementary flip log change on a 1001-point phase grid at L=4,8,16,32,64; this is a sampled illustration of the exact derivative bound.

For the orientation flip of one component m_i against m_rest, the exact log probability ratio (flipped/original) is

    8 pi² beta <m_i,Delta3^+m_rest>
      + sum_a [log Theta_beta(alpha_a-2 alpha_i,a)-log Theta_beta(alpha_a)].

Thus long-range oriented Coulomb covariance, not a local harmonic parity bias, is the remaining bulk issue. Rare noncontractible components are handled by the exact total-m formula, not by unsupported individual fillings.

## Exact all-order parity structure; new obstruction to signless resummation

Condition on unoriented individually homologically trivial components. Write m=sum η_i m_i, η_i=±1; each choice has the same support and connected-component decomposition. The harmonic phase adds linearly modulo integers. With J_ij=4 pi² beta <m_i,Delta3^+m_j>, the sign-dependent Coulomb weight is product exp(-J_ij η_i η_j). Decompose each into cosh(J_ij) [1−tanh(J_ij) η_i η_j]. Harmonic Poisson gives

    Theta_beta(a) = (2 pi beta)^(-1/2) sum_h exp(-h²/(2 beta)) exp(2 pi i h a).

For each six-vector harmonic Fourier label h, sign averaging an interaction subgraph now assigns to vertex i the factor cos(2 pi h·alpha_i) if degree is even, i sin(2 pi h·alpha_i) if odd. An inserted η_i η_j orientation covariance toggles the degree parity at its endpoints. At h=0 precisely even-degree subgraphs survive in the partition function; the two-point numerator has odd endpoints and even elsewhere. Nonzero h explicitly introduces parity sources, which cannot silently be deleted even though the harmonic phase of each fixed local component shrinks as L^-2. The code compares exact finite orientation sums with all subgraphs, both partition and two-point insertion, with real and nonzero harmonic labels, and also checks the full one-coordinate harmonic Poisson sum.

Why not simply apply absolute-value polymer bounds to the remaining even-cycle vacuum diagrams? Here is an exact obstruction for a marginal positive reference kernel, not an identification with the true signed loop interaction. On the four-dimensional infinite grid consider scalar multiplier F(k)=-log(lambda(k)/16), lambda(k)=4 sum sin²(k_i/2). It is nonnegative, with nonnegative real-space kernel from the lazy random walk expansion sum_(n>=1) (1-lambda/16)^n/n. It models the marginal logarithmic Fourier singularity of a signless r^-4 dipolar interaction. The absolute closed length-n cycle sum is the convolution moment integral of F^n. Restricting to Euclidean |k|<=1 gives lambda<=|k|² and hence

    integral F^n d^4k/(2pi)^4 >= n! / (32 pi² 2^n).

This follows directly by integrating r³(2 log(1/r))^n. A ring-only series with weight z^n/n in this positive reference therefore has zero radius by the root test, even though every fixed cycle coefficient is finite. Merely enforcing even parity is insufficient in such a marginal absolute comparator. For the *signed* elementary projected kernel of the previous pass, all whole-operator power traces are instead rank (P^n=P). Genuine gauge-quotiented multiscale control must retain sign cancellations, or reorganize cycles before bounding. The positive reference is an obstacle to a style of absolute estimate, not a physical no-go or proof the actual polymer expansion diverges.

## Sources and scope
Verification: photon.py produced photon.json and passed all integer fillings, Fourier quotient and parity tests. Scoped repository queries for harmonic+monopole+quotient and even-subgraph+monopole returned no commit matches; oriented+loop+quotient only unrelated Heisenberg-Schreier work. Primary examples of relevant prior methods are [Banks, Myerson and Kogut](https://doi.org/10.1016/0550-3213(77)90129-8), [Ukawa, Windey and Guth](https://doi.org/10.1103/PhysRevD.21.1013), [Garban and Sepulveda](https://arxiv.org/abs/2107.04021), and [Kac-Ward even-subgraph expansions](https://arxiv.org/abs/1709.06052). This is an exact finite-volume gauge quotient and an all-order orientation algebra. It does not close the fixed-beta nonzero infrared lower bound or establish the native W33 Maxwell pole.
