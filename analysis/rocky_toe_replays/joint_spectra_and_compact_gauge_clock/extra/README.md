# One forward-link gauge vector on every 17-power box, without real doublers

The previous arithmetic control needed extra vector copies to preserve cubic transformations and worked over Fourier fields of odd degree over F3. Here the trade is different: pick an axis microscopically, but move the resulting dispersion anisotropy to arbitrarily high order. One ordinary gauge vector then has **exactly** the required rank at every nonzero momentum of every 17-power box in characteristic three, as well as every nonzero real momentum. The odd-degree-field construction does not cover these boxes (their Fourier field has even degree).

## A fixed stencil for the whole tower

Use the usual forward gradient d_i=z_i−1. The star inverts the Laurent variables and transposes, so lambda_i=d_i^*d_i=2−z_i−z_i^-1. Fix any positive integer s not divisible by 4, set D=3^s, and define

```
m = 1 + lambda_1^(D−1)
M = diag(m,1,1)
S = sum_i lambda_i
L = d^* M d = S + lambda_1^D
K = LM − (Md)(Md)^*.
```

The entries are integral Laurent polynomials. The stencil has coordinate reach at most D along axis 1 and 1 along axes 2,3, independent of box size. Kd=0 identically. If M is invertible and L is nonzero, then M^-1 K=L I − d(d^*M) has kernel exactly span(d); the stiffness has rank two and gives an isomorphism from the gauge quotient onto ker(d^*). There is no extra copy or hidden polarization.

## Characteristic three

