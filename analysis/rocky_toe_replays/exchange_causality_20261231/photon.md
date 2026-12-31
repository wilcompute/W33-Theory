# Volume-uniform derivative floor for renormalized compact Wilson flux response

Take pure compact U(1) Wilson on a four-dimensional periodic cubic complex with L divisible by 3 and L>=6, beta>0 fixed. Couple a real plaquette 2-cochain B by shifting the Wilson argument F=d theta to F+B. Character expansion gives the exact positive integer surface law
[
 Z(B)/Z(0)= E_n exp(i<n,B>),\qquad
 P(n)\propto 1_{d^*n=0}\prod_p I_{n_p}(\beta).
]
The action Hessian at B=0 (constant flux helicity is a special case) is therefore K=Cov(n). On the original angle side, differentiating gives the exact identity
[
 K=\beta\operatorname{diag}\langle\cos F_p\rangle-\beta^2\operatorname{Cov}(\sin F).
]
In particular 0<=K<=beta I; means vanish by reversal. Exact forms B=d h have K B=0 by the shift symmetry. This is the connected, contact-subtracted flux susceptibility, not the unrenormalized loop ratio. Its identification with an exchange-model Hamiltonian electric correlator would require a separate operator/time matching.

## Constructive lower bound at fixed beta

Let d2 be plaquette-to-cube coboundary. Divide all cubes into 324 colors (four coordinate triple orientations and each of four lower-corner coordinates modulo three). Within each color they share no links, hence no faces. Given n on the exterior plaquettes of one color, the local solutions for the six unknown face integers of each cube differ by t times its oriented boundary. This follows because the only 2-cycle supported on the boundary of an elementary cube is the fundamental oriented surface. Constraints involve disjoint sets of touched links, so these independent conditional branches factor.

Choose M=ceil sqrt(12 beta). The unconditional probability of all six face integers within [-M,M] is at least 1/2 by the union bound and E n_p²<=beta from the exact covariance identity. For an integer shift m>=1 let
[
 r_m=\left[\min_{|a|\le M,\sigma=\pm1}
 I_{a+\sigma m}(\beta)/I_a(\beta)\right]^6.
]
This lies in (0,1]. On each conditioned cube branch p_t, any good t (all six integers in range) has p_(t+m)>=r_m p_t. For its branch mean mu, pair the variance contributions at t and t+m. Their sum is at least r_m p_t m²/2 because (t-mu)²+(t+m-mu)²>=m²/2. Sum over good t: each index can occur at most twice. Thus conditional Var(t)>=r_m m² P_good/4, and the average is >=r_m m²/8. Conditioning and the law of total variance applied to <u,n> now bound its variance by this constant times the sum of |<u,boundary c>|² over a color. Average over colors:
[
 \boxed{\quad K\succeq \frac{\sup_{m\ge1} m^2 r_m}{2592}\,d_2^*d_2 .\quad}
]
Every finite m supplies a rigorous positive constant; no defect suppression or matching limit assumed. Compatible periodic sizes have the same bound, with no volume parameter in the coefficient. At low momentum, d2*d2 acts by lambda(k)=4 sum sin²(k_i/2) on coexact modes (and zero on exact or harmonic modes). The floor is therefore genuinely nonzero at fixed nonzero momentum but only quadratic as k approaches zero. It cannot prove the acoustic response which requires stronger, effectively nonlocal, surface fluctuations. For a fixed small positive c and m near c sqrt(beta), usual Bessel central asymptotics give r_m of order exp[-6(sqrt(12)c+c²/2)] and order-beta derivative coefficient as beta tends to infinity. This observation does not improve the infrared momentum exponent at finite beta.

## Exact controls and scope
photon.py tests the 324-color disjoint-edge count (5184 cubes at L=6); elementary-cube character sums give explicit K=Var(n)11^T, tested against every entry of the original sine/cosine connected identity at seven beta values. It tests local conditional branch probabilities with 203 typical offsets at each beta. It also calculates exact 2D periodic-sheet response as a counter-control: the dual law is one constant integer n across N plaquettes with probabilities proportional to I_n(beta)^N. Its K has identically zero nonzero-momentum spectrum, and only one harmonic eigenvalue N Var(n), exponentially decreasing at any fixed beta as N grows. Hence contact subtraction and Ward identities alone do not certify a photon. This sheet is not the full four-dimensional model. The derivative floor above is compatible with a gapped phase and a nonzero acoustic limit; it leaves the central infrared question unresolved.

Primary prior art: [Vettorazzo and de Forcrand on compact Wilson helicity](https://arxiv.org/abs/hep-lat/0311006); [Driver's fixed-coupling continuum current-sector theorem](https://doi.org/10.1007/BF01212424) already establishes a renormalized free electromagnetic current sector under pure-theory assumptions, not the native exchange normalization/dressed dynamics. [Garban and Sepulveda](https://arxiv.org/abs/2107.04021) defect-sensitive bounds target Villain Wilson loops. Scoped repo searches for helicity modulus and dual-surface covariance found no commit matches; the Fisher criteria in Life 0.75 and 0.77 concern spectral sharpness and require their own lower-bound/operator bridge. This packet supplies a local derivative floor, not a completed three-dimensional photon.
