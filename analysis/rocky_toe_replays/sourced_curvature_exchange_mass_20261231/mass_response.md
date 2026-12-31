# Geometrically suppressed mass has an exact distributed strain sensitivity

The earlier project established geometric tunneling energy hierarchies (Catalan junction paths, dimer arms), and distinguished wavefunction localization from reciprocal stress. This independent comparator asks what happens to an exponentially small mass scale if local microscopic information exchanges are strained. It uses the familiar chiral dimer chain (primary context Su–Schrieffer–Heeger https://doi.org/10.1103/PhysRevLett.42.1698; finite edge-mode discussion https://arxiv.org/abs/1509.02295), but derives a nonperturbative logarithmic strain bound, including nonuniform bond strengths.

Let the off-diagonal chiral hopping block Q be n×n upper bidiagonal, Q_ii=h_i>0, Q_i,i+1=J_i>0. The full Hermitian Hamiltonian [0 Q; Q^T 0] has eigenenergies ±singular values of Q; define the smallest positive energy m=σ_min(Q), or the pair splitting 2m. This is a finite-cluster excitation, not a particle rest mass measurement. Suppose adjacent ratios h_i/J_i and h_(i+1)/J_i are at most r<1.

By exact triangular inversion, after removing alternating signs,
    A |Q^-1|_ij = 1_(i≤j) ∏_(k<i) h_k/J_k ∏_(k>j) h_k/J_(k−1),
where A=(∏ h_i)/(∏ J_i). The corner entry i=1,j=n is one, and the sum of squared entries is at most (1−r²)^−2. Therefore, without a perturbation series,
    (1−r²)A ≤ m ≤ A.
This works also for disordered positive couplings satisfying the local ratios.

Let u,v be the positive normalized largest singular vectors of M=A|Q^-1| (entry nonnegative, irreducible positive M M^T), and define probability weights
    w_ij=u_i M_ij v_j / ||M||₂.
They sum to one. The exact local logarithmic mass response is
    ∂log m/∂log h_k = Σ_(i≤k≤j) w_ij,
    −∂log m/∂log J_k = Σ_(i≤k<j) w_ij.
This follows by differentiating the largest singular value of |Q^-1|, using its interval product entries. Thus each derivative lies between zero and one. For h_k the omitted weights correspond to j<k or i>k; their matrix norms are bounded by the Frobenius tails of M. Hence
    1−(r^k+r^(n−k+1))/(1−r²) ≤ ∂log m/∂log h_k ≤1.
For J_k the corresponding lower bound on the negative derivative is 1−(r^k+r^(n−k))/(1−r²). There is an exact sum rule: sum h-derivatives minus sum of the positive J-sensitivities is one, since each weighted interval contains one more weak link than strong links.

The physical surprise: this mass scale can be sensitive to essentially EVERY link in a bridge even though the low-mode probability density is exponentially concentrated at the ends. For n=64, r=.5, the middle wavefunction probability is about 1.02e−19, yet each middle log weak-link sensitivity is essentially +1 and strong-link sensitivity −1. Uniformly changing only h gives a logarithmic response of 63.333333, changing only J gives −62.333333, while rescaling all microscopic energies together gives precisely +1. The *absolute* energy response remains tiny, but the *fractional* response to differential strain is large. A universal lapse rescaling acts identically on all gaps; a geometric distortion that changes the relative strengths can introduce amplified nonuniversal responses across a hierarchy. A physical equivalence principle therefore cannot be inferred from the hierarchy itself; the metric coupling must select the common rescaling or enforce another compensating symmetry. No gravitational field, observed particle mass, or equivalence-principle violation in the actual universe is claimed.

Tested 48 uniform/disordered configurations through n=128. Exact inverse factor, norm bound, distributed gradient inequalities and sum rule; finite difference of log energy stable even for exponentially small energies, maximum derivative residual 1.58e−9. Ordinary direct SVD checked where spectral resolution permits. Run python mass_response.py.
