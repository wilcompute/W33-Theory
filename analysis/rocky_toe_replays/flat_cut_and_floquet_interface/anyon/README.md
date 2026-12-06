# Explicit Fourier map on all exceptional-double anyons

For the previous categorical equivalence, set A=F2^4/<1111> and K=S4. The coordinate pairing identifies its Pontryagin dual with the even subspace, equivariantly. The untwisted group doubles are the Drinfeld centers of Vec_(A⋊K) and Vec_(A*⋊K).

## Braided functor, not merely matching modular histograms

Write a center object as an (A⋊K)-graded Yetter–Drinfeld space V with compatible group action. Let L_b be its A action and K_k its K action. On the old k-sector V_k=⊕_a V_(a,k), decompose into A weights χ with L_b v=χ(b)v. In the new object the weight-χ subspace has grade (k·χ,k), where (k·χ)(b)=χ(k⁻¹b). Its new K action is the old K action; its new A* action M_μ multiplies the old (a,k) grade by μ(a). The sign convention is fixed by L_b M_μ L_b⁻¹/M_μ=μ(kb)/μ(b), giving exactly the conjugation of the new grade by μ. The K covariance is direct. Applying the construction twice gives grade (ka,k) on old V_(a,k) and action L_(k⁻¹b) on the k-sector. K_k identifies the result with V; it intertwines both actions and grades.

The tensorator J:F(V)⊗F(W)→F(V⊗W) sends v⊗w to L_b v⊗w on w's old grade (b,l). It is unitary (controlled by orthogonal old grades). It intertwines dual charge action since the resulting old tensor flux coordinate is a+(1−k)b+kb=a+b. For v of old A-weight χ and w of old A-weight ψ, J's result has old total weight (l⁻¹χ)ψ, and hence the new grade is exactly the product (kχ,k)(lψ,l). On a third old flux (c,m), both associativity paths yield L_(b+c)v⊗L_c w⊗z. For braiding, take v in old k-sector with A-weight χ and w of old grade (b,l). The new braid sends it to χ(b)K_k w⊗v. After J_(W,V), the component on the old (a,k) grade of v is χ(b)L_a K_k w⊗v_a. This is exactly what the old braid does after applying J_(V,W). Thus the map preserves the braid operation explicitly. This derivation is exact, not a numerical assertion.

## Formula for each new centralizer character

For a prospective new flux g'=(kχ,k) and h'=(μ,l)∈C(g'), its trace on that fiber is Tr(P_χ M_μ K_l on V_k). Here P_χ=(1/|A|)∑_b χ(b)⁻¹ L_b. Written entirely in old simple-label character data, it is

    (1/|A|) ∑_{a,b : la+(1−k)b=a} χ(b)⁻¹ μ(la) Tr_old_fiber(a,k)[(b,l)].

The old trace is zero for a grade not in the old flux class; otherwise conjugate (b,l) back to a chosen old class representative and evaluate its centralizer character. Exactly one new flux class has nonzero identity trace, and the remaining values identify its unique centralizer irrep by character inner products. This is a formula for the map on arbitrary individual simple labels, not just total counts.

Run `python replay.py` (NumPy). It constructs the 192-element groups independently, obtains centralizer character tables by diagonalizing a seeded Hermitian combination of central class sums and using character orthogonality, and prints all 146 row labels in the two reproducible table orderings. It checks the forward and reverse maps and their inverseness, plus every dimension and topological spin. Character computations on the machine are floating point with explicit residual checks; the braided proof and character-projector identity above are exact. Of 14 pure-charge completion-group labels, 5 remain pure charges and 9 become nontrivial normal-subgroup fluxes; conversely 8 originally nontrivial normal fluxes map to pure charges in W(D4). This is a gauge-model duality, not an identification of microscopic groups or a dynamical phase-transition result.
