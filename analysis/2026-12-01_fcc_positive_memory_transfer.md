# Positive FCC boundary transfer with a discarded tensor pole retained as memory

The [cutoff channel calculation](2026-12-01_fcc_cutoff_channel_completion.md) measured two positive tensor residues in a discarded physical mode. The repo already constructs [free tensor Mehler kernels](2026-11-30_FCC_constraint_completion_TT_transfer.md). Here the actual low and high pole residues calibrate a joint Gaussian boundary observable. Its projected Euclidean correlations are reflection positive, but they fail an exact one-slice composition test. A separate quantum source pulse verifies that the apparent loss from the high vacuum is recovered by summing the excited high states.

This is an explicit Gaussian boundary and driven-source model. It keeps the physical pole information and discards analytic contact terms. It does not derive a nonlinear coupling to the discarded modes from the FCC action or a complete gravity measure.

## Extracting pole weights from the FCC edge fields

At each spatial character, use the original 15-edge Hessian, quotient its four gauge directions, and isolate the two-dimensional on-shell tensor kernel. With \(W\) its orthonormal basis and \(B\) the two conserved simplex stress sources, use the positive-frequency residue

$$
R=(W^\dagger B)^\dagger \big[W^\dagger(\partial_\theta H)W\big]^{-1}(W^\dagger B).
$$

Both eigenvalues are positive. At spatial characters \((0.27,0.18,-0.1)\) and \((1.3,0,0)\), respectively, the phases are \(0.03637371\ldots\) and \(0.14042448\ldots\). The low weights are approximately \(0.41233,0.41509\) and the high weights \(0.062829,0.065949\). Use their two spectral channels as standing-wave oscillator probes. Choosing one observed coordinate per channel to probe both poles is a supplied coarse observation, not free momentum mixing in the lattice action.

## A reflection-positive marginal that cannot compose on one observed slice

In each of the two channels the vacuum Euclidean covariance of the observed sum is

$$
C(n)=A e^{-\theta_L|n|}+B e^{-\theta_H|n|},
$$

where \(A,B\) are the low and high residues of that channel. This comes from two independent positive oscillator transfers, with Euclidean factors \(e^{-\theta_LN_L}\) and \(e^{-\theta_HN_H}\). Reflection pairs time slices through \(C(n+m)\) for \(n,m\ge0\). This is a sum of two positive rank-one matrices in each channel. Its rank across both channels is four. Gaussian reflection positivity follows for the marginal because it is a linear projection of the joint positive oscillator process.

Writing \(r_L=e^{-\theta_L}\) and \(r_H=e^{-\theta_H}\), the one-slice conditional-independence defect is

$$
C(2)-\frac{C(1)^2}{C(0)}=\frac{AB}{A+B}(r_L-r_H)^2.
$$

The two values are \(4.9507\times10^{-4}\) and \(5.1674\times10^{-4}\). Thus knowing the observed fields at the intermediate slice does not suffice to glue the two halves as a Gaussian Markov process. The rank-four reflection matrix is also a lower bound on the state dimension of a stationary linear realization of this covariance. Four oscillator coordinates realize it exactly, two more than the observed coordinates.

The effective inverse covariance exposes the missing history directly. With \(c_j=\cosh\theta_j\) and \(a_L=A\sinh\theta_L,\ a_H=B\sinh\theta_H\), the frequency-space covariance is \(a_L/(c_L-\cos\omega)+a_H/(c_H-\cos\omega)\). Polynomial division of its inverse gives a nearest-time part and a tail proportional to \(e^{-\mu|n|}\) for \(|n|\ge2\), where

$$
\cosh\mu=\frac{a_Lc_H+a_Hc_L}{a_L+a_H}.
$$

Both measured exponents lie between the two oscillator phases, approximately \(0.11357\) and \(0.11278\). Direct Fourier inversion verifies the tail at four delays. The Euclidean memory in the inverse covariance differs from the real-time retarded oscillatory memory of the isolated high pole.

## The high pole accounts for real-time exclusive loss

For a real source history \(j_n\), couple each high oscillator with a unitary kick \(\exp[i j_n\sqrt B(a+a^\dagger)]\), interleaved with its free evolution. The oscillator ends in a coherent state with displacement

$$
\alpha=i\sqrt B\sum_n j_n e^{-i(N-n)\theta_H}
$$

up to a common step convention. Its mean excited occupation is \(|\alpha|^2\). The source history also gives the same occupation through the quadratic noise kernel \(B\cos[(n-m)\theta_H]\). The vacuum probability is \(e^{-\sum|\alpha|^2}\), and the sum over all final oscillator states equals one. This is the single-oscillator form of the influence-functional construction. [Feynman and Vernon, *The Theory of a General Quantum System Interacting with a Linear Dissipative System*](https://www.roma1.infn.it/~presilla/teaching/mqm/feynman.vernon.1963.pdf)

For the supplied pulse the vacuum probability is \(0.0959133\) and the nonvacuum probability \(0.904087\). Direct finite Fock-space evolution reproduces the analytic Poisson probabilities. The recovered probability concerns excitations of the supplied driven high oscillator. It is not a cross section for the coupled gravitational field.

Finally, use the existing [length-derived boundary Gram matrices](2026-11-30_length_frame_transfer_threshold_targets.md) for three FCC interface perturbations. Attach oscillator coherent-state features to the seven half-history labels using supplied pulses. Their pairwise overlap matrix is positive semidefinite, so its entrywise product with the length Gram matrix is positive semidefinite. The numerical controls retain positivity and resolve high-mode overlap suppression of about \(28\%\). This tests compatibility with the actual boundary feature Gram data. It does not fix the pulse functional from the geometry or the full interface constraint measure.

The [replay](toe_20261201_fcc_positive_memory_transfer.py) reproduces the [residue, memory, probability and boundary Gram certificate](../data/toe_20261201_fcc_positive_memory_transfer.json).
