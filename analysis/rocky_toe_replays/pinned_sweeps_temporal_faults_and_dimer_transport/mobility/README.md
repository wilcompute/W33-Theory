# Across-length dimer transport: critical perfect and dark subsequences

This directly couples distinct arm lengths, unlike the equal-length transverse Bloch families in 008a1cb. Concatenate actual open SSH arms of lengths n_j=1+nu_2(j) (j≥1), each with n_j intracell hoppings r in (0,1), n_j−1 intercell hoppings 1, and a hopping g>0 from the B end of arm j to the A start of arm j+1. This is a nearest-neighbor bipartite chain with fixed positive hopping floor min(r,1,g); it is a distinct local Hamiltonian, not a claim that the earlier independent swaps permit cross-length coupling. It can be mounted in the odd sector of two identical copies exchanged as a whole, with equal attachments to a backbone (the odd components cancel there). Keeping only the common swap is essential: independent original swaps forbid cross-arm matrix elements. Lead amplitudes describe transport in this one-particle chain, not an interacting vacuum or derived light speed.

## Exact scattering

Couple an N-arm prefix to ideal semi-infinite unit leads, taking both contact hoppings sqrt(r). Let M=sum_j n_j. The chiral zero-energy recurrence b_j psi_(j+1) = −b_(j−1) psi_(j−1) on the 2M vertices decouples the odd and even sublattices. The product of the odd bonds is r^M and the product of the interior even bonds is g^(N−1). Solving the two lead matching equations at k=pi/2 gives transmission amplitude (up to propagation phase) 2R/(1+R²), with R=r^M/(r g^(N−1)); transmission probability sech²(ln R).

The valuation sum is exactly M=2N−popcount(N). Hence ln R=N ln(r²/g)−popcount(N) ln r+ln(g/r). The critical interarm hopping is g_c=r², and away from criticality the zero-energy transmission has exponential rate 2|ln(r²/g)| per arm. No nonzero-energy spectral-type inference follows.

At criticality R=r^(1−popcount(N)). N=2^k has exactly unit transmission with these fixed contacts, while N=2^k−1 has transmission asymptotic to 4r^(2k−2), equivalently 4/r² times N^(−2 ln(1/r)/ln 2). For the previously supplied shallow-hierarchy value r=2^(−13/2), that tail is N^(−13). Thus even a zero exponential transport rate does not entail a single conducting thermodynamic limit: the limsup is 1 and liminf is 0 at exactly the same coupling. The perfect subsequence uses the supplied contacts; fixed other positive contacts still leave a positive limsup and zero liminf.

## Spectrum at the critical point, and a boundary diagnostic

For a semi-infinite open chain the A-sublattice zero-energy solution has first-site amplitude of arm j, relative to the leftmost amplitude and ignoring its sign, (r²/g)^(j−1) r^(−popcount(j−1)). It decreases by factor r within each arm. The B component vanishes by the open left boundary equation. Hence a normalizable half-line zero mode exists exactly for g>r². At criticality all arm starts have magnitude at least 1; truncate after N=2^k arms. The norm grows at least sqrt(N) and the only nonzero Hpsi component, at the last B site, whose cancellation would require the next arm, has magnitude r^(2N−popcount(N))/g^(N−1)=r. Normalized residual therefore tends to zero: zero belongs to the critical half-line spectrum, but is not a half-line eigenvalue. This is a gap-closing witness, not ballistic propagation or a transport exponent at nonzero energy. Other rare-region modes may exist off criticality and are not excluded.

## Replay

Run node replay.js. It checks the valuation identity by direct generation, independently multiplies the bond recurrence via logs (so huge products cannot underflow), matches the two ideal-lead equations wherever conditioning allows, and verifies the perfect/dark subsequences and a normalized spectral residual bound. The only model inputs are the existing dimerization r and a new interarm bond g; neither is fundamentally selected.

## The hard dimer sector remains separated

For each isolated n-cell arm, the off-diagonal chiral block is a unilateral shift (n−1 singular values one and one zero) plus rI. Singular-value perturbation therefore places one singular value at most r and the other n−1 at least 1−r. Every interarm bond joins different endpoint sites, so the interarm perturbation is a disjoint sum of two-site off-diagonal blocks and has norm g, not g times the number of arms. The coupled N-arm Hamiltonian has exactly 2N eigenvalues in [−r−g,r+g] separated from the remaining internal bands when r+g<1/2; the latter lie at |E|≥1−r−g. This holds at and around the critical point for the 1/13 shallow-hierarchy parameter; no hard dimer gap was sacrificed to produce the nonconvergent critical transmission. The r=1/2 replay is a simple scattering control, outside this sufficient separation bound.

Related primary context for the standard zero-energy hopping-product method: [Observation of a topological phase transition in random coaxial cable structures with chiral symmetry](https://doi.org/10.1103/hnqs-xh69). The deterministic dyadic model and its exact subsequences are the specific result here.


## A robustness obstruction beyond constant interarm bonds

Allow arbitrary interarm hoppings g_j bounded below by g_min>0, with the same principal arm orientations, fixed r<1 and fixed equal lead contacts. The exact product now has denominator r∏_{j<N}g_j, so R_N/R_(N−1)=r^{n_N}/g_(N−1). At N=2^k, this ratio is at most r^(k+1)/g_min→0. If transmission were uniformly bounded below for all sufficiently large prefixes, sech²(ln R_N)≥δ would confine R_N to a single compact positive interval, contradicting these arbitrarily small consecutive ratios. More quantitatively, for N=2^k, min(T_N,T_(N−1))≤4r^(k+1)/g_min, because max(|ln R_N|,|ln R_(N−1)|)≥½|ln(R_N/R_(N−1))|. Consequently no uniformly positive lower bound on zero-energy prefix transmission is achievable by changing only the interarm bonds while retaining their microscopic floor. This does not apply to extra channels, altered arm orientations, or nonzero energies.

