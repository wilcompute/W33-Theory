# Two calibrated clocks resolve the Hamiltonian branch ambiguity

The local positive Hamiltonian counterexample in the native-locality work and the static-tick obstruction in activation_record_dynamics_20261231 distinguish a discrete tick from its continuous generator. This note asks precisely which extra observable resolves the branch ambiguity. It deliberately does not assume a native duration or derive the golden ratio physically.

## Exact two-time theorem, including noncommuting Hamiltonians

Let H,K be arbitrary finite-dimensional Hermitian operators with eigenvalues h_a,k_b and orthonormal eigenvectors u_a,v_b. For two positive calibrated durations t1,t2, put D=h_a-k_b and w_ab=|<u_a,v_b>|². Direct expansion of the Frobenius norm gives

    ||H-K||_F² = sum_ab w_ab D²,
    sum_j ||exp(-it_j H)-exp(-it_j K)||_F²
          = sum_ab w_ab sum_j 4 sin²(t_j D/2).

No assumption that H,K commute or have a common eigenbasis is needed. If the two unitary samples agree and t2/t1 is irrational, a nonzero w_ab requires simultaneously t1 D and t2 D to be integer multiples of 2pi. Thus D=0 on every nonzero overlap and H=K. Equivalently, irrationally related sample times eliminate all logarithm branches in this time-independent, exactly calibrated model. For rational ratio p/q, H plus 2pi q Q/t1 gives the same samples whenever Q has integer spectrum and commutes with H. Local additive conserved charges supply precisely such counterexamples.

With ordinary quantum process tomography, global unitary phases are invisible. The same result therefore applies to Liouville generators A_H=I⊗H-H^T⊗I and channels U*⊗U. Since ||A_H-A_K||_F²=2d||H-K-Tr(H-K)I/d||_F², two incommensurate calibrated samples determine the Hamiltonian up to its scalar energy origin. Every spectral degeneracy is covered. This neither fixes the absolute energy zero nor resolves how the microscopic coupling responds to metric strain.

## Rigorous stability using the golden ratio

Choose units t1=1, t2=phi=(1+sqrt(5))/2. Assume |D|≤R, and X=R/(2pi). Write x=D/(2pi), and m,n nearest integers to x,phi x. Let delta=max(|x-m|,|phi x-n|). For |x|≤1/2 the first chord is at least 4|x|. For |x|>1/2, m≠0; the algebraic norm (phi m-n)(phi' m-n)=n²-mn-m² is a nonzero integer, where phi'=-1/phi. Therefore

    1 ≤ |phi m-n| |phi' m-n|
      ≤ (phi+1) delta [sqrt(5)(X+1/2)+(phi+1)/2].

A chord 2|sin pi y| is at least four times the distance from y to the closest integer. Combining these estimates proves

    (sum_j 4 sin²(t_j D/2))^(1/2) ≥ c(R)|D|,

where for X≤1/2, c(R)=2/pi, and otherwise

    c(R)=(2/pi) min(1,1/[X(phi+1)(sqrt(5)(X+1/2)+(phi+1)/2)]).

Consequently for ||H||,||K||≤E, using the two samples in the spectral identity yields a global inverse Lipschitz bound

    ||H-K||_F ≤ (||U_H(1)-U_K(1)||_F²+
                   ||U_H(phi)-U_K(phi)||_F²)^(1/2)/c(2E).

For phase-insensitive process samples use c(4E) and divide the right hand side by sqrt(2d), recovering the trace-centered Hamiltonian. This is an explicit stability theorem rather than simply an exact irrationality argument. Time calibration errors are also observable: if calibrated duration t is wrong by η, the channel can move by at most |η| ||A_H||_F by Duhamel, so calibration uncertainty must be counted in the data error. The bound is not asserted to be the finite-band optimal choice of times.

## Pascal/Fibonacci and sharp loss of precision

Consecutive Fibonacci numbers obey |phi F_n-F_(n+1)|=phi^(-n), and F_(n+1)^2−F_n F_(n+1)−F_n²=(-1)^n. Therefore a spectral difference 2pi F_n is *exactly* invisible to the first clock; the second chord is 2 sin(pi phi^(-n)), of order 1/F_n. Since the Hamiltonian difference is order F_n, the inverse conditioning grows as F_n². The R^-2 exponent of the global lower bound cannot be improved uniformly, even for commuting two-level examples. The identities also arise from consecutive shallow diagonal sums of Pascal: F_(n+1)=sum_j binom(n-j,j). This is a concrete operational use of phi, not a derivation that nature selects phi or that all physical clocks have this ratio. Two clocks with a rational ratio still alias exactly, however many repetitions are measured.

An autonomous process whose only accessible observations are at integer exchange counts cannot supply this extra calibration by assertion. A second clock must provide genuinely independent phase/duration data; even exact time-independent H recovery does not identify lapse/strain responses or resolve the static-locality obstruction where no such H exists. Nor is the overall energy-time scale determined if both times are uncalibrated.

## Verification and literature

clock_spectrum.py checks the spectral and channel formulas for 160 random noncommuting Hermitian pairs across dimensions 2,3,4,6 and bandwidths 0.1–100, 700007 scalar samples, 21 consecutive Fibonacci aliases and four rational-clock examples. The rigorous scalar inequality above is independent of sampling. The earlier positive local energy-branch counterexample is reproduced on a three-level comparator. Primary literature on Hamiltonian identification from temporal records: Zhang and Sarovar, https://doi.org/10.1103/PhysRevLett.113.080401, and the Hamiltonian tomography study, https://doi.org/10.1088/1367-2630/17/10/101001. Our result concerns full exact samples rather than restricted observations. It does not claim novel Diophantine theory or a physical derivation of constants.