For n=17^r, the multiplicative order of 3 modulo n is phi(n): 3^8=−1 mod 17 and 3^16=171 mod 289, so a binomial lift increases the order by a factor of 17 at each step. Thus a primitive n-th root has minimal polynomial Phi_n over F3 (its Frobenius orbit already exhausts the primitive roots). This is the standard [cyclotomic factor-degree fact](https://www.aimspress.com/article/doi/10.3934/math.20241141); the sparse consequence below is specific to this construction.

Write z=(xi^a,xi^b,xi^c) for a primitive xi. After collecting equal exponents modulo n, any nonzero F3 polynomial with <17 monomials and degree <n is nonzero at xi: every nonzero multiple of Phi_n of degree <n is Q Phi_n with degree Q<n/17, and each nonzero coefficient of Q contributes 17 monomials in its own residue class modulo n/17, with no cross-cancellation.

The Frobenius identity gives lambda_1^D = 2−z_1^D−z_1^-D. Hence L has at most 9 terms. If a is nonzero, the four exponent slots ±a and ±Da are distinct and nonzero (17 divides neither D−1 nor D+1). At least one starting term with coefficient −1 is present at each slot, so cancellation modulo 3 would require at least two additional terms at each. Axes 2 and 3 offer only four terms total. If a is zero, L is lambda_2+lambda_3; a nonzero slot can occur at most twice, since an odd order disallows self-opposite nonzero exponents. Thus L only vanishes at the origin.

If m vanishes, then u=lambda_1 is nonzero and u^(3^s)=−u. Applying Frobenius twice puts u in F_(3^(2s)); z_1 solves a quadratic over this field and is in F_(3^(4s)). If z_1≠1 on the tower it has order divisible by 17, requiring 16|4s, excluded by hypothesis. At z_1=1 m=1. The proof applies to equal boxes and rectangular boxes with each side a power of 17 (use the largest power for xi). It is genuinely a sparse tower statement: at z=(−1,−1,1) on side 2 the same K has rank one modulo three. It also does not evade the earlier exact cubic single-vector no-go, because M singles out an axis.

## Real dynamics check

On the real Brillouin torus M is positive and L>0 away from the origin. Weighted Cauchy–Schwarz gives K positive semidefinite, with the exact gauge kernel. With identity electric kinetic matrix, the two transverse squared frequencies are L and mS (one eigenvector is perpendicular to both d and axis 1; trace gives the other, with collinear cases by continuity). Their differences from the ordinary lattice S are lambda_1^D and S lambda_1^(D−1), both O(|k|^(2D)), and their leading speed is one in lattice units. There is also an **exact, fully local non-birefringent Hamiltonian** on this control. Keep the same magnetic K; take electric Hamiltonian matrix N=adj(M)=diag(1,m,m), so NM=mI. Impose the ordinary electric constraint d^*E=0. Hamilton's equations in temporal gauge are dot A=N E and dot E=−K A; the constraint is preserved since d^*K=0. Consequently

```
N K = m [L I − d(d^*M)].
```

On the gauge quotient this is exactly mL times the identity. Both physical polarizations therefore have the same squared frequency mL at every real momentum, with no inverse stencil in the Hamiltonian and no real doublers. The same product is nonzero away from the origin on the 17-power arithmetic tower. Its difference from S is again O(|k|^(2D)). The ordinary discretization's own O(|k|^4) cubic anisotropy remains. The arbitrarily high order refers to the *additional* directional breaking, not exact cubic symmetry or all-order rotational invariance.

## A finite-range real-time update

One can make this a discrete clock without using the nonlocal exact exponential of the continuous-time Hamiltonian. Use the two canonical shears

```
E_next = E − delta K A
A_next = A + delta N E_next
```

with delta=1/[4(1+4^D)]. Both preserve Gauss and commute with time-independent gauge shifts; composition is symplectic and exactly local, with coordinate reach at most 2D per tick. Each physical polarization has determinant-one update and trace 2−delta² mL. Since m≤1+4^(D−1) and L≤12+4^D, 0<delta²mL<4 at all nonzero real momenta. Therefore the two eigenphases have the same stable dispersion cos(omega delta)=1−delta²mL/2, with neither extra stationary modes nor a zone-edge crossing. The microscopic causal bound here is a support bound per update, not the same as the small-k speed or a derived speed of light. The rational delta also remains nonzero modulo three, so on the arithmetic tower the physical update has no additional +1 eigenvalue; no claim about −1 eigenvalues over finite fields is needed.

## Compact U(1) lift and quantum tick

This K factors into actual plaquette differences, not just a continuum gauge condition. Let F_ij=d_i A_j−d_j A_i denote a plaquette and T_1 the unit translate in axis 1. The magnetic quadratic form is sum over i<j of m_i m_j |F_ij|² for (m_1,m_2,m_3)=(m,1,1): expanding it gives K exactly. Put Q=(T_1−1)^(D−1), whose coefficients are integers; Q^*Q=lambda_1^(D−1). On compact link rotors A in R/(2 pi Z), take the magnetic Hamiltonian

```
H_B = sum_x [ sum_{i<j} (1−cos F_ij(x))
                 + (1−cos Q F_12(x)) + (1−cos Q F_13(x)) ].
```

The added operator is a product of parallel plaquette Wilson loops with signed integer multiplicities, so the cosines are single-valued and exactly gauge invariant. With integer electric flux E take

```
H_E = (1/2) sum_x [ sum_i E_i(x)^2 + (Q E_2(x))^2 + (Q E_3(x))^2 ].
```

This is a concrete compact, nonquadratic comparator. Its small-angle magnetic and electric forms are exactly K and N. On a finite periodic lattice the two Hamiltonians define an exact gauge-preserving unitary tick exp(−i delta H_E) exp(−i delta H_B). Within each stage all terms commute, and operators outside the initial support commute through the other gates in that stage, giving a volume-independent finite support radius per tick. In the Gaussian (quadratic) approximation its classical phase-space map gives the two shears above. The compact model may have monopoles, renormalized dispersion, or heating under repeated driving; none of the quadratic results establishes an interacting Coulomb phase or a photon pole.

Replay `python tower.py` checks all 4,913 and 24,137,569 momentum triples for sides 17 and 289 using exact cyclotomic remainders (counted by matching pairs), confirms m is nonzero there for s=1 and s=5, exhibits the side-2 failure, and cross-checks the real bands and the doubly degenerate local Hamiltonian at 1,024 reproducible momenta. The rank theorem is for the quadratic stiffness of the engineered model, not an interacting spectrum, a spin-2 theory, or something selected dynamically by W33.
