# Finite-work replenishment does not replenish common-mode coherence

Extension of the coherent condensate recharge result in prep.md. Supply a fixed total number M of bosonic work quanta in n sites. In each step add one local quantum with number-normalized incoherent channel

    R(ρ) = (Σ_i a_i† ρ a_i)/(M+n).

This is trace-preserving between fixed-M and fixed-(M+1) sectors by Σ a_i a_i†=M+n. By unitary mode change, the sum is equally Σ_j b_j†ρ b_j, including the uniform mode W. In the number-diagonal comparator the exact transition is n_j→n_j+1 with probability (n_j+1)/(M+n): the standard Pólya urn. More generally expectation of the augmented occupation fraction (N_W+1)/(M+n) is invariant, even for coherent inputs, since the adjoint channel gives E N_W'=E N_W+(E N_W+1)/(M+n). Starting vacuum never preferentially populates the uniform mode in mean; the condensate fraction is 1/n. From an initially pure M0-boson condensate the probability to remain completely condensed after t independent incoherent injections is exactly (M0+1)_t/(M0+n)_t, decreasing polynomially as t^{-(n−1)}. Thus replenishing bare energy by a homogeneous local incoherent source does not autonomously regenerate the coherence needed by the shared-port recharge. Additional coherent pumping, cooling, or correlated quantum work preparation is necessary, and its preparation cost must be included.

Replayed exact Fraction-valued transition enumeration in work_replenishment.py. It verifies normalization, invariant expectation and all-condensed probability on 16 (n,M0) choices through 8 injections. This is a supplied number-normalized injection channel, not a thermal equilibrium or autonomous condensation theorem.
