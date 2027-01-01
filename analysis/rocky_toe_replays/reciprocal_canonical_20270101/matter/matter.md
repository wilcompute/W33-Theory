# Actual monad matter metric and the SM-preserving height obstruction

Reconciliation: [Pass13192](https://github.com/wilcompute/W33-Theory/commit/34020b0eedb36343d7e50a6439fd23b17c040914) claimed an exact absence of the carrier loop mass, but [Pass13193](https://github.com/wilcompute/W33-Theory/blob/8e40f55/analysis/PASS13193_ORBITS.md) **withdraws that claim** because the ten-dimensional three-form Majorana-Weyl mass has an allowed mirror-even 489 component. The corrected parallel model estimates a small nonzero coefficient but still fails coupling matching in its circle comparator. This calculation makes no claim of exact loop-mass prohibition. The new parallel curved-monad analysis agrees that 27-only heights are not D-flat and the cubic does not split doublets and triplets. Our independent root certificate and actual numerical bundle/cohomology metric computation clarify two separate questions.

## 1. Geometry-derived Dolbeault representatives, not arbitrary family weights

Use the explicitly certified Fermat quintic monad and free Z5 quotient of the previous chiral and residue-algebra packets. The holomorphic family cubic is the exact three-orbit multiplication algebra, but physical kinetic metrics depend on the Hermitian Yang-Mills connection, Ricci-flat metric, and harmonic bundle-valued forms, not solely on the algebraic residues. Background numerical methods: [Numerical Hermitian Yang-Mills Connections and Vector Bundle Stability](https://arxiv.org/abs/1004.4399), [A Numerical Framework for Computing Physical Yukawa Couplings](https://arxiv.org/abs/2612.46465), and [Computation of quark masses from string theory](https://www.sciencedirect.com/science/article/pii/S0550321324003444).

For the actual polynomial map f:B→C, in an affine coordinate chart let R=(ff†)^−1 and P=I−f†Rf. Initially use diagonal ambient B metric proportional to the identity in its O(1) line metric. The minimal lift of a holomorphic section u of C is b=f†Ru. Since f is holomorphic, f b=u, and its Dolbeault connecting representative is

    α(u)=dbar b=P(dbar f†)Ru.

It is a closed V-valued (0,1)-form representing the correct H^1(V) class. We compute three representatives from y2 z2²,y2 z1z3,y2 z0z4, precisely the former cubic basis. The code independently finite-differences this derivative and the projected trial-section derivative (residual about 8e−11), and checks pointwise membership in ker(f).

The physical harmonic representative minimizes the squared L² norm over its affine Dolbeault class. Instead of treating the raw α as a physical solution, we use projected smooth sections v=P b0 and subtract their exact dbar v:

    dbar(P b0)=P dbar b0 − P(dbar f†)R f b0.

The first trial level comprises the six invariant holomorphic B sections; the second adds all 90 equivariant smooth global basis sections e_j z_a z_b bar(z_c)/||z||² with b_j−a−b+c=0 mod5. For each positive bundle/tangent metric we minimize the three-form Gram matrix by the Schur complement of these exact-form trial Gram matrices. The 96-dimensional trial space has numerical rank81, after removing its dependencies. This is a Galerkin upper-norm construction for the specified metrics in exact integration, not a rigorous quadrature error bound or a claim of having solved the full harmonic PDE.

## 2. Actual projective quadrature and induced-bundle controls

We integrate over all 20 ordered charts in which one coordinate is maximal and a second is next largest. Set the first to1, sample the other three complex coordinates uniformly in the unit disk via scrambled Sobol points, and solve the fifth power equation for the eliminated coordinate with a uniformly sampled root. Accept only samples where the solved coordinate indeed is second largest. This covers the smooth quintic once up to measure-zero chart coincidences. The removed coordinate magnitude is at least 4^(-1/5), preventing a small Jacobian denominator. The holomorphic-volume density is 1/(25 |z_eliminated|^8); the induced Fubini-Study density is det of the pullback Hermitian metric. Both are evaluated, with independent training and heldout scrambles. 512 Sobol points per chart yield 2774 and 2808 accepted points.

The raw, projected and refined cohomology metrics are transformed into the three algebra idempotent directions from the preceding exact cubic. Absolute normalized Gram correlations, heldout sample:

| reference metric / measure | raw representative | six exacts removed | all 96 exacts removed |
|---|---|---|---|
| induced FS / FS | .537,.580,.989 | .556,.470,.887 | .538,.454,.884 |
| induced FS / Ω | .584,.621,.990 | .549,.455,.889 | .532,.440,.888 |
| fitted diagonal B / FS | .583,.617,.992 | .595,.518,.900 | .582,.505,.899 |
| fitted diagonal B / Ω | .612,.642,.993 | .605,.523,.908 | .585,.505,.907 |

The raw representative can give an apparent highly correlated metric (normalized condition 241–396). Removing its exact component reduces this to 20.6–27.0. This is precisely why a cohomology calculation alone cannot assign a physical kinetic matrix.

The initial B induced kernel metric is not HYM. Its mean-curvature RMS in FS units is 5.94 training, 6.22 heldout (the integrated trace approximately zero, as c1=0 requires). Optimize five independent constant log diagonal weights of the ambient B fiber metric, with determinant fixed, on a small training subset. Heldout RMS drops to 5.31 but remains far from HYM. This fitted bundle metric is merely a diagnostic.

## 3. Finite Bergman approximation on the actual non-Abelian bundle

We then step beyond the ambient fiber ansatz. Approximate the CY tangent metric at degree-two by the Fermat-symmetric balanced ansatz with two monomial coefficients (square and cross). Balance them using the actual holomorphic-volume measure. Next construct global sections of V(k) by the explicit polynomial kernel of the monad map at k=3 and4, reducing the polynomial relation by Q. Numeric section kernels and independent GF101 ranks agree in all five Z5 character sectors. Dimensions are 57 and141, with polynomial-map residuals of order 10^-13. All sampled evaluation matrices have rank3.

At each sample choose an orthonormal frame of ker(f) and evaluate the global sections in this frame, E. The finite Bergman metric is encoded by K=E H^-1 E†. Iterate the bundle T-operator

    T(H)=(N/3) average_Ω[E† K^-1 E].

Use determinant/trace scale fixing, damped updates, and exact projection onto the five character-diagonal blocks to preserve deck equivariance despite quadrature noise. The T residual is an algebraic balance residual, **not** an HYM PDE residual. After 30 iterations the training residuals fall from roughly .30 and .28 to below 2e−4; the JSON also records independent heldout residuals.

Untwist the metric using the canonical determinant trivialization of V. If U is an ambient Euclidean orthonormal kernel frame, the canonical det V section has squared magnitude det(ff†) in that frame before the new fiber metric. Thus choose h_V=(det K/det(ff†))^(1/3) K^-1, giving exact unit determinant for the canonical SU3 trivialization. The code checks this identity pointwise. It also estimates the tracefree mean-curvature defect from derivatives of the holomorphic global sections in a locally chosen free-coordinate frame on V. This is an actual differentiated finite bundle metric diagnostic, not an assertion of HYM convergence.

Finally recompute the same 96-dimensional harmonic trial minimization, with the O(2) tangent metric and determinant-normalized V(3), V(4) metrics, using Ω-volume and independent heldout quadrature. The output records raw, six-trial and 96-trial matrices for both finite levels. Final full-trial heldout idempotent correlations are (.41753,.32352,.85474) for V(3) and (.41388,.32062,.85398) for V(4), with normalized metric conditions 15.1812 and 15.0567. By comparison the raw norms in the same balanced metrics have normalized conditions 215.2 and 213.5. Independent heldout T residuals are .04552,.07881; the tracefree mean-curvature RMS is 2.21665 and 1.96673. The latter reduction is encouraging but far from a certified HYM solution.

This is a controlled finite computational route from the exact monad to its physical-metric problem. It does not converge-certify the physical harmonic metric: higher embedding degrees, larger quadrature and trial spaces, and control of the Ricci-flat and HYM PDE residuals are still necessary. In particular the previously constructed two-sector symmetric CKM benchmark requires normalized idempotent-metric correlation .991997 (condition lower bound248.9 for that convention); smaller finite-level trial correlations are a numerical mismatch in these approximations, not a theorem excluding a physical flavor fit.

## 4. Independent exact mass obstruction in the actual chiral monad content

The monad has three chiral 27s, no conjugate 27s. Our exact E6 construction chooses a native 27 weight S; its orthogonal E6 roots are D5, and charge ψ(w)=3(w·S) yields 16_1+10_-2+1_4. Pick the second singlet N with ψ=1; their common orthogonal root set is A4. Choosing a chain of these roots gives ordinary SU3×SU2 and Y (norm5/6), and direct all-weight inspection shows the only SM-neutral 27 weights are precisely S,N with ψ=4,1. The actual signed cubic reconstructed from the E8 root brackets is zero on every singlet-pair contraction. Hence any singlet VEVs in any number of these 27s are F-flat for the cubic alone.

More constructively the two singlet-induced cubic mass matrices combine into five three-vertex stars (one distinct ψ=-2 5 component coupled to two conjugate components) and 12 isolated directions. For every nonzero complex singlet pair the rank of that mass matrix is exactly10. In all three algebra idempotent family sectors with nonzero singlet pairs this would be rank30, lifting the vectorlike extra 5+bar5 per family. This is a real mass mechanism **conditional on nonzero singlet VEVs**, not a mechanism splitting their color triplets from the electroweak doublets.

But with only the actual chiral fields all those singlets carry positive ψ. Tr_27 ψ²=72 and standard Tr_27 T²=3 imply Tψ=ψ/√24. A single cyclic order-five E6 Wilson element is toral and retains Cartan rank, hence Tψ remains a gauge direction in any alignment preserving these 27-SM singlets. The D potential obeys the exact lower bound

    V_D >= (g²/48) (Σ_i [4|S_i|²+|N_i|²])².

No nonzero SM-preserving D-flat VEV is possible from those chiral fields alone. A nontrivial positive family Kähler metric does not change the positivity conclusion; it just replaces sums by positive weighted norms (canonical normalization gives the displayed result). This prevents simply transplanting the earlier two-height 27/conjugate27 model to the actual stable three-family bundle. Additional charged conjugate sectors, a genuine FI/Green-Schwarz mechanism, noncommuting rank-breaking connection, or explicitly derived SUSY-breaking mass potential are needed. None is inferred merely from the cubic mass rank. The exact bound concerns the supplied 27-only content and ordinary gauge D term; it does not rule out all nonflat compactifications.

Replay: metric.py and tensor.json (NumPy/SciPy) regenerate metric.json; balanced.py imports metric.py and regenerates balanced.json; height.py and rootdata.py (NumPy/SymPy) regenerate height.json. The numerical metrics are conditional finite approximations; compare their physical outputs with numerical tolerances. The weight/cubic/height certificate is exact. No loop coefficient, physical HYM connection, physical CKM matrix or TOE is claimed.
