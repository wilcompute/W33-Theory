
## 5. Further advance: actual normalized quantum-path crossing clusters

The deterministic action alone is insufficient, but a distinct stochastic argument controls **specified coarse flux-passage events** without comparing formal Brownian actions. In finite volume the stationary ground-transformed diffusion has generator L=(U/2)Delta+U grad(log Omega).grad, reversible in Omega²dtheta. For any smooth real f on the torus, on a time block of duration h define forward martingale M_s=f(X_s)-f(X_0)-integral_0^s Lf(X_u)du, and the corresponding reversed martingale Mbar_s for the time-reversed stationary diffusion on that block. Both have quadratic variation U integral |grad f|² dt. Direct subtraction cancels the same drift integral exactly:
2(f(X_s)-f(X_0))=M_s-(Mbar_h-Mbar_(h-s)).
This is the smooth reversible Lyons–Zheng decomposition. See primary crossing-estimate literature https://mathweb.ucsd.edu/~pfitz/downloads/crossing.pdf.

For a triangular face choose f=cos(C_p theta), with grad norm²≤3. A block is called a coarse crossing of p if it contains both |principal B_p|≤pi/4 and |principal B_p|≥pi/2 (order irrelevant). Then oscillation of f is at least d0=1/sqrt(2); the supremum of |f_s-f_0| is at least d0/2. The displayed decomposition implies either a forward martingale or a reversed martingale reaches absolute magnitude a0=d0/4=1/(4sqrt(2)) in that block. A single block probability is bounded by 4 exp[-1/(192 U h)] by the exponential martingale inequality and union over direction/sign (the uniform bracket bound is 3Uh). Time h=1/sqrt(UK) gives exponential suppression in sqrt(K/U). This is a normalized probability, not a classical-path rate guess.

The key strengthening: take any prescribed m distinct face/block pairs, possibly repeated faces in different disjoint time blocks, with the same h. On the event that all are coarse crossings at least n=ceil(m/2) have a martingale hit in the same direction (forward or globally reversed). For a specified subset of n and prescribed signs, stop each signed martingale increment at its first +a0 hit or the block end. Monotone traversal in the chosen time direction makes these stopping rules adapted. Sum the stopped increments; the sum's noise integrand at any time is sqrt(U) C^T w where w_p is zero except for active face/block pairs and |w_p|≤1. No orthogonality assumption is necessary. Since ||C||²≤18, its total quadratic variation is at most 18 U h n, even for overlapping faces or dependence between disjoint blocks. On the joint hit event the sum is at least n a0. The exponential martingale inequality therefore gives
P(all designated signed hits) <= exp[-n/(1152 U h)].
Union over two directions, binom(m,n) subsets and 2^n signs proves
P(all m prescribed coarse crossings) <= min(1, 2 binom(m,n)2^n exp[-n/(1152Uh)])
                                    <= min(1, 2^(3/2) exp[-alpha m]),
alpha=1/(2304Uh)-(3/2)ln2.
For the first single-event estimate one can keep the sharper 3 rather than 18 bracket. No independence or local conditional-probability claim is used.

Crossing-only clusters: form a spacetime graph of face/block pairs, adjoining faces sharing an edge in one block, and in neighboring blocks adjoining equal or edge-sharing faces. Degree ≤15+2(16)=47. The number of connected m-sets containing a fixed root is at most 47^(2(m-1)), by encoding a deterministic depth-first spanning-tree walk (a visited-vertex set recovers the connected set). A root crossing component with at least m vertices contains a connected m-set. Hence
P(root belongs to crossing component of size >=m) <= min(1, 2^(3/2) 47^(2(m-1)) exp[-alpha m]).
At sufficiently large but fixed K/U, taking h=1/sqrt(UK), alpha exceeds 2 ln47, so this is a uniform exponential tail for *crossing-only* components, across arbitrary volumes and time horizons. The constants are deliberately conservative; no optimal threshold claim.

This does not yet control long-lived high-flux cells that never visit the low band within the relevant blocks. Such cells may connect otherwise disjoint crossing components and are necessary for the full monopole worldline. The bulk Chernoff estimate in Section 3 is not a local joint estimate for them. The next proof task is a normalized joint persistent-occupation bound (possibly vacuum-energy comparison with localized tilts), followed by a Wilson-loop defect expansion. It remains incorrect to claim a native compact Coulomb phase or growing Wilson perimeter law from crossing-only clusters.

Replay supplement: checks the actual Freudenthal face conflict graph, validates stopped-martingale bracket domination on randomized face coefficient vectors, and evaluates the cluster tail exponent. These arithmetic tests do not simulate the rare diffusion events; the probability bound follows from the exact martingale argument.

