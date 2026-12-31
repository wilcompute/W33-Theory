# Why the compact local flux bound does not become acoustic by using a larger individual surface

## An exact obstruction to a uniform single-surface conditional argument

Use the same actual compact Wilson law as the previous packet: dual integer plaquette surfaces n with boundary zero, weight product I_(n_p)(beta), and contact-subtracted response K=Cov(n) with 0<=K<=beta I. Let S be the oriented surface of an ell-by-ell-by-ell cubical box in a three-dimensional slice of the periodic four-dimensional lattice (large enough to avoid wrap). Its area A=6 ell². Its only internal closed integer 2-chains are integer multiples of the oriented surface; fixing all exterior plaquettes therefore leaves one integer branch t with face labels sigma_p(t+a_p). The statement below concerns actual conditional laws of the compact theory, not Gaussian substitutions.

**Zero-offset fiber.** Fix exterior n=0; all offsets a_p=0. Then p(t) is proportional to I_t(beta)^A and, at each fixed finite beta>0, the variance of the normalized surface observable is

    A Var(t) = 2 A (I_1(beta)/I_0(beta))^A (1+o(1)) -> 0.

Indeed the Bessel ratios decrease strictly with |t| and the next term |t|=2 has smaller exponential base. The branch becomes effectively frozen. Growing the area of a conditional surface does not give a uniform conditional susceptibility floor; the exponential collapse is faster than the polynomial gain from normalization.

**Half-offset fiber.** Such a fiber is also realizable with the same geometry. At each of any A/2 chosen faces, attach an elementary three-cell into the fourth direction and take its boundary with orientation chosen so its unique face of S has amplitude -sigma_p. Summing these boundaries yields a divergence-free integer n, whose intersection with S has half offsets -1 and half zero. Then p(t) is proportional to [I_t(beta) I_(t-1)(beta)]^(A/2). It is exactly symmetric around t=1/2; every integer lies distance >=1/2 from this mean, hence Var(t)>=1/4. Moreover as area grows probability concentrates equally on 0 and 1 (strict decrease of the Bessel sequence), so A Var(t)~A/4. The verifier constructs closed exterior configurations by integer incidence operations and checks the surface intersection, not merely a formal offset assignment.

Both fibers are admissible for the full compact law at the same beta. Thus an argument using a volume-uniform lower bound on the susceptibility of every conditioned extended surface is false. Conversely, large surface conditional variance is allowed; it is not a proof of global mass. Law of total variance applied to the normalized surface observable gives E[A Var(t|exterior)] <= beta. Consequently fibers with Var(t|exterior)>=1/4 have total probability <= min(1,4 beta/A). Showing their actual prevalence or cooperative correlations requires more than the individual surface estimate. Their rare large conditional variance remains capable in principle of contributing finite total weight.

For the explicit transfer check, photon.py evaluates both exact Bessel branch distributions at four beta and six areas each; it verifies the asymptotic logarithm and the half-offset lower bound, including cases where the variance is too small for floating-point storage (logs remain representable). It tests actual integer closed box/extrusion constructions at ell=1,2,4,6. This supplies an explicit obstruction to the proposed simple extension of the previous derivative bound, not to the compact photon itself. A collective multiscale conditional law, with overlapping surfaces or a genuine renormalization proof, is still needed.

## Why the existing rigorous current-sector theorem is not the missing probe by itself

Read [Driver 1987, pp.480 and 484](https://mathweb.ucsd.edu/~bdriver/DRIVER/Papers/Drivers_Papers/A1-U%281%29_4-Lattice.pdf). Its stated continuum result is for the lattice current d*F or equivalently closed 2-form tests F(dj). It expressly avoids the field-strength Bianchi/monopole problem by restricting the sector. It is important prior art, but the theorem's current-sector statement alone cannot identify all transverse field-strength residues.

Here is an exact positive Euclidean covariance counterexample. At nonzero four-momentum p let M(p) be the 6-by-4 antisymmetric derivative matrix, M_(ij),l=p_i delta_(jl)-p_j delta_(il). Write P=MM^*/|p|² and Q=I-P, the rank-three exact and coexact projectors. For a>0 and m>0 define the Gaussian plaquette covariances

    C0 = a P,
    Cm = a[P + m²/(|p|²+m²) Q]
       = a[MM^* + m²I]/(|p|²+m²).

Both are positive, and M^* C0 M = M^* Cm M = a |p|² projector onto transverse one-forms. Consequently all Gaussian current-sector laws agree exactly, not just one moment. Nevertheless the contact-subtracted flux kernels are

    K0 = aI-C0 = a Q,
    Km = aI-Cm = a |p|²/(|p|²+m²) Q.

K0 has a finite coexact infrared eigenvalue and K_m tends quadratically to zero; C_m is analytic at p=0 as a full tensor, unlike C0. This is a Euclidean covariance obstruction to inferring the missing coexact sector from the restricted current theorem or Ward identities. It does not assert that this massive comparator satisfies Osterwalder-Schrader positivity with a physical tensor reflection action; it is used solely to demonstrate the underdetermination by current tests. The four tested momenta give zero to roundoff current mismatch and the expected shrinking Km eigenvalue.

Other direct prior art: [Guth's pure Villain nonconfining phase theorem](https://doi.org/10.1103/PhysRevD.21.2291), [Garban-Sepulveda defect-sensitive spin-wave bound](https://arxiv.org/abs/2107.04021), both distinguish loop expectation statements from a proof of the desired native interacting photon. The present upper/lower/conditional identities are in the ordinary compact U(1) pure Wilson model. Neither the W33 exchange operator matching nor its volume-uniform, normalized acoustic lower bound follows from the controls.
Scoped live repo commit searches for extended surface and Driver photon returned no matches; current sector matched A8 simple-current sectors (not the electromagnetic current). The previous Rocky compact derivative bound remains the direct starting result of this pass; no priority claim beyond the scoped checks.
