# What survives projection, normalization and transport?

## The inherited cubic in Pass 12980

Let X be its K3, E the elliptic curve and V the orbit sum of three lines on X, pulled back to X × E. Work on the smooth cover with the classical holomorphic Chern–Simons coupling, before the finite projection. Every nonzero effective divisor pairs positively with an ample invariant class. Since the three nontrivial lines and their inverses have slope zero, none has sections. Serre duality and Riemann–Roch give h(L)=(0,3,0) for L²=−10. Thus the nine copies on the cover have exactly one possible Künneth degree (1,0), with the second entry measuring antiholomorphic degree on E.

The inherited charged 27³ coupling is **zero**. The product would have degree (3,0), whereas integration against the holomorphic volume form needs (2,1). In fact the first two distinct lines already multiply into H²(X,L_k inverse)=H⁰(X,L_k)*=0. Repeated line indices vanish under the fiber determinant. This replaces the generic tensor test in section 6 of Pass 12980 for this particular sector. Projection is restriction of the zero map. Invertible kinetic redefinitions on any leg likewise preserve zero.

This extends to nonsplit pullbacks with H⁰(X,V)=0, including slope-stable SU(3) bundles of slope zero. Deforming the metric or just recombining the lines on X cannot rescue this vertex. For simple stable V even the torus component of the infinitesimal fixed-determinant bundle deformation vanishes since H⁰(X,End₀ V)=0. This last observation need not apply at the split point. We have not computed twisted or resolved sectors, other Higgs representations, non-pullback backgrounds, or nonperturbative couplings. The argument does not invalidate the family count. See [Gray on cohomological vanishing](https://arxiv.org/abs/2406.19191) for broader context.

### Conditional escape and a minimality result

Suppose additional localized contributions have a common real frame A with r columns a_i, kinetic form G=AAᵀ and tensor Σ a_i⊗a_i⊗a_i. These are extra assumptions, not a calculation of orbifold interactions. Fewer than three terms have insufficient rank. At three independent terms, whitening gives an orthogonal matrix G^(−1/2) A, so all Yukawas have common singular axes, regardless of complex Higgs coefficients. The nondegenerate mixing invariant vanishes.

At four, take A=[I | (1,1,1)ᵀ], h_u=(1,2,4), h_d=(2,1+i,3−i). Define Y=A diag(Aᵀh) Aᵀ and H=Y G⁻¹ Y† G⁻¹, similar by a common transformation to the normalized left squared matrices. The exact determinant det[H_u,H_d]=434469 i/8. Adding I to G still gives 378261 i/625. Higgs amplitudes are arbitrary and unnormalized. Nonzero is the meaningful test. The separate Windows scan finds 22 nonzero determinants in 49 primitive fourth columns up to sign with entries bounded by two, for this fixed pair. This is an existence example and no fit to nature.

The separate Tian–Yau flag fits in annular and annular_large concern the second connection component in a restricted annular region. Held-out norm changed from 0.00016893 to 0.00018117 at 10,800 points and from 0.00022514 to 0.00017188 at 54,000 points. Each fit uses half the sample, grouping 18 points per error block. The improvement is sample sensitive. Neither a converged Hermitian Yang–Mills solution nor normalized physical Yukawas follow.

## Sign information and unavoidable frustration

Use one binary sign per undirected transport link and quotient by vertex flips. There are 216−27+1=190 bits. A Wilson trace changes by the product of the signs along its cycle. A zero trace contributes no such measurement. The flux script enumerates all unoriented simple cycles through length five. It checks the squared spin trace against 1+χ(V)+χ(Λ²V) using integer permutation characters on the five-dimensional module.

| length | cycles | nonzero | binary rank of visible loops |
|---|---:|---:|---:|
| 3 | 720 | 0 | 0 |
| 4 | 6750 | 3510 | 189 |
| 5 | 73008 | 28512 | 190 |

Thus all squares together leave precisely global link negation modulo gauge, since this negation reverses every odd cycle. One visible pentagon suffices to finish the reconstruction. Even the pentagons alone suffice. This is a statement about labeled measurements with a fixed transport reference.

Define loss as the sum of absolute trace magnitudes of squares whose signed trace is negative. Each of 1080 complete four-site sets gives three unit squares with negative sign product, each edge used twice. These sets account for all 3240 unit terms without sharing a square. The remaining 270 magnitude-four squares have binary rank 159. Elimination finds a negative relation of length 15. Transporting its support using the 72 six-cliques gives 216 checked negative relations, each containing 15 terms, each term appearing 12 times. Hence at least 18 heavy violations are necessary. Equality would partition the 216 relations by the violated terms. The energy script exhausts this exact-cover problem, branching on a remaining relation with the fewest feasible columns, and excludes a partition. Therefore

**loss ≥ 1080 + 4×19 = 1156** out of total weight 4320, or signed square sum ≤ 2008.

No optimum is claimed. The sign Hamiltonian is a model choice. These results do not resolve a continuum fermionic anomaly or select chirality.

## Local hypercharge versus global transport

On the complexified Petersen module a transposition T has multiplicities (3,2) at (+1,−1). The primitive traceless charge constant on those spaces is 6Y=(I−5T)/2 up to sign. Assuming an SU(5) ambient action, its centralizer is S(U(3)×U(2)). The map (A,B,z) ↦ diag(z⁻²A,z³B) has kernel of order six. The even exterior algebra yields the familiar charges with multiplicities in section.json. Linear, cubic and mixed nonabelian charge sums vanish. The ambient group and chiral representation are inputs. The order-three triality action has multiplicities (1,2,2), incompatible even up to phase with a color center of multiplicities (2,3,0).

The section script checks the integer polynomial product over roots −4,−2,−1,2,4,8 of (A−root I) equals a constant all-ones matrix for the 270-state adjacency A. Off constants the largest eigenvalue is at most 8. A section x has squared norm 27 and squared constant projection 2.7. Twice its matched count is ≤16×2.7+8×24.3=237.6. So at most 118 of 216 links match, with a witness for 96. The independent time-limited mark_search run found only 84. A global parallel choice of these local transpositions is impossible.

## Two testable dynamics

* In a frame adapted to the two principal planes the triality drive is two identical beam splitters. Use two copies and the dual rails (4,0) and (5,2), with the other inputs vacuum. For 30 of 45 pairs the intensity transmission is 1/3. The coincidence permanent is CZ/3. The other 15 are filters. This realizes the [known coincidence strategy](https://arxiv.org/abs/quant-ph/0112088) in this encoding, conditional on mode control and destructive output selection. For ++ input and squared internal overlap μ the accepted fraction is (2−μ)/9 and target fidelity (1+μ)/(4−2μ). The normalized partial transpose determinant is −μ²/[16(2−μ)⁴]. In this ideal model any positive overlap entangles the accepted state, though fidelity exceeds one half only for μ>1/2.
* Given the earlier time axis and a step of 1/5, choose a flip-flop shift between sublattices along the five spatial vectors S and the Grover reflection 2J/5−I. With D=diag(exp(i k·S)), squaring the walk gives products of two reflections, whose uniform normals have overlap modulus |mean D_jj|. Thus the dispersing branch satisfies cos θ=|mean D_jj|. Along unit direction v let m_j be the mean of (v·S)^j. Then θ²=m₂r²+(m₂²−m₄)r⁴/12+O(r⁶), r=|k|. Isotropy gives m₂=6/25. The effective speed squared is 6 versus 24 for an individual step. The three tested quartic coefficients of frequency squared are −0.27, −0.18 and −0.02. The time axis, coin and lattice are assumed. This is a four-spatial-dimensional dispersive walk, with no derivation of Einstein dynamics.

## Reproduction

Run the six toe_20261218_ scripts with suffixes inherited, flux, energy, section, interference and walk from analysis in a disposable checkout with NumPy and SymPy and the prior dependencies. Existing spin_cover and triality imports regenerate their JSON side effects. Signed histograms can vary with lift conventions. Ranks and relation sign products are invariant. The localized_scan script uses SymPy. The two annular scripts require the earlier flag_sources NPZ generation and SciPy. mark_search uses OR-Tools and is time dependent.
