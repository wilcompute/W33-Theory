# Exact zero-energy realization using only pair interactions and one mediator

The previous [two-body impossibility certificate](../orientation_index_20261231/selector.md) applies on the original six-carrier branch with no extra system. Here we keep exactly that code as the projection of a dressed ground space. This is a different claim from an undressed ground code.

## Fourier duality in the minor sector

Use the three effective minor bosons of the earlier proof. Write A_i for occupation of a mode and B_i for occupation of a Fourier-rotated mode. The function f(n)=n(n-1)(3-n)/2 is the indicator n=2 on 0,1,2,3. Then sum f(A_i)=Q selects the permutations of 210. In the Fourier basis a cyclic permutation is diagonal. Its nonzero charges occur exactly on permutations of 210, since 300 permutations and 111 have zero charge. Thus sum f(B_i)=I-P and

    H_target = I - sum f(A_i) + sum f(B_i) = 2I-P-Q.

## Engineering the selector

Use a 13-level mediator, with one reference, six hopping levels and six excited levels indexed by the six N=A_i or B_i. Put a=t on the A levels and -t on B with 0<t<1/3. Let s=-1 on A, +1 on B. For strength scale L>0 define

    g^2 = (1+a)(1+2a)(1+3a)/(2|a|)
    D_N = L (1+aN),      V_N = sqrt(L) g N.

There is no coupling among excited levels. To calculate the needed counterterm first define polynomials r_N(N) defined on integer occupations by

    r_N(n) = s f(n) + g^2 n^2/(1+a n).

Its third forward difference is -3s - 6 a g^2/[(1+a)(1+2a)(1+3a)] = 0. Hence r_N is quadratic. Placing this polynomial directly on a reference level would require a three-body term. Instead use the following six extra hopping levels.

Write r(n)=r(1)n+b n(n-1), where b=1/(2t)+sign(a)>0. Within each of the two bases add three excited levels of energy L with reference-to-excited matrix elements sqrt(2b L) times T_i = b_(i+1)^dagger b_i, with indices cyclic and b_i here denoting a boson annihilator. Their total second moment satisfies

    sum T_i^dagger T_i = sum N_i (N_(i+1)+1)
                         = 6 I - sum N_i(N_i-1)/2.

Consequently a scalar reference energy 1+sum_bases [3r(1)+12b] suffices. Eliminating the hopping levels produces exactly the needed quadratic terms. Eliminating the six number-coupled levels then subtracts g^2 n^2/(1+a n). All excited blocks are strictly positive. The zero-energy Schur complement is H_target, so the full Hamiltonian is positive with a two-dimensional kernel projecting bijectively to the logical space. For block entries H00,V*,V,D the lift of a logical vector u is (u,-D^(-1) V u). This is exact at zero energy. The entire excited spectrum is not obtained by this elimination.

Each nonconstant mediator coupling is linear in a collective family generator. On the original branch these are linear combinations of individual carrier transitions and constants, via the cofactor representation. Thus each coupling is between one carrier and the mediator. This presumes one physical system with 13 levels. Realizing those levels with many qubits, enforcing the branch, and deriving the tuned couplings from a more basic interaction are separate problems.

## Cost

Rows of mediator.py give the first positive eigenvalue, the two reference weights and a squared complementary-channel leakage diagnostic from the normalized dressed basis. At t=1/4 and L=10000 the gap is about 0.99216 and both weights about 0.99218. The mediator leaks information at finite scale. Taking larger L increases the required energies and hopping amplitudes. The earlier whole-family erasure theorem applies to the projected code. It has not been proved for the dressed states. This construction does not assert passive cooling, an exact bare ground code, or a minimal mediator size.
