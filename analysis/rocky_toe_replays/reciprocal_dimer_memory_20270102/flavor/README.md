# Joint non-diagonal geometry, the two-knob hierarchy and CP

## Parallel reconciliation

Reviewed Pass 13205, commit [1719110](https://github.com/wilcompute/W33-Theory/commit/171911000485ff46fc4ded2f0eb788fe708ed950), including fast, limit, evolve, ruler, charges, two-knob and best-member calculations. This is significant evidence that changing the common z3 weight changes the *joint* geometry (not merely the isolated quartic). In the evolved real sample the eight fitted ratios are within 1.91 under the polynomial ruler and 3.151 on the sampled threefold, not a parameter-free mass prediction. The search changes the cubic plane and monad field as well as the seven coefficients (400 stored random numbers, seven weights); the actual rank-two up/down sectors still have zero lightest mass. One q=10^6, p=30 sample in the published limit file has four rather than three colored bars, with a near-zero partner. The healthy-limit claim must be distinguished from a uniform no-exotics result. The new tests below use the six exact upstream seed paths, not a re-fit, and do not claim to reproduce its full geometry or partner tests.

## Full joint moment map

Previous diagonal comparison was not enough to make the six ambient coordinates into a genuine geometric ruler: deck-equal variables can mix. Let Q be the apolar quartic tensor (four symmetric covariant slots in the chosen basis), and let C0,C1 be the ordinary cubic coefficient tensors (coefficients divided by their degree-three multinomial). The complex deck-preserving group is GL(2)^3, with total determinant one; the three blocks are (0,3), (1,4), (2,5). Use actions Q -> g^(⊗4)Q and C -> (g^-T)^(⊗3)C, so the pairing is covariant. Define

    V(g) = log ||g Q||² + log ||g(C0∧C1)||².

The second factor is the determinant of the two by two cubic Gram matrix. A GL2 change of cubic generators changes V by an additive constant, not its minimizer. The 11 real Hermitian tracefree directions include all complex off-diagonal generators, not merely real scaling. For a Hermitian X, the projective derivative is 2 times its mean in the tensor state; the second derivative is 4 times the variance. In the cubic wedge, this variance is the squared Hilbert–Schmidt norm of the component of the infinitesimal plane motion perpendicular to the plane. These identities give a Newton method on the full positive metric space, including all complex directions. Finite derivative checks are additional controls, not how the derivative was obtained.

Nine actual frozen pairs (eight original floating-point seeds and one rational lift) give stationary points with positive-definite numerical Hessians. Smallest Hessian eigenvalue > 1.33 and max moment residual < 1e-8. Nine arbitrary complex deck shears and nine invertible changes of cubic-plane basis leave the resulting ruler covariant. K = g†g transforms as K(AQ,A⁻ᵀC)=A⁻†K(Q,C)A⁻¹. The quotient kinetic metric is then induced from the inverse degree-two transformation, with all Gram entries included. The computed charm/top ranges 0.1618–0.8052, seven of eight increasing compared with the flat polynomial ruler. No third up-type singular value appears. The objective is geodesically convex by the variance identities; if an exact zero-moment point exists with strictly positive Hessian, it is a unique global ruler in the positive determinant-one quotient. Our certificates are numerical stationary points, not interval proofs of an exact zero, and this algebraic ruler is *not* a Ricci-flat Calabi–Yau metric or Yang–Mills metric.

Primary mathematical precedent: Allen-Zhu, Garg, Li, Oliveira, Wigderson, [Operator scaling via geodesically convex optimization](https://www.math.ias.edu/~avi/PUBLICATIONS/Allen-ZhuGaLiOlWi2018_stoc.pdf). For the physical normalization distinction see [Computation of Quark Masses from String Theory](https://arxiv.org/abs/2402.01615) and [A Numerical Framework for Computing Physical Yukawa Couplings in Heterotic Calabi-Yau Compactifications](https://arxiv.org/abs/2612.46465).

## Direct two-knob path and exact rank hierarchy

Using the *same* upstream generator M, fixture seeds 300, 301, 302, p={1,30} and q={1,10,100,10^4,10^6}, calculate the full ruler independently for each actual member. At q=10^6 the six full-ruler charm/top ratios are 1.2857e-6, 5.8017e-6, 1.6298e-6, 2.2739e-6, 1.6646e-6, 1.6480e-4. All retain rank-two up coupling, finite moment Hessian (the smallest across endpoints >0.68), and finite metric condition numbers (10.8 to 26098). As a further control, keep the q=10^6 cubic plane but discard the subdominant quartic terms, obtaining the projective leading two-term tensor. Every endpoint retains a finite local balance with positive Hessian. This gives a strong numerical *conditional* confirmation that the inverse-q suppression survives this non-diagonal ambient norm, but not a proof that the true CY/HYM kinetic metric is bounded along these paths. The large variation of coefficient and condition number means the bare polynomial mass coefficient is not reliable.

There is also an exact simplification, independent of fitting. With trace coefficients (a,b/p,qc,d,e,qf,g), the actual degree-two up-charge catalecticant has only a 3×2 active block

    M = [[e, q f], [a,0], [0,q c]].

All other entries vanish. On the usual polynomial-ruler orthonormal basis the nonzero matrix is

    B = [[sqrt(2)e, 2qf], [sqrt(2)a,0], [0,2qc]].

For real coefficients define W=a²(f²+c²)+e²c². Then

    det(Bᵀ B)=8 q² W,
    Tr(Bᵀ B)=2(a²+e²)+4q²(f²+c²).

For generic a,c nonzero, only two singular values can occur. The ratio of smaller to larger is sqrt(det)/lambda_max(BᵀB). Its asymptotic coefficient is therefore

    lim q*m_c/m_t = sqrt(W)/(sqrt(2)*(f²+c²)).

The other three parameters b,d,g do not enter this block at all, including the p-knob. Because all monad relations annihilate the supplied quartic, the nonzero full-catalecticant singular values coincide with those on the orthogonal quotient; 24 independent numerical quotient controls match the exact formula. Any positive-definite matter kinetic normalization is invertible, so it cannot repair the exact rank obstruction; q scaling is robust under any pair of quotient normalizations uniformly bounded along the q path, by the singular-value minmax inequality (not necessarily the same coefficient). Rank-three mass generation requires another holomorphic coupling or corrections beyond this seven-term perturbative family.

## CP and a new constraint

The up active graph has five row/column vertices and four coefficient-bearing edges and is a tree. Its integer vertex-edge rephasing matrix has rank four, hence *all four up-sector phases* can be removed with diagonal rephasings. The flat-ruler two nonzero singular values depend only on the absolute values of the four coefficients, even for arbitrary complex phases. This is tested with 128 arbitrary complex coefficients and verified to machine precision. The fact that the isolated apolar quartic can have a complex invariant does not imply physical CKM CP violation.

With the up Hermitian squared-mass matrix diagonal, l1,l2,l3, an exact independent control is

    Tr([Hu,Hd]^3) = 6i (l1-l2)(l2-l3)(l3-l1) Im(Hd12 Hd23 Hd31).

An oriented phase requires the down-sector triangle in the common physical ruler. A single zero up mass (not a degeneracy) does not force this invariant to vanish. This identity, and the exact phase-tree result, distinguish CP of the full matter pair from phases of the quartic alone. No physical CP prediction or heavy colored-partner bound claimed in this limited test.

## Reproduction

Run with Python 3, NumPy, SciPy, SymPy. Each verifier writes its JSON to stdout. Commands:

    python full_balance.py
    python q_limit.py
    python rank_hierarchy.py
    python phase_tree.py

input_joint.json and input_seeds.json are exact frozen copies of the preceding packet's inputs. upstream_size.py is a copy of analysis/toe_pass13204_size.py from the existing repository (import only). No new fit, no modification to parallel work, no physical masses predicted.
